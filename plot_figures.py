"""Rebuild the three manuscript figures from supplied aggregate plotting data."""
from pathlib import Path
import argparse
import json

from PIL import Image
import original_plotting as source

ROOT = Path(__file__).resolve().parent
NAMES = {
    'Figure3_company_flow_current': 'Figure_1_company_flow',
    'Figure2_baseline_evidence_current': 'Figure_2_baseline_evidence',
    'Figure1_publication_business_exit_current': 'Figure_3_cumulative_incidence',
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'outputs')
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    def export(fig, original_name):
        stem = args.output_dir / NAMES[original_name]
        for extension in ('png', 'svg', 'eps'):
            fig.savefig(stem.with_suffix('.' + extension), dpi=300, bbox_inches='tight')
        tiff = stem.with_suffix('.tiff')
        fig.savefig(tiff, dpi=1200, bbox_inches='tight',
                    pil_kwargs={'compression': 'tiff_lzw'})
        with Image.open(tiff) as image:
            rgb = Image.new('RGB', image.size, 'white')
            rgb.paste(image.convert('RGB'),
                      mask=image.getchannel('A') if image.mode == 'RGBA' else None)
            rgb.save(tiff, dpi=(1200, 1200), compression='tiff_lzw')
        source.plt.close(fig)
        print(stem.name)

    source.export = export
    source.build_figures(json.loads((ROOT / 'inputs/figure_data.json').read_text()))


if __name__ == '__main__':
    main()

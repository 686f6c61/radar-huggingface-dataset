# VBoussot/TotalSegmentator-KonfAI

## Resumen

TotalSegmentator-KonfAI es una adaptación acelerada con KonfAI del modelo TotalSegmentator, un sistema de segmentación médica multi-órgano para imágenes de tomografía computarizada (CT) y resonancia magnética (MRI). Lo desarrolla VBoussot y se distribuye bajo licencia Apache 2.0 en Hugging Face, con un repositorio de 7,6 GB.

El modelo resuelve la segmentación automática de estructuras anatómicas en volúmenes 3D: desde 117 órganos en CT de cuerpo completo hasta 50 estructuras en MRI, 77 etiquetas dentales en CBCT/CT y 4 etiquetas de vasos pulmonares. Su relevancia radica en que reimplementa el pipeline de TotalSegmentator sobre el framework KonfAI, logrando entre 1,8 y 3,9 veces más velocidad y entre 2,7 y 4,8 veces menos RAM de host que la implementación original, manteniendo los mismos pesos.

La arquitectura subyacente es una 3D residual UNet con parches de `[96, 128, 160]` voxels remuestreados a 1,5 mm, con variantes específicas para dientes, estructuras craneofaciales y vasos pulmonares que conservan los planes de nnU-Net originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D residual UNet (basada en nnU-Net) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | no aplica (segmentación de imagen médica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Pipeline | image-segmentation |
| Libreria | konfai |
| Tamano del repositorio | 7,6 GB |
| Modalidades | CT, MRI, CBCT |
| Variantes | `total` (117 etiquetas, ensemble de 5), `total-3mm` (117, 1 modelo), `total_mr` (50, ensemble de 2), `total_mr-3mm` (50, 1 modelo), `teeth` (77, 0,5 mm), `craniofacial_structures` (7, 0,5 mm), `lung_vessels` (4), `total-3mm-crop` (117, 3 mm) |

## Arquitectura y entrenamiento

El modelo emplea una 3D residual UNet, herencia directa de los planes de nnU-Net utilizados por TotalSegmentator. El pipeline estándar (`total`) procesa parches de `[96, 128, 160]` voxels remuestreados a 1,5 mm de espaciado, con un ensemble de 5 modelos para maximizar la precisión. Las variantes `teeth`, `craniofacial_structures`, `lung_vessels` y `total-3mm-crop` conservan los parches y espaciados de sus respectivos planes nnU-Net originales (0,5 mm para dientes y estructuras craneofaciales, 3 mm para las variantes rápidas).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de segmentación). La innovación técnica principal es la reimplementación del pipeline sobre KonfAI, que introduce selección automática del tamaño de batch según la VRAM libre, acumulación en GPU y streaming para volúmenes grandes, lo que permite reducir el uso de RAM de host y acelerar la inferencia sin modificar los pesos. Las variantes `teeth`, `craniofacial_structures`, `lung_vessels` y `total-3mm-crop` requieren una versión de KonfAI superior a 1.8.8.

## Capacidades

- Segmentación 3D multi-órgano en CT de cuerpo completo con 117 etiquetas.
- Segmentación en MRI con 50 etiquetas (`total_mr`).
- Segmentación dental en CBCT/CT con 77 etiquetas a 0,5 mm de resolución (`teeth`).
- Segmentación de estructuras craneofaciales (7 etiquetas) a 0,5 mm (`craniofacial_structures`).
- Segmentación de vasos pulmonares (4 etiquetas) con recorte automático a los pulmones (`lung_vessels`).
- Variantes rápidas a 3 mm (`total-3mm`, `total_mr-3mm`) para equipos con menos de 24 GB de VRAM.
- Recorte automático de regiones de interés (`total-3mm-crop`).
- Selección automática de batch size en función de la VRAM disponible.
- Despliegue mediante CLI (`totalsegmentator-konfai`), runner genérico de KonfAI y visor interactivo SlicerKonfAI.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Planificación quirúrgica en oncología: el modelo `total` segmenta 117 órganos en CT de cuerpo completo, permitiendo delimitar volúmenes tumorales y órganos de riesgo con un ensemble de 5 modelos para mayor precisión en el contorno.
- Dosimetría en radioterapia: la segmentación automática de órganos de riesgo (OAR) acelera la planificación de tratamientos, y la variante `total-3mm` ofrece un equilibrio entre velocidad y precisión para volúmenes grandes.
- Odontología y cirugía maxilofacial: la variante `teeth` segmenta 77 estructuras dentales a 0,5 mm en CBCT, útil para planificación de implantes y ortodoncia.
- Análisis de vasos pulmonares: `lung_vessels` recorta automáticamente los pulmones detectados por `total-3mm-crop` y segmenta 4 etiquetas vasculares, aplicable en estudios de embolia pulmonar o planificación de resecciones.
- Segmentación en MRI: `total_mr` segmenta 50 estructuras en resonancia magnética, útil en estudios de cuerpo completo o abdominales donde no hay CT disponible.
- Investigación clínica a gran escala: el streaming de KonfAI mantiene el uso de VRAM acotado (10,6 GB en volúmenes de 512×512×531) frente a los 23,1 GB del original, lo que permite procesar cohortes grandes en GPUs de 24 GB.
- Integración en visores médicos: SlicerKonfAI permite ajustar tamaño de parche y batch desde un diálogo avanzado, facilitando la validación interactiva por radiólogos.

## Benchmarks y rendimiento

Datos medidos con el mismo input, los mismos pesos (Datasets 291–295, 1,5 mm, ensemble de 5 modelos `total`), PyTorch 2.12.1 con cu13.0, una NVIDIA RTX PRO 5000 (24 GB) y TotalSegmentator 2.18.0 (2026-09-09):

| Caso (voxels) | Herramienta | Tiempo | RAM pico | VRAM pico |
|---|---|---|---|---|
| S (240 × 220 × 200) | KonfAI | 7,6 s | 5,0 GB | 12,3 GB |
| S (240 × 220 × 200) | Original | 29,9 s | 22,6 GB | 3,3 GB |
| M (249 × 246 × 246) | KonfAI | 17,7 s | 5,2 GB | 15,4 GB |
| M (249 × 246 × 246) | Original | 58,3 s | 25,2 GB | 7,1 GB |
| L (512 × 512 × 531) | KonfAI | 212 s | 17,6 GB | 10,6 GB |
| L (512 × 512 × 531) | Original | 377 s | 47,9 GB | 23,1 GB |

KonfAI es entre 1,8 y 3,9 veces más rápido y usa entre 2,7 y 4,8 veces menos RAM de host. En casos pequeños y medianos consume más VRAM que el original (intercambio por velocidad), pero en casos grandes el streaming acota la VRAM a 10,6 GB frente a los 23,1 GB del original. No se han publicado métricas de precisión (Dice, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para `total` (ensemble de 5): 12,3 GB en casos pequeños, 15,4 GB en medianos y 10,6 GB en grandes (con streaming).
- VRAM estimada para `total-3mm` (1 modelo): no disponible, pero el autor recomienda usarlo en tarjetas con menos de 24 GB.
- GPU recomendadas: NVIDIA RTX PRO 5000 (24 GB) es la referencia medida; cualquier GPU con 24 GB o más debería ejecutar `total` con batch auto-seleccionado.
- En consumer GPU: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) para `total`; para tarjetas con menos VRAM se recomienda `total-3mm`.
- Opciones de despliegue: CLI `totalsegmentator-konfai`, runner genérico `konfai-apps infer`, SlicerKonfAI (interactivo), y el paquete PyPI `totalsegmentator-konfai`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: 7,6 s (S), 17,7 s (M) y 212 s (L) en RTX PRO 5000 para `total`; el original tarda 29,9 s, 58,3 s y 377 s respectivamente.
- Tamaño del repositorio: 7,6 GB, lo que condiciona el espacio en disco y la descarga inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TotalSegmentator-KonfAI | no disponible | no aplica (3D) | 1,8–3,9× más rápido que el original; 2,7–4,8× menos RAM | Apache 2.0 | Hugging Face, PyPI, GitHub |
| TotalSegmentator (original) | no disponible | no aplica (3D) | Referencia: 29,9 s (S), 58,3 s (M), 377 s (L) | Apache 2.0 | GitHub, PyPI |
| nnU-Net (framework base) | no disponible | no aplica (3D) | Depende del plan y dataset | Apache 2.0 | GitHub, PyPI |

No se dispone de datos de benchmarks de precisión ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (Dice, Hausdorff, etc.) en la información disponible; el rendimiento reportado es exclusivamente de velocidad y memoria.
- El uso de más VRAM en casos pequeños y medianos (12,3–15,4 GB frente a 3,3–7,1 GB del original) puede impedir la ejecución en GPUs de menos de 24 GB con la variante `total`; en esos casos hay que usar `total-3mm`.
- Las variantes `teeth`, `craniofacial_structures`, `lung_vessels` y `total-3mm-crop` requieren KonfAI superior a 1.8.8; versiones anteriores fallan.
- La segmentación está entrenada para CT, MRI y CBCT; no se garantiza su comportamiento en otras modalidades ni en anatomías fuera de distribución.
- El modelo no procesa texto ni idiomas; no aplica la evaluación de sesgos lingüísticos, pero sí puede heredar sesgos de los datasets de entrenamiento de TotalSegmentator (composición demográfica no disponible).
- Riesgo de alucinación de estructuras en volúmenes con artefactos, bajo contraste o campos de visión parciales; no se documentan umbrales de confianza en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero las imágenes de ejemplo del repositorio tienen licencias propias: `total/preview.webp` proviene de SynthRAD2025 (CC BY-NC 4.0, no comercial) y `total_mr/preview.webp` de TotalSegmentator MRI (CC BY 4.0, con imágenes de Imaging Data Commons bajo CC BY 3.0 o CC BY 4.0).
- El tamaño del repositorio (7,6 GB) y la dependencia de KonfAI condicionan el despliegue en entornos con espacio o versiones restringidas.

## Enlaces

- Hugging Face: https://huggingface.co/VBoussot/TotalSegmentator-KonfAI
- TotalSegmentator original: https://github.com/wasserth/TotalSegmentator
- KonfAI: https://github.com/vboussot/KonfAI
- SlicerKonfAI: https://github.com/vboussot/SlicerKonfAI
- PyPI: https://pypi.org/project/totalsegmentator-konfai/
- SynthRAD2025 (imagen de ejemplo): https://zenodo.org/records/14918089
- TotalSegmentator MRI (imagen de ejemplo): https://zenodo.org/records/22688334

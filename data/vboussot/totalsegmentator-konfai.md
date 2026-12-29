# VBoussot/TotalSegmentator-KonfAI

## Resumen

TotalSegmentator-KonfAI es una adaptación acelerada con KonfAI del modelo TotalSegmentator, una red de segmentación multiórgano de cuerpo completo para tomografías computarizadas (CT) y resonancia magnética (MRI). Lo publica el usuario VBoussot en Hugging Face y reempaqueta los modelos nnU-Net originales de TotalSegmentator (desarrollado por wasserth) en un formato ejecutable mediante la librería KonfAI y exportable a ONNX.

El modelo resuelve la segmentación automática de estructuras anatómicas: hasta 117 etiquetas en CT (`total`), 50 en MRI (`total_mr`), 77 etiquetas dentales (`teeth`), 7 estructuras craneofaciales y 4 relacionadas con vasos pulmonares. Su relevancia actual radica en el rendimiento: en una CT de 512 × 512 × 325 píxeles con el modelo `total` y su ensemble de 5 modelos, KonfAI completa la inferencia en 28 s con 9,4 GiB de VRAM y 2,6 GiB de RAM, frente a 121 s, 11,7 GiB de VRAM y 32,0 GiB de RAM del TotalSegmentator original (4,4 veces más rápido).

La arquitectura subyacente es nnU-Net PlainConvUNet, con parches de `[128, 128, 128]` para `total`, `[96, 128, 160]` para `total-3mm` y `[96, 96, 128]` para `total_mr-3mm`, reescalados a 1,5 mm cuando no se indica otro espaciado. El repositorio ocupa 9,8 GB y acumula 12.622 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net PlainConvUNet (red convolucional 3D tipo U-Net) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen) |
| Tipos de cuantizacion | no disponible (exportación a ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | KonfAI / ONNX (librería `konfai`, tag `onnx`) |

Variantes incluidas en el repositorio:

| Tarea | Modalidad | Etiquetas | Ensemble | Notas |
|---|---|---|---|---|
| `total` | CT | 117 | 5 | máxima precisión |
| `total-3mm` | CT | 117 | 1 | rápido (3 mm) |
| `total_mr` | MRI | 50 | 2 | — |
| `total_mr-3mm` | MRI | 50 | 1 | rápido (3 mm) |
| `teeth` | CBCT / CT | 77 | 1 | 0,5 mm, recorta a los dientes |
| `craniofacial_structures` | CT / CBCT | 7 | 1 | 0,5 mm, recorta al cráneo |
| `lung_vessels` | CT | 4 | 1 | recorta a los pulmones |
| `total-3mm-crop` | CT | 117 | 1 | usado para recorte |
| `total-6mm-crop` | CT | 117 | 1 | usado para recorte |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura nnU-Net PlainConvUNet, una U-Net convolucional 3D con bloques de convolución estándar (sin atención ni mecanismos transformer), que es la base de TotalSegmentator. La adaptación a KonfAI mantiene los pesos y planes de nnU-Net pero reorganiza la ejecución: los datos se reescalan a 1,5 mm salvo indicación contraria y se procesan por parches de tamaño `[128, 128, 128]` en `total`, `[96, 128, 160]` en `total-3mm` y `[96, 96, 128]` en `total_mr-3mm`; el resto de variantes usan el parche definido en sus planes de nnU-Net. El tamaño de batch se ajusta automáticamente a la memoria libre de la GPU y se puede forzar con `--patch-size` y `--batch-size`.

No se proporcionan en la información disponible detalles sobre el número de tokens o volúmenes de entrenamiento, la composición del dataset, ni si se aplicó ajuste fino con RLHF o DPO (no aplica en un modelo de segmentación). Las imágenes de ejemplo del repositorio proceden de SynthRAD2025 (CC BY-NC 4.0) y de TotalSegmentator MRI (CC BY 4.0, con imágenes de Imaging Data Commons bajo CC BY 3.0 o CC BY 4.0). Los modelos requieren KonfAI 1.9.2 o superior.

## Capacidades

- Segmentación multiórgano de cuerpo completo en CT con hasta 117 etiquetas (`total`).
- Segmentación en MRI con hasta 50 etiquetas (`total_mr`).
- Segmentación dental en CBCT/CT con 77 etiquetas (`teeth`), a 0,5 mm.
- Segmentación de estructuras craneofaciales (7 etiquetas) a 0,5 mm.
- Segmentación de vasos pulmonares (4 etiquetas).
- Modos "crop": recorte automático a regiones de interés (dientes, cráneo, pulmones) para segmentaciones de alta resolución.
- Variantes rápidas a 3 mm y 6 mm para flujos de trabajo con menos memoria o menor tiempo de ejecución.
- Soporte de ensemble: `total` combina 5 modelos y `total_mr` combina 2.
- Ejecución mediante línea de comandos (`totalsegmentator-konfai`) o runner genérico de KonfAI.
- Integración interactiva con SlicerKonfAI, con diálogo avanzado para sobrescribir tamaño de parche y batch.
- No dispone de capacidades de texto, visión general, tool calling, agentes ni multilingüismo: es un modelo puramente de segmentación de imagen médica.

## Casos de uso

- **Segmentación de órganos en CT abdominal y torácica para investigación clínica**: usar `total` con su ensemble de 5 modelos para obtener las 117 etiquetas anatómicas a 1,5 mm, con la precisión máxima del repositorio.
- **Integración en PACS o pipelines de radiología**: ejecutar `totalsegmentator-konfai segment total -i input_ct.nii.gz -o output/` sobre volúmenes NIfTI y consumir los archivos de etiquetas resultantes para medición volumétrica o planificación quirúrgica.
- **Análisis dental en CBCT**: aplicar `teeth` (77 etiquetas, 0,5 mm) tras localizar los dientes con `craniofacial_structures`, útil para ortodoncia o planificación de implantes.
- **Evaluación de vasos pulmonares en CT de tórax**: usar `lung_vessels` (4 etiquetas) sobre el recorte que genera `total-3mm-crop` en los pulmones.
- **Segmentación en resonancia magnética**: emplear `total_mr` (50 etiquetas, ensemble de 2) o `total_mr-3mm` (1 modelo, 3 mm) según el compromiso entre precisión y tiempo.
- **Despliegue con memoria limitada**: usar las variantes `total-3mm` o `total-6mm-crop` para reducir el parche y la memoria pico, o ajustar `--patch-size` y `--batch-size` desde la CLI para adaptarse a la GPU disponible.
- **Flujos interactivos en 3D Slicer**: ejecutar las variantes desde SlicerKonfAI y lanzar el recorte a cráneo o dientes desde el diálogo *Advanced*, útil para revisión manual en radioterapia o neurología.
- **Orquestación de inferencia con KonfAI**: servir los modelos con el runner genérico `konfai-apps infer VBoussot/TotalSegmentator-KonfAI:total -i input_ct.nii.gz -o output/` dentro de un servicio de inferencia compartido con otros modelos KonfAI.

## Benchmarks y rendimiento

Se ha publicado una única medición de rendimiento en una CT de 512 × 512 × 325 píxeles con el modelo `total` (ensemble de 5 modelos, un archivo de etiquetas por lado), con GPU NVIDIA RTX PRO 5000 (24 GB), PyTorch 2.12.1, KonfAI 1.9.2 y TotalSegmentator 2.18.0, medida el 2026-12-26 como media de dos ejecuciones:

| Herramienta | Tiempo | RAM pico | VRAM pico |
|---|---|---|---|
| KonfAI | 28 s | 2,6 GiB | 9,4 GiB |
| Original | 121 s | 32,0 GiB | 11,7 GiB |

KonfAI es 4,4 veces más rápido en esta CT y reduce la RAM pico de 32,0 GiB a 2,6 GiB. No se han publicado resultados de benchmarks de métricas de segmentación (Dice, precisión por órgano, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM pico medida**: 9,4 GiB para `total` con ensemble de 5 modelos en una RTX PRO 5000 de 24 GB; el modelo original requiere 11,7 GiB.
- **RAM pico**: 2,6 GiB frente a 32,0 GiB del original, lo que permite ejecutar en máquinas con menos memoria de sistema.
- **GPUs recomendadas**: el autor reporta medidas sobre NVIDIA RTX PRO 5000 (24 GB); no se documentan resultados en A100, H100 o RTX 4090.
- **Consumer GPU**: no disponible (no hay datos publicados de ejecución en GPU de consumo; las variantes `total-3mm`, `total_mr-3mm`, `teeth` y `craniofacial_structures` usan menos modelos o parches menores y deberían requerir menos VRAM, pero no se cuantifica).
- **Ajuste de memoria**: el tamaño de batch se adapta a la memoria libre de la GPU y puede forzarse con `--patch-size` y `--batch-size`.
- **Opciones de despliegue**: CLI `totalsegmentator-konfai`, runner genérico `konfai-apps infer`, SlicerKonfAI para uso interactivo, y exportación a ONNX (tag `onnx` del repositorio).
- **Latencia y throughput**: 28 s por CT de 512 × 512 × 325 con `total` en RTX PRO 5000; no se documentan valores para otras variantes ni GPUs.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tareas / etiquetas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| TotalSegmentator-KonfAI (este) | nnU-Net PlainConvUNet vía KonfAI/ONNX | CT 117, MRI 50, dientes 77, cráneo 7, vasos 4 | Apache 2.0 | 28 s y 9,4 GiB VRAM en CT 512×512×325 (RTX PRO 5000) | Hugging Face (`VBoussot/TotalSegmentator-KonfAI`), PyPI `totalsegmentator-konfai` |
| TotalSegmentator original | nnU-Net PlainConvUNet | misma cobertura anatómica (117 etiquetas CT, 50 MRI) | Apache 2.0 | 121 s, 11,7 GiB VRAM y 32,0 GiB RAM en la misma CT | GitHub `wasserth/TotalSegmentator`, PyPI `totalsegmentator` |
| Otros modelos de segmentación multiórgano | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa documentada es frente al TotalSegmentator original, del que reutiliza los pesos y planes de nnU-Net: misma licencia (Apache 2.0), misma cobertura anatómica, pero menor tiempo (28 s frente a 121 s) y menor consumo de RAM (2,6 GiB frente a 32,0 GiB) con una VRAM pico algo inferior (9,4 GiB frente a 11,7 GiB). No se incluyen datos frente a otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- **Sin benchmarks de precisión publicados**: solo se documenta rendimiento de tiempo y memoria, no métricas de segmentación (Dice, precisión). La precisión se hereda de los pesos de TotalSegmentator, sin cuantificación propia en la información disponible.
- **Alucinación / errores de segmentación**: al ser un modelo de segmentación 3D, los riesgos son etiquetas incorrectas o incompletas en anatomías atípicas, artefactos de imagen o modalidades fuera de su dominio (CT, MRI, CBCT); no se documentan tasas de error.
- **Restricciones de licencia**: los modelos se distribuyen bajo Apache 2.0, pero las imágenes de ejemplo de la model card incluyen datos de SynthRAD2025 bajo CC BY-NC 4.0 (uso no comercial) y de TotalSegmentator MRI bajo CC BY 4.0; las imágenes de Imaging Data Commons mantienen su licencia de colección (CC BY 3.0 o CC BY 4.0). Verificar la licencia de los datos de origen antes de uso comercial.
- **Dependencia de versión**: los modelos requieren KonfAI 1.9.2 o superior; versiones anteriores pueden no cargarlos.
- **Idiomas**: no aplica, pero el repositorio no documenta soporte de idioma alguno al no incluir componente de texto.
- **Contexto y tamaño de entrada**: la inferencia se realiza por parches 3D de tamaño fijo según variante; volúmenes con espaciados o tamaños muy distintos a los planes de nnU-Net requieren reescalado a 1,5 mm o el uso de las variantes `-crop`.
- **Datos no documentados**: número de parámetros, tamaño del dataset de entrenamiento, tipos de cuantización y rendimiento en GPU de consumo no están disponibles; no deben asumirse.
- **Caveat de producción**: las medidas de rendimiento corresponden a una única CT y a una única GPU (RTX PRO 5000); el tiempo y la VRAM en otros equipos y volúmenes pueden variar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VBoussot/TotalSegmentator-KonfAI
- TotalSegmentator original: https://github.com/wasserth/TotalSegmentator
- KonfAI: https://github.com/vboussot/KonfAI
- SlicerKonfAI: https://github.com/vboussot/SlicerKonfAI
- Paquete PyPI: https://pypi.org/project/totalsegmentator-konfai/
- Dataset SynthRAD2025 (imagen de ejemplo `total`): https://zenodo.org/records/14918089
- Dataset TotalSegmentator MRI (imagen de ejemplo `total_mr`): https://zenodo.org/records/22688334

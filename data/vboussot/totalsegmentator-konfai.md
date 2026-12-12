# VBoussot/TotalSegmentator-KonfAI

## Resumen

TotalSegmentator-KonfAI es una adaptación acelerada con KonfAI del conocido TotalSegmentator, una herramienta de segmentación automática multiórgano de cuerpo completo sobre imágenes de tomografía computarizada (CT) y resonancia magnética (MRI). Lo desarrolla VBoussot, autor también del framework KonfAI, y se distribuye bajo licencia Apache 2.0. El modelo resuelve el problema de la delineación automática de estructuras anatómicas en volúmenes médicos 3D, una tarea crítica en flujos de trabajo de radiología, planificación quirúrgica y análisis cuantitativo.

A diferencia de un modelo de lenguaje, se trata de una red neuronal convolucional 3D de tipo residual UNet (arquitectura derivada de nnU-Net) que opera sobre parches volumétricos de `[96, 128, 160]` voxels remuestreados a 1,5 mm. El repositorio reúne ocho variantes de tareas: segmentación total en CT (117 etiquetas), total en MRI (50 etiquetas), dientes (77 etiquetas), estructuras craneofaciales (7 etiquetas) y vasos pulmonares (4 etiquetas), entre otras.

Su relevancia actual radica en la optimización del rendimiento: según la model card, la implementación KonfAI logra entre 1,8 y 3,9 veces más velocidad y entre 2,7 y 4,8 veces menos RAM de host que la implementación original, manteniéndose dentro de los 24 GB de VRAM de una GPU profesional. El repositorio ocupa 7,5 GB y acumula más de 1300 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D residual UNet (derivada de nnU-Net) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos gestionados por la librería konfai; repo de 7,5 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de red convolucional 3D de tipo residual UNet, heredada de los planes de nnU-Net que utiliza el TotalSegmentator original. Trabaja sobre parches de `[96, 128, 160]` voxels con remuestreo a 1,5 mm para las tareas `total` y `total_mr`; las tareas `teeth`, `craniofacial_structures`, `lung_vessels` y `total-3mm-crop` conservan los tamaños de parche y espaciados propios de sus planes nnU-Net y requieren una versión de KonfAI superior a 1.8.8.

La innovación técnica principal no está en la arquitectura de red sino en el motor de inferencia KonfAI, que aplica parches de mayor tamaño, acumulación en GPU y streaming para volúmenes grandes. Esto permite seleccionar automáticamente el tamaño de lote según la VRAM libre y limita el consumo de memoria en casos volumétricos grandes. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento, más allá de la referencia a los Datasets 291–295 usados en las pruebas de rendimiento. Las variantes `total` y `total_mr` emplean ensembles de 5 y 2 modelos respectivamente para maximizar la precisión, mientras que las variantes `-3mm` usan un único modelo para priorizar velocidad.

## Capacidades

- Segmentación automática multiórgano de cuerpo completo en CT con 117 etiquetas anatómicas.
- Segmentación multiórgano en MRI con 50 etiquetas.
- Segmentación dental en CBCT/CT con 77 etiquetas a resolución de 0,5 mm.
- Segmentación de estructuras craneofaciales (7 etiquetas) a 0,5 mm sobre la imagen completa.
- Segmentación de vasos pulmonares (4 etiquetas) mediante recorte automático a partir de la segmentación pulmonar.
- Segmentación rápida en CT a 3 mm (`total-3mm`) con un solo modelo para GPUs de menos de 24 GB.
- Modo de recorte (`total-3mm-crop`) que reproduce el flujo de recorte del TotalSegmentator original.
- Ejecución mediante CLI (`totalsegmentator-konfai`), runner genérico (`konfai-apps infer`) o interfaz interactiva en SlicerKonfAI.
- Ajuste manual de tamaño de parche y tamaño de lote mediante `--patch-size` y `--batch-size`.

## Casos de uso

- Radiología clínica y análisis cuantitativo: segmentar automáticamente 117 órganos en CT para calcular volúmenes, densidades o métricas de composición corporal en estudios de investigación y seguimiento de pacientes.
- Planificación quirúrgica y radioterapia: generar contornos de órganos de referencia (OAR) sobre CT para planificación de dosis, aprovechando la ventana de contexto volumétrico completo y la resolución de 1,5 mm.
- Odontología y cirugía maxilofacial: usar la tarea `teeth` (77 etiquetas a 0,5 mm) para identificar piezas dentales individuales en CBCT antes de implantes o cirugía guiada.
- Neurorradiología y otorrinolaringología: emplear `craniofacial_structures` para delinear cráneo y senos paranasales a alta resolución en estudios preoperatorios.
- Análisis pulmonar: segmentar vasos pulmonares con `lung_vessels` para estudiar la vascularización en enfermedades respiratorias o planificación de biopsias.
- Investigación en imagen médica: procesar lotes grandes de volúmenes en pipelines automatizados, donde el menor consumo de RAM del host permite paralelizar en servidores con recursos limitados.
- Segmentación multimodal CT/MRI: usar `total_mr` para extraer 50 estructuras en resonancia, útil en estudios de tejidos blandos donde la CT no aporta contraste suficiente.
- Despliegue en estaciones de trabajo con GPU de 24 GB: ejecutar la variante `total` completa en una RTX PRO 5000, o `total-3mm` en tarjetas de menor capacidad, integrando el resultado en visores como 3D Slicer mediante SlicerKonfAI.

## Benchmarks y rendimiento

Datos de la model card, medidos con el mismo input, mismos pesos (Datasets 291–295, 1,5 mm, ensemble de 5 modelos `total`), PyTorch 2.12.1 con cu13.0, sobre una NVIDIA RTX PRO 5000 (24 GB), TotalSegmentator 2.18.0:

| Caso (voxels) | Herramienta | Tiempo | RAM pico | VRAM pico |
|---|---|---|---|---|
| S (240 × 220 × 200) | KonfAI | 7,6 s | 5,0 GB | 12,3 GB |
| S (240 × 220 × 200) | Original | 29,9 s | 22,6 GB | 3,3 GB |
| M (249 × 246 × 246) | KonfAI | 17,7 s | 5,2 GB | 15,4 GB |
| M (249 × 246 × 246) | Original | 58,3 s | 25,2 GB | 7,1 GB |
| L (512 × 512 × 531) | KonfAI | 212 s | 17,6 GB | 10,6 GB |
| L (512 × 512 × 531) | Original | 377 s | 47,9 GB | 23,1 GB |

En resumen: entre 1,8 y 3,9 veces más rápido y entre 2,7 y 4,8 veces menos RAM de host. En casos pequeños y medianos KonfAI consume más VRAM (hasta 15,4 GB) a cambio de la aceleración; en casos grandes el streaming acota la VRAM a 10,6 GB frente a los 23,1 GB del original. No se han publicado métricas de calidad de segmentación (Dice, IoU) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 10,6 GB y 15,4 GB para la variante `total` en los casos medidos; el lote se autoselecciona según la VRAM libre.
- GPU recomendadas: NVIDIA RTX PRO 5000 (24 GB) para la variante `total` completa; tarjetas con menos de 24 GB deben usar `total-3mm` (1 modelo, 3 mm).
- Cabe en GPU de consumo: no se confirma para la variante `total`; la variante `total-3mm` está pensada para tarjetas por debajo de 24 GB.
- Opciones de despliegue: CLI `totalsegmentator-konfai`, runner genérico `konfai-apps infer`, extensión SlicerKonfAI para 3D Slicer; requiere KonfAI superior a 1.8.8 para las tareas de alta resolución.
- Latencia y throughput: 7,6 s para un volumen pequeño, 17,7 s para uno mediano y 212 s para uno grande (512 × 512 × 531) con la variante `total`; el consumo de RAM de host se sitúa entre 5,0 y 17,6 GB.

## Comparativa con modelos similares

| Modelo | Arquitectura | Etiquetas (CT) | Ensemble | Licencia | Motor |
|---|---|---|---|---|---|
| TotalSegmentator-KonfAI | 3D residual UNet (nnU-Net) | 117 | 5 | Apache 2.0 | KonfAI |
| TotalSegmentator original | 3D residual UNet (nnU-Net) | 117 | 5 | Apache 2.0 | PyTorch |
| TotalSegmentator-KonfAI (`total-3mm`) | 3D residual UNet (nnU-Net) | 117 | 1 | Apache 2.0 | KonfAI |

La comparación directa más relevante es con el TotalSegmentator original, del que esta versión es una reimplementación acelerada con los mismos pesos. No se dispone de datos de otros modelos comparables de segmentación multiórgano en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni razonamiento; su ámbito es exclusivamente la segmentación de imágenes médicas.
- No se han publicado métricas de calidad de segmentación (Dice, IoU) ni detalles del dataset de entrenamiento en la información disponible.
- Los resultados dependen de la modalidad y del protocolo de adquisición; la variante `total` está entrenada para CT y `total_mr` para MRI, sin garantía de transferencia entre modalidades.
- La variante `total` puede superar los 15 GB de VRAM en casos medianos, por lo que no es apta para GPUs de consumo con menos de 24 GB; en esos casos debe usarse `total-3mm`, con menor precisión.
- Las tareas de alta resolución (`teeth`, `craniofacial_structures`, `lung_vessels`, `total-3mm-crop`) requieren KonfAI superior a 1.8.8 y no funcionan con versiones anteriores.
- Licencia Apache 2.0 permite uso comercial, pero la imagen de previsualización procede de SynthRAD2025 bajo CC BY-NC 4.0 y conserva esa restricción no comercial.
- Uso clínico: no se documenta validación regulatoria ni certificación como dispositivo médico; los resultados deben ser revisados por personal cualificado antes de cualquier decisión clínica.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de segmentaciones erróneas en anatomías atípicas, artefactos o volúmenes fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VBoussot/TotalSegmentator-KonfAI
- TotalSegmentator original: https://github.com/wasserth/TotalSegmentator
- KonfAI: https://github.com/vboussot/KonfAI
- Paquete PyPI: https://pypi.org/project/totalsegmentator-konfai/
- SlicerKonfAI: https://github.com/vboussot/SlicerKonfAI
- Dataset SynthRAD2025 (imagen de previsualización): https://zenodo.org/records/14918089

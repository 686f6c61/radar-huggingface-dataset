# YoungKook7/puma-track1

## Resumen

PUMA Track 1 es un conjunto de pesos de visión por computador para patología digital, publicado por el usuario YoungKook7 en Hugging Face. No se trata de un modelo de lenguaje, sino de un paquete de modelos de segmentación y detección entrenados para el reto PUMA sobre imágenes histopatológicas de melanoma. El repositorio incluye dos tareas: segmentación de tejido en 6 clases (fondo, estroma, vasos, tumor, epidermis y necrosis) y detección y clasificación de núcleos en 3 clases (tumor, linfocitos infiltrantes de tumor y otros).

El modelo final de la tarea 1 es una U-Net con codificador ConvNeXt-Tiny y una estrategia de manejo de clases raras; el de la tarea 2 es HoVer-NeXt con backbone ConvNeXt-V2 Tiny, siguiendo la configuración del baseline oficial del reto. Ambos se entrenaron con una única GPU T4 de Google Colab, lo que condiciona el tamaño y el número de épocas. El paquete incluye además modelos de referencia y ablaciones (nnU-Net 2D, U-Net sin mitigaciones, CellViT-256) y los archivos de partición y resultados.

Es relevante para quienes trabajan en análisis de imagen biomédica porque ofrece pesos listos para inferencia y reproducibilidad completa del pipeline, aunque con un rendimiento moderado y limitaciones claras en clases poco representadas. El repositorio ocupa 2,1 GB y los pesos están en formato `state_dict` de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ConvNeXt-Tiny (tarea 1); HoVer-NeXt con ConvNeXt-V2 Tiny (tarea 2); nnU-Net 2D y CellViT-256 como referencias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 256×256 a 10x en tarea 1 y 1024×1024 a 40x en tarea 2) |
| Tipos de cuantizacion | no disponible (pesos `state_dict` en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | no disponible en la model card; sujeta a las licencias de los repositorios de origen |
| Formato de pesos | PyTorch `state_dict`; nnU-Net en formato de checkpoint propio |

## Arquitectura y entrenamiento

La tarea 1 emplea una U-Net de `segmentation_models_pytorch==0.6.0` con encoder `tu-convnext_tiny` y 6 clases de salida, con entrada RGB normalizada con media y desviación típica de ImageNet. La variante final, denominada `rare_reg`, combina ponderación de clases y sobremuestreo para las clases raras con medidas anti-sobreajuste: 40 épocas, aumento de datos agresivo y weight decay de 0,05. La tarea 2 usa HoVer-NeXt con backbone `convnextv2_tiny.fcmae_ft_in22k_in1k`, con 4 canales de clasificación y 5 de instancia, entrenado 30.000 pasos con batch 12 según el baseline oficial, y postprocesado con las funciones y umbrales del repositorio `PUMA-challenge-baseline-track1`.

El entrenamiento se realizó con validación cruzada de 5 folds sobre 175 ROI y una partición de test separada de 31 ROI, evaluada una sola vez. La inferencia final promedia las salidas de los 5 modelos de fold con TTA de 4 variantes de volteo. Los datos provienen del dataset PUMA (Schuiveling, Blokx y Breimer, Zenodo, licencia CC0 1.0), con anotaciones de tejido y núcleos. No se documenta uso de RLHF ni de técnicas de alineación, al no ser aplicables a este tipo de modelo.

## Capacidades

- Segmentación semántica de tejido histopatológico en 6 clases (fondo, estroma, vasos, tumor, epidermis y necrosis) a aumento 10x.
- Detección y clasificación de núcleos en 3 clases (tumor, TILs y otros) a aumento 40x sobre ROI completos de 1024×1024.
- Inferencia por ensemble de 5 folds con TTA de volteo para ambas tareas.
- Pipeline de evaluación reproducible con el código oficial del reto PUMA Track 1.
- Inclusión de modelos de referencia y ablaciones para comparación interna (nnU-Net 2D, U-Net sin mitigaciones, U-Net solo con clases raras, CellViT-256).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo generativo de texto.

## Casos de uso

- Investigación en patología computacional: permite reproducir el baseline del reto PUMA Track 1 y comparar variantes de segmentación de tejido y detección de núcleos con las mismas particiones de datos.
- Análisis exploratorio de biopsias de melanoma: la U-Net `rare_reg` puede generar mapas de tejido (estroma, tumor, epidermis) para cuantificar la proporción de área tumoral en ROI anotados.
- Cuantificación de infiltrado linfocitario: HoVer-NeXt clasifica TILs frente a núcleos tumorales, lo que sirve para estudios de correlación entre densidad de TILs y pronóstico.
- Docencia y formación: el paquete incluye ablaciones y modelos de referencia que permiten ilustrar el efecto de las mitigaciones de clases raras y del aumento de datos.
- Prototipado de pipelines de imagen médica: el cuaderno `90_inference.ipynb` descarga datos desde Zenodo, ejecuta la inferencia y calcula métricas oficiales en una sesión de Colab, útil como plantilla para nuevos experimentos.
- Validación de métodos de detección de núcleos: CellViT-256 y HoVer-NeXt incluidos permiten comparar arquitecturas bajo un mismo protocolo de evaluación y postprocesado.
- Estudio de clases minoritarias: la documentación de la inestabilidad de la clase necrosis (Dice 0 en test, 0 a 0,69 entre folds) sirve como caso práctico de desbalance extremo en segmentación médica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (31 ROI) y validación cruzada (175 ROI):

| Tarea | Modelo | Test (ensemble 5 folds) | CV media ± desviación (val) |
|---|---|---|---|
| Tarea 1, micro Dice sin fondo (5 clases) | U-Net rare_reg | 0,5942 | 0,5992 ± 0,0813 |
| Tarea 2, macro F1 oficial | HoVer-NeXt | 0,6576 | 0,6162 ± 0,0213 |
| Tarea 2, macro F1 agrupada (referencia) | HoVer-NeXt | 0,7742 | 0,7375 ± 0,0066 |

No se han publicado en la información disponible resultados comparativos de los modelos de referencia (nnU-Net, CellViT-256, ablaciones de U-Net) ni métricas por clase más allá de la mención al Dice de necrosis.

## Requisitos de hardware

- Entrenamiento realizado en una única GPU T4 de Google Colab, lo que acota los requisitos de memoria para reproducir el pipeline.
- Inferencia ligera: la U-Net con ConvNeXt-Tiny y HoVer-NeXt con ConvNeXt-V2 Tiny caben holgadamente en GPUs de consumo (RTX 3060, RTX 4090) e incluso en T4.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los backbones (Tiny) y las resoluciones de entrada, se espera un consumo moderado, aunque no se aporta una cifra concreta.
- Despliegue: PyTorch con `segmentation_models_pytorch==0.6.0` para la U-Net y el repositorio `hover_next_train` para HoVer-NeXt; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Backbone | Contexto de entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| U-Net rare_reg (este repo) | Segmentación de tejido | ConvNeXt-Tiny | 256×256 a 10x | micro Dice 0,5942 (test) | no disponible | Hugging Face |
| nnU-Net 2D (este repo) | Segmentación de tejido | nnU-Net | 10x, 100 épocas | no publicado en la model card | según MIC-DKFZ/nnUNet | Hugging Face |
| HoVer-NeXt (este repo) | Detección y clasificación de núcleos | ConvNeXt-V2 Tiny | 1024×1024 a 40x | macro F1 0,6576 (test, oficial) | según digitalpathologybern/hover_next_train | Hugging Face |
| CellViT-256 (este repo) | Detección y clasificación de núcleos | CellViT | 256 | no publicado en la model card | según TIO-IKIM/CellViT | Hugging Face |

No se dispone de comparación con modelos externos al repositorio en la información proporcionada.

## Limitaciones y advertencias

- La clase necrosis obtiene Dice 0 en test y es inestable en validación cruzada (0 a 0,69 entre folds), por lo que no debe usarse para cuantificar necrosis sin revisión adicional.
- El entrenamiento se recortó para ajustarse a una GPU T4: 40 épocas en la U-Net y 100 épocas en nnU-Net, frente a 1.000 por defecto y 500 en el baseline oficial, lo que limita el rendimiento alcanzable.
- El micro Dice de 0,5942 en test indica un margen amplio de mejora; no es adecuado como sistema clínico autónomo.
- Riesgo de sobreajuste a la distribución del dataset PUMA y a los aumentos de resolución empleados (10x y 40x); no se documenta comportamiento en otras fuentes.
- La licencia no está indicada en la model card; el uso comercial queda sujeto a las licencias de los repositorios de código y de los datos de origen, que deben verificarse antes de cualquier despliegue.
- Los pesos son `state_dict` de PyTorch y requieren reconstruir la arquitectura con las versiones y commits exactos indicados; no hay formato GGUF ni ONNX.
- No se documentan sesgos demográficos ni de adquisición, pero al tratarse de un dataset único de melanoma, la generalización a otras poblaciones o escáneres no está validada.
- El postprocesado de núcleos depende de umbrales fijos del baseline oficial, sensibles a cambios de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoungKook7/puma-track1
- Dataset PUMA en Zenodo: https://doi.org/10.5281/zenodo.15050523
- Repositorio HoVer-NeXt: https://github.com/digitalpathologybern/hover_next_train
- Baseline oficial Track 1: https://github.com/tueimage/PUMA-challenge-baseline-track1
- Código de evaluación oficial: https://github.com/tueimage/PUMA-challenge-eval-track1
- CellViT: https://github.com/TIO-IKIM/CellViT
- nnU-Net: https://github.com/MIC-DKFZ/nnUNet

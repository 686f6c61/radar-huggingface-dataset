# shivainduri/nanogeovit

## Resumen

NanoGeoViT es un Vision Transformer (ViT) compacto entrenado desde cero para clasificación de usos y coberturas del suelo (LULC) en imágenes satelitales RGB de 64x64 píxeles procedentes del dataset EuroSAT. Lo publica el usuario shivainduri en Hugging Face bajo licencia MIT, con el pipeline de image-classification.

El modelo reduce las 10 clases originales de EuroSAT a 3 categorías agregadas (Water, Vegetation, Built-up), excluyendo la clase Highway. Con 6 bloques transformer, dimensión de embedding 128 y 4 cabezas de atención, el modelo prioriza ligereza y velocidad de entrenamiento frente a capacidad bruta.

Es relevante porque ofrece una línea base reproducible y de código abierto para tareas de teledetección con requisitos de cómputo muy bajos, alcanzando un 95,10% de accuracy en el conjunto de test. Su tamaño reducido permite entrenamiento e inferencia en GPUs de consumo, lo que facilita prototipado rápido en proyectos de monitorización territorial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de 6 bloques |
| Parámetros totales | no disponible (embedding de 128, 6 bloques, 4 cabezas; cifra exacta no publicada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de imagen 64x64x3) |
| Tipos de cuantización | no disponible (pesos en PyTorch state dict; cuantización no documentada) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`checkpoints/nanogeovit_best.pt`) |

## Arquitectura y entrenamiento

NanoGeoViT es un ViT de 6 bloques con tamaño de parche 8x8, lo que produce 64 parches más 1 token [CLS] para una entrada de 64x64x3. La dimensión de embedding es 128, con 4 cabezas de atención, ratio MLP de 4 con activación GELU y dropout de 0,1. La salida es una capa de clasificación de 3 clases (Water, Vegetation, Built-up).

El entrenamiento se realizó desde cero durante 20 épocas con batch size 64, optimizador AdamW (lr=3e-4, weight_decay=1e-4) y scheduler CosineAnnealingLR (T_max=20). Las aumentaciones de datos incluyen flip horizontal y vertical aleatorios, ColorJitter (0.1, 0.1, 0.1) y normalización con media y desviación 0,5. El dataset EuroSAT se remapea a 3 clases: Water agrupa River y SeaLake; Vegetation agrupa AnnualCrop, PermanentCrop, Forest, HerbaceousVegetation y Pasture; Built-up agrupa Industrial y Residential. Los totales son 17.150 muestras de entrenamiento, 4.900 de validación y 2.450 de test. No se documenta uso de RLHF ni DPO (no aplica en clasificación de imágenes).

## Capacidades

- Clasificación de imágenes satelitales RGB de 64x64 en 3 clases LULC (Water, Vegetation, Built-up).
- Inferencia sobre parches individuales con salida de etiqueta de clase.
- Generación de mapas de clasificación LULC a partir de conjuntos de test (script `map.py`, salida `outputs/final_lulc_map.png`).
- Evaluación con matrices de confusión y métricas por clase (scripts `validate.py` y `test.py`).
- Entrenamiento reproducible desde cero con el script `train.py`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la clasificación de imagen.
- No hay capacidades multilingües (modelo puramente visual).

## Casos de uso

- Monitorización de cobertura del suelo a escala regional: clasificar parches satelitales de 64x64 en Water, Vegetation o Built-up para generar mapas temáticos con `map.py`, aprovechando el 95,10% de accuracy en test.
- Detección de cambios en uso del suelo: procesar series temporales de parches y comparar etiquetas predichas para identificar transiciones entre vegetación y superficies construidas.
- Prototipado académico de pipelines de teledetección: servir como línea base reproducible con EuroSAT para comparar arquitecturas ViT más grandes o con preentrenamiento.
- Filtrado rápido de escenas satelitales: integrar el modelo en un preprocesado que descarte o etiquete parches antes de análisis más costosos, dada su baja huella de cómputo.
- Clasificación de imágenes de dron o satélite de bajo coste: al aceptar entradas 64x64 y entrenarse en GPUs de consumo, es viable en despliegues con hardware limitado.
- Educación y experimentación con Vision Transformers: el código de `train.py` y `dataset.py` expone la definición completa del modelo y el remapeo de clases, útil como ejemplo didáctico de ViT entrenado desde cero.

## Benchmarks y rendimiento

Evaluación sobre `checkpoints/nanogeovit_best.pt` en GPU (cuda).

Validación (4.900 muestras): accuracy global 94,78% (4644/4900).

| Clase | Support | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Water | 1.100 | 0,9581 | 0,8527 | 0,9024 |
| Vegetation | 2.700 | 0,9342 | 0,9774 | 0,9553 |
| Built-up | 1.100 | 0,9735 | 0,9700 | 0,9718 |

Test (2.450 muestras): accuracy global 95,10% (2330/2450).

| Clase | Support | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Water | 550 | 0,9556 | 0,8618 | 0,9063 |
| Vegetation | 1.350 | 0,9396 | 0,9800 | 0,9594 |
| Built-up | 550 | 0,9762 | 0,9691 | 0,9726 |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño compacto (embedding 128, 6 bloques, entrada 64x64) es del orden de decenas o pocos cientos de MB, apta para cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU CUDA moderna (RTX 3060/4060/4090, A100, H100); el entrenamiento se documenta en GPU cuda pero sin modelo de GPU concreto indicado.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte CUDA y también en CPU para inferencia puntual (no se publican cifras).
- Opciones de despliegue: PyTorch (script de inferencia propio con `torch`, `torchvision`, `pillow`, `numpy`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imagen de estas características).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NanoGeoViT | ViT 6 bloques | no disponible | imagen 64x64x3 | 95,10% accuracy test (EuroSAT 3 clases) | MIT | Hugging Face |
| ViT-base (estándar) | ViT 12 bloques | ~86M | imagen 224x224 | no comparable directamente (dataset y clases distintos) | según versión | amplia |
| no disponible | — | — | — | — | — | — |

No se dispone en la información proporcionada de comparativas con modelos específicos de teledetección equivalentes; los datos de ViT-base se indican solo como referencia de categoría y no como comparación de rendimiento sobre el mismo benchmark.

## Limitaciones y advertencias

- Clasificación restringida a 3 clases agregadas: no distingue las 10 clases originales de EuroSAT, y la clase Highway queda excluida del entrenamiento.
- Sesgo hacia Vegetation: al concentrar 9.450 muestras de entrenamiento frente a 3.850 de Water y Built-up, el recall de Water es notablemente inferior (0,8618 en test) frente a Vegetation (0,9800).
- Riesgo de alucinación de etiqueta: como clasificador, puede asignar una clase errónea en escenas ambiguas o distintas de la distribución EuroSAT; no se documentan evaluaciones fuera de dominio.
- Entrada fija de 64x64: no acepta resoluciones mayores sin redimensionar, lo que puede degradar el rendimiento en imágenes de alta resolución.
- Dominio limitado a EuroSAT (escenas europeas Sentinel-2); no se garantiza generalización a otras regiones, sensores o estaciones.
- Licencia MIT permite uso comercial, pero no se documentan prácticas de seguridad ni sesgos geográficos más allá de los datos de evaluación.
- Caveat de producción: los pesos están en un state dict de PyTorch (`checkpoints/nanogeovit_best.pt`) que incluye el diccionario `classes`; es necesario replicar la definición del modelo de `train.py` para cargarlos.

## Enlaces

- Hugging Face: https://huggingface.co/shivainduri/nanogeovit
- Dataset EuroSAT (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Repositorio de código: no disponible como enlace externo; los scripts `dataset.py`, `train.py`, `validate.py`, `test.py`, `map.py` se describen dentro de la model card
- Paper o blog: no disponible

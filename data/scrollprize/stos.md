# scrollprize/stos

## Resumen

`scrollprize/stos` es un checkpoint de deteccion de tinta 3D desarrollado por el equipo de Vesuvius Challenge (`scrollprize`) para su pipeline `vesuvius.ink_detection.stos`. No es un modelo de lenguaje: es una red neuronal convolucional 3D (U-Net residual) entrenada para predecir, a partir de volumenes de tomografia computarizada (CT) de papiros carbonizados, la probabilidad de que cada voxel contenga tinta.

El checkpoint publicado corresponde a los pesos EMA del profesor (teacher) de un esquema de aprendizaje auto-supervisado o semi-supervisado, con 25,57 millones de parametros, cabeza de tinta de tipo `linear`, `field_stride = 4` y un intervalo de actualizacion EMA de 100.000 pasos. Se entreno sobre seis papiros publicos del Vesuvius Challenge (`PHerc1667`, `PHerc0139`, `PHercParis4`, `PHerc0814`, `PHerc0009B`, `PHerc0500P2`) usando etiquetas 3D de tipo scribble y regiones crecidas.

Su relevancia es acotada pero muy especifica: permite a investigadores del proyecto reproducir o afinar la deteccion de tinta sobre nuevos segmentos de papiro, generando volumenes de probabilidad en formato OME-Zarr o predicciones sobre superficies `.tifxyz`, lo que es un paso critico en la lectura virtual de rollos carbonizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D residual (`residual` 3D U-Net) con cabeza de tinta `linear` |
| Parametros totales | 25,57 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint en `float` PyTorch, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), 98 MiB (`stos-25.57m-linear-fs4.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 3D residual con `field_stride = 4` y una cabeza de prediccion de tinta lineal. El checkpoint publicado son los pesos EMA del teacher, actualizados cada 100.000 pasos, lo que sugiere un esquema de entrenamiento tipo teacher-student o de auto-etiquetado iterativo, habitual en pipelines de segmentacion 3D con etiquetas parciales.

El entrenamiento se realizo sobre seis rollos publicos del Vesuvius Challenge usando etiquetas 3D de tipo scribble y regiones crecidas, publicadas en el bucket `hf://buckets/scrollprize/datasets/stos` (`stos_ink_labels.parquet` y `manifest.json`). El script de fine-tuning documentado usa 8 GPU, `batch-size 8`, `max-queries 8192`, `learning-rate 3e-4` con decaimiento a `3e-5`, `warmup 2000` y `cooldown` desde el paso 80.000 hasta 100.000, con `ink-anchor-share 0.40` e `ink-loss-share 0.30`. No se especifica el numero total de tokens ni el volumen exacto de datos de entrenamiento.

## Capacidades

- Deteccion de tinta 3D sobre volumenes CT de papiros carbonizados, devolviendo un volumen de probabilidad por voxel.
- Inferencia sobre cajas delimitadoras `zyx` arbitrarias dentro de un volumen OME-Zarr.
- Escritura directa sobre la rejilla del nivel 2 de la piramide CT mediante `--output-stride 4`, con desplazamiento trilineal de `+3/8` de celda centrado en `4j + 1.5`.
- Prediccion sobre superficies `.tifxyz` (segmentos de superficie de papiro) ademas de volumenes completos.
- Reentrenamiento y fine-tuning sobre nuevos rollos o etiquetas mediante el modulo `vesuvius.ink_detection.stos.train`.
- No soporta tool calling, agentes, generacion de texto, vision 2D natural, audio ni capacidades multilingues: es un modelo puramente de vision 3D cientifica.

## Casos de uso

- Lectura virtual de papiros del Vesuvius Challenge: el modelo genera un volumen de probabilidad de tinta sobre un `bbox` del rollo (por ejemplo, `4000 4000 4000 4512 4512 4512` en `PHerc1667`), que despues se umbraliza y se proyecta para reconstruir el texto.
- Segmentacion sobre superficies `.tifxyz`: dado un segmento de superficie ya extraido del papiro, el modelo predice la probabilidad de tinta directamente sobre la malla, lo que simplifica el post-procesado para leer trazos.
- Fine-tuning sobre nuevos rollos: con 8 GPU y el manifiesto de etiquetas, se puede adaptar el checkpoint a rollos no vistos usando etiquetas scribble adicionales.
- Generacion de etiquetas pseudo-reales para auto-entrenamiento: al ser pesos EMA de un teacher, el checkpoint sirve para producir predicciones de alta calidad que alimenten iteraciones posteriores del pipeline.
- Validacion de calidad de segmentaciones: comparar la prediccion del modelo sobre un segmento `.tifxyz` con las etiquetas humanas permite detectar errores de segmentacion o de alineacion.
- Investigacion en deteccion de tinta con etiquetas parciales: el modelo y su pipeline son un caso reproducible de entrenamiento con scribbles 3D y regiones crecidas sobre datos publicos.
- Integracion en pipelines de reconstruccion a gran escala: la salida en OME-Zarr con `--output-stride 4` encaja directamente en la piramide CT existente, evitando remuestreos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por tamano (25,57 M de parametros, ~98 MiB en `float`), el modelo cabe holgadamente en cualquier GPU consumer, aunque el cuello de botella real es el volumen CT de entrada y la memoria necesaria para procesar el `bbox` o la superficie.
- GPU recomendadas: no especificadas para inferencia; el fine-tuning documentado se ejecuta con `torchrun --nproc_per_node=8`, es decir, 8 GPU (no se indica el modelo concreto).
- Cabe en GPU consumer: si, por tamano de pesos, siempre que el volumen de entrada quepa en memoria.
- Opciones de despliegue: modulo Python `vesuvius.ink_detection.stos.infer` (via `uv run --extra models`) y `vesuvius.ink_detection.stos.train` para entrenamiento; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables de deteccion de tinta 3D ni publica metricas frente a alternativas.

## Limitaciones y advertencias

- Es un modelo de vision 3D cientifica, no un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, idiomas, tool calling).
- Entrenado unicamente sobre seis rollos publicos del Vesuvius Challenge; el rendimiento sobre otros rollos o condiciones de CT distintas no esta documentado.
- El checkpoint es el teacher EMA, no el student: no se describe el procedimiento completo de destilacion ni como se usa en el pipeline.
- No se publican metricas de calidad (precision, recall, IoU, F1) ni curvas de validacion, por lo que no es posible verificar el rendimiento de forma independiente.
- La licencia MIT permite uso comercial y modificaciones, pero el uso previsto es la investigacion sobre los datos del Vesuvius Challenge; el autor no ofrece garantias.
- La inferencia depende de la rejilla CT de nivel 2 y de un desplazamiento trilineal concreto (`+3/8` de celda, centrado en `4j + 1.5`); usar otra rejilla o stride puede producir desalineaciones.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican al tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/scrollprize/stos
- Dataset de etiquetas: https://huggingface.co/buckets/scrollprize/datasets/tree/stos (`stos_ink_labels.parquet`, `manifest.json`)
- Volumen CT de ejemplo (`PHerc1667`): https://vesuvius-challenge-open-data.s3.us-east-1.amazonaws.com/PHerc1667/volumes/20251217075048-2.399um-0.2m-78keV-masked.zarr

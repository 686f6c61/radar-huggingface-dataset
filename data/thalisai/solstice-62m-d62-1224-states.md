# ThalisAI/solstice-62m-d62-1224-states

## Resumen

Solstice 62M 1.0 (d62-1224) training states es un repositorio de estados de entrenamiento publicados por ThalisAI que contiene los checkpoints intermedios de la ejecución completa detrás de Solstice 62M 1.0, edición de Navidad, un modelo generativo de sprites pixel-art basado en rectified flow. El repositorio recoge 56 ficheros `.pt` de aproximadamente 1,07 GB cada uno (unos 60,1 GB en total), guardados cada 6.000 pasos desde el paso 6.000 hasta el paso 336.000, que marca el final del entrenamiento.

No se trata de un modelo listo para inferencia: cada fichero es un diccionario de PyTorch con los pesos brutos, dos EMA (rápida, decaimiento 0,9995, y lenta, decaimiento 0,999875), dos optimizadores (Muon y AdamW) y el número de paso. Su función es permitir reanudar exactamente el entrenamiento, ramificar desde un paso intermedio con otro esquema de decaimiento, hacer fine-tuning desde un punto anterior o estudiar la evolución del modelo durante el run.

Es relevante para desarrolladores e investigadores interesados en reproducibilidad de entrenamiento y en ajuste fino de modelos generativos pequeños (61,56 M de parámetros) que corren en una sola GPU. Para generar sprites debe usarse el modelo liberado en `ThalisAI/solstice-62m-pixel-art`, no estos estados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para rectified flow (generación de imágenes/sprites); 384 tensores, 144 capas lineales con Muon y 240 tensores con AdamW |
| Parametros totales | 61,56 M (pesos brutos de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ficheros contienen pesos fp32; no se documenta cuantización) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `torch.save` (`.pt`), cargable con `torch.load(path, map_location="cpu", weights_only=True)`; el modelo liberado usa `safetensors` |

## Arquitectura y entrenamiento

El modelo es un generador de sprites pixel-art basado en rectified flow, con 61,56 M de parámetros y configuración `d62-1224` (archivo `configs/d62-1224.json`). El entrenamiento se hizo desde cero durante 336.000 pasos con batch de 256 en una sola GPU. El optimizador combina Muon (lr 0,015) para las 144 matrices lineales de los bloques transformer (con buffers de momento Nesterov) y AdamW (lr 3e-4) para los otros 240 tensores. El schedule incluye 1.000 pasos de warmup y decaimiento coseno desde el paso 228.000 hasta el 336.000 con suelo de 0,1x.

Se mantuvieron dos EMA: rápida (0,9995) y lenta (0,999875). Los timesteps se muestrean con distribución logit-normal (media 0,25, con rampa a 0 entre los pasos 40.000 y 90.000, y desviación 1,0). La mezcla de captions combina un 15% de design row, 15% de forma corta, 10% reordenada y 10% vacía, con espejado direccional (*direction-aware mirroring*). El modelo se entrenó con datos de adultos. El modelo público 1.0 Regular corresponde al EMA lento (decay 0,999875) en el paso 332.000.

Los ficheros de estado no incluyen estado del scheduler de learning rate ni estado de RNG: el trainer recalcula la tasa a partir del paso y de las banderas de schedule, y re-siembra el orden de los batches con `--seed` más el paso (continuación determinista, no bit a bit idéntica).

## Capacidades

Estos ficheros no son modelos de inferencia; sus capacidades son de entrenamiento y análisis:

- Reanudar exactamente el entrenamiento desde cualquier paso múltiplo de 6.000 entre 6.000 y 336.000, con pesos, ambas EMA, ambos optimizadores y número de paso.
- Ramificar desde un paso intermedio (por ejemplo, 228.000, inicio del decaimiento) y probar otro `--steps`, `--cooldown-from` o `--cooldown-floor`.
- Fine-tuning desde la EMA rápida de un estado mediante `--init`, reiniciando optimizadores y paso con el preset `finetune`.
- Estudio de la evolución del modelo a lo largo del run (comparación de estados, curvas de EMA, análisis de convergencia).
- Exportación de checkpoints `ema_<step>.safetensors` que `generate.py` y `train_lora.py --checkpoint` cargan directamente.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo de rectified flow de pixel-art, y la generación se hace con el modelo liberado en el repositorio hermano.

## Casos de uso

- Reproducción de experimentos: reanudar desde `state_006000.pt` o cualquier otro estado con `--resume-state` para validar que el schedule, las EMA y los optimizadores reproducen la curva original y analizar la varianza por semilla.
- Prueba de esquemas de decaimiento alternativos: ramificar desde `state_228000.pt` modificando `--steps`, `--cooldown-from` o `--cooldown-floor` para comparar un cooldown más corto o con suelo distinto sin repetir 228.000 pasos.
- Fine-tuning de sprites propios: partir de `state_228000.pt` con `--init` y el preset `finetune` para adaptar el modelo a un estilo o conjunto de sprites concreto manteniendo el conocimiento adquirido en la primera mitad del run.
- Investigación sobre EMA y convergencia: comparar la EMA rápida (decay 0,9995) y la lenta (0,999875) en distintos pasos usando el mismo estado, para medir cuánto tarda la EMA lenta en estabilizarse antes del paso 332.000.
- Análisis de dinámica de optimización: extraer `opt_m` (momentos Nesterov de Muon en 144 capas lineales) y `opt_a` (estado de AdamW en 240 tensores) para estudiar normas de gradiente, actualización efectiva y comportamiento del par Muon/AdamW a lo largo de 336.000 pasos.
- Integración en pipelines internos de entrenamiento: sustituir el guardado propio por estos estados en un flujo con `train_model.py` para auditoría de checkpoints intermedios y evaluación cada 6.000 pasos con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe la configuración de entrenamiento y los protocolos de reanudación y fine-tuning; no incluye métricas de calidad, FID ni comparaciones con otros modelos.

## Requisitos de hardware

- Espacio en disco: unos 60,1 GB para los 56 estados completos (1,07 GB por fichero); un fichero individual ocupa 1.073.934.237 bytes.
- VRAM de inferencia: no disponible para estos ficheros (no son modelos de inferencia). Para el modelo liberado, la model card no especifica requisitos.
- VRAM de reanudación: el diccionario carga pesos brutos (61,56 M de parámetros en fp32, unos 246 MB), dos EMA y estado de Muon y AdamW; el pico dependerá de si el trainer carga los tensores en GPU o en CPU. No se documenta una cifra exacta.
- GPU: el run original se entrenó en una sola GPU; no se especifica el modelo de GPU. Una RTX 4090 (24 GB) debería ser suficiente por capacidad, pero la model card no lo confirma.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI. El flujo de trabajo es `train_model.py` (presets `manual` y `finetune`) con `--init` o `--resume-state`, y `generate.py` / `train_lora.py` sobre los `ema_<step>.safetensors` generados.
- Versión de PyTorch: los ficheros se probaron con PyTorch 2.15 y `weights_only=True` con `map_location="cpu"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no menciona modelos comparables de rectified flow de pixel-art ni benchmark alguno frente a alternativas. El único modelo relacionado identificado es la propia versión liberada `ThalisAI/solstice-62m-pixel-art`, del mismo autor, con los mismos 62 M de parámetros y la misma licencia Apache-2.0, destinada a inferencia y no a entrenamiento.

## Limitaciones y advertencias

- No son ficheros de inferencia: para generar sprites hay que usar `ThalisAI/solstice-62m-pixel-art`; intentar usar los estados directamente no tiene sentido si no es con el trainer.
- Los estados no incluyen configuración, argumentos de entrenamiento ni datos; si no se pasan las banderas originales, la tasa de aprendizaje y las curvas de timesteps no continúan donde estaban.
- No hay estado de RNG ni de scheduler: la reanudación es determinista por semilla más paso, pero no bit a bit idéntica al run original.
- Sin `--ema2 0.999875` en la reanudación, el trainer solo conserva la EMA rápida.
- Los datos y la caché de texto no se incluyen: cada usuario debe aportar su propio conjunto (`--data my-sprites`).
- El modelo se entrenó con datos de adultos; no se documentan consideraciones adicionales sobre sesgos ni alucinación, aunque es un modelo de generación de imágenes de sprites, no de texto.
- Licencia Apache-2.0 permite uso comercial; el material y el modelo padre comparten la misma licencia.
- El tamaño del repositorio (60,1 GB) puede ser un obstáculo para descargas y almacenamiento; conviene descargar solo el estado necesario.

## Enlaces

- Repositorio de estados: https://huggingface.co/ThalisAI/solstice-62m-d62-1224-states
- Modelo liberado de pixel-art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Tag de la release d62-1224: https://huggingface.co/ThalisAI/solstice-62m-pixel-art/tree/d62-1224
- Documentación "How it works": https://huggingface.co/ThalisAI/solstice-62m-pixel-art/blob/main/docs/how-it-works.md
- Documentación "Train your own": https://huggingface.co/ThalisAI/solstice-62m-pixel-art/blob/main/docs/train-your-own.md
- Trainer público: https://huggingface.co/ThalisAI/solstice-62m-pixel-art/blob/main/train_model.py

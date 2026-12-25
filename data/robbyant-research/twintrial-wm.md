# Robbyant-Research/TwinTrial-WM

## Resumen

TwinTrial-WM es un conjunto de modelos del mundo (world models) condicionados por acciones, desarrollados por Robbyant-Research, que generan video a partir de observaciones de camara y secuencias de acciones de robot. El modelo parte del backbone Wan2.2-TI2V-5B (5.100 millones de parametros) y se post-entrena con datos de robots reales (DROID, GR-1, AgiBot) para predecir los 12 fotogramas siguientes de cada vista de camara dado el estado actual y las acciones ejecutadas. Su proposito principal es servir como evaluador de politicas de robotica: el paper asociado (arXiv:2612.26425) lo emplea tanto en reproduccion en bucle abierto (renderizar una trayectoria real grabada) como en rollout en bucle cerrado (una politica real actua sobre los fotogramas generados).

El repositorio incluye siete checkpoints con distintos niveles de pre-entrenamiento y post-entrenamiento, desde la base pre-entrenada con video egocentrico humano (`ego-pretrain`) hasta el modelo principal `ego-100k`, entrenado 100.000 pasos sobre DROID. Cada checkpoint post-entrenado ocupa 20,4 GB en fp32. Es relevante ahora porque propone un marco empirico para evaluar politicas roboticas mediante modelos del mundo, con la advertencia central de que la correlacion en el ranking de politicas no implica acuerdo a nivel de caso individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Wan2.2-TI2V-5B (modelo de difusion video con flow matching) con condicionamiento de accion, estado y multi-vista |
| Parametros totales | 5.100 millones (5,10B) por checkpoint post-entrenado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de 1 fotograma actual + 12 futuros por paso; videos largos por ventanas con memoria de fotogramas generados) |
| Tipos de cuantizacion | No disponible (los pesos liberados son fp32; la inferencia usa autocast BF16) |
| Idiomas soportados | No disponible (modelo de video, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` por carpeta, con `config.json`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Wan2.2-TI2V-5B, un backbone de generacion de video image-to-video basado en difusion con objetivo de flow matching. Los checkpoints post-entrenados anaden condicionamiento de acciones, estado y multiples vistas mediante embedders de estado inicializados a cero (por eso `ego-pretrain` tiene 717 tensores frente a 725 en los post-entrenados). La representacion de accion es un vector unificado de 256 dimensiones con mascaras de validez, que codifica angulos articulares y apertura de pinza convertidos a pose del efector final en el marco base; no usa extrinsecos de camara, por lo que no requiere calibracion.

El pre-entrenamiento egocentrico (`ego-pretrain`) usa 2,23 millones de clips de video humano egocentrico (aproximadamente 5.000 horas) de Ego4D, EPIC-KITCHENS, EgoDex y EgoScale, con ventanas de 13 fotogramas y acciones de mano en el marco de camara del primer fotograma. Se entrena 40.000 pasos con batch 128, AdamW (weight decay 0,03) y schedule warmup-stable-decay (1k pasos de warmup a 2e-5, constante hasta 34k, decaimiento coseno a 2e-6). El post-entrenamiento sobre DROID usa batch 64, learning rate 1e-5, 200 pasos de warmup, tres vistas a 192x320 y 15 Hz. El post-entrenamiento cross-embodiment (GR-1, AgiBot) usa una vista a 384x512, 10 Hz y ruido adicional en el fotograma actual. El codigo de entrenamiento no esta liberado.

## Capacidades

- Generacion de video condicionada por acciones: dado el fotograma actual de cada camara y una secuencia de acciones, predice los 12 fotogramas futuros.
- Generacion multi-vista: los modelos Franka producen 3 vistas simultaneas (exterior 1, muneca, exterior 2) a 192x320 y 15 Hz.
- Generacion autoregresiva por ventanas: videos mas largos se generan ventana a ventana usando los fotogramas generados como memoria.
- Condicionamiento de estado y accion en representacion unificada de 256 dimensiones con mascaras de validez.
- Soporte de reproduccion en bucle abierto (renderizar trayectorias reales grabadas).
- Soporte de rollout en bucle cerrado (una politica real actua sobre los fotogramas generados).
- Adaptacion cross-embodiment a otros robots (GR-1, AgiBot) con una sola vista a 384x512 y 10 Hz.
- No dispone de capacidades de texto, tool calling, agentes ni multilingues: es un modelo de video puro.

## Casos de uso

- Evaluacion de politicas roboticas en bucle cerrado: el modelo genera los fotogramas que observaria una politica real al ejecutar acciones, permitiendo estimar el exito de la politica sin desplegar hardware fisico en cada iteracion.
- Reproduccion en bucle abierto de trayectorias grabadas: dado un dataset de trayectorias reales (por ejemplo DROID), el modelo renderiza la secuencia de video correspondiente para inspeccion visual o analisis de consistencia.
- Generacion de datos sinteticos para entrenamiento de politicas: los rollouts generados pueden servir como datos aumentados para politicas que se entrenan sobre imagenes.
- Analisis de sensibilidad a acciones: variando la secuencia de acciones en la entrada se pueden estudiar contrafactuales sobre el resultado visual esperado.
- Validacion de modelos del mundo como evaluadores: el propio paper usa estos checkpoints para medir el acuerdo entre el ranking de politicas que produce el modelo del mundo y el ranking real.
- Investigacion en modelos del mundo condicionados por accion: la liberacion de checkpoints con distintas ablaciones (sin pre-entrenamiento egocentrico, con rollouts reales, con distinta longitud de post-entrenamiento) permite reproducir los experimentos del paper.
- Adaptacion a nuevos robots: los checkpoints GR-1 y AgiBot demuestran el protocolo de post-entrenamiento cross-embodiment para incorporar una nueva plataforma con una sola vista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el codigo liberado reproduce elemento a elemento la implementacion del paper en cada ventana de bucle abierto comprobada, pero no incluye cifras de benchmarks en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint post-entrenado pesa 20,4 GB en fp32; con autocast BF16 el peso en memoria ronda los 10-11 GB, mas activaciones y el VAE, tokenizer y text encoder de Wan2.2-TI2V-5B-Diffusers (no incluidos en el repo). No se proporciona una cifra exacta de VRAM total.
- GPU recomendadas: la model card indica explicitamente que la inferencia requiere una GPU Hopper con FlashAttention 3 (por ejemplo H100 o H200).
- Cabe en GPU consumer: no disponible; la dependencia de FlashAttention 3 y de una GPU Hopper sugiere que no esta pensado para GPUs consumer.
- Opciones de despliegue: el repositorio proporciona `infer.py` en el codigo de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput estimados: no disponible. La configuracion de inferencia usa sampler flow-UniPC con 30 pasos, shift 5 y sin classifier-free guidance (escala 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| TwinTrial-WM (este) | 5,10B | 1 fotograma actual + 12 futuros por ventana; multi-vista (3 vistas) | Apache 2.0 | Hugging Face (7 checkpoints) |
| Wan-AI/Wan2.2-TI2V-5B | 5B (backbone base) | Image-to-video generico | No disponible en la informacion | Hugging Face (modelo base) |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | 5B | Image-to-video generico en formato Diffusers | No disponible en la informacion | Hugging Face |

La comparativa se limita al backbone del que deriva, ya que no se han proporcionado datos de otros modelos del mundo condicionados por accion comparables. TwinTrial-WM anade condicionamiento de accion, estado y multi-vista sobre Wan2.2-TI2V-5B, y se distribuye bajo Apache 2.0.

## Limitaciones y advertencias

- Correlacion no es acuerdo: la model card advierte que un modelo del mundo puede ordenar politicas en el orden real correcto mientras falla en muchos casos individuales; debe leerse el paper antes de usarlo como evaluador de politicas.
- Los modelos se liberaron para respaldar el hallazgo principal del paper, no como producto listo para produccion.
- El codigo de entrenamiento no esta liberado.
- El VAE, tokenizer y text encoder no estan incluidos en el repositorio; deben obtenerse de Wan-AI/Wan2.2-TI2V-5B-Diffusers.
- La inferencia requiere una GPU Hopper con FlashAttention 3, lo que restringe el despliegue a hardware de centro de datos.
- `ego-pretrain` no es ejecutable con `infer.py`; es solo el punto de partida para post-entrenamiento.
- Los modelos GR-1 y AgiBot solo soportan bucle abierto (segun la tabla de la model card) y usan una unica vista.
- El modelo no procesa texto ni idiomas; no tiene capacidades de tool calling ni de agentes.
- Riesgo de alucinacion visual: al ser un modelo generativo de video, los fotogramas generados pueden divergir de la realidad fisica en rollouts largos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del backbone Wan2.2-TI2V-5B del que deriva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Robbyant-Research/TwinTrial-WM
- Paper: https://arxiv.org/abs/2612.26425
- Codigo: https://github.com/robbyant-research/TwinTrial
- Dataset Franka419: https://huggingface.co/datasets/Robbyant-Research/TwinTrial-Franka419
- Backbone base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Backbone en formato Diffusers (VAE, tokenizer, text encoder): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers

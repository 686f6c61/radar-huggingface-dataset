# vanshnawander/Dream-v0-Instruct-7B-SliceGPT-20

## Resumen

Dream-v0-Instruct-7B-SliceGPT-20 es un checkpoint derivado de Dream-org/Dream-v0-Instruct-7B, un modelo de lenguaje de tipo diffusion (no autoregresivo) de 7.000 millones de parametros desarrollado por Dream-org. La version publicada por el usuario vanshnawander aplica un proceso de poda estructurada (structured pruning) mediante la tecnica SliceGPT, con un objetivo de reduccion del 20 % en la dimension de las matrices, y anade una recuperacion mediante fine-tuning con LoRA y fusion posterior (training order: wikitext2, c4, alpaca).

El modelo resultante conserva la arquitectura diffusion del original pero con matrices de pesos recortadas, lo que reduce el coste computacional y el tamano en disco (13,4 GB en el repositorio) a cambio de una posible degradacion de calidad respecto al checkpoint base. Es relevante ahora porque SliceGPT es una de las tecnicas de compresion post-entrenamiento mas estudiadas para modelos diffusion LLM, y este checkpoint permite evaluar el impacto real de una poda del 20 % sobre una arquitectura que no es transformer autoregresiva clasica.

La ficha se basa unicamente en la informacion disponible en la model card y en los metadatos de Hugging Face; muchos campos (licencia, idiomas, benchmarks) no estan documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion language model (base Dream-org/Dream-v0-Instruct-7B), con poda estructurada SliceGPT en patron de dimensiones |
| Parametros totales | 7B nominales en el modelo base; no se indica el numero exacto tras la poda del 20 % (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (el repo contiene pesos en precision completa, 13,4 GB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos safetensors con codigo custom (custom_code) y loader propio (`load_checkpoint.py`) |
| Modelo base | Dream-org/Dream-v0-Instruct-7B (commit 05334cb9faaf763692dcf9d8737c642be2b2a6ae) |
| Objetivo de poda | 20 % (patron: dimensions) |
| Calibracion de poda | WikiText-2, 128 x 2048 tokens, seed 42 |
| Tamano del repo | 13,4 GB |

## Arquitectura y entrenamiento

El modelo base Dream-v0-Instruct-7B es un modelo de lenguaje de difusion (diffusion LLM) de 7B parametros, una familia distinta de los transformers autoregresivos habituales: genera tokens mediante un proceso de denoising iterativo en lugar de prediccion token a token. Sobre ese checkpoint se aplica una poda estructurada SliceGPT con un objetivo del 20 % en el patron de dimensiones, que elimina filas y columnas redundantes de las matrices de pesos y proyecta el resto para mantener la funcionalidad de la red.

Tras la poda, el autor recupera capacidad mediante fine-tuning con adaptadores LoRA y fusion posterior, en el orden wikitext2, c4 y alpaca. La model card indica que los pesos y el tokenizer fueron guardados y verificados mediante una forward pass tras la recarga, y que las estadisticas medidas de la poda estan en `pruning_statistics.json`. La carga requiere el loader incluido (`load_checkpoint.py`), ya que la arquitectura recortada no se instancia con la configuracion estandar del modelo base. No se documentan el numero de tokens de entrenamiento del modelo base ni detalles de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto mediante decodificacion diffusion (no autoregresiva), heredada del modelo base Dream-v0-Instruct-7B.
- Instrucciones conversacionales: el checkpoint base es la variante Instruct, por lo que se espera soporte de dialogo multi-turno (no verificado en la model card).
- Razonamiento y generacion de codigo: capacidades propias de un LLM de 7B, aunque no se documentan evaluaciones especificas tras la poda.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de compresion: este checkpoint sirve como referencia experimental para medir el impacto de una poda SliceGPT del 20 % sobre un diffusion LLM, comparando perplejidad y calidad de generacion frente al modelo base Dream-v0-Instruct-7B.
- Despliegue con restricciones de memoria: al reducir las dimensiones de las matrices, el modelo ocupa menos VRAM que el 7B original y puede ser util en entornos donde el checkpoint completo no cabe con la precision deseada.
- Investigacion en modelos de difusion para texto: permite estudiar como afecta la poda a la dinamica de denoising y al numero de pasos necesarios para converger.
- Generacion de texto en laboratorio: uso en notebooks y scripts de investigacion para comparar salidas del modelo podado frente al base en tareas de instrucciones.
- Fine-tuning posterior: el checkpoint puede servir como punto de partida para nuevos adaptadores LoRA sobre la arquitectura ya recortada, reduciendo el coste de entrenamiento.
- Benchmarking de robustez: util para analizar si la recuperacion con wikitext2, c4 y alpaca compensa la perdida de capacidad introducida por la poda en tareas de instruccion.
- Educacion y divulgacion: ejemplo practico de pipeline completo de poda estructurada (calibracion, recorte, recuperacion con LoRA y verificacion con forward pass).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que existen estadisticas de poda en `pruning_statistics.json` y que se verifico una forward pass tras la recarga, sin cifras de MMLU, HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 13,4 GB, lo que sugiere que en precision completa (fp16/bf16) el modelo ronda los 13-14 GB de pesos y necesita al menos ~16 GB de VRAM para cargar con overhead.
- GPU recomendadas: no documentadas por el autor; por tamano, GPUs de 16-24 GB (RTX 4090, A10, L4) serian el minimo razonable en precision completa, y A100/H100 para mayor throughput.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) en bf16; en GPUs de 12 GB requeriria cuantizacion, que no esta documentada para este checkpoint.
- Opciones de despliegue: carga mediante el loader incluido (`load_checkpoint.py`) con `huggingface_hub.snapshot_download`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` y arquitectura recortada complica el soporte en frameworks estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-SliceGPT-20 (este) | 7B nominales, poda 20 % | no disponible | no disponible | no disponible | Hugging Face, 36 descargas |
| Dream-org/Dream-v0-Instruct-7B | 7B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Dream-v0-Instruct-7B-SliceGPT-20-LoRA | 7B con adaptadores LoRA | no disponible | no disponible | no disponible | Hugging Face (repo enlazado) |
| Otros diffusion LLM de 7B (p. ej. LLaDA) | 7B | no disponible | no disponible | no disponible | Mencionado en la model card como parte de la misma coleccion de poda |

La comparativa se limita a los modelos citados en la informacion disponible; no hay datos de rendimiento ni de licencia para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La poda del 20 % introduce degradacion de calidad respecto al modelo base; no se publican metricas que cuantifiquen esa perdida.
- La recuperacion con LoRA (wikitext2, c4, alpaca) puede introducir sesgos hacia los dominios de esos datasets.
- Riesgo de alucinacion: inherente a los LLM de 7B y no evaluado en este checkpoint.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Dream-org/Dream-v0-Instruct-7B antes de usarlo en produccion.
- Idiomas no declarados: no se garantiza soporte multilingue.
- Requiere codigo custom (`load_checkpoint.py`) y arquitectura recortada, lo que limita la compatibilidad con frameworks de inferencia estandar.
- Longitud de contexto no documentada; no se debe asumir la del modelo base sin verificarla.
- El checkpoint tiene muy pocas descargas (36) y 0 likes, por lo que no hay validacion comunitaria de su calidad.
- La fecha de creacion indicada (2026-12-19) es posterior a la fecha actual en algunos contextos; conviene verificar la procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-20
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Checkpoint con LoRA: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-20-LoRA
- Repositorio de SliceGPT (referencia de la tecnica): no disponible en la informacion proporcionada
- Paper de Dream: no disponible en la informacion proporcionada
- Demo: no disponible

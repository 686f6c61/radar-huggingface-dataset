# vanshnawander/LLaDA-8B-Base-SliceGPT-40-LoRA

## Resumen

LLaDA-8B-Base-SliceGPT-40-LoRA es un adaptador LoRA entrenado sobre una version podada al 40 % del modelo de difusion de lenguaje LLaDA-8B-Base, publicada por el usuario vanshnawander. La propuesta combina dos tecnicas de compresion: SliceGPT, que elimina parcialmente dimensiones de las matrices de pesos mediante rotaciones ortogonales, y LoRA, que anade adaptadores de bajo rango para recuperar calidad tras la poda. El adaptador final se fusiona en la arquitectura SliceGPT guardada, de modo que el repositorio contiene tanto los adaptadores intermedios como el checkpoint fusionado.

El modelo base LLaDA es un modelo de difusion de tipo transformer no autorregresivo que genera texto mediante desruido iterativo de una secuencia completa, en lugar de predecir token a token. Esta ficha describe unicamente la publicacion concreta del repositorio, que incluye un manifiesto de ajuste fino (`finetune_manifest.json`), un script de carga (`load_checkpoint.py`) y un conjunto de evaluaciones publicadas con pesos fijados por revision.

La relevancia practica es experimental y de investigacion: se trata de un checkpoint de bajo trafico (37 descargas, 0 likes en el momento de la consulta) con licencia no declarada, orientado a estudiar la interaccion entre poda estructural, adaptacion de bajo rango y modelos de difusion de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de lenguaje (LLaDA), podado con SliceGPT al 40 % y adaptado con LoRA |
| Parametros totales | No disponible de forma explicita; el modelo base LLaDA-8B-Base tiene 8 000 millones, pero el checkpoint podado no declara su recuento exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; la evaluacion usa BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (con codigo personalizado, `custom_code`) |
| Tamano del repositorio | 11,0 GB |
| Modelo base | vanshnawander/LLaDA-8B-Base-SliceGPT-40 |
| Precisión de evaluacion | BF16, seed 42, MC=128, batch size 32 |

## Arquitectura y entrenamiento

El checkpoint parte de LLaDA-8B-Base, un modelo de difusion de lenguaje que genera texto mediante un proceso de desruido en bloques: en lugar de decodificacion autorregresiva, el modelo enmascara tokens y los reconstruye iterativamente. Sobre esa base se aplica SliceGPT, una tecnica de poda estructural que rota las matrices de pesos y elimina un porcentaje de dimensiones (aqui, el 40 %), reduciendo el coste computacional a cambio de cierta perdida de calidad.

Posteriormente se entrena un adaptador LoRA usando particiones de entrenamiento en el orden WikiText-2 y despues C4. El adaptador final se fusiona en la arquitectura SliceGPT guardada; los adaptadores intermedios y finales se conservan en el directorio `adapters/`. Los ajustes y las revisiones de codigo fuente quedan registrados en `finetune_manifest.json`, y la model card indica que la verificacion de recarga y ejecucion (`forward`) se supero correctamente. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto no autorregresiva mediante desruido iterativo (paradigma de difusion de lenguaje).
- Razonamiento y respuesta a preguntas de opcion multiple en tareas tipo ARC, BoolQ, OpenBookQA, PIQA y WinoGrande, con resultados moderados tras la poda.
- Generacion de codigo y resolucion de problemas matematicos basicos, aunque con rendimiento muy bajo en la evaluacion publicada (HumanEval 0,0; tinyGSM8k 12,1 %).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso estructurado.
- Capacidades multilingues: no disponibles.
- No se declara modo de pensamiento (etiquetas think), vision ni audio.

## Casos de uso

- Investigacion sobre compresion de modelos de difusion: el checkpoint permite medir cuanto degrada la poda SliceGPT al 40 % la perplejidad y las tareas de sentido comun, comparando con el modelo base sin podar.
- Estudio de adaptacion LoRA tras poda estructural: los adaptadores intermedios en `adapters/` permiten analizar el efecto de cada etapa de ajuste (WikiText-2 y C4) sobre la recuperacion de calidad.
- Evaluacion reproducible de modelos de difusion de lenguaje: el repositorio incluye configuracion de evaluacion fija (BF16, seed 42, MC=128, batch 32) y ficheros JSON crudos, lo que facilita replicar experimentos.
- Prototipado de generacion de texto con desruido por bloques: util para quienes exploran decodificacion no autorregresiva en lugar de modelos autoregresivos clasicos.
- Base para experimentos academicos de pruning + PEFT: sirve como punto de partida para probar otras combinaciones de ratio de poda y rango LoRA.
- Despliegue en entornos con memoria limitada: al reducir dimensiones un 40 %, el checkpoint ocupa menos que el LLaDA-8B-Base completo, aunque el repositorio pesa 11 GB por incluir adaptadores y pesos fusionados.

## Benchmarks y rendimiento

Resultados publicados en la model card (pesos fijados por revision `8ffae2ac5b24`, BF16, seed 42, MC=128, batch 32, zero-shot salvo GSM8K/tinyGSM8k con 5-shot integrado; HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de desruido):

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 25,544177 |
| ppl:wikitext2 | perplexity | 12,389351 |
| arc_challenge | acc | 0,326792 |
| arc_challenge | acc_norm | 0,379693 |
| arc_easy | acc | 0,618266 |
| arc_easy | acc_norm | 0,574916 |
| boolq | acc | 0,638226 |
| humaneval | pass@1 (create_test) | 0,000000 |
| openbookqa | acc | 0,248000 |
| openbookqa | acc_norm | 0,344000 |
| piqa | acc | 0,680631 |
| piqa | acc_norm | 0,676279 |
| tinyGSM8k | exact_match (strict) | 0,121232 |
| tinyGSM8k | exact_match (flexible) | 0,121232 |
| winogrande | acc | 0,617995 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estas mismas tablas. La model card advierte de que un benchmark ausente esta pendiente, no es un cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de 8 000 millones en BF16 requiere aproximadamente 16 GB de VRAM para los pesos; con la poda del 40 % el requisito real es menor, pero no se publica la cifra exacta.
- GPU recomendadas: no disponible. Por tamano, cabria esperar ejecucion en A100, H100 o RTX 4090 en BF16, pero el autor no lo documenta.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el repositorio de 11 GB sugiere que en cuantizacion (no publicada) podria caber en GPUs de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante `snapshot_download` y el script `load_checkpoint.py` incluido, o mediante el "structured-diffusion-eval portable runner". No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion usa 512 pasos de desruido para generar 512 tokens en HumanEval y tinyGSM8k, lo que implica un coste de generacion elevado frente a decodificacion autorregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LLaDA-8B-Base-SliceGPT-40-LoRA (este) | 8B base, podado 40 % | no disponible | no disponible | Hugging Face, 37 descargas | Adaptador LoRA fusionado sobre SliceGPT |
| LLaDA-8B-Base (modelo base) | 8B | no disponible en esta ficha | no disponible | Hugging Face | Modelo de difusion de lenguaje sin poda |
| LLaDA-8B-Base-SliceGPT-40 | 8B podado 40 % | no disponible | no disponible | Hugging Face | Version podada sin adaptador LoRA |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada. Otros modelos de difusion de lenguaje comparables (por ejemplo, variantes de LLaDA o Diffusion-LM) no aparecen referenciados en la ficha.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial ni restricciones; debe consultarse con el autor antes de cualquier uso en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real del checkpoint.
- Rendimiento bajo en tareas generativas: HumanEval con pass@1 de 0,0 y tinyGSM8k con 12,1 % indican que la poda y el ajuste no recuperan capacidades de codigo ni matematicas.
- Perplejidad elevada tras la poda (25,54 en C4, 12,39 en WikiText-2), coherente con una compresion agresiva del 40 %.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo base sin ajuste de instrucciones, no esta alineado para conversacion ni para seguir instrucciones.
- Requiere codigo personalizado (`custom_code`) y un script de carga especifico (`load_checkpoint.py`), lo que anade friccion de integracion frente a checkpoints estandar.
- Repositorio de gran tamano (11 GB) por incluir adaptadores intermedios y pesos fusionados.
- Modelo de investigacion con muy baja adopcion (37 descargas, 0 likes): no hay evidencia de uso en produccion ni soporte de la comunidad.
- La model card advierte de que los benchmarks ausentes estan pendientes, no son ceros; no deben interpretarse como resultados negativos confirmados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-40-LoRA
- Modelo base (podado): https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-40
- Evaluaciones crudas (JSON): https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-40-LoRA/tree/main/eval
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este checkpoint.

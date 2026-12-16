# nkmyeti-lab/yetipure-qwen3.8-27b-ja-v1-merged-gguf

## Resumen

yetipure-qwen3.8-27b-ja-v1-merged-gguf es un modelo derivado de Qwen3.8-27B (27.000 millones de parametros) publicado por nkmyeti-lab, un proyecto personal experimental. Consiste en un ajuste fino supervisado (SFT) en japones mediante QLoRA que se ha fusionado manualmente en los pesos base, de modo que se distribuye como un unico archivo GGUF sin necesidad de cargar un adaptador aparte. El objetivo declarado no es anadir conocimiento nuevo, sino mejorar la naturalidad del japones y la tendencia del modelo a razonar y concluir en japones en lugar de derivar al ingles.

El modelo se ofrece en dos variantes GGUF: una version fusionada de 25,5 GB (con los tensores afectados por el LoRA recuantizados a Q8_0) y una version recuantizada a Q4_K_M de 16,8 GB, que es la recomendada por el autor porque cabe completa en una GPU de 24 GB de VRAM como una RTX 4090. El ajuste se realizo sobre 2.400 ejemplos (2.230 en japones provenientes de datasets llm-jp y 170 en ingles de FineTome como lastre para preservar capacidades en ingles), con LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion y MLP (79,7 millones de parametros entrenables).

La relevancia de este modelo radica en que demuestra un flujo de trabajo reproducible de ajuste en japones sobre un modelo grande con cuantizacion de 4 bits, midiendo el resultado con una evaluacion propia de 26 preguntas y 130 puntos en la que la version fusionada obtiene 128/130 y la recuantizada 125/130, frente a 119/130 del modelo base sin ajustar. Es, por tanto, un ejemplo practico de como un SFT ligero puede mejorar el comportamiento linguistico de un modelo sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.8-27B, modelo base de Qwen) |
| Parametros totales | 27B (indicado en el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (configuracion usada en la evaluacion; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | Q4_K_M (version recuantizada, 16,8 GB) y UD-Q4_K_M con tensores seleccionados en Q8_0 (version fusionada, 25,5 GB); distribucion de tipos de la recuantizada: Q4_K 439, Q6_K 67, F32 360 (866 tensores) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos derivados); modelo base Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer decoder-only de 27.000 millones de parametros con modo de razonamiento (reasoning) y plantilla de conversacion propia. Sobre la version cuantizada UD-Q4_K_M de Unsloth se aplico un ajuste QLoRA con rango 16, alpha 32, tasa de aprendizaje 5e-5, 600 pasos y 1 epoca, entrenando 512 tensores LoRA (79,7 millones de parametros entrenables) en las proyecciones de atencion y MLP. La base de entrenamiento fue `unsloth/Qwen3.8-27B-unsloth-bnb-4bit`.

El dataset de SFT consta de 2.400 ejemplos: 2.230 en japones (magpie-sft-v1.0 con 1.130, oasst2-33k-ja con 500, oasst1-21k-ja con 300 y databricks-dolly-15k-ja con 300) y 170 en ingles de FineTome como lastre para mantener capacidades en ingles. Se aplicaron filtros automaticos (presencia obligatoria de hiragana, exclusion de caracteres exclusivos del chino simplificado, limite de proporcion de caracteres latinos, limite de longitud y deduplicacion). El dataset llm-jp-4.1-thinking-sft-data se excluyo deliberadamente porque su formato de canales entra en conflicto con la plantilla de razonamiento de Qwen3.8.

La fusion se realizo manualmente con gguf-py: los tensores LoRA (r16/alpha32, 256 tensores objetivo) se aplicaron con escala 1.0 sobre el modelo base UD-Q4_K_M mediante descompresion, suma de delta y recuantizacion a Q8_0, dejando el resto de tensores sin cambios. Como consecuencia, el archivo fusionado crece hasta 25,5 GB. La version recuantizada se genero con `llama-quantize --allow-requantize` a Q4_K_M, reduciendo el tamano a 16,8 GB. El autor advierte de que ambas versiones presentan ruido de recuantizacion y difieren ligeramente del comportamiento del LoRA aplicado en tiempo de ejecucion.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con modo de razonamiento (etiquetas think) configurable mediante `reasoning_effort`.
- Razonamiento multi-paso orientado a concluir en japones, que es el objetivo principal del ajuste.
- Resolucion de preguntas y tareas de conocimiento general, matematicas y logica segun la evaluacion propia del autor (categorias M, L, K, C, R, I, P, S).
- Conversaciones multi-turno con contexto de hasta 32.768 tokens en la configuracion medida.
- Salida limpia sin mezcla de caracteres exclusivos del chino simplificado (verificado en las pruebas del autor).
- Soporte de plantilla de razonamiento de Qwen3.8 compatible con llama.cpp.
- No se menciona soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en japones: el modelo mantiene coherencia en conversaciones multi-turno con hasta 32.768 tokens de contexto y esta ajustado para responder en japones natural sin derivar al ingles, lo que reduce la friccion en productos orientados al mercado japones.
- Razonamiento y resolucion de problemas en japones: el modo de razonamiento con `reasoning_effort` permite tareas que requieren cadenas de pensamiento largas (analisis, calculo, comparaciones) con la respuesta final en japones, algo que el modelo base tiende a hacer en ingles.
- Despliegue local en estacion de trabajo con GPU consumer: la version recuantizada de 16,8 GB cabe completa en una RTX 4090 (24 GB) y se sirve con `llama-server` o `llama-cli`, lo que permite uso privado sin enviar datos a la nube.
- Generacion de contenido y resumenes en japones: la mejora de naturalidad y la ausencia de caracteres chinos simplificados lo hacen adecuado para redaccion y resumenes de documentos en japones.
- Prototipado de aplicaciones de IA en japones: al ser un GGUF unico sin adaptador, se integra directamente en pipelines basados en llama.cpp, Ollama o servidores compatibles con la API de OpenAI (el repositorio esta marcado como `endpoints_compatible`).
- Evaluacion y experimentacion academica: sirve como referencia reproducible de un flujo QLoRA + fusion manual + recuantizacion sobre un modelo de 27B, con metodologia de evaluacion documentada y hashes SHA-256 publicados.
- Fine-tuning posterior: al estar bajo CC BY-SA 4.0 y derivar de un base Apache-2.0, puede usarse como punto de partida para nuevos ajustes en japones, siempre respetando las condiciones de share-alike.

## Benchmarks y rendimiento

El autor publica una evaluacion propia de 26 preguntas y 130 puntos (temperature 0, contexto 32.768, KV q8_0, reasoning_effort low, llama.cpp, layer split). Los problemas y rubricas no son publicos para evitar contaminacion.

| Modelo | Puntuacion | Tamano | Cabe en 24 GB VRAM |
|---|---|---|---|
| Qwen3.8-27B UD-Q4_K_S (base) | 119 / 130 | ~15,4 GB | Si |
| LoRA en tiempo de ejecucion (UD-Q4_K_S) | 127 / 130 | Base + 159 MB | Si |
| Fusionado (este repo, 25,5 GB) | 128 / 130 | 25.530.403.776 bytes | No |
| Recuantizado (este repo, 16,8 GB, recomendado) | 125 / 130 | 16.810.716.096 bytes | Si |

Desglose por categorias (maximos: M20, L20, K20, C20, R10, I15, P15, S10):

| Variante | M | L | K | C | R | I | P | S |
|---|---|---|---|---|---|---|---|---|
| Fusionado (128) | 20 | 20 | 19 | 20 | 10 | 15 | 15 | 9 |
| Recuantizado (125) | 20 | 20 | 17 | 20 | 10 | 14 | 15 | 9 |

Notas del autor: la version fusionada completo las 26 preguntas sin terminaciones por longitud y sin caracteres chinos simplificados; la recuantizada pierde 3 puntos respecto a la fusionada, principalmente por un error en un plazo o articulo normativo, pero mantiene la ausencia de caracteres simplificados y mejora la velocidad. En una prueba de estilo con el LoRA, la proporcion de mezcla de ingles a temperature 0.8 bajo del 4,8% al 2,8%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 16,8 GB para la version recuantizada Q4_K_M y 25,5 GB para la version fusionada.
- GPU recomendadas: RTX 4090 (24 GB) o superior para la version recuantizada completa; la version fusionada requiere offload parcial o GPUs de 32 GB o mas (A100 40 GB, H100, RTX A6000).
- Cabe en GPU consumer: si, la version recuantizada en RTX 4090, RTX 3090 (24 GB) o similar; no en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y servidores compatibles con la API de OpenAI (marcado `endpoints_compatible`); vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo indica que la version recuantizada es mas rapida que la fusionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yetipure-qwen3.8-27b-ja-v1 (este) | 27B | 32.768 (config. evaluada) | 125-128 / 130 (eval. propia) | CC BY-SA 4.0 | GGUF en Hugging Face |
| Qwen3.8-27B base (UD-Q4_K_S) | 27B | No disponible | 119 / 130 (misma eval.) | Apache-2.0 | GGUF en Hugging Face |
| LoRA adaptador yetipure-qwen3.8-27b-ja-v1 | 27B + 159 MB LoRA | No disponible | 127 / 130 (misma eval.) | CC BY-SA 4.0 | Adaptador en Hugging Face |

No hay datos publicados de comparacion con otros modelos japoneses de tamano similar (por ejemplo de la familia llm-jp, Sarashina o Swallow) en la informacion disponible.

## Limitaciones y advertencias

- Es un proyecto personal experimental sin garantias de calidad ni de seguridad.
- Riesgo de alucinacion no cuantificado; la evaluacion propia mide 26 preguntas, una muestra muy reducida.
- La evaluacion esta hecha con problemas y rubricas no publicos, por lo que no es verificable de forma independiente.
- Las dos versiones GGUF presentan ruido de recuantizacion y se comportan de forma ligeramente distinta al LoRA aplicado en tiempo de ejecucion.
- Idiomas limitados a japones e ingles; el rendimiento en otros idiomas no esta documentado.
- La licencia CC BY-SA 4.0 de los pesos derivados impone obligaciones de share-alike; el modelo base Qwen3.8-27B mantiene Apache-2.0, por lo que hay que cumplir ambas condiciones.
- El modelo puede derivar al ingles en contextos de alta temperatura, aunque el ajuste reduce esa proporcion (del 4,8% al 2,8% a temperature 0.8).
- La version fusionada de 25,5 GB no cabe en GPUs de 24 GB y requiere offload parcial.
- No se documentan capacidades de tool calling, vision ni audio.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/nkmyeti-lab/yetipure-qwen3.8-27b-ja-v1-merged-gguf
- Hugging Face (adaptador LoRA): https://huggingface.co/nkmyeti-lab/yetipure-qwen3.8-27b-ja-v1
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Pagina de detalle de benchmarks: https://muse.ai/s/du-zi-bentimakuxiang-xi-xlxm6xmtxwo03vj/6dfgP08MpsTN8SLa_Sy7-4HEl6NkiElQozkoMGyfC1Q

# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.4 es un ajuste fino (fine-tune) de meta-llama/Llama-3.2-3B-Instruct publicado por el usuario sympo-paper como artefacto de investigacion asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo parte de un checkpoint intermedio entrenado con SFT sobre datos Alpaca (sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT) y aplica optimizacion de preferencias con el metodo ROPO (alpha = 14) sobre datos de comparacion de GPT-4-LLM en los que se ha invertido aleatoriamente el 40% de las etiquetas de preferencia.

El proposito no es ofrecer un asistente de proposito general, sino servir como evidencia empirica de que una funcion de perdida simetrica (ROPO) mantiene el rendimiento bajo optimizacion de politicas con ruido en las etiquetas. Es un modelo de 3.212.749.824 parametros con arquitectura transformer densa de la familia Llama 3.2, ventana de contexto de 128.000 tokens (heredada del modelo base) y pesos en safetensors en precision bfloat16. Su relevancia es metodologica: permite reproducir y comparar el comportamiento de ROPO frente a metodos estandar como DPO cuando el conjunto de preferencias contiene ruido.

Al tratarse de un checkpoint de investigacion, no dispone de model card orientada a producto, no declara idiomas soportados y cuenta con 12 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; max length de entrenamiento 512 tokens (max prompt 256) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en bfloat16 y admiten cuantizacion posterior con herramientas estandar (llama.cpp, bitsandbytes) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License (sujeta tambien a la Llama 3.2 Acceptable Use Policy) |
| Formato de pesos | safetensors (repo de 6,4 GB) |
| Metodo de ajuste | ROPO con alpha = 14 y beta = 0,1 |
| Modelo base | sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT (a su vez fine-tune de meta-llama/Llama-3.2-3B-Instruct) |
| Ruido de etiquetas | 40% de los pares de entrenamiento con chosen/rejected intercambiados con probabilidad 0,4 (seed 0) |
| Hiperparametros | 1 epoca, lr 5e-6, 150 pasos de warmup, AdamW, batch 64, bfloat16, seed 0 |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con normalizacion RMSNorm, atencion con RoPE, activacion SwiGLU y tokenizer BPE de Llama 3 con plantilla de chat propia. El modelo no introduce cambios estructurales respecto al base; toda la diferencia reside en el procedimiento de ajuste.

El entrenamiento se organiza en dos fases. Primero, un SFT sobre datos Alpaca que produce el checkpoint intermedio Llama-3.2-3B-Instruct-Alpaca-SFT. Segundo, una fase de optimizacion de preferencias con ROPO (alpha = 14, beta = 0,1) sobre el conjunto comparison_data_v2.json de GPT-4-LLM: para cada instruccion Alpaca se comparan las respuestas de tres modelos puntuadas por GPT-4, se forma el par preferencia/rechazo con la mejor y la peor respuesta (descartando empates) y se reservan 2.000 prompts como test. Sobre ese conjunto se corrompen las etiquetas: en cada par, chosen y rejected se intercambian de forma independiente con probabilidad 0,4, lo que afecta aproximadamente al 40% de los pares. El entrenamiento dura 1 epoca con lr 5e-6, 150 pasos de warmup, AdamW, batch 64, longitud maxima 512 y longitud maxima de prompt 256, en bfloat16 y con semilla 0.

La innovacion tecnica es la funcion de perdida simetrica de ROPO, disenada para ser insensible al ruido simetrico en las preferencias: si las etiquetas se invierten con una probabilidad conocida, la esperanza del gradiente apunta al objetivo limpio. El articulo asociado (Nishimori, Zhang, Lodkaew y Sugiyama, TMLR 2026) y el repositorio nissymori/SymPO proporcionan el codigo para reproducir el entrenamiento y la evaluacion.

## Capacidades

- Generacion de texto conversacional en formato chat de Llama 3, con la plantilla de chat que conserva el tokenizer.
- Razonamiento de un solo turno y respuestas a instrucciones del estilo Alpaca, que constituyen el dominio de entrenamiento.
- Generacion de codigo y matematicas basicas heredadas de Llama 3.2 3B Instruct, aunque no reforzadas especificamente en este ajuste.
- Capacidad multilingue heredada del modelo base, no declarada ni evaluada en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking) ni de capacidades de vision o audio.
- No se documenta ninguna capacidad especial adicional; el checkpoint esta orientado a investigacion sobre optimizacion de preferencias con ruido.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite verificar los resultados del articulo de ROPO cargandolo con `python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.4` dentro del repositorio SymPO, sin necesidad de reentrenar.
- Linea base para comparativas de robustez al ruido: sirve como referencia frente a variantes DPO o IPO entrenadas con el mismo 40% de etiquetas invertidas, para medir la degradacion de la recompensa implicita.
- Estudio de calibracion de preferencias: al conocerse la tasa exacta de ruido (0,4) y la semilla (0), se pueden analizar los sesgos inducidos por etiquetas corruptas en un modelo de 3B.
- Evaluacion de metodos de seleccion de datos: el split de test de 2.000 prompts permite medir como cambia el rendimiento al variar la fraccion de ruido en el conjunto de entrenamiento.
- Prototipado de asistentes de bajo coste en entornos de investigacion: con 3,2B parametros y cuantizacion de 4 bits cabe en GPUs de consumo, lo que facilita iterar sobre la funcion de perdida sin infraestructura de gran escala.
- Analisis de alineacion en modelos pequenos: util para estudiar como se manifiestan los sesgos de preferencia de GPT-4 (el anotador del dataset) en un modelo de 3B ajustado con datos derivados de sus puntuaciones.
- Docencia y formacion: ejemplo reproducible de un pipeline completo SFT + optimizacion de preferencias con ruido controlado, con hiperparametros y semilla documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, mas KV cache y activaciones; en la practica se recomienda entre 8 y 10 GB para secuencias cortas.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 3,5-4 GB; con cuantizacion de 4 bits (GGUF Q4_K_M o similar): alrededor de 2-2,5 GB.
- GPU recomendadas para bfloat16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) con holgura para lotes pequenos.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion de 4 bits, en tarjetas de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversion a GGUF, y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.4 | 3,21B | 128.000 tokens (base); 512 en entrenamiento | ROPO con 40% de ruido en preferencias | Llama 3.2 Community License | Hugging Face, 12 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | RLHF/DPO de Meta | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | 128.000 tokens (base) | SFT sobre Alpaca, sin fase de preferencias | Llama 3.2 Community License | Hugging Face |
| Modelos de 3B ajustados con DPO estandar sobre Alpaca | ~3,2B | variable | DPO sin correccion de ruido | variable | no disponible como referencia concreta en la informacion proporcionada |

La comparativa relevante es interna a la familia SymPO: el checkpoint ROPO se diferencia del SFT puro por la fase de optimizacion de preferencias y del Llama 3.2 Instruct original por el dataset (Alpaca comparison de GPT-4-LLM) y por el ruido inyectado. No hay datos de benchmarks publicados que permitan cuantificar la diferencia de rendimiento entre ellos.

## Limitaciones y advertencias

- El modelo se entrena con el 40% de las etiquetas de preferencia invertidas de forma deliberada; su comportamiento puede estar sesgado hacia preferencias corruptas en dominios cercanos a Alpaca.
- La longitud maxima de entrenamiento es de 512 tokens (256 de prompt), muy inferior a la ventana de 128.000 tokens del modelo base; el rendimiento en contextos largos no esta garantizado.
- No se declaran idiomas soportados; el dataset Alpaca es predominantemente en ingles, por lo que el rendimiento en castellano es incierto.
- No hay benchmarks publicados, por lo que no se puede verificar su calidad frente a Llama 3.2 3B Instruct en tareas estandar.
- Riesgo de alucinacion propio de un modelo de 3B sin evaluacion especifica; no se ha medido la tasa de alucinacion.
- Uso comercial sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy, con las restricciones de atribucion y de uso aceptable que impone Meta.
- Es un artefacto de investigacion con 12 descargas y 0 likes; no hay garantia de mantenimiento, soporte ni actualizaciones.
- No se documenta soporte de tool calling, agentes ni modo de pensamiento, lo que limita su uso en pipelines de produccion que requieran esas capacidades.
- El tokenizer conserva la plantilla de chat de Llama 3; usar una plantilla distinta puede degradar las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.4
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT intermedio: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM

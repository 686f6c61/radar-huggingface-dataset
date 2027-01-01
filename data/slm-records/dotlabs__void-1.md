# SLM-Records/dotlabs__void.1

## Resumen

void.1 es un modelo de lenguaje pequeno (SLM) preentrenado desde cero por dotlabs (republicado en el Hub bajo el espacio SLM-Records) sobre un corpus diverso de textos de alta calidad combinado con un kernel simbolico interno. El modelo trabaja a nivel de bytes (byte-level), no con un tokenizador BPE convencional, y esta orientado a la comprension fina de razonamiento abstracto y simbolico sobre texto en ingles. Su proposito es servir como base para tareas de generacion y razonamiento en entornos con recursos muy limitados.

Con 90.148.352 parametros, el modelo se posiciona en la franja de menos de 100 millones de parametros y fue entrenado en una unica RTX PRO 6000 durante unos 12 dias, consumiendo 131,69 mil millones de bytes (equivalentes a entre 32,92 y 43,90 mil millones de tokens estandar, aproximadamente 38 mil millones de tokens BPE en promedio). Su relevancia actual radica en que ocupa el primer puesto en la categorria de menos de 90 millones de parametros del Open SLM Leaderboard, con una puntuacion de 24,38 II frente a los 23,33 II de palmer-006, y en que propone una aproximacion byte-level que evita las limitaciones de vocabulario de un tokenizador.

El modelo se publica bajo licencia Apache 2.0, unicamente en ingles, y las actualizaciones mas recientes corresponden al paso 900.000 del entrenamiento, con la tasa de aprendizaje decaida a cero sobre unos 10.000 millones de bytes adicionales. La serie void.2 fue pausada para centrar esfuerzos en modelos con mejor rendimiento y usabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer byte-level, inspirada en la familia Qwen3 (tag `qwen3`) |
| Parametros totales | 90.148.352 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Qwen3 (el tag `qwen3` aparece en la model card) pero opera sobre bytes en lugar de tokens subword, lo que implica un vocabulario de 256 simbolos y elimina el sesgo introducido por los tokenizadores BPE. El tamano total de pesos es de 90.148.352 parametros, cifra coherente con un modelo denso en la franja sub-100M. La model card indica que el modelo fue preentrenado desde cero sobre un conjunto diverso de textos de alta calidad junto con un "kernel simbolico interno", orientado a razonamiento abstracto y simbolico sobre texto en ingles. No se detalla en la informacion disponible la composicion exacta de la arquitectura (numero de capas, dimensiones de atencion, tipo de atencion o si emplea mecanismos hibrilares), por lo que estos datos deben considerarse no disponibles.

El entrenamiento consumio 131,69 mil millones de bytes, equivalentes a aproximadamente 38 mil millones de tokens BPE en promedio (rango entre 32,92 y 43,90 mil millones de tokens estandar). Se realizo durante unos 12 dias en una unica GPU RTX PRO 6000. La model card menciona que la revision evaluada corresponde al paso 900.000, con la tasa de aprendizaje decaida a cero sobre unos 10.000 millones de bytes adicionales. Los datasets empleados, segun los metadatos del Hub, son `karpathy/climbmix-400b-shuffle`, `openbmb/Ultra-FineWeb-L3`, `dotlabs/rewrite` y `nvidia/OpenMathInstruct-2`. No se especifica en la informacion disponible si hubo fases de RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva a nivel de byte, sin tokenizador BPE.
- Razonamiento simbolico y abstracto sobre texto en ingles, segun la propia descripcion del autor.
- Capacidad de modelo base (pretraining), pensado como punto de partida para fine-tuning.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Integracion con la libreria `transformers` y con `text-generation-inference` (tags `text-generation-inference` y `endpoints_compatible`).

## Casos de uso

- Fine-tuning para clasificacion y etiquetado de texto corto: al ser un modelo base de 90M parametros y licencia Apache 2.0, es adecuado como backbone economico para tareas de clasificacion o analisis de sentimiento tras un ajuste supervisado con datasets propios en ingles.
- Razonamiento simbolico sobre expresiones y tareas de tipo logico o matematico: el entrenamiento incluye un kernel simbolico interno y datos de OpenMathInstruct-2, por lo que puede servir como base para tareas de aritmetica y razonamiento estructurado tras ajuste.
- Prototipado rapido en entornos de investigacion: su tamano reducido (90M parametros, ~1,1 GB de repo) permite cargarlo en una GPU de consumo o incluso en CPU para experimentos de bajo coste con `transformers`.
- Generacion de texto en dispositivos perifericos: el tamano permite ejecutarlo con cuantizacion en GPUs consumer o en equipos con poca memoria, aunque los formatos de cuantizacion concretos no estan documentados.
- Base para estudios sobre modelos byte-level: al no usar tokenizador BPE, es un objeto de estudio util para investigaciones sobre representaciones a nivel de byte y su impacto en el rendimiento de SLMs.
- Evaluacion comparativa en leaderboards de modelos pequenos: su inclusion en el Open SLM Leaderboard lo convierte en una referencia para comparar modelos sub-100M, y puede usarse como baseline en experimentos de escalado.
- Integracion en pipelines de generacion de texto con `text-generation-inference`: los tags de compatibilidad con TGI y endpoints permiten desplegarlo en infraestructuras de inferencia existentes, aunque no se documenta la longitud de contexto maxima.

## Benchmarks y rendimiento

La unica metrica comparable publicada en la informacion disponible es la puntuacion del Open SLM Leaderboard:

| Modelo | Categoria | Puntuacion (II) |
|---|---|---|
| dotlabs/void.1 | < 90M parametros | 24,38 |
| appvoid/palmer-006 | < 90M parametros | 23,33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite al notebook de evaluaciones y a los ficheros de configuracion y metricas de TensorBoard para obtener cifras detalladas, pero estos datos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): ~360 MB solo para pesos (90M x 4 bytes), mas memoria para activaciones y contexto.
- VRAM estimada en fp16/bf16: ~180 MB para pesos, mas activaciones.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM para bf16; en el entrenamiento se uso una RTX PRO 6000, pero para inferencia el modelo cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM; tambien es viable en CPU para inferencia lenta.
- Opciones de despliegue: `transformers` (libreria principal), `text-generation-inference` (tags de compatibilidad), y en general cualquier runtime compatible con safetensors; no se documenta soporte especifico de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dotlabs/void.1 | 90.148.352 | no disponible | 24,38 II (Open SLM Leaderboard, <90M) | Apache 2.0 | Hugging Face, transformers, TGI |
| appvoid/palmer-006 | no disponible | no disponible | 23,33 II (Open SLM Leaderboard, <90M) | no disponible | Hugging Face |
| Qwen3 (familia base referenciada en tags) | no disponible para el tamano comparable | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al par disponible en la informacion proporcionada; no hay datos suficientes para comparar con alternativas como SmolLM, TinyLlama o modelos sub-100M de otras familias.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta documentado y previsiblemente sera pobre.
- Al ser un modelo base de solo 90M parametros, la calidad de generacion libre sera limitada y el riesgo de alucinacion es alto, especialmente en tareas de conocimiento factual.
- No se documenta la longitud de contexto soportada, por lo que no se puede asumir una ventana larga en produccion.
- La model card no detalla sesgos conocidos ni evaluaciones de seguridad; se recomienda auditar antes de desplegar en aplicaciones con usuarios finales.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un modelo base sin ajuste por instrucciones no esta garantizada la utilidad directa en produccion sin fine-tuning.
- Los metadatos de la ficha en el Hub indican 0 descargas y 0 likes en el momento de la consulta, lo que refleja un modelo muy reciente y poco validado por la comunidad.
- La propia model card indica que la serie void.2 fue pausada, lo que sugiere que esta version puede no recibir actualizaciones.
- El trabajo a nivel de byte implica secuencias mas largas para el mismo texto, con el consiguiente mayor coste computacional por token efectivo en comparacion con modelos BPE.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/dotlabs__void.1
- Modelo original del autor: https://huggingface.co/dotlabs/void.1
- Open SLM Leaderboard (seccion del modelo): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard#dotlabs-void.1
- Notebook de evaluaciones: https://huggingface.co/dotlabs/void.1/blob/main/evals.ipynb
- Fichero de configuracion de entrenamiento: https://huggingface.co/dotlabs/void.1/blob/main/training_config.json
- Metricas de TensorBoard: https://huggingface.co/dotlabs/void.1/tensorboard
- Modelo comparable palmer-006: https://huggingface.co/appvoid/palmer-006

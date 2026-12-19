# paulmonday/Qwen4-35B-A3B-Wodehouse-LoRA

## Resumen

Qwen4-35B-A3B-Wodehouse-LoRA es un adaptador LoRA publicado por el usuario paulmonday sobre el modelo base Qwen/Qwen4-35B-A3B, orientado a generacion de texto creativo en el estilo del escritor britanico P. G. Wodehouse. El adaptador no es un modelo autonomo: esta disenado como segundo paso de un pipeline de tres fases (esquema, borrador y refinado) en el que un LLM general mas potente planifica la historia antes y la corrige despues.

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE), con 35B parametros totales y A3B de parametros activos segun la nomenclatura del identificador. El adaptador LoRA tiene rango 32 (con algunas proyecciones almacenadas como rango 96 por requisitos de vLLM) y anade unos 2,3 GB al repositorio. El modelo esta pensado exclusivamente para ingles y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que demuestra un patron de uso especializado: un adaptador de bajo rango que captura un estilo literario muy concreto y se integra en un flujo hibrido donde modelos generales de mayor capacidad se encargan de la coherencia narrativa. El autor reporta que en sus pruebas el 89% de las palabras del texto final provienen de los borradores del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | A3B (aproximadamente 3B activos en el modelo base) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | No disponible (el autor indica que las versiones cuantizadas no han sido probadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y aproximadamente 3B activos. El LoRA tiene rango 32, entrenado durante una epoca con tasa de aprendizaje 1.9e-4 y tamano de lote 16 en la plataforma Tinker. La nota tecnica del autor indica que `in_proj_qkv` aparece con rango 96 porque tres adaptadores de rango 32 se almacenan como uno solo, tal como exige vLLM. El adaptador cubre tambien los expertos compartidos y la capa de salida, lo que obliga a usar flags especificos de vLLM (`--enable-moe-shared-loras`, `--enable-lora-embedding-modules`, `--max-expert-lora-rank 32`).

Los datos de entrenamiento consisten en 3.033 pasajes extraidos de 16 libros de P. G. Wodehouse obtenidos de Project Gutenberg, con 40 pasajes adicionales reservados para validacion. Para cada pasaje, un LLM genero un brief estructurado con cinco etiquetas fijas (Setting, Characters, Narration, Context y Events) y el adaptador aprendio a reconstruir el pasaje a partir de ese brief. El formato de entrenamiento es rigido: el adaptador solo funciona correctamente si se respeta la plantilla exacta con esas cinco etiquetas y su orden, con temperatura 0.7 y el modo de pensamiento desactivado. No se ha probado con PEFT/transformers, SGLang, llama.cpp ni fusionado en el modelo base.

## Capacidades

- Generacion de prosa de ficcion en el estilo de P. G. Wodehouse a partir de briefs estructurados de 250 a 450 palabras por pasaje.
- Transferencia de estilo literario: reproduce el tono, el ritmo y los recursos comicos caracteristicos del autor.
- Generacion de dialogos y narracion en ingles con registro de epoca.
- Integracion en pipelines multi-paso donde un LLM general planifica (outline) y refina (refine) el texto.
- No soporta tool calling ni function calling de forma nativa.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.
- El adaptador no genera tramas coherentes por si solo: requiere que el brief contenga los eventos concretos de la escena.

## Casos de uso

- Generacion de relatos cortos de humor britanico: el adaptador redacta pasajes individuales de 250 a 450 palabras a partir de briefs detallados, manteniendo el estilo de Wodehouse mientras un LLM general se encarga del esquema y la revision final.
- Escritura asistida por capas en produccion editorial: un editor define la idea y el esquema con un modelo general, el adaptador produce borradores estilisticamente consistentes y un tercer paso refina coherencia y continuidad.
- Prototipado de pipelines de escritura hibrida: sirve como caso de estudio para arquitecturas donde un adaptador especializado aporta voz literaria y un modelo general aporta control narrativo.
- Generacion de contenido de estilo retro para newsletters o blogs: el adaptador puede producir textos breves con una voz marcada siempre que se le suministre un brief con eventos concretos.
- Investigacion sobre transferencia de estilo con LoRA: el repositorio documenta el metodo completo (brief generado por LLM, entrenamiento de adaptador, evaluacion con palabras compartidas en runs de cuatro palabras) y puede replicarse con otros autores.
- Evaluacion de despliegue de LoRA sobre modelos MoE en vLLM: el ejemplo de configuracion con flags especificos de expertos compartidos y offload del n-gram table a RAM sirve como referencia tecnica para integrar adaptadores en modelos MoE.
- Generacion de dialogos comicos para guiones o piezas teatrales breves: el adaptador maneja bien el ritmo de intercambio verbal caracteristico de Wodehouse, aunque requiere revision humana para la logica de la escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor reporta una metrica propia de su pipeline: en sus historias de prueba, el 89% de las palabras del texto final provienen de los borradores del adaptador (medido como secuencias compartidas de cuatro palabras). En el ejemplo publico concreto (examples/bees), la cifra es de aproximadamente el 85%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 87 GB con el modelo base sin cuantizar y la configuracion de offload del n-gram table a RAM (probado en una RTX PRO 6000 de 96 GB).
- El modelo base incluye una tabla de n-gramas de aproximadamente 41 GB que puede mantenerse en RAM convencional mediante `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la unica configuracion probada por el autor. No hay datos para A100, H100 ni otras GPU.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) en la configuracion probada; el autor indica que las tarjetas mas pequenas y las versiones cuantizadas no han sido probadas.
- Opciones de despliegue: vLLM nightly (`0.36.0rc1.dev304+g11fe12931`) con transformers 5.27.1. La version estable vLLM 0.35.0 no soporta este modelo base.
- No se ha probado con PEFT/transformers, SGLang, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Wodehouse-LoRA | 35B totales / ~3B activos (base) + LoRA rango 32 | 8192 | Adaptador de estilo Wodehouse en ingles | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Modelo general MoE | Apache 2.0 | Hugging Face |
| Modelos generales de ficcion (Claude, GPT, Gemini) | No disponible | No disponible | Generacion creativa general | Propietaria | APIs comerciales |

No hay modelos directamente comparables publicados con el mismo enfoque de adaptador de estilo Wodehouse. La comparativa natural es con el modelo base sin adaptador (que carece del estilo pero mantiene coherencia narrativa) y con LLMs generales usados en los pasos 1 y 3 del pipeline.

## Limitaciones y advertencias

- El adaptador no es autonomo: no genera tramas coherentes por si solo y pierde el seguimiento de que sabe cada personaje. Requiere un brief detallado con cinco a siete eventos concretos.
- Solo funciona con el formato exacto de brief de cinco etiquetas (Setting, Characters, Narration, Context, Events) y con el prompt de entrenamiento copiado de `TEMPLATE` en `pipeline.py`. Desviarse del formato degrada el resultado.
- Entrenado exclusivamente en ingles; no soporta otros idiomas.
- Entrenado con 3.033 pasajes de 16 libros de un solo autor; el estilo puede saturar o resultar monotono en textos largos.
- El adaptador cubre los expertos compartidos y la capa de salida, lo que exige flags especificos de vLLM y complica el despliegue.
- vLLM 0.35.0 no soporta el modelo base; se necesita una build nightly concreta.
- No probado con PEFT/transformers, SGLang, llama.cpp ni fusionado en el modelo base.
- Requiere aproximadamente 87 GB de VRAM en la configuracion probada; no hay datos de cuantizacion.
- Riesgo de alucinacion en detalles de trama si el brief es escaso; el autor recomienda briefs detallados.
- Licencia Apache 2.0 permite uso comercial, pero el contenido de entrenamiento proviene de obras de Project Gutenberg (dominio publico en EE. UU.); verificar la situacion legal en otras jurisdicciones.
- El autor no ha publicado benchmarks estandar; la unica metrica es la proporcion de palabras compartidas en su pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Wodehouse-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de vLLM (wheels nightly): https://wheels.vllm.ai/nightly/cu132
- Project Gutenberg (fuente de los textos de entrenamiento): https://www.gutenberg.org
- Plataforma de entrenamiento Tinker: no disponible como enlace en la informacion proporcionada

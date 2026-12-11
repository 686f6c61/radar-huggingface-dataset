# Sankar-2910/genz-translator-v3

## Resumen

GenZ Translator v3 es un modelo de lenguaje decoder-only de arquitectura estilo Llama, desarrollado por el usuario independiente Sankar-2910, especializado en una única tarea: traducir jerga y abreviaturas de la generacion Z (slang de internet en ingles) a ingles estandar claro y natural, preservando el significado, la emocion y el contexto original. Con 29.653.568 parametros, es un modelo extremadamente compacto pensado para inferencia local y en dispositivos con recursos limitados, incluyendo telefonos moviles.

El modelo emplea una arquitectura transformer decoder-only de 7 capas, con un tamano oculto de 448, 7 cabezas de atencion y 7 cabezas KV, capa intermedia de 1.792 y un vocabulario de 8.000 tokens con tokenizer BPE a nivel de byte personalizado. Su ventana de contexto es de solo 384 tokens, coherente con su tarea de traduccion de mensajes cortos y publicaciones de redes sociales. Los embeddings de entrada y la cabeza de salida no estan atados (`tie_word_embeddings=False`).

Es relevante ahora como ejemplo de modelo ultraespecializado y ligero que demuestra que un transformer de ~30M de parametros puede resolver tareas de normalizacion linguistica con latencias inferiores a 5 ms por prompt en batch de 32, sin necesidad de infraestructura GPU dedicada. Su licencia Apache 2.0 facilita la integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (segun model card); sin listado formal de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

Otras especificaciones de la arquitectura:

| Parametro | Valor |
|---|---|
| Capas | 7 |
| Tamano oculto | 448 |
| Cabezas de atencion | 7 |
| Cabezas KV | 7 |
| Tamano intermedio | 1.792 |
| Vocabulario | 8.000 |
| Tokenizer | BPE a nivel de byte personalizado |
| Framework | PyTorch / Transformers |
| Tarea prevista | Traduccion de slang de un solo turno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con una configuracion inspirada en Llama pero drasticamente reducida: 7 capas, 448 dimensiones ocultas y 7 cabezas de atencion con atencion multi-cabeza estandar (7 cabezas KV, es decir, sin GQA). Usa embeddings de entrada y pesos de la cabeza de salida separados, lo que anade parametros respecto a una configuracion con pesos atados. El tokenizer es un BPE a nivel de byte personalizado con un vocabulario de 8.000 tokens, ajustado al dominio del slang y las abreviaturas de internet.

El entrenamiento parte de un fine-tuning sobre el dataset propio `Sankar-2910/genz-to-english`. La version v2 introdujo una etapa de fine-tuning continuado orientada a mejorar abreviaturas comunes (`WYD`, `tbh`, `omw`, `ty`, `np`) y preguntas sobre el significado de expresiones. Segun la model card, la perdida de validacion combinada bajo de 0,9301 a 0,3704 en el checkpoint seleccionado, aunque la perdida de validacion curada (82 ejemplos) debe interpretarse con cautela por el tamano reducido de la muestra. No se documentan el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Traduccion de abreviaturas comunes de internet al ingles estandar (`WYD`, `tbh`, `omw`, `ty`, `np`, entre otras).
- Reescribir mensajes informales en ingles conversacional claro preservando significado, emocion y actitud.
- Responder a preguntas sobre el significado de expresiones de la generacion Z.
- Procesamiento de leyendas y mensajes cortos de redes sociales.
- Capacidad de passthrough: devolver texto que ya es ingles estandar sin alterarlo.
- Manejo de polaridad y preservacion de significado en frases cortas.
- No soporta tool calling ni function calling (no documentado).
- No esta disenado para razonamiento multi-paso ni uso como agente.
- Sin capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderacion y normalizacion de contenido en redes sociales: el modelo puede reescribir mensajes de usuarios escritos en jerga a ingles estandar antes de pasarlos a sistemas de moderacion o analisis de sentimiento, gracias a su baja latencia (4,7 ms por prompt en batch de 32).
- Preprocesamiento en pipelines de NLP: convertir texto informal de foros o comentarios a ingles estandar como paso previo a clasificadores, traductores o sistemas de busqueda, reduciendo el vocabulario fuera de dominio.
- Atencion al cliente en canales informales: interpretar mensajes de usuarios jovenes escritos con abreviaturas y slang para que un agente o sistema posterior los entienda, con despliegue en el propio dispositivo por su tamano de ~30M de parametros.
- Aplicacion movil de traduccion de jerga: segun la model card, existe una demo movil que ejecuta el modelo en un telefono con 4 GB de RAM con latencia inferior a 50 ms, adecuado para apps de mensajeria que expliquen slang en tiempo real.
- Herramientas educativas para aprendices de ingles: explicar el significado de expresiones informales que no aparecen en diccionarios convencionales, limitado a mensajes de hasta 384 tokens.
- Investigacion sobre modelos compactos: servir como banco de pruebas para experimentos de fine-tuning, tokenizers personalizados y evaluacion de tareas de normalizacion linguistica con muy pocos recursos.
- Enriquecimiento de datasets: normalizar grandes volumenes de texto informal recolectado de internet a ingles estandar de forma automatizada y a bajo coste computacional.

## Benchmarks y rendimiento

Benchmark artesanal (pass rate por categoria, v1 frente a este modelo):

| Categoria | Ejemplos | v1 | Este modelo |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82% | 100% |
| Abreviaturas contextuales | 16 | 88% | 94% |
| Preguntas de significado | 11 | 27% | 100% |
| Overflow | 1 | 100% | 100% |
| Parrafos | 5 | 100% | 100% |
| Passthrough | 8 | 75% | 75% |
| Polaridad | 10 | 90% | 90% |
| Preservacion de significado | 7 | 57% | 71% |
| Robustez | 37 | 86% | 92% |
| Slang | 34 | 91% | 88% |
| **Total categorias puntuadas** | — | **80,2%** | **92,4%** |

Benchmark sobre dataset held-out:

| Metrica | v1 | Este modelo |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Slang residual en la salida | 0,0% | 0,1% |
| Salidas en estilo definicion | 0,1% | 0,0% |
| Latencia, batch de 32 | 4,1 ms/prompt | 4,7 ms/prompt |

Perdida de validacion durante el fine-tuning de v2:

| Metrica de validacion | Antes | Checkpoint seleccionado |
|---|---:|---:|
| Perdida de validacion general | 0,5268 | 0,5241 |
| Perdida de validacion curada | 1,3334 | 0,2168 |
| Perdida de validacion combinada | 0,9301 | 0,3704 |

Advertencia del autor: el benchmark artesanal mide reglas de evaluacion por categoria y no debe interpretarse como precision universal de traduccion. El exact match es estricto y penaliza reformulaciones validas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (29,65M de parametros, ~119 MB de pesos) y aproximadamente 60 MB en fp16; el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso CPU; el modelo esta pensado para inferencia local y movil.
- Cabe holgadamente en GPU consumer y en telefonos moviles: la model card cita una demo en un dispositivo con 4 GB de RAM ejecutando otras apps en segundo plano con latencia inferior a 50 ms.
- Opciones de despliegue: Transformers (PyTorch), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput: 4,7 ms por prompt en batch de 32 (segun la model card); menos de 50 ms en movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenZ Translator v3 | 29,65M | 384 | Traduccion de slang EN | Apache 2.0 | Hugging Face |
| Modelos de traduccion genericos (p. ej. MarianMT) | variable (decenas de millones) | variable | Traduccion general | variable | Hugging Face |
| LLM generalistas pequenos (p. ej. Qwen2.5-0.5B) | ~500M | miles de tokens | Proposito general | variable | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones directas con modelos especializados en normalizacion de slang; los datos de la tabla para alternativas son orientativos y no provienen de una evaluacion comun.

## Limitaciones y advertencias

- No es un asistente de proposito general: no esta disenado para conversacion, codigo, matematicas ni recuperacion de conocimiento.
- Ventana de contexto de solo 384 tokens: no admite conversaciones largas ni documentos extensos.
- Dificultades documentadas con ortografias inusuales, caracteres repetidos, texto mezclado de varios idiomas, URLs y preservacion de todos los detalles de la entrada.
- El exact match en held-out es bajo (14,5%) y no mejoro respecto a v1; la mejora del benchmark artesanal no se traslada necesariamente a datos reales.
- La evaluacion curada se basa en solo 82 ejemplos, por lo que las cifras de perdida deben interpretarse con cautela.
- Riesgo de alucinacion en preguntas de significado fuera del dominio de entrenamiento y en slang regional o de rapida evolucion.
- Idiomas: solo se declara ingles; no se garantiza el tratamiento correcto de texto en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad en produccion.
- No se documentan sesgos especificos, aunque al entrenarse con jerga de internet puede heredar sesgos presentes en ese tipo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sankar-2910/genz-translator-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en video (v2): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia de la arquitectura Llama (arxiv:2302.13971): https://arxiv.org/abs/2302.13971

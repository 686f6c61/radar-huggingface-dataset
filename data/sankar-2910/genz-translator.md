# Sankar-2910/genz-translator

## Resumen

GenZ Translator es un modelo de lenguaje especializado en la traduccion de jerga y abreviaturas de la generacion Z (Gen Z) al ingles estandar. Lo desarrolla el usuario Sankar-2910 y se distribuye en Hugging Face bajo licencia Apache 2.0. El modelo resuelve un problema muy concreto: interpretar expresiones informales de internet (`WYD`, `tbh`, `omw`, `ty`, `np`) y reescribirlas en ingles conversacional claro, preservando el significado, la emocion y el contexto original.

Se trata de un transformer decoder-only de estilo Llama con tan solo 29.653.568 parametros, 7 capas, tamano oculto 448 y 7 cabezas de atencion. Su ventana de contexto es de 384 tokens y utiliza un tokenizer BPE a nivel de byte personalizado con un vocabulario de 8.000 tokens. Su relevancia actual radica en que demuestra que un modelo de ~30M de parametros puede ejecutarse en dispositivos moviles con 4 GB de RAM y latencias inferiores a 50 ms, algo atractivo para aplicaciones de mensajeria y moderacion de contenido en tiempo real.

La version v2 introduce un fine-tuning continuado que mejora el manejo de abreviaturas comunes y preguntas sobre el significado de expresiones. No obstante, el propio autor advierte que las mejoras varian segun el conjunto de evaluacion: el benchmark artesanal sube del 80,2% al 92,4%, pero el benchmark sobre dataset reservado no muestra una mejora correspondiente en exact-match (15,2% frente a 14,5%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

| Parametro adicional | Valor |
|---|---|
| Capas | 7 |
| Tamano oculto | 448 |
| Cabezas de atencion | 7 |
| Cabezas KV | 7 |
| Tamano intermedio | 1.792 |
| Vocabulario | 8.000 |
| Tokenizer | BPE a nivel de byte personalizado |
| Framework | PyTorch / Transformers |
| Tarea prevista | Traduccion de jerga en un solo turno |
| Tied embeddings | No (`tie_word_embeddings=False`) |
| Tamano del repo | 3,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama, con 7 capas, dimension oculta de 448, 7 cabezas de atencion y 7 cabezas KV (atencion multi-cabeza estandar), y un tamano intermedio de 1.792 en las capas feed-forward. Emplea embeddings de entrada y pesos de la cabeza de salida separados (`tie_word_embeddings=False`) y un tokenizer BPE a nivel de byte propio con vocabulario de 8.000 tokens, disenado especificamente para capturar abreviaturas y jerga informal.

El entrenamiento parte de un fine-tuning sobre el dataset propio `Sankar-2910/genz-to-english`. La version v2 anade una etapa de fine-tuning continuado orientada a mejorar abreviaturas comunes y respuestas a preguntas sobre el significado de expresiones. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La validacion durante el fine-tuning de v2 reporta una perdida combinada que baja de 0,9301 a 0,3704 en el checkpoint seleccionado, con la perdida de validacion curada descendiendo de 1,3334 a 0,2168 sobre un conjunto de solo 82 ejemplos.

## Capacidades

- Traduccion de abreviaturas de internet al ingles estandar (`WYD`, `tbh`, `omw`, `ty`, `np`).
- Reescritura de mensajes informales a ingles conversacional claro.
- Interpretacion de expresiones comunes de la generacion Z.
- Respuesta a preguntas sobre el significado de expresiones de jerga.
- Procesamiento de leyendas y mensajes cortos de redes sociales.
- Traduccion de parrafos cortos manteniendo polaridad y significado.
- Generacion de texto en un solo turno (single-turn).
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (explicitamente fuera de su diseno).
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion y normalizacion de contenido en redes sociales: el modelo puede reescribir mensajes con jerga a ingles estandar para que sistemas de moderacion o analisis de sentimiento los procesen correctamente, gracias a su tokenizer especializado en abreviaturas.
- Aplicaciones de mensajeria para publicos no nativos: integrado en un cliente de chat, traduce mensajes de jerga a ingles claro para usuarios que no dominan la cultura de internet, con latencia inferior a 50 ms en movil.
- Atencion al cliente en canales informales: normaliza mensajes de usuarios jovenes antes de pasarlos a un agente o a un sistema de tickets, reduciendo errores de interpretacion de abreviaturas.
- Herramientas educativas de idiomas: explica el significado de expresiones de jerga a estudiantes de ingles, aprovechando su capacidad de responder preguntas sobre significado (100% de acierto en la categoria de preguntas de significado del benchmark artesanal de v2).
- Preprocesamiento en pipelines de NLP: como paso previo a clasificadores de sentimiento o toxicidad, convierte jerga en texto estandar para mejorar la precision de modelos posteriores.
- Investigacion sobre modelos compactos: sirve como banco de pruebas para estudiar fine-tuning de modelos de ~30M de parametros en tareas de traduccion especializada, con un repo de 3,4 GB y formato safetensors.
- Traduccion de subtitulos y comentarios en plataformas de video: normaliza comentarios cortos con jerga para generar subtitulos o resumenes legibles.

## Benchmarks y rendimiento

Benchmark artesanal (pass rate por categoria, v1 frente a v2):

| Categoria | Ejemplos | v1 | v2 |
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
| Jerga | 34 | 91% | 88% |
| **Total categorias puntuadas** | — | **80,2%** | **92,4%** |

Benchmark sobre dataset reservado (held-out):

| Metrica | v1 | v2 |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Jerga restante en la salida | 0,0% | 0,1% |
| Salidas en estilo definicion | 0,1% | 0,0% |
| Latencia, batch 32 | 4,1 ms/prompt | 4,7 ms/prompt |

Perdida de validacion durante el fine-tuning de v2:

| Metrica de validacion | Antes | Checkpoint seleccionado |
|---|---:|---:|
| Perdida de validacion general | 0,5268 | 0,5241 |
| Perdida de validacion curada | 1,3334 | 0,2168 |
| Perdida de validacion combinada | 0,9301 | 0,3704 |

El autor advierte que el benchmark artesanal mide reglas de evaluacion por categoria y no debe interpretarse como una precision universal de traduccion. El exact-match es estricto y puede marcar como incorrecta una traduccion valida con redaccion distinta a la referencia. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (29,65M de parametros, ~120 MB en fp32); el repo ocupa 3,4 GB por incluir pesos y artefactos adicionales.
- GPU recomendadas: cualquier GPU consumer moderna; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente todas; tambien se ejecuta en CPU y en dispositivos moviles con 4 GB de RAM segun la demo del autor.
- Opciones de despliegue: Transformers (libreria nativa), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`); no se documenta soporte explicito de GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput: 4,7 ms/prompt con batch de 32 en el benchmark del autor; menos de 50 ms de latencia en la demo movil con 4 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| GenZ Translator (este) | 29,65M | 384 | Traduccion de jerga Gen Z | Apache 2.0 | Hugging Face |
| Modelos de traduccion genericos de ~30M | No disponible | No disponible | Traduccion general | No disponible | No disponible |
| LLMs generalistas (p. ej. Llama 3 8B) | ~8.000M | 8.192 | Proposito general | Licencia Llama | Hugging Face |
| Modelos de traduccion especializados tipo OPUS-MT | ~70M-300M | 512 | Traduccion entre idiomas | Varía | Hugging Face |

No se dispone en la informacion proporcionada de resultados de benchmarks comparativos con alternativas de la misma categoria, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- No es un asistente de proposito general: el autor lo excluye explicitamente para conversacion general, codigo, razonamiento matematico y recuperacion de conocimiento.
- Ventana de contexto muy reducida (384 tokens), lo que limita conversaciones multi-turno y textos largos.
- Solo soporta ingles; no traduce a otros idiomas ni procesa texto multilingue de forma fiable.
- Dificultades documentadas con ortografias inusuales, caracteres repetidos, texto mezclado con otros idiomas, URLs y preservacion de todos los detalles de la entrada.
- El exact-match sobre dataset reservado es bajo (14,5% en v2), inferior al de v1 (15,2%), lo que sugiere que las mejoras del benchmark artesanal no se trasladan necesariamente a una mayor precision semantica.
- La validacion curada se realizo sobre solo 82 ejemplos, por lo que sus resultados deben interpretarse con cautela.
- Riesgo de alucinacion en preguntas de significado no cubiertas por el dataset de entrenamiento.
- Sesgos potenciales derivados del dataset `genz-to-english`, cuya composicion no se detalla en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de precision en produccion.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Paper de referencia de la arquitectura Llama: https://arxiv.org/abs/2302.13971
- Demo en video (movil): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Tarjeta de especificaciones visual: https://huggingface.co/Sankar-2910/genz-translator/resolve/main/genz-spec-card.png
- Comparativa de benchmarks v1 vs v2: https://huggingface.co/Sankar-2910/genz-translator/resolve/main/genz-benchmark.png

# Sankar-2910/genz-translator

## Resumen

GenZ Translator es un modelo de lenguaje compacto de 29,65 millones de parámetros desarrollado por el usuario Sankar-2910 y publicado en Hugging Face. Su única finalidad es traducir jerga y abreviaturas de la generación Z (expresiones como "WYD", "tbh" u "omw") a inglés estándar, conservando el significado, la emoción y el contexto originales. Se trata de un modelo especializado, no de un asistente de propósito general.

Arquitectura y tamano: transformer decoder-only de estilo Llama con 7 capas, tamano oculto de 448, 7 cabezas de atención y 7 cabezas KV, tamano intermedio de 1.792 y vocabulario de 8.000 tokens con tokenizador BPE a nivel de byte personalizado. La longitud de contexto es de solo 384 tokens, coherente con su tarea de traducción de mensajes cortos de una sola interacción.

Su relevancia actual radica en la eficiencia: con menos de 30 millones de parámetros puede ejecutarse en dispositivos móviles con 4 GB de RAM y ofrece latencias inferiores a 50 ms según la demostración del autor, lo que lo hace util para moderación de contenido, normalización de texto informal o preprocesamiento de datos de redes sociales en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Capas | 7 |
| Tamano oculto | 448 |
| Cabezas de atencion | 7 |
| Cabezas KV | 7 |
| Tamano intermedio | 1.792 |
| Vocabulario | 8.000 |
| Tokenizador | BPE a nivel de byte personalizado |
| Embeddings atados | No (tie_word_embeddings=False) |
| Framework | PyTorch / Transformers |
| Tarea prevista | Traduccion de jerga en un solo turno |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama con 7 capas y atencion multi-cabeza estandar (7 cabezas de consulta y 7 cabezas KV, sin agrupacion de consultas). Emplea embeddings de entrada y pesos de la cabeza de salida separados, con un vocabulario reducido de 8.000 tokens adaptado al dominio de la jerga digital. El contexto maximo de 384 tokens limita la entrada a mensajes o publicaciones cortas.

El entrenamiento parte de un ajuste fino supervisado sobre el dataset propio Sankar-2910/genz-to-english. La version actual (v2) introduce una etapa adicional de ajuste fino continuado orientada a mejorar abreviaturas frecuentes y jerga contextual. Durante esta etapa, la perdida de validacion combinada descendio de 0,9301 a 0,3704, y la perdida de validacion curada paso de 1,3334 a 0,2168 sobre un conjunto de 82 ejemplos. No se documentan el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Traduccion de abreviaturas de internet frecuentes (WYD, tbh, omw, ty, np) a ingles estandar.
- Reescritura de mensajes informales en ingles conversacional claro.
- Interpretacion de expresiones comunes de la generacion Z.
- Respuesta a preguntas sobre el significado de expresiones de jerga.
- Procesamiento de leyendas y mensajes cortos de redes sociales.
- Traduccion de parrafos cortos dentro del limite de 384 tokens.
- Salida terminada en token EOS de forma consistente (100 % en la evaluacion interna).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.

## Casos de uso

- Moderacion de contenido en redes sociales: el modelo normaliza mensajes con jerga a ingles estandar para que los clasificadores posteriores operen sobre texto comprensible, gracias a su baja latencia (4,7 ms por prompt con lote de 32).
- Normalizacion de datos para analitica: convertir comentarios informales en texto estandar antes de alimentar pipelines de analisis de sentimiento o topic modeling.
- Atencion al cliente en canales informales: interpretar mensajes de usuarios jovenes escritos con abreviaturas y reformularlos para agentes humanos o sistemas de ticketing.
- Preprocesamiento en dispositivos moviles: al ocupar pocos recursos y funcionar con 4 GB de RAM, puede integrarse en aplicaciones moviles para traducir mensajes en local sin enviar datos a la nube.
- Investigacion sobre modelos compactos: servir como banco de pruebas para experimentos de ajuste fino y evaluacion de modelos de menos de 30 millones de parametros en tareas de traduccion de dominio especifico.
- Accesibilidad linguistica: ayudar a padres, educadores o moderadores no familiarizados con la jerga digital a comprender conversaciones de adolescentes en foros y chats.
- Filtrado y enriquecimiento de datasets: traducir corpus de redes sociales a ingles estandar para construir conjuntos de datos de entrenamiento mas limpios.

## Benchmarks y rendimiento

Benchmark artesanal (tasa de aprobacion por categoria, v1 frente a v2):

| Categoria | Ejemplos | v1 | v2 |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82 % | 100 % |
| Abreviaturas contextuales | 16 | 88 % | 94 % |
| Preguntas de significado | 11 | 27 % | 100 % |
| Desbordamiento | 1 | 100 % | 100 % |
| Parrafos | 5 | 100 % | 100 % |
| Passthrough | 8 | 75 % | 75 % |
| Polaridad | 10 | 90 % | 90 % |
| Preservacion de significado | 7 | 57 % | 71 % |
| Robustez | 37 | 86 % | 92 % |
| Jerga | 34 | 91 % | 88 % |
| Total categorias puntuadas | — | 80,2 % | 92,4 % |

Benchmark sobre dataset reservado (held-out):

| Metrica | v1 | Modelo actual |
|---|---:|---:|
| Coincidencia exacta | 15,2 % | 14,5 % |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100 % | 100 % |
| Jerga residual en la salida | 0,0 % | 0,1 % |
| Salidas en estilo definicion | 0,1 % | 0,0 % |
| Latencia, lote de 32 | 4,1 ms/prompt | 4,7 ms/prompt |

Perdida de validacion durante el ajuste fino de v2:

| Metrica | Antes | Checkpoint seleccionado |
|---|---:|---:|
| Perdida de validacion general | 0,5268 | 0,5241 |
| Perdida de validacion curada | 1,3334 | 0,2168 |
| Perdida de validacion combinada | 0,9301 | 0,3704 |

El propio autor advierte que el benchmark artesanal mide reglas de evaluacion por categoria y no constituye una tasa universal de precision de traduccion. La coincidencia exacta es estricta y el Token F1 no mide plenamente la correccion semantica.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (29,65 M de parametros, aproximadamente 120 MB en fp32 y 60 MB en fp16), sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo esta disenado para ejecutarse incluso en moviles con 4 GB de RAM. En servidor, una T4 o superior es mas que suficiente.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: Transformers (libreria nativa), text-generation-inference (etiqueta tgi en el repo) y endpoints compatibles de Hugging Face. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: 4,7 ms por prompt con lote de 32 segun la evaluacion del autor; en la demo movil se reportan menos de 50 ms de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| GenZ Translator (este) | 29,65 M | 384 | Traduccion de jerga gen Z a ingles | Apache 2.0 | Hugging Face |
| Modelos de traduccion genericos (p. ej. MarianMT) | 70-300 M | 512 | Traduccion entre idiomas naturales | Variable (MIT/Apache) | Hugging Face |
| LLM de proposito general pequenos (p. ej. TinyLlama) | 1,1 B | 2.048 | Conversacion general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con alternativas en la informacion proporcionada; las cifras de esta ficha son las reportadas por el autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- No es un asistente de proposito general: no sirve para conversacion abierta, codigo, matematicas ni recuperacion de conocimiento.
- Contexto muy limitado (384 tokens): no admite conversaciones largas ni documentos extensos.
- Dificultades documentadas con grafias inusuales, caracteres repetidos, texto mezclado de varios idiomas y URL, asi como con la preservacion de todos los detalles de la entrada.
- La jerga evoluciona rapidamente; el modelo puede fallar con expresiones regionales o de nueva aparicion no vistas en el entrenamiento.
- Riesgo de alucinacion en la interpretacion de expresiones ambiguas o poco frecuentes.
- La mejora de v2 es desigual: el benchmark artesanal sube, pero el benchmark sobre datos reservados no muestra mejora en coincidencia exacta (14,5 % frente a 15,2 %) y el Token F1 es practicamente identico.
- El conjunto de validacion curada tiene solo 82 ejemplos, por lo que las cifras de perdida deben interpretarse con cautela.
- Solo soporta ingles; no traduce a otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento original.
- No se documentan tecnicas de seguridad, filtrado ni evaluacion de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en video: https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia citado (LLaMA): https://arxiv.org/abs/2302.13971

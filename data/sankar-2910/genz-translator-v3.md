# Sankar-2910/genz-translator-v3

## Resumen

GenZ Translator v3 es un modelo de lenguaje de tipo decoder-only con arquitectura estilo Llama, desarrollado por el usuario independiente Sankar-2910 y publicado en Hugging Face. Con 29.653.568 parámetros, es un modelo extremadamente compacto especializado en una única tarea: traducir jerga y abreviaturas de la generación Z (inglés informal de internet) a inglés estándar, preservando el significado, la emoción y el contexto original. No es un asistente generalista, sino un traductor de dominio muy restringido.

El modelo emplea una arquitectura transformer decoder-only de 7 capas, tamaño oculto de 448, 7 cabezas de atención y 7 cabezas KV, con un tamaño intermedio de 1.792, un vocabulario propio de 8.000 tokens mediante tokenizer BPE a nivel de byte y una ventana de contexto de solo 384 tokens. Los pesos están en formato safetensors y se distribuyen bajo licencia Apache 2.0.

Su relevancia actual radica en su tamaño reducido (repo de 0,1 GB), que permite inferencia local en dispositivos con recursos limitados, incluidos móviles, con latencias declaradas por el autor por debajo de 50 ms en un teléfono con 4 GB de RAM. Es un ejemplo de modelo de nicho ultraligero orientado a un caso de uso concreto más que a capacidades generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parámetros totales | 29.653.568 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (entrada y salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos arquitectónicos adicionales declarados por el autor: 7 capas, tamaño oculto 448, 7 cabezas de atención, 7 cabezas KV, tamaño intermedio 1.792, vocabulario de 8.000 tokens, tokenizer BPE a nivel de byte personalizado, `tie_word_embeddings=False` (embeddings de entrada y cabeza de salida separados), framework PyTorch/Transformers.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama, muy compacto, con 7 capas y 448 dimensiones ocultas. Usa embeddings de entrada y pesos de cabeza de salida independientes, y un tokenizer BPE a nivel de byte propio con un vocabulario de 8.000 tokens, lo que sugiere un vocabulario ajustado al dominio de jerga y abreviaturas de internet. La ventana de contexto es de solo 384 tokens, coherente con su tarea de traducción de mensajes y fragmentos cortos de una sola interacción.

El entrenamiento se basa en fine-tuning sobre el dataset propio `Sankar-2910/genz-to-english`. La versión v3 se presenta como una etapa de fine-tuning continuado respecto a versiones anteriores (v1 y v2), orientada a mejorar abreviaturas comunes (`WYD`, `tbh`, `omw`, `ty`, `np`) y preguntas sobre el significado de expresiones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La model card reporta pérdidas de validación antes y después del fine-tuning de v2 (pérdida de validación combinada de 0,9301 a 0,3704 sobre un conjunto curado de 82 ejemplos), pero no se detalla el proceso de entrenamiento de v3 más allá de la mejora de pérdida.

## Capacidades

- Traducción de jerga y abreviaturas de la generación Z a inglés estándar.
- Reescritura de mensajes informales preservando significado, emoción y actitud.
- Interpretación y explicación del significado de expresiones de jerga (preguntas tipo "qué significa X").
- Procesamiento de mensajes cortos de redes sociales y captions.
- Traducción de párrafos breves y fragmentos de texto.
- Manejo de abreviaturas comunes (`WYD`, `tbh`, `omw`, `ty`, `np`).
- Capacidad de "passthrough" (devolver texto ya estándar sin alterarlo) y de preservar polaridad (positivo/negativo).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta visión, audio ni modo de razonamiento extendido.
- Multilingüe: no; solo inglés.

## Casos de uso

- Moderación y normalización de contenido en comunidades online: el modelo puede convertir mensajes con jerga en texto estándar para que sistemas de moderación o análisis posteriores procesen el contenido con mayor fiabilidad, dado que su salida elimina la jerga (0,1 % de jerga residual según la evaluación del autor).
- Preprocesado para pipelines de análisis de sentimiento: al reescribir mensajes informales en inglés claro, facilita que clasificadores de sentimiento o de polaridad posteriores trabajen sobre texto normalizado.
- Atención al cliente en canales informales: puede normalizar mensajes de usuarios jóvenes antes de enrutarlos a agentes o a sistemas de tickets, con latencia muy baja (4,7 ms por prompt en batch de 32 según el autor).
- Herramientas educativas o de accesibilidad lingüística: explicar el significado de expresiones de jerga a personas que no las conocen, aprovechando su capacidad para responder preguntas sobre significado.
- Inferencia en el dispositivo (on-device): su tamaño de 29,65 M de parámetros y repo de 0,1 GB permiten ejecutarlo en móviles o entornos con pocos recursos, como demuestra la demo móvil del autor con 4 GB de RAM.
- Enriquecimiento de datasets: normalizar grandes volúmenes de mensajes sociales para crear corpus en inglés estándar, dado su bajo coste computacional y su throughput.
- Prototipado e investigación en modelos compactos: servir de base para experimentos con modelos ultraligeros de dominio específico.

## Benchmarks y rendimiento

El autor publica dos evaluaciones. La primera es un benchmark artesanal (pass rate por categoría), que compara v1 y v2; la model card de v3 no aporta una columna específica para v3 en esa tabla, por lo que se reproduce la comparación v1/v2 tal como aparece:

| Categoría | Ejemplos | v1 | v2 |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82 % | 100 % |
| Abreviaturas contextuales | 16 | 88 % | 94 % |
| Preguntas de significado | 11 | 27 % | 100 % |
| Overflow | 1 | 100 % | 100 % |
| Párrafos | 5 | 100 % | 100 % |
| Passthrough | 8 | 75 % | 75 % |
| Polaridad | 10 | 90 % | 90 % |
| Preservación de significado | 7 | 57 % | 71 % |
| Robustez | 37 | 86 % | 92 % |
| Jerga | 34 | 91 % | 88 % |
| **Total categorías puntuadas** | — | **80,2 %** | **92,4 %** |

La segunda es un benchmark sobre dataset held-out:

| Métrica | v1 | este modelo |
|---|---:|---:|
| Exact match | 15,2 % | 14,5 % |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100 % | 100 % |
| Jerga residual en la salida | 0,0 % | 0,1 % |
| Salidas en estilo definición | 0,1 % | 0,0 % |
| Latencia, batch de 32 | 4,1 ms/prompt | 4,7 ms/prompt |

El propio autor advierte de que el benchmark artesanal mide el cumplimiento de reglas por categoría y no debe interpretarse como precisión universal de traducción, y que el benchmark held-out no muestra mejora en exact match respecto a v1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 29,65 M de parámetros en fp32 son aproximadamente 0,12 GB; en fp16, unos 0,06 GB; en cuantizaciones de 8 o 4 bits, por debajo de 0,05 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es viable incluso en CPU. Para despliegue de alto throughput, una RTX 4090 o A100 están sobradamente dimensionadas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en móviles (el autor demuestra ejecución en un teléfono con 4 GB de RAM).
- Opciones de despliegue: Transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: el autor reporta 4,7 ms/prompt con batch de 32 y menos de 50 ms de latencia en un móvil con 4 GB de RAM ejecutando otras aplicaciones en segundo plano.

## Comparativa con modelos similares

No se dispone de información sobre modelos directamente comparables en la información proporcionada. A modo de referencia de categoría, se compara con modelos compactos genéricos de tamaño similar, aunque ninguno está especializado en traducción de jerga:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| GenZ Translator v3 | 29,65 M | 384 | Traducción de jerga gen Z | Apache 2.0 |
| Modelos tipo GPT-2 small | ~124 M | 1.024 | Generación general | MIT (según variante) |
| Modelos tipo TinyLlama | ~1,1 B | 2.048 | Generación general | Apache 2.0 |

Los datos de rendimiento de los modelos alternativos no están disponibles en la información proporcionada, por lo que no se ofrece comparación cuantitativa.

## Limitaciones y advertencias

- No es un asistente general: no está diseñado para conversación general, razonamiento matemático, generación de código ni recuperación de conocimiento.
- Contexto muy limitado: 384 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo inglés: no soporta otros idiomas; el texto mezclado de idiomas es una limitación declarada.
- Dificultades declaradas con ortografías inusuales, caracteres repetidos, URLs y con la preservación de todos los detalles del texto de entrada.
- Exact match bajo en held-out (14,5 %), lo que indica que la formulación exacta de la salida varía respecto a las referencias; el token F1 (0,699) mide solapamiento léxico, no corrección semántica plena.
- El benchmark artesanal no equivale a precisión universal de traducción; el propio autor lo advierte.
- Riesgo de alucinación en preguntas de significado o en expresiones de jerga poco comunes o en rápida evolución.
- La jerga regional o emergente puede no estar cubierta.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la calidad en dominios no previstos.
- El conjunto de validación curado tiene solo 82 ejemplos, por lo que las métricas de pérdida deben interpretarse con cautela.
- No se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sankar-2910/genz-translator-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en vídeo (v2, móvil): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia de la arquitectura Llama (arxiv:2302.13971): https://arxiv.org/abs/2302.13971

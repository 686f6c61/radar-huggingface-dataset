# Raven-Lab/genz-translator-v3

## Resumen

GenZ Translator v3 es un modelo de lenguaje compacto de 29,65 millones de parámetros desarrollado por Raven-Lab (publicado originalmente bajo el identificador `Sankar-2910/genz-translator`). Su tarea es muy concreta: traducir jerga y abreviaturas de la Generación Z (por ejemplo `WYD`, `tbh`, `omw`) a inglés estándar natural, preservando el significado, la emoción y el contexto del mensaje original. No es un asistente de propósito general, sino un traductor especializado de un único par de "idiomas": inglés informal de internet a inglés conversacional.

Arquitectura y escala: se trata de un transformer decoder-only de estilo Llama, con 7 capas, tamaño oculto de 448, 7 cabezas de atención (sin GQA, ya que las cabezas KV coinciden con las de atención) y tamaño intermedio de 1.792. Su vocabulario es de 8.000 tokens con un tokenizador BPE byte-level personalizado, y la ventana de contexto es de solo 384 tokens, coherente con su uso previsto: mensajes y subtítulos cortos.

La relevancia de este modelo es la de un caso de estudio de especialización extrema: demuestra que con ~30 M de parámetros y un dataset curado se puede resolver una tarea lingüística acotada con latencias muy bajas (del orden de milisegundos por prompt en batch) y ejecución en dispositivos móviles. La versión 3 se apoya en la etapa de fine-tuning continuado introducida en la v2, que mejoró de forma notable las categorías de abreviaturas y preguntas de significado en el benchmark artesanal del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | inglés (entrada en jerga/abreviaturas de internet, salida en inglés estándar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otras especificaciones declaradas por el autor:

| Parametro | Valor |
|---|---|
| Capas | 7 |
| Tamano oculto | 448 |
| Cabezas de atencion | 7 |
| Cabezas KV | 7 |
| Tamano intermedio | 1.792 |
| Vocabulario | 8.000 |
| Tokenizador | BPE byte-level personalizado |
| Framework | PyTorch / Transformers |
| Tarea prevista | traduccion de jerga en un solo turno |
| Tamano del repo | 0,1 GB |
| Embeddings de entrada/salida | no compartidos (`tie_word_embeddings=False`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama de pequeña escala: 7 capas, dimensión oculta 448 y FFN de 1.792, con 7 cabezas de atención y 7 cabezas KV (sin grouped-query attention). Usa embeddings de entrada y pesos de la cabeza de salida separados, decisión poco habitual en modelos de este tamaño que el autor documenta explícitamente. El tokenizador es un BPE byte-level propio con un vocabulario de 8.000 tokens, ajustado al dominio de jerga y abreviaturas.

El entrenamiento parte de un fine-tuning sobre el dataset `Sankar-2910/genz-to-english` (identificador de Hugging Face citado en la model card). La versión 2 introdujo una etapa de fine-tuning continuado con un conjunto curado adicional; la model card reporta la evolución de la pérdida de validación durante esa etapa: la pérdida de validación general pasó de 0,5268 a 0,5241, la del conjunto curado de 1,3334 a 0,2168 y la combinada de 0,9301 a 0,3704. El conjunto curado de validación tenía solo 82 ejemplos, por lo que el autor advierte de que esa mejora debe interpretarse con cautela. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Traducción de jerga de la Generación Z a inglés estándar en un solo turno, preservando significado, emoción y actitud.
- Interpretación de abreviaturas comunes de internet (`WYD`, `tbh`, `omw`, `ty`, `np`), área que la v2 mejoró de forma explícita.
- Respuesta a preguntas sobre el significado de expresiones de jerga (categoría "meaning questions" del benchmark, con 100 % de acierto en la evaluación artesanal de la v2).
- Procesamiento de mensajes cortos, subtítulos de redes sociales y fragmentos de párrafo dentro del límite de 384 tokens.
- Salida en inglés natural sin jerga residual: la evaluación held-out reporta 0,1 % de jerga restante en la salida.
- Terminación correcta de secuencias: el 100 % de las salidas evaluadas terminan en token EOS.
- No soporta tool calling ni function calling, ni razonamiento multi-paso, ni agentes: la model card excluye explícitamente conversación general, código, matemáticas y recuperación de conocimiento.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Moderación y normalización de contenido en redes sociales: el modelo reescribe comentarios y mensajes escritos en jerga a inglés estándar antes de pasarlos a un clasificador o a un sistema de moderación que no entiende abreviaturas informales. Su ventana de 384 tokens cubre comentarios y captions típicos.
- Atención al cliente en canales informales: cuando un usuario escribe en jerga, el modelo puede normalizar el mensaje a inglés claro antes de enrutarlo a un agente o a un sistema de tickets, reduciendo errores de interpretación.
- Accesibilidad lingüística: traducción de mensajes de adolescentes o comunidades online a inglés estándar para padres, moderadores o lectores no familiarizados con la jerga, con latencias de pocos milisegundos que permiten integración en tiempo real.
- Preprocesado en pipelines de análisis de opinión: normalizar texto informal antes de un análisis de sentimiento o de extracción de temas, de modo que los modelos downstream reciban lenguaje estándar y se reduzca el vocabulario fuera de distribución.
- Traducción en el dispositivo (on-device): con ~30 M de parámetros y un repo de 0,1 GB, cabe en aplicaciones móviles; el autor demuestra en su vídeo una interfaz móvil con 4 GB de RAM ejecutando el modelo con latencia inferior a 50 ms.
- Investigación y docencia sobre modelos compactos: sirve como banco de pruebas reproducible para estudiar fine-tuning de dominio, tokenizadores personalizados y evaluación de traducción a pequeña escala, con licencia Apache 2.0.
- Generación de datos sintéticos de normalización: usar el modelo para producir pares jerga → inglés estándar que alimenten el entrenamiento de modelos mayores o de clasificadores de texto informal.

## Benchmarks y rendimiento

Benchmark artesanal del autor (tasas de acierto por categoría; mide si la salida cumple reglas específicas de cada categoría, no precisión universal de traducción):

| Categoria | Ejemplos | v1 | Este modelo (v2/v3) |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82 % | 100 % |
| Abreviaturas contextuales | 16 | 88 % | 94 % |
| Preguntas de significado | 11 | 27 % | 100 % |
| Overflow | 1 | 100 % | 100 % |
| Parrafos | 5 | 100 % | 100 % |
| Passthrough | 8 | 75 % | 75 % |
| Polaridad | 10 | 90 % | 90 % |
| Preservacion de significado | 7 | 57 % | 71 % |
| Robustez | 37 | 86 % | 92 % |
| Jerga | 34 | 91 % | 88 % |
| **Total categorias puntuadas** | — | **80,2 %** | **92,4 %** |

Benchmark sobre dataset held-out:

| Metrica | v1 | Este modelo |
|---|---:|---:|
| Exact match | 15,2 % | 14,5 % |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100 % | 100 % |
| Jerga restante en la salida | 0,0 % | 0,1 % |
| Salidas en estilo definicion | 0,1 % | 0,0 % |
| Latencia, batch de 32 | 4,1 ms/prompt | 4,7 ms/prompt |

El autor advierte de que el exact match es estricto (una traducción válida con redacción distinta cuenta como fallo) y que el token F1 mide solapamiento léxico, no corrección semántica. La mejora del benchmark artesanal no se corresponde con una mejora en exact match del held-out (de hecho, baja ligeramente de 15,2 % a 14,5 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa ~0,1 GB en safetensors en precisión de entrenamiento (probablemente fp32 o bf16); en fp16 ocuparía unos 60 MB de pesos, y en cuantización de 8 bits unos 30 MB, más el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es trivial para una RTX 4090, A100 o H100, y está pensado para ejecutarse incluso en CPU y en dispositivos móviles.
- Cabe holgadamente en GPU de consumo: cualquier GPU con 2 GB o más de VRAM lo ejecuta sin problema; también en iGPU y en móviles (el autor demuestra ejecución en un teléfono con 4 GB de RAM compartida).
- Opciones de despliegue: Transformers (librería nativa), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` aparecen en el repo), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF, aunque la model card no documenta conversiones oficiales.
- Latencia y throughput: 4,7 ms por prompt con batch de 32 en la evaluación del autor; menos de 50 ms de latencia en la demo móvil con otras aplicaciones en segundo plano.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación numérica de rendimiento no está disponible. A modo de contexto estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| GenZ Translator v3 | 29,65 M | 384 | Traduccion de jerga Gen Z → ingles | Apache 2.0 |
| Modelos decoder-only compactos tipo TinyLlama/SmolLM (referencia de categoria) | 100 M – 1 B | 2.048 – 8.192 | Proposito general | Apache 2.0 / MIT |
| Modelos de traduccion especializados de gran tamano (NLLB, Seamless) | 600 M – 54 B | 512 – 10.000 | Traduccion multilingue | CC-BY-NC / otros |

La comparación de rendimiento frente a estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente de propósito general: la model card excluye explícitamente conversación general, código, matemáticas, recuperación de conocimiento y conversaciones de contexto largo.
- Contexto muy limitado (384 tokens): mensajes largos, hilos de conversación o documentos quedan fuera de su ventana.
- El exact match en el held-out es bajo (14,5 %) y no mejora respecto a la v1 (15,2 %); la mejora del benchmark artesanal (80,2 % → 92,4 %) no se traslada al held-out, según reconoce el propio autor.
- Limitaciones declaradas: ortografías inusuales, caracteres repetidos, texto mezclado de varios idiomas, URLs y preservación de todos los detalles del input.
- Riesgo de alucinación en preguntas de significado o en expresiones de jerga regional o de evolución rápida que no estén en el dataset de entrenamiento.
- La jerga evoluciona más rápido que cualquier dataset: el modelo puede quedar desactualizado y no cubre variantes regionales de forma fiable.
- Solo inglés: no soporta otros idiomas de entrada ni de salida.
- La evaluación se basa en benchmarks artesanales del propio autor y en un conjunto curado de validación de solo 82 ejemplos, por lo que las cifras deben tomarse con cautela.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías de calidad para producción sin evaluación propia en el dominio objetivo.
- No soporta tool calling ni integración como agente; cualquier uso en pipelines debe tratarlo como un componente de traducción de un solo turno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raven-Lab/genz-translator-v3
- Repositorio original citado en la model card: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento citado: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en vídeo (interfaz móvil): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia de la arquitectura Llama (arxiv:2302.13971): https://arxiv.org/abs/2302.13971

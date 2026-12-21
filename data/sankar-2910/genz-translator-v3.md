# Sankar-2910/genz-translator-v3

## Resumen

GenZ Translator v3 es un modelo de lenguaje de 29,65 millones de parametros desarrollado por el usuario Sankar-2910 y publicado en Hugging Face. Su proposito es especifico: traducir jerga y abreviaturas del ingles informal de la generacion Z (expresiones como `WYD`, `tbh`, `omw`) a ingles estandar claro, preservando el significado, la emocion y el contexto original. No es un asistente generalista, sino un traductor especializado de un solo turno.

Arquitectura y escala lo sitúan en la categoria de modelos compactos para inferencia local: transformer decoder-only de estilo Llama con 7 capas, tamano oculto de 448, 7 cabezas de atencion y una ventana de contexto de solo 384 tokens. El vocabulario es de 8.000 tokens con un tokenizer BPE a nivel de byte personalizado, y los pesos se distribuyen en formato safetensors bajo licencia Apache 2.0.

Su relevancia practica radica en el nicho: permite ejecutar traduccion de jerga en dispositivos con recursos muy limitados (el autor muestra una demo en movil con 4 GB de RAM y latencias inferiores a 50 ms) sin depender de APIs externas ni de modelos de miles de millones de parametros. La version v3 corresponde a un ajuste fino continuado sobre v2 orientado a mejorar abreviaturas comunes y preguntas sobre el significado de expresiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de arquitectura:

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
| Tarea prevista | Traduccion de jerga en un solo turno |
| Atado de embeddings | No (`tie_word_embeddings=False`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de inspiracion Llama, con 7 capas, dimension oculta de 448, 7 cabezas de atencion (sin atencion agrupada por consultas, ya que el numero de cabezas KV coincide con el de cabezas de atencion) y dimension intermedia de 1.792. Los embeddings de entrada y la cabeza de salida no comparten pesos (`tie_word_embeddings=False`), lo que explica que el recuento total de parametros (29,65 M) sea ligeramente superior al que resultaria de atar ambas matrices. El tokenizer es un BPE a nivel de byte personalizado con un vocabulario de 8.000 tokens, disenado para cubrir abreviaturas y caracteres propios del texto informal.

El entrenamiento parte de un ajuste fino sobre el dataset `Sankar-2910/genz-to-english`, con una etapa adicional de ajuste fino continuado que da lugar a la version actual. La model card reporta metricas de perdida de validacion antes y despues de esa etapa: la perdida general pasa de 0,5268 a 0,5241, la perdida sobre el conjunto curado de validacion baja de 1,3334 a 0,2168 y la perdida combinada (media aritmetica de ambas) desciende de 0,9301 a 0,3704. El conjunto curado de validacion contiene 82 ejemplos, por lo que el autor advierte de que esa mejora debe interpretarse con cautela. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Traduccion de abreviaturas de internet al ingles estandar (`WYD`, `tbh`, `omw`, `ty`, `np`, entre otras).
- Reescribir mensajes informales en ingles conversacional claro manteniendo significado, emocion, actitud y contexto.
- Interpretacion de expresiones de jerga de la generacion Z y respuesta a preguntas sobre su significado.
- Procesamiento de frases cortas, subtitulos y mensajes de redes sociales.
- Generacion de texto en un solo turno con salida terminada en token EOS de forma consistente (100 % en la evaluacion reportada).
- Capacidad de "passthrough": dejar pasar texto que ya esta en ingles estandar sin alterarlo (categoria evaluada con un 75 % de acierto en el benchmark artesanal).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderacion y normalizacion de contenido en redes sociales: el modelo puede reescribir comentarios y mensajes escritos en jerga a ingles estandar antes de pasarlos a un clasificador de toxicidad o a un sistema de analisis de sentimiento, con un coste computacional minimo y latencia inferior a 5 ms por prompt en lotes de 32.
- Atencion al cliente en canales informales: integrado como preprocesador, convierte mensajes de usuarios jovenes escritos con abreviaturas en texto comprensible para agentes humanos o para un bot posterior, aunque su ventana de 384 tokens limita el historial a mensajes cortos.
- Analitica de opinion sobre productos en plataformas sociales: permite traducir captions y comentarios a ingles estandar para alimentar pipelines de extraccion de temas y sentimiento, aprovechando que el modelo elimina practicamente toda la jerga residual (0,1 % en la evaluacion reportada).
- Herramientas educativas para aprendizaje de ingles informal: el modelo responde a preguntas del tipo "que significa X" con una tasa de acierto del 100 % en la categoria de preguntas de significado del benchmark artesanal, lo que lo hace util como glosario interactivo de jerga.
- Preprocesado en dispositivos de borde: con 29,65 M de parametros y pesos en safetensors de aproximadamente 0,1 GB, puede ejecutarse en moviles o Raspberry Pi para normalizar texto antes de enviarlo a un servicio en la nube, reduciendo el ancho de banda y preservando la privacidad del mensaje original.
- Generacion de subtitulos legibles para contenido de video corto: traduce leyendas y comentarios escritos en jerga a ingles claro para audiencias no familiarizadas, siempre que cada fragmento no supere los 384 tokens.
- Evaluacion comparativa de modelos compactos: sirve como caso de estudio reproducible para investigar ajuste fino de modelos de menos de 30 M de parametros en tareas de traduccion especializada.

## Benchmarks y rendimiento

El autor publica dos evaluaciones distintas. La primera es un benchmark artesanal con reglas especificas por categoria; la segunda, una evaluacion sobre un conjunto de datos reservado (held-out).

Benchmark artesanal (tasas de aprobacion por categoria):

| Categoria | Ejemplos | v1 | v2/v3 |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82 % | 100 % |
| Abreviaturas contextuales | 16 | 88 % | 94 % |
| Preguntas de significado | 11 | 27 % | 100 % |
| Desbordamiento (overflow) | 1 | 100 % | 100 % |
| Parrafos | 5 | 100 % | 100 % |
| Passthrough | 8 | 75 % | 75 % |
| Polaridad | 10 | 90 % | 90 % |
| Preservacion de significado | 7 | 57 % | 71 % |
| Robustez | 37 | 86 % | 92 % |
| Jerga | 34 | 91 % | 88 % |
| **Total categorias puntuadas** | — | **80,2 %** | **92,4 %** |

Evaluacion sobre conjunto reservado:

| Metrica | v1 | Modelo actual |
|---|---:|---:|
| Exact match | 15,2 % | 14,5 % |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100 % | 100 % |
| Jerga residual en la salida | 0,0 % | 0,1 % |
| Salidas en estilo definicion | 0,1 % | 0,0 % |
| Latencia, lote de 32 | 4,1 ms/prompt | 4,7 ms/prompt |

El autor advierte de que el exact match es una metrica estricta que penaliza traducciones validas con redaccion distinta a la referencia, y que el benchmark artesanal mide reglas de evaluacion especificas por categoria, no una precision universal de traduccion. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, y el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en precision completa (fp32) para 29,65 M de parametros; alrededor de 0,12 GB en fp16/bf16. El repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve, incluida una GTX 1060 o superior; tambien funciona en CPU sin problema. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, y tambien en moviles y dispositivos de borde (el autor muestra una demo en un telefono con 4 GB de RAM).
- Opciones de despliegue: Transformers (PyTorch) de forma nativa, text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes en el repositorio), y endpoints de Hugging Face. No se documentan variantes GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: 4,7 ms por prompt con lote de 32 segun la evaluacion del autor; en la demo movil se reportan latencias inferiores a 50 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenZ Translator v3 | 29,65 M | 384 tokens | Traduccion de jerga EN | Apache 2.0 | Hugging Face |
| Modelos de traduccion tipo MarianMT (p. ej. Helsinki-NLP opus-mt-en-es) | 70-80 M | 512 tokens | Traduccion generica entre idiomas | MIT / CC-BY | Hugging Face |
| Modelos compactos tipo SmolLM2-135M | 135 M | 2.048 tokens | Generacion de texto general | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5 B | 32.768 tokens | Generacion general y multilingue | Apache 2.0 | Hugging Face |

La comparativa es orientativa: GenZ Translator v3 es un orden de magnitud mas pequeno que los modelos generalistas de la tabla y esta especializado en una unica tarea, por lo que no compite en razonamiento, codigo ni conocimiento general. Frente a los modelos MarianMT, ofrece un vocabulario y un ajuste especificos para jerga informal, pero con una ventana de contexto mucho menor (384 frente a 512 tokens) y sin soporte multilingue. No se dispone de datos de benchmarks comparativos directos con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado sobre jerga de internet en ingles, puede reflejar los sesgos presentes en ese tipo de texto.
- Riesgo de alucinacion: el modelo no esta disenado para recuperacion de conocimiento ni conversacion general; las preguntas fuera de su tarea pueden producir respuestas poco fiables.
- Limitaciones de contexto: la ventana de 384 tokens restringe el uso a mensajes cortos; no admite conversaciones multi-turno largas ni documentos extensos.
- Limitaciones de idioma: solo soporta ingles; el texto con mezcla de idiomas, URLs, errores ortograficos inusuales o caracteres repetidos se maneja de forma deficiente segun el propio autor.
- Preservacion de detalles: el autor reconoce que el modelo no siempre conserva todos los detalles del texto de entrada; la categoria de preservacion de significado obtiene un 71 % en el benchmark artesanal.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no hay restricciones adicionales documentadas.
- Caveats para produccion: el exact match en el conjunto reservado es bajo (14,5 %), por lo que no debe usarse como traductor de precision en contextos donde la redaccion exacta sea critica; el rendimiento varia segun el conjunto de evaluacion y el conjunto de validacion curado tiene solo 82 ejemplos; no se ofrecen pesos cuantizados oficiales, lo que obliga a convertir si se quiere usar con llama.cpp u Ollama.
- El modelo no soporta tool calling, agentes, codigo, matematicas ni vision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sankar-2910/genz-translator-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Repositorio de la version anterior (v2) referenciado en la model card: https://huggingface.co/Sankar-2910/genz-translator
- Demo en video (v2, interfaz movil): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia de la arquitectura Llama (arxiv:2302.13971): https://arxiv.org/abs/2302.13971

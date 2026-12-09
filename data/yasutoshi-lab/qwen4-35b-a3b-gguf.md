# yasutoshi-lab/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una conversión a formato GGUF del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). Esta versión la publica el usuario independiente yasutoshi-lab y está pensada para su uso con llama.cpp, lo que permite ejecutar el modelo en hardware local sin depender de infraestructura en la nube. El modelo combina un codificador de visión con un modelo de lenguaje causal, de modo que acepta entradas de imagen y texto.

La arquitectura Qwen4 apuesta por un diseño híbrido de atención lineal y atención dispersa que reduce drásticamente la huella de caché en secuencias largas, con una ventana de contexto nativa de 1.000.000 de tokens. El modelo es un MoE (mixture of experts) con 35.000 millones de parámetros totales de los que solo 3.000 millones se activan por token, a los que se suman 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en el módulo MTP (multi-token prediction). Esa esparsidad extrema es lo que hace viable su despliegue en equipos de gama alta para consumidores.

La relevancia de esta ficha radica en que el repositorio ofrece un abanico muy amplio de cuantizaciones (desde BF16 de 111 GB hasta IQ1_M de casi 20 GB), incluye el proyector multimodal mmproj para entrada de imágenes y dispone de variantes MTP que habilitan decodificación especulativa en llama.cpp. Todo ello bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parámetros totales | 35B (más 20B de embeddings n-gram y 2B del módulo MTP); el dato real en safetensors reporta 55.518.065.792 |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1.000.000 de tokens nativa (ejemplos de llama.cpp con `-c 32768`) |
| Tipos de cuantización | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XS, IQ1_M (esta última con salida degradada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para visión en F16 y BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256, RoPE de 64 dimensiones y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida. La dimensión oculta es 2048 y el vocabulario de tokens asciende a 248.320 (con padding). Los embeddings n-gram (bigramas y trigramas, hasta 10 millones) se insertan en la capa 2 para mejorar la calidad sin coste adicional de cómputo ni memoria de acelerador.

El modelo se ha entrenado en dos fases, preentrenamiento y postentrenamiento, e incorpora un módulo MTP (multi-token prediction) que en esta conversión se ofrece como variante separada para habilitar decodificación especulativa en llama.cpp. La model card del autor original no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, por lo que esos datos no están disponibles. El repositorio de yasutoshi-lab se generó con llama.cpp (commit `59b7165`) a partir de la revisión `c93e56b` del modelo original.

## Capacidades

- Generación de texto y razonamiento de propósito general, con niveles de esfuerzo de pensamiento (thinking) diferenciados.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al codificador de visión y al proyector mmproj incluido.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte, pensadas para tareas sostenidas en el tiempo.
- Soporte de tool calling y function calling, según la model card del modelo base.
- Capacidades multilingües: la model card original no especifica la lista de idiomas, por lo que no está disponible.
- Decodificación especulativa mediante el módulo MTP en las variantes MTP del GGUF.
- Integración con llama.cpp, con plantilla de chat compatible con el tokenizador del modelo original.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y revisar código en un entorno autoalojado con llama.cpp, aprovechando sus 3B de parámetros activos para mantener un throughput razonable en GPUs de gama alta para consumidores.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, sirve para extraer información de capturas, diagramas o interfaces y responder preguntas sobre ellos.
- Agentes de largo horizonte: su contexto nativo de 1.000.000 de tokens y su atención híbrida permiten mantener conversaciones o flujos de trabajo muy extensos sin degradar el rendimiento de caché.
- Desarrollo frontend y prototipado visual: la model card destaca mejoras en código para entregables visuales y creativos, por lo que encaja en pipelines que generan componentes de interfaz a partir de descripciones o bocetos.
- Automatización de tareas de conocimiento: con tool calling y razonamiento multi-paso, puede orquestar llamadas a APIs y completar flujos de productividad dentro de una empresa que prefiera no enviar datos a la nube.
- Despliegue en estaciones de trabajo con GPU única: las cuantizaciones Q4_K_M (35,52 GB) o IQ4_XS (30,51 GB) permiten ejecutar el modelo en una sola GPU de 48 GB o en configuraciones de varias GPU de consumo.
- Experimentación e investigación: la disponibilidad de 16 niveles de cuantización y de variantes MTP facilita estudios de compromiso entre calidad, velocidad y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 20 GB con IQ1_M (calidad degradada) hasta 111 GB con BF16. Las opciones intermedias más realistas son Q4_K_M (~35,5 GB), IQ4_XS (~30,5 GB) y Q3_K_M (~28,5 GB).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para cuantizaciones altas. Para Q4_K_M o IQ4_XS, una RTX 6000 Ada (48 GB) o dos RTX 4090 (24 GB cada una) son suficientes.
- ¿Cabe en GPU de consumo? Sí, en cuantizaciones de 3-4 bits y repartiendo capas entre varias GPU; una sola RTX 4090 de 24 GB no basta para las cuantizaciones de 4 bits, pero sí para IQ2_XS (~22 GB) con riesgo de pérdida de calidad.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `-ngl 99`, `-fa on` y `--jinja`. El modelo base también es compatible con vLLM, SGLang y TokenSpeed en formato Transformers.
- Latencia y throughput: no disponibles. La model card original indica que la actualización del módulo MTP (2026/12/07) mejora la velocidad de generación sin alterar los pesos principales.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B + 20B n-gram + 2B MTP | 3B | 1.000.000 | Apache 2.0 | GGUF, Transformers |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo menciona Qwen4-Max como modelo insignia de la familia, sin especificaciones detalladas. No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización IQ1_M produce salida degradada según advierte el propio autor del GGUF; no debe usarse en producción.
- La plantilla de chat incluida proviene del directorio `tokenizer-compat/` del modelo original y, según la model card, puede generar identificadores de token distintos a los de la implementación oficial aunque el texto formateado sea idéntico.
- La lista de idiomas soportados no está disponible, lo que impide garantizar un rendimiento multilingüe homogéneo.
- No se han publicado benchmarks en la información disponible, por lo que no es posible cuantificar la calidad frente a alternativas.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no aporta datos específicos sobre mitigaciones.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los componentes de terceros.
- El repositorio ocupa 1.469,4 GB, por lo que la descarga completa es inviable para la mayoría de usuarios; conviene descargar solo la cuantización necesaria.
- El modelo requiere configuración cuidadosa de sampling (temperatura 1.0 con thinking, 0.7 sin thinking) para evitar degradación de la calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yasutoshi-lab/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp

# Xylolabs/Ling-3.2-flash-GGUF

## Resumen

Ling-3.2-flash-GGUF es una cuantización en formato GGUF del modelo Ling-3.2-flash, desarrollado originalmente por inclusionAI y convertida por Xylolabs para su uso con llama.cpp. Se trata de un modelo de generación de texto de gran escala con aproximadamente 563.946 millones de parámetros totales, lo que lo sitúa en la categoría de modelos masivos que requieren infraestructura de servidor para su despliegue. La versión cuantizada Q4_K_M ocupa 345,84 GB distribuidos en ocho archivos divididos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de este tamaño en hardware que no puede alojarlo completo en VRAM, mediante la técnica de mantener los expertos enrutados en RAM del host y descargar el resto de capas a la GPU. El modelo base admite entradas de texto, imagen y vídeo en una ventana de contexto de 1 millón de tokens, según el extracto de la model card original.

La licencia MIT facilita el uso comercial, aunque el tamaño del modelo y los requisitos de hardware limitan su aplicación práctica a entornos con recursos considerables. La cuantización emplea una matriz de importancia (imatrix) para guiar la precisión de los distintos componentes, manteniendo los controles recurrentes y de enrutamiento en F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); detalles completos no disponibles |
| Parametros totales | 563.946.483.520 (aprox. 564 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (según extracto de la model card original) |
| Tipos de cuantizacion | Q4_K_M (4,91 bits por peso); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (8 archivos divididos, Q4_K_M) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base emplea una arquitectura de mezcla de expertos (MoE), dado que la model card de la cuantización menciona "expertos enrutados" y "expertos compartidos" como componentes diferenciados en el proceso de cuantización. Los parámetros totales ascienden a aproximadamente 564 mil millones, aunque no se especifica el número de parámetros activos por token ni la configuración exacta de expertos.

El proceso de cuantización utiliza una matriz de importancia que guía la precisión de cada componente: los expertos enrutados se cuantizan en Q4_K y Q5_K, los expertos compartidos en Q5_K, las proyecciones de atención en Q6_K o Q5_0, las capas densas de feed-forward en Q4_K y Q6_K, y el LM head en Q6_K. Los embeddings de tokens usan Q5_K, mientras que los controles recurrentes y de enrutamiento se mantienen en F32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Procesamiento de entradas multimodales: texto, imagen y vídeo, según el extracto de la model card original.
- Ventana de contexto de 1 millón de tokens, adecuada para documentos extensos y conversaciones de múltiples turnos.
- Soporte de conversación multi-turno mediante el flag `-cnv` de llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de información sobre tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Análisis de documentos extensos: la ventana de 1 millón de tokens permite procesar libros completos, expedientes o bases de código en una sola pasada, sin necesidad de fragmentación.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo, manteniendo el hilo de la conversación durante sesiones prolongadas.
- Procesamiento de vídeo e imagen: la capacidad multimodal del modelo base permite generar descripciones, resúmenes o respuestas basadas en contenido visual, útil en aplicaciones de accesibilidad o análisis de medios.
- Investigación académica: la licencia MIT y el formato GGUF facilitan la experimentación en entornos de investigación con hardware limitado, descargando expertos a RAM.
- Generación de contenido editorial: el contexto extendido permite mantener coherencia en la generación de documentos largos, informes o artículos técnicos.
- Despliegue en servidores con GPU modesta: la técnica de offloading de expertos a CPU permite ejecutar el modelo en GPUs que no pueden alojar los 345 GB completos, ampliando el acceso a hardware de gama media-alta.
- Prototipado de asistentes conversacionales: la integración con llama.cpp y la compatibilidad con endpoints facilitan la creación de prototipos sin infraestructura propietaria.

## Benchmarks y rendimiento

La model card de la cuantización proporciona datos de calidad de la cuantización, no benchmarks de rendimiento del modelo en tareas estándar:

| Metrica | Valor |
|---|---|
| Cuantizacion | Q4_K_M |
| Tamano | 345,84 GB |
| Bits por peso | 4,91 |
| KL media | 0,11193 |
| Respuestas correctas | 39/40 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no es posible alojar el modelo completo en VRAM de forma práctica; se requiere offloading de expertos a RAM del host. Con la técnica `-ot 'exps=CPU'`, la VRAM necesaria corresponde a las capas no-expertas, que no se especifica pero es sustancialmente menor que los 345 GB totales.
- RAM del host: se requiere suficiente memoria del sistema para alojar los expertos enrutados; el tamaño del repo es de 345,8 GB, por lo que se recomienda al menos 384 GB de RAM.
- GPU recomendadas: no disponible; se sugiere una GPU con la mayor VRAM posible para descargar las capas de atención y densas (A100, H100, RTX 4090, etc.), aunque no hay datos concretos.
- ¿Cabe en GPU consumer? No de forma completa; solo mediante offloading parcial a RAM.
- Opciones de despliegue: llama.cpp (versión b13072 o superior, según la model card), con soporte para `llama-cli` y el flag `-ngl 99 -ot 'exps=CPU'`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones específicas en la información disponible.
- Limitaciones de contexto o idioma: se desconoce la lista de idiomas soportados; el contexto es de 1 millón de tokens según el extracto, pero no se detallan limitaciones prácticas.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; sin embargo, se debe consultar el archivo LICENSE y NOTICE del repositorio para condiciones adicionales.
- Caveat para producción: el tamaño del modelo (345,8 GB en Q4_K_M) y la necesidad de offloading a RAM implican latencias elevadas y requisitos de hardware considerables; no es adecuado para entornos con recursos limitados. La cuantización Q4_K_M introduce una pérdida de calidad medible (KL media de 0,11193), aunque el modelo respondió correctamente 39 de 40 preguntas de evaluación.
- La información sobre arquitectura, entrenamiento y capacidades específicas es limitada; se recomienda consultar la model card del modelo base (inclusionAI/Ling-3.2-flash) para obtener datos completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Revisión upstream: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- llama.cpp PR #33360: https://github.com/ggml-org/llama.cpp/pull/33360
- llama.cpp release b13072: https://github.com/ggml-org/llama.cpp/releases/tag/b13072
- Benchmarks de la cuantización: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/BENCHMARKS.md
- Datos CSV de precisión: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/accuracy-by-size.csv
- Manifiesto de archivos: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/MANIFEST
- Licencia: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/NOTICE

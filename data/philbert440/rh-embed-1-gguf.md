# philbert440/rh-embed-1-GGUF

## Resumen

`rh-embed-1-GGUF` es la exportación a formato GGUF del modelo `philbert440/rh-embed-1`, un embedder multimodal (texto y visión) de 752 millones de parámetros (aproximadamente 0,8B) desarrollado por philbert440 y publicado bajo licencia Apache-2.0. Está diseñado específicamente para la creación de embeddings destinados a memoria de agentes, es decir, representaciones vectoriales de conversaciones, código y contenido visual que un agente puede almacenar y recuperar posteriormente mediante búsqueda semántica.

El modelo resuelve el problema de dotar a sistemas agénticos de una capa de memoria persistente que combine texto e imágenes en un mismo espacio vectorial. El repositorio GGUF incluye tres ficheros: el backbone de texto en FP16 (`rh-embed-1-f16.gguf`, 1,5 GB), una cuantización de 8 bits (`rh-embed-1-q8_0.gguf`, 775 MB) y un proyector multimodal congelado para visión (`rh-embed-1-mmproj-f16.gguf`, 196 MB), pensado para ejecutarse con `llama.cpp` y su servidor `llama-server`.

La relevancia de esta publicación radica en que permite ejecutar un embedder multimodal de 0,8B en hardware modesto con paridad casi exacta respecto a la referencia en PyTorch (coseno de 0,999999 en FP16), lo que facilita desplegar memoria semántica de agentes en infraestructura propia sin depender de APIs externas de embeddings. El modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (embedder multimodal texto + visión; backbone transformer y proyector multimodal según los ficheros) |
| Parametros totales | 752.393.024 (0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (según el ejemplo de `llama-server` con `-c 16384`) |
| Tipos de cuantizacion | FP16 (f16) y Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); pesos originales BF16/FP16 en el repo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del backbone ni la composición del dataset de entrenamiento. Lo que sí se desprende de la model card es que se trata de un embedder multimodal compuesto por un backbone de texto/código/memoria y un proyector multimodal de visión (`mmproj`) que se mantiene congelado respecto al texto: el autor indica "text drift" de 0,00000000 al añadir el proyector, lo que sugiere que la parte de visión se entrena de forma separada sin alterar las representaciones textuales.

El uso previsto es la extracción de features mediante pooling de tipo "last" (`--pooling last`), lo que implica que el embedding se obtiene de la última capa del modelo. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones como decodificación especulativa; al tratarse de un modelo de embeddings, no aplica la generación autoregresiva.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de memoria.
- Embeddings multimodales: procesa imágenes mediante el proyector `mmproj` y las proyecta al mismo espacio vectorial que el texto.
- Embeddings de código y de "memoria" de agentes (conversaciones, trazas, estados).
- Ejecución compatible con `llama-server` en modo `--embeddings`, con endpoints compatibles con la API de OpenAI (`endpoints_compatible`).
- Soporte de procesamiento paralelo en servidor (`-np 8` en el ejemplo de despliegue).
- Capacidad conversacional declarada en los tags del repositorio.
- No se documentan tool calling, function calling ni modos de razonamiento multi-paso: es un modelo de feature-extraction, no un modelo generativo.

## Casos de uso

- Memoria a largo plazo de agentes: almacenar embeddings de cada turno de conversación y recuperar los fragmentos relevantes por similitud coseno, aprovechando el contexto de 16.384 tokens y el pooling de última capa para representar diálogos completos.
- Búsqueda semántica sobre documentación técnica y código: indexar repositorios o manuales y servir consultas mediante el endpoint de embeddings de `llama-server`, con la cuantización Q8_0 para reducir VRAM a unos 3,6 GB.
- Recuperación aumentada (RAG) multimodal: indexar capturas de pantalla, diagramas o figuras junto con texto en un único índice vectorial, gracias al proyector de visión congelado que no altera los embeddings textuales.
- Deduplicación y clustering de tickets de soporte: generar embeddings de incidencias y agruparlas por similitud para enrutarlas automáticamente, usando el f16 con paridad casi exacta frente a la referencia PyTorch.
- Clasificación y moderación de contenido: usar los vectores como features de entrada para clasificadores ligeros sobre conversaciones o imágenes.
- Sistemas de recomendación basados en contenido: representar ítems textuales y visuales en un mismo espacio para calcular afinidades.
- Despliegue en infraestructura propia: servir el modelo con `llama-server` en una V100 o GPU consumer con cuantización Q8_0, evitando dependencias de APIs externas de embeddings.

## Benchmarks y rendimiento

La model card proporciona datos de paridad y latencia medidos en una V100 con `llama-server`:

| Fichero | Tamano | Paridad coseno vs PyTorch | Latencia p50 (V100, `llama-server`) | Notas |
|---|---|---|---|---|
| `rh-embed-1-f16.gguf` | 1,5 GB | 0,999999 (media y mínimo) | 9,30 ms (108,2 QPS con `-np 8`) | Backbone FP16 sin pérdida |
| `rh-embed-1-q8_0.gguf` | 775 MB | 0,999865 (mínimo 0,999825) | 14,73 ms (3,6 GB VRAM con mmproj) | Cuantización 8 bits |
| `rh-embed-1-mmproj-f16.gguf` | 196 MB | 0,00000000 de deriva en texto | +0,1 ms | Proyector de visión congelado |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB para el backbone f16 y unos 3,6 GB en total con el proyector mmproj según la model card (cifra asociada a la configuración Q8_0).
- GPU recomendadas: el autor reporta mediciones en una V100; por tamaño, cabe holgadamente en RTX 4090, RTX 3090 y GPUs consumer con 8 GB o más.
- Cabe en GPU consumer: sí, tanto el f16 como el Q8_0 con mmproj.
- Opciones de despliegue: `llama-server` de `llama.cpp` con `--embeddings --pooling last`, `-ngl 99 -fa on -c 16384 -ub 4096 -b 4096 -np 8`; también es posible usar los pesos BF16 originales con SentenceTransformers desde el repo base.
- Latencia y throughput: 9,30 ms p50 y 108,2 QPS con f16 en V100 con 8 slots paralelos; 14,73 ms p50 con Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| rh-embed-1 | 0,8B | 16.384 | Sí (visión + texto) | Apache-2.0 | Sí |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (embedders multimodales de ~0,8B), por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado y podría degradarse.
- Al ser un modelo de embeddings, no genera texto: no debe usarse para tareas generativas, tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplica directamente, pero sí el riesgo de recuperaciones semánticamente erróneas si los embeddings se usan para RAG sin validación posterior.
- No se han publicado datos sobre sesgos del dataset de entrenamiento.
- La cuantización Q8_0 introduce una pequeña pérdida de paridad (coseno 0,999865 frente a 0,999999 en f16); para aplicaciones sensibles conviene usar f16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks estándar (MTEB u otros), lo que limita la evaluación independiente de su calidad.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/philbert440/rh-embed-1-GGUF
- Modelo base: https://huggingface.co/philbert440/rh-embed-1
- Página del autor: https://rivethub.ai/rh-embed-1.html
- llama.cpp: https://github.com/ggml-org/llama.cpp

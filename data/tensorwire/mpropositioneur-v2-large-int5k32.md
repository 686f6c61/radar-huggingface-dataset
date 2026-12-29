# tensorwire/MPropositioneur-V2-large-int5k32

## Resumen

MPropositioneur-V2-large-int5k32 es una cuantización a 5 bits del modelo Zual/MPropositioneur-V2-large, realizada por Tensorwire. El modelo original es un fine-tune de Qwen/Qwen3-4B orientado a una tarea muy concreta: dividir un texto en afirmaciones cortas (atomización), no a conversación general. La cuantización emplea el formato propietario int5k32, una variante del bloque Q5_K de llama.cpp con orden de bytes propio, que reduce los pesos a 5,5 bits por parámetro.

El repositorio ocupa 3,86 GB y contiene 36 archivos de capa más un archivo skeleton con embeddings y cabeza de salida. Los archivos son safetensors legibles por cualquier lector, pero el layout no puede cargarse con transformers ni vLLM: requiere el motor Tensorwire. Para esos programas hay que usar el repositorio original.

Es relevante ahora porque muestra el ecosistema de cuantizaciones alternativas a GGUF: formatos bloqueados a un motor concreto que sacrifican compatibilidad por un ahorro de memoria, y porque documenta con precisión los cambios y límites respecto al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3-4B) |
| Parámetros totales | No disponible (el recuento del repo no está verificado) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int5k32 (5,5 bits por peso) para capas lineales y cabeza de salida; FP16 para embeddings y normas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con layout propietario Tensorwire (36 archivos L00000–L00035 + skeleton.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen/Qwen3-4B, un transformer de 4.000 millones de parámetros. La cuantización int5k32 divide cada fila de una matriz de pesos en grupos de 256 pesos y cada grupo en 8 bloques de 32. Cada peso es un entero de 5 bits; cada bloque tiene una escala y un mínimo de 6 bits, y cada grupo dos factores FP16. El resultado son 5,5 bits por peso. Esta estructura de bloques coincide con la de Q5_K de llama.cpp, pero el orden de bytes es propio de Tensorwire.

Los cambios respecto al original son: cuantizar capas lineales y cabeza de salida a int5k32; convertir a FP16 los tensores que estaban en BF16 (los valores muy pequeños pierden bits); y separar un tensor único de embedding/salida en dos, con embedding en FP16 y cabeza cuantizada. El conjunto almacena 253 tensores int5k32 (2,76 GB) y 146 tensores F16 (0,78 GB). No se dispone de información sobre el entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Atomización de texto: divide un texto en afirmaciones cortas. Es la única tarea para la que está diseñado.
- No es un modelo de chat general: el autor advierte explícitamente de ello.
- Requiere iniciar el mensaje de usuario con el prefijo `Atomize: ` seguido del texto; la plantilla de chat no añade ese prefijo.
- Generación de texto y modo conversacional según la pipeline declarada (text-generation), pero limitada a la tarea de atomización.
- No hay información disponible sobre tool calling, agentes, razonamiento multietapa, visión, audio ni capacidades multilingües.

## Casos de uso

- Extracción de afirmaciones para verificación de hechos: dado un párrafo de un artículo, el modelo lo descompone en frases atómicas que después se contrastan una a una contra una base de conocimiento. El prefijo `Atomize: ` delimita la tarea.
- Preprocesado de corpus para búsqueda semántica: dividir documentos largos en unidades mínimas antes de generar embeddings, mejorando la precisión de la recuperación.
- Construcción de grafos de conocimiento: convertir descripciones textuales en tripletas o afirmaciones independientes que alimentan un grafo.
- Anotación de datasets para NLP: generar etiquetas de nivel de cláusula en pipelines de entrenamiento supervisado.
- Anonimización o moderación por cláusulas: aislar cada afirmación de un texto de usuario para evaluarla por separado con reglas o clasificadores.
- Análisis de contratos o documentación técnica: fragmentar cláusulas en enunciados simples antes de un análisis jurídico o de cumplimiento.

En todos los casos el modelo debe ejecutarse con el motor Tensorwire; no es compatible con transformers, vLLM ni llama.cpp en este formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte de que las puntuaciones del modelo original corresponden a los pesos originales en el software del autor, no a esta cuantización.

## Requisitos de hardware

- Tamaño en disco: 3,86 GB (253 tensores int5k32 de 2,76 GB y 146 tensores F16 de 0,78 GB).
- VRAM estimada para inferencia: no disponible de forma oficial; con 3,86 GB de pesos más overhead de activaciones y KV cache, el modelo debería caber en GPU consumer de 8 GB o más, aunque no hay cifras publicadas.
- GPU recomendadas: no disponible; por tamaño de pesos, tarjetas de 8-12 GB serían suficientes, pero el motor Tensorwire no documenta requisitos.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este layout. Para esos programas hay que usar Zual/MPropositioneur-V2-large.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| tensorwire/MPropositioneur-V2-large-int5k32 | No disponible (base Qwen3-4B) | No disponible | Safetensors int5k32 (Tensorwire) | Apache-2.0 | Solo motor Tensorwire |
| Zual/MPropositioneur-V2-large | No disponible (base Qwen3-4B) | No disponible | Safetensors BF16 | Apache-2.0 | transformers, vLLM |
| Qwen/Qwen3-4B | 4.000 millones | No disponible | Safetensors BF16 | Apache-2.0 | transformers, vLLM, llama.cpp (GGUF) |

La comparativa se limita a las tres variantes de la misma familia; no hay datos de rendimiento para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Los pesos de 5 bits son cercanos a los originales pero no iguales; las respuestas pueden diferir de las del modelo base.
- El modelo hace una sola tarea (atomizar texto) y no es un modelo de chat general.
- El prefijo `Atomize: ` debe añadirlo el usuario; la plantilla de chat no lo incluye.
- Los benchmarks del modelo original no son válidos para esta cuantización.
- Los archivos safetensors se abren con cualquier lector, pero transformers y vLLM no pueden cargar este layout como modelo.
- La conversión de BF16 a FP16 hace que los valores muy pequeños pierdan bits.
- La licencia Apache-2.0 se hereda de Qwen/Qwen3-4B; el repositorio no contiene archivo de licencia propio y la línea de copyright es de Alibaba Cloud.
- Tensorwire realizó los cambios y Zual no los ha revisado.
- No hay información sobre sesgos, alucinación ni idiomas soportados.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/MPropositioneur-V2-large-int5k32
- Modelo base: https://huggingface.co/Zual/MPropositioneur-V2-large
- Licencia del modelo base: https://huggingface.co/Zual/MPropositioneur-V2-large/blob/810853a927099b4cea1cd8295bfa48924745f859/README.md
- Modelo origen de la familia: https://huggingface.co/Qwen/Qwen3-4B

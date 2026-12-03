# Xylolabs/gemma-4-E4B-it-MLX-4bit

## Resumen

Gemma 4 E4B IT MLX 4-bit es una cuantización de 4 bits del modelo instructivo multimodal google/gemma-4-E4B-it, publicada por Xylolabs y empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo base es un transformer de la familia Gemma 4 con capacidad de entrada de imagen y texto (pipeline image-text-to-text) y un total de 7.463.013.418 parámetros almacenados en safetensors, que ocupa 5,3 GB en el repositorio.

La relevancia de esta ficha reside en que no se trata de una cuantización uniforme: Xylolabs aplica una asignación de precisión mixta por capas (4 bits en embeddings por capa y proyecciones gate/up del MLP, 6 bits en down_proj, 8 bits en embeddings de token, proyecciones por capa y proyecciones de atención), optimizada con OBS de Hessiano completo en dos pasadas y reajuste de escalas y sesgos. El resultado es un checkpoint de 5,28 GB que conserva una concordancia top-1 del 92,06% en WikiText-2 y del 94,96% en datos de chat frente al modelo en bfloat16.

Está pensado para desarrolladores que quieran ejecutar un modelo multimodal de ~7,5 mil millones de parámetros en Macs con memoria unificada, usando mlx-lm como runtime. La licencia declarada es Apache 2.0, la misma que la del modelo base, con los cambios documentados en el fichero NOTICE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), multimodal image-text-to-text |
| Parametros totales | 7.463.013.418 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (grupo 64) en embed_tokens_per_layer; 4-bit affine (grupo 32) en gate_proj y up_proj del MLP; 6-bit affine (grupo 64) en down_proj del MLP; 8-bit affine (grupo 64) en embeddings de token, proyecciones por capa y proyecciones de atencion; escalas y normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (misma que google/gemma-4-E4B-it; cambios en NOTICE) |
| Formato de pesos | safetensors (MLX), repositorio de 5,3 GB; checkpoint cuantizado de 5,28 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del modelo google/gemma-4-E4B-it, que emplea una arquitectura transformer con torre de visión para entrada de imagen y texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo base en la información proporcionada.

La innovación técnica de esta publicación está en el esquema de cuantización: una asignación de precisión mixta denominada internamente g4_sota4, con precisión variable según el tipo de tensor, optimizada mediante OBS (Optimal Brain Surgeon) con Hessiano completo en dos pasadas y reajuste posterior de escalas y sesgos. Las capas transformer de 4 y 6 bits se optimizan con este procedimiento, mientras que los tensores más sensibles (embeddings, proyecciones de atención y proyecciones por capa) se mantienen en 8 bits para limitar la degradación. El autor publica métricas de divergencia KL y concordancia top-1 frente al modelo BF16 de referencia (commit 4ecc2ba6).

## Capacidades

- Generación de texto conversacional en modo instructivo (sufijo -it del modelo base).
- Entrada multimodal de imagen y texto, según el pipeline image-text-to-text declarado.
- Ejecución local en Apple Silicon mediante la librería MLX y mlx-lm.
- Modo chat interactivo a través de mlx_lm.chat y generación por línea de comandos con mlx_lm.generate.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede desplegarse con mlx_lm.chat sobre memoria unificada de Apple Silicon, sin necesidad de GPU dedicada, lo que permite prototipar asistentes con datos que no salen del equipo.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede emplearse para extraer información de capturas, formularios escaneados o gráficos combinándolos con instrucciones textuales.
- Evaluación de cuantizaciones en pipelines de investigación: las métricas de KL y top-1 publicadas frente a BF16 permiten usar este checkpoint como referencia para estudiar el impacto de la precisión mixta en tareas de generación.
- Desarrollo y pruebas en portátiles Mac: con 5,28 GB de pesos, cabe en equipos con 16 GB de memoria unificada, lo que facilita iterar en local antes de escalar a entornos con GPU.
- Generación de texto asistida en herramientas de escritorio: la integración con mlx-lm permite incorporar el modelo a aplicaciones macOS mediante scripts de generación por lotes.
- Baseline para comparativas de cuantización: sirve como punto de comparación reproducible (mismo commit del modelo base) en estudios sobre técnicas OBS y precisión mixta.

## Benchmarks y rendimiento

Métricas publicadas por el autor frente al modelo BF16 google/gemma-4-E4B-it@4ecc2ba6. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 7,93 GB | 0,006640 | 96,75% | 0,002836 | 98,28% | 0,004860 | 97,49% |
| MLX 4-bit | 5,28 GB | 0,037543 | 92,06% | 0,021029 | 94,96% | 0,031886 | 93,65% |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 5,28 GB de pesos en 4 bits; el runtime MLX añade overhead de activaciones y caché KV, por lo que se recomienda al menos 8-12 GB de memoria unificada disponible.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; no está pensado para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más de memoria unificada; en configuraciones de 8 GB el margen es muy ajustado.
- Opciones de despliegue: mlx-lm (mlx_lm.generate, mlx_lm.chat); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI al ser un checkpoint MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-MLX-4bit | 7,46 B | no disponible | MLX safetensors, 4/6/8-bit mixto | apache-2.0 | Hugging Face, 35 descargas |
| Xylolabs/gemma-4-E4B-it-MLX-8bit | no disponible | no disponible | MLX safetensors, 8-bit | apache-2.0 | Hugging Face (repo del mismo autor) |
| google/gemma-4-E4B-it | no disponible | no disponible | safetensors BF16 | misma que el base (ver NOTICE) | Hugging Face (modelo base) |

No se dispone de datos de rendimiento en tareas comparables para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: la concordancia top-1 cae al 92,06% en WikiText-2 y al 94,96% en chat frente al BF16, con divergencia KL de 0,037543 y 0,021029 respectivamente.
- El checkpoint solo es ejecutable con MLX en hardware Apple; no es portable a otros runtimes sin conversión.
- No se especifican idiomas soportados ni longitud de contexto en la información disponible, lo que impide garantizar comportamiento multilingüe o conversaciones de contexto largo.
- No hay datos publicados sobre sesgos, tasas de alucinación o robustez en producción para esta cuantización concreta.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor remite al fichero NOTICE para los cambios; conviene revisarlo antes de uso comercial.
- El número de descargas (35) y de likes (0) es bajo, por lo que la validación comunitaria del checkpoint es limitada.
- El repositorio no incluye información sobre tool calling ni agentes; no debe asumirse su disponibilidad sin verificación empírica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Cuantización MLX 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de métricas de precisión: accuracy-by-size.csv (en el repositorio del modelo)

# zahari00/cohere-transcribe-2-0.5b-mlx-4bit

## Resumen

Cohere Transcribe 2 (MLX, 4 bits) es una conversión al framework MLX de Apple del modelo de reconocimiento automático de voz Cohere Transcribe 2, en su variante de aproximadamente 0,5 mil millones de parámetros. Lo publica el usuario zahari00 como un derivado cuantizado a 4 bits con cuantización afín de MLX y tamaño de grupo 64, pensado para ejecutarse de forma eficiente en hardware Apple Silicon. El modelo resuelve la tarea de transcripción de audio a texto (ASR) y se distribuye bajo licencia Apache-2.0.

La relevancia de esta ficha es doble: por un lado, ofrece una alternativa ligera y cuantizada para transcripción en local sobre Mac; por otro, es un ejemplo de conversión de pesos a un layout específico (pensado para un port en Swift, `coscribe-mlx-1`) que no sigue el layout estándar de `mlx-audio`, lo que condiciona su integración. El repositorio ocupa 0,3 GB y el fichero de pesos `model.safetensors` pesa unos 281 MB, coherente con una cuantización a 4 bits de un modelo de ~456 millones de parámetros.

Conviene señalar que la model card del autor deja el campo `base_model` sin resolver (literal `UPSTREAM-REPO-TO-FILL-ON-7-DEC`), por lo que no se puede confirmar con certeza la identidad exacta del modelo original ni su revisión. Toda la información sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo original no está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico de voz; familia Cohere ASR v2 segun el tag `cohere_asr_v2`) |
| Parametros totales | 455.985.527 (~456 M) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64; capa de frontera de palabra en float32; resto de pesos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `config.json`, `tokenizer.json`, `processor_config.json`, `generation_config.json` y `manifest.json` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo original (tipo de encoder/decoder, atencion, etc.) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta la model card es el proceso de conversion: se aplica cuantizacion afin de MLX a 4 bits con tamano de grupo 64 sobre cada capa Linear y sobre el embedding de tokens enlazado (tied token embedding), mientras que la cabeza de frontera de palabra (word boundary head) se mantiene en float32 y el resto de pesos en bf16.

Una particularidad tecnica relevante es el layout de los tensores: los nombres y las disposiciones de convolucion estan adaptados al port en Swift `coscribe-mlx-1`, y se advierte explicitamente de que no es el layout de `mlx-audio`. Esto implica que el modelo no se puede cargar directamente con las herramientas estandar de `mlx-audio` sin una adaptacion previa. El repositorio incluye un `manifest.json` con digests SHA-256 por tensor que permiten verificar la integridad de los pesos.

## Capacidades

- Reconocimiento automatico de voz (speech-to-text) como tarea principal, segun el `pipeline_tag` `automatic-speech-recognition`.
- Salida con informacion de fronteras de palabra, dado que el modelo incorpora una cabeza especifica (word boundary head) mantenida en float32.
- Ejecucion en hardware Apple Silicon mediante MLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes, razonamiento multi-paso, vision o audio de entrada adicional: no disponibles o no aplicables segun la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Transcripcion de reuniones en local sobre Mac: el modelo, al estar cuantizado a 4 bits y ocupar unos 281 MB de pesos, permite transcribir audio sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de video en flujos de edicion en macOS: la salida con fronteras de palabra facilita la alineacion temporal de subtitulos, y el tamano reducido permite ejecutarlo junto a herramientas de edicion en la misma maquina.
- Prototipado rapido de aplicaciones de voz en Swift: al estar adaptado al layout de `coscribe-mlx-1`, encaja en proyectos que ya usan ese port en Swift en lugar de `mlx-audio`.
- Dictado por voz en aplicaciones de escritorio: la baja huella de memoria permite mantener el modelo cargado de forma permanente en un Mac con Apple Silicon.
- Preprocesado de audio para pipelines de NLP: transcribir lotes de audio antes de pasarlos a modelos de lenguaje o de analisis de texto.
- Investigacion y evaluacion de ASR cuantizado: sirve como punto de comparacion entre precision bf16 y 4 bits en tareas de transcripcion, aunque no se publican metricas al respecto.
- Verificacion de integridad de pesos: el `manifest.json` con digests por tensor permite auditar que la conversion se ha realizado correctamente en entornos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 0,3 GB para los pesos cuantizados a 4 bits (fichero `model.safetensors` de 281 MB), mas el overhead del runtime MLX y del procesador de audio.
- GPU recomendadas: hardware Apple Silicon (serie M1, M2, M3, M4 y superiores) con memoria unificada suficiente; no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no aplica a GPU de consumo x86.
- Opciones de despliegue: MLX y el port en Swift `coscribe-mlx-1`; no es compatible directamente con `mlx-audio`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria, ya que no se detallan el modelo base exacto ni sus metricas. A modo orientativo:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2 MLX 4-bit (este) | ~456 M | no disponible | Apache-2.0 | safetensors (MLX) | Solo Apple Silicon; layout `coscribe-mlx-1` |
| Whisper (variantes pequenas) | ~39 M - 244 M | no disponible | MIT | safetensors, GGUF | Ecosistema amplio, multiplataforma |
| Alternativas ASR de ~0,5 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

La comparativa con Whisper se incluye solo como referencia de categoria; no se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- El campo `base_model` de la model card esta sin resolver (`UPSTREAM-REPO-TO-FILL-ON-7-DEC`), por lo que no se puede verificar la procedencia exacta ni la revision del modelo original.
- El layout de tensores esta adaptado a `coscribe-mlx-1` y no es compatible con `mlx-audio`; la integracion requiere usar ese port en Swift o reescribir la carga.
- Solo funciona en hardware Apple Silicon; no hay soporte para CUDA ni para despliegue en servidores x86 convencionales.
- La cuantizacion a 4 bits puede degradar la precision de transcripcion respecto al modelo original en bf16; no se publican metricas que cuantifiquen esa perdida.
- No se dispone de informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni robustez ante ruido o acentos.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` y la atribucion correspondiente.
- El modelo tiene un numero muy bajo de descargas (3) y ningun like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zahari00/cohere-transcribe-2-0.5b-mlx-4bit
- Modelo base: no disponible (el campo `base_model` aparece sin resolver en la model card)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.

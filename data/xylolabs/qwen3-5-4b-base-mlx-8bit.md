# Xylolabs/Qwen3.5-4B-Base-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-4B-Base-MLX-8bit es una cuantizacion en 8 bits del modelo base Qwen/Qwen3.5-4B-Base, empaquetada en el formato de pesos MLX para su ejecucion en Apple Silicon. El autor, Xylolabs, redistribuye los pesos del modelo de Qwen bajo la misma licencia Apache-2.0, con la cuantizacion como unica modificacion respecto al modelo original. El repositorio pesa 4,6 GB y declara el pipeline image-text-to-text heredado de la arquitectura multimodal del modelo base.

La relevancia de esta ficha radica en dos aspectos: por un lado, ofrece un punto de entrada ligero y de alta fidelidad para probar el modelo Qwen3.5-4B en equipos Apple si necesidad de infraestructura de GPU dedicada; por otro, incluye un drafter MTP (modelo predictivo multi-token) de 140 MB para decodificacion especulativa en oMLX >= 0.8.6rc1, lo que reduce la latencia de generacion. La cuantizacion 8-bit mantiene una divergencia KL de 0,000775 frente al BF16 de referencia en WikiText-2 y un top-1 del 97,77%, cifras notablemente mejores que la variante 4-bit del mismo autor.

Al tratarse de un modelo base (sin fine-tuning de instrucciones ni RLHF), no esta disenado para conversacion directa, sino como punto de partida para ajuste fino o para pipelines de generacion de texto controlada. Su contexto declarado por el autor es de 32K tokens en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5, no disponible el detalle completo) |
| Parametros totales | no disponible (el repositorio no verifica el recuento de parametros; el nombre indica 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun el autor en la tabla de hardware) |
| Tipos de cuantizacion | 8-bit (MLX), con drafter MTP de 140 MB para decodificacion especulativa |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), mas model-mtp.safetensors para el drafter |

| Metadato adicional | Valor |
|---|---|
| ID en Hugging Face | Xylolabs/Qwen3.5-4B-Base-MLX-8bit |
| Modelo base | Qwen/Qwen3.5-4B-Base |
| Biblioteca | mlx (mlx-lm) |
| Tamano del repositorio | 4,6 GB |
| Pipeline declarado | image-text-to-text |
| Descargas | 293 |
| Likes | 0 |
| Fecha de creacion | 2026-12-01 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B-Base de Qwen, del que no se detalla en la informacion disponible el numero exacto de capas, dimensiones ni composicion del dataset de entrenamiento. La model card solo indica que se trata de un modelo base (etiqueta base-model) orientado a generacion de texto y multimodal por su pipeline image-text-to-text. La cuantizacion aplicada por Xylolabs reduce los pesos a 8 bits en formato MLX, con un tamano de 4,61 GB, lo que implica aproximadamente 4 bytes por parametro efectivo tras el empaquetado.

La innovacion tecnica principal anadida por Xylolabs es el drafter MTP de decodificacion especulativa, publicado el 2026-12-20 con 29 tensores `language_model.mtp.*` extraidos de la revision `1001bb4d82`. Este componente permite acelerar la generacion en oMLX activando `mtp_enabled = true`, al predecir varios tokens por paso de verificacion. No hay informacion disponible sobre si el modelo base empleo RLHF, DPO u otro tipo de ajuste por preferencias; siendo un modelo base, lo esperable es que no los incluya.

## Capacidades

- Generacion de texto autoregresiva en todos los idiomas que soporte el modelo base (los idiomas concretos no se listan en la informacion disponible).
- Capacidad multimodal image-text-to-text, segun el pipeline declarado.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm.
- Decodificacion especulativa mediante el drafter MTP integrado en oMLX >= 0.8.6rc1.
- Al ser un modelo base, no esta alineado con instrucciones ni con dialogos multi-turno; requiere prompting estructurado o ajuste fino.
- No se confirma soporte de tool calling, function calling, agentes ni modos de razonamiento extendido (etiquetas think).

## Casos de uso

- Generacion de texto supervisada en macOS: el modelo se ejecuta con `mlx_lm.generate` directamente sobre Apple Silicon, lo que permite generar prompts de continuacion, resumenes o texto controlado sin GPU dedicada.
- Servir modelos en oMLX con baja latencia: al activar `mtp_enabled = true`, el drafter MTP reduce el coste por token en despliegues de inferencia local, adecuado para aplicaciones interactivas en equipos de escritorio.
- Punto de partida para ajuste fino: al ser un modelo base de 4B con licencia Apache-2.0, es una base economica para fine-tuning LoRA o full de tareas especificas (clasificacion, extraccion, generacion de codigo) en entornos academicos o de prototipado.
- Experimentacion multimodal: el pipeline image-text-to-text sugiere que la arquitectura base soporta entrada de imagen; sirve para prototipar pipelines de captioning o VQA en local antes de escalar a modelos mayores.
- Evaluacion de cuantizaciones: el autor publica metricas KL y top-1 frente al BF16, lo que hace de esta ficha una referencia practica para comparar el impacto de 8-bit frente a 4-bit en tareas reales.
- Investigacion de decodificacion especulativa: el drafter MTP y sus configuraciones permiten estudiar el rendimiento de tecnicas especulativas en modelos de 4B con MLX.
- Generacion offline en dispositivos con memoria unificada: el requisito de 4,6 GB de pesos permite ejecutar el modelo en equipos Apple con 16 GB o mas, ideal para entornos sin conectividad.

## Benchmarks y rendimiento

Datos publicados por el autor frente a la referencia BF16 del modelo base:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,61 GB | 0,000775 | 97,77% | 0,000784 | 98,19% |
| Xylolabs MLX 4-bit | 2,507680224 GB | 0,029900 | 90,35% | 0,033316 | 90,46% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio para el resto de comparativas.

## Requisitos de hardware

- Memoria requerida: 4,6 GB para los pesos 8-bit, mas overhead de ejecucion y cache KV; el autor tabula 128 GB, 256 GB y 512 GB de memoria unificada para Apple Silicon en su tabla de "which file for your hardware", pero esas cifras corresponden al contexto de 32K y no representan el minimo real.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; el modelo no esta pensado para CUDA.
- Cabe en consumer GPU: no aplica en el sentido tradicional; en Apple Silicon cabe en equipos con 16 GB de memoria unificada o superior, segun el tamano del repo y el contexto. El autor no declara un minimo explicito.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`) y oMLX >= 0.8.6rc1 con sertidor `omlx serve`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el drafter MTP esta pensado para mejorar el throughput en oMLX.
- Configuracion de contexto: el autor tabula 32K para todos los niveles de memoria Apple Silicon, sin distinguir configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4B (no verificado) | 32K | 8-bit MLX | Apache-2.0 | Hugging Face, mlx-lm |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4B (no verificado) | no disponible | 4-bit MLX | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar comparables con estos modelos en la informacion proporcionada; la unica comparativa disponible es la tabla de KL y top-1 frente a BF16 y 4-bit.

## Limitaciones y advertencias

- Es un modelo base: no esta alineado por instrucciones, por lo que puede producir continuaciones no deseadas si se usa como asistente conversacional directo.
- Riesgo de alucinacion estandar en modelos base sin RLHF; conviene restringir su uso a tareas supervisadas o con prompts muy especificos.
- Los idiomas soportados no estan documentados en la informacion disponible; no se puede garantizar cobertura multilingue.
- La cuantizacion 8-bit introduce una divergencia KL de 0,000775 frente a BF16; es baja pero no nula, y el impacto en tareas de razonamiento o codigo no se ha medido.
- Licencia Apache-2.0: permite uso comercial, pero conserva las obligaciones de atribucion y reproduccion del NOTICE. Las modificaciones de Xylolabs se detallan en `NOTICE`.
- El recuento de parametros no esta verificado; el "4B" del nombre debe considerarse nominal hasta confirmacion.
- La ejecucion depende de MLX y Apple Silicon; no hay version GGUF ni CUDA publicada por el autor en esta ficha, lo que limita el despliegue en Linux con GPUs NVIDIA.
- El drafter MTP solo se soporta en oMLX >= 0.8.6rc1; en versiones anteriores no aporta aceleracion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio tensix-bfp-gptq (carga de assets): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
- Archivos de referencia del repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `accuracy-kl-dark.png`, `accuracy-top1-dark.png`, `NOTICE`

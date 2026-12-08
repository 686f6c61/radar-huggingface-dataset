# shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B MLX 4-bit es una redistribucion no oficial del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el desarrollador independiente Jeremy "ShoeMoney" Schoemaker. Se trata de una version editada mediante ablacion direccional con la herramienta Heretic, que elimina el circuito de rechazo (refusal) del modelo base y lo convierte en un modelo "uncensored" orientado a contenido sin restricciones, incluido material NSFW. La edicion se aplica directamente sobre los pesos, sin trucos de prompting, y se distribuye en formato MLX cuantizado a 4 bits para inferencia en Apple Silicon.

El modelo conserva la arquitectura del Qwen4-35B-A3B original: un transformer Mixture-of-Experts (MoE) con aproximadamente 35.000 millones de parametros en el backbone del lenguaje y unos 3.000 millones activos por token, 256 expertos enrutados en cada una de las 40 capas, ademas de una tabla n-grama de unos 20.000 millones de parametros y una cabeza nativa de prediccion multi-token (MTP). El repositorio declara 56.823.261.843 parametros totales en los safetensors, cifra que incluye la tabla n-grama y la cabeza MTP.

La relevancia de esta ficha es doble: por un lado documenta un caso de uso de edicion de pesos sobre un MoE de gran tamano con cuantizacion MLX de 4 bits; por otro, advierte de que se trata de un modelo sin salvaguardas, con implicaciones legales y eticas importantes para cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 256 expertos enrutados por capa, 40 capas, tabla n-grama y cabeza MTP |
| Parametros totales | 56.823.261.843 (safetensors, incluye backbone, tabla n-grama y MTP) |
| Parametros activos | Aproximadamente 3.000 millones por token (backbone de unos 35.000 millones) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit (oQ4e, imatrix-calibrated, aprox. 4,96 bpw); existen variantes 3-bit, 6-bit, 8-bit y 4-bit con tabla n-grama a 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (4-bit); tambien GGUF y BF16 en repos separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados en cada una de sus 40 capas y unos 35.000 millones de parametros en el backbone del lenguaje, de los cuales aproximadamente 3.000 millones se activan por token. Incorpora ademas una tabla n-grama de unos 20.000 millones de parametros y una cabeza nativa de prediccion multi-token (MTP), que actua como mecanismo de decodificacion especulativa integrada. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La modificacion principal es una ablacion direccional aplicada con la herramienta Heretic (fork propio del autor para soportar MoE de Qwen4). El proceso identifica la direccion interna que gobierna el rechazo y la elimina de cada capa directamente en los pesos, ajustando despues para preservar el resto de capacidades. La cuantizacion es oMLX v0.8.5 oQ4e, calibrada con imatrix y con la cabeza MTP retenida. El autor declara que el proceso es reproducible y publica hashes SHA-256 para verificacion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4 (no verificados en esta edicion).
- Prediccion multi-token nativa (MTP) para decodificacion especulativa y mayor throughput.
- Tabla n-grama de gran tamano integrada en los pesos.
- Ausencia total de rechazo reflexivo: responde a practicamente cualquier peticion, incluido contenido NSFW.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre edicion de pesos y ablacion direccional: permite estudiar como la eliminacion de una direccion concreta afecta al comportamiento de un MoE de gran tamano, comparando con el modelo base sin editar.
- Generacion creativa de ficcion para adultos: el modelo esta disenado para producir narrativa sin restricciones de contenido, adecuado para autores que necesitan explorar tematicas que los modelos alineados rechazan.
- Desarrollo de personajes conversacionales sin filtros: util para prototipos de chatbots de rol o entretenimiento en entornos controlados y con usuarios adultos.
- Pruebas de robustez y evaluacion de seguridad: sirve como referencia "sin salvaguardas" para medir la eficacia de clasificadores de contenido o sistemas de moderacion.
- Inferencia local en Apple Silicon: el formato MLX 4-bit permite ejecutar un MoE de gran tamano en equipos Mac con memoria unificada, sin depender de GPUs dedicadas.
- Benchmarking de cuantizacion MLX: comparar la variante 4-bit con las versiones 3-bit, 6-bit y 8-bit del mismo autor para evaluar el impacto de la cuantizacion en calidad y velocidad.
- Estudio de decodificacion especulativa con MTP: la cabeza multi-token retenida permite medir ganancias de throughput en hardware Apple frente a decodificacion autoregresiva clasica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona recuentos de rechazo y una puntuacion KL como metricas del proceso de ablacion, pero no incluye valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 120,9 GB, aunque la variante 4-bit en MLX esta pensada para caber en memoria unificada de Mac con 64 GB o mas; el tamano exacto en memoria depende de la carga de la tabla n-grama.
- GPU recomendadas: el formato MLX esta optimizado para Apple Silicon (series M1, M2, M3 y M4, especialmente Max y Ultra). Para GPUs NVIDIA se recomienda usar la variante GGUF o BF16 en repos separados.
- Cabe en GPU consumer: en Apple Silicon si, en configuraciones con memoria unificada suficiente (64 GB o mas recomendable). En GPUs consumer NVIDIA, solo mediante la variante GGUF cuantizada.
- Opciones de despliegue: MLX (libreria oficial de Apple) para este repo; llama.cpp u Ollama para la variante GGUF; vLLM o TGI no estan soportados de forma nativa para MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B MLX 4-bit (este) | 56,8B totales / ~3B activos | No disponible | Apache 2.0 | MLX safetensors | Editado con Heretic, sin rechazo, NSFW |
| Qwen/Qwen4-35B-A3B (base) | ~35B backbone / ~3B activos | No disponible | Apache 2.0 | Safetensors | Modelo original alineado, con rechazo |
| Variantes MLX 3-bit, 6-bit y 8-bit del mismo autor | Mismo backbone | No disponible | Apache 2.0 | MLX safetensors | Mismo proceso de ablacion, distinta cuantizacion |
| Variante GGUF del mismo autor | Mismo backbone | No disponible | Apache 2.0 | GGUF | Para llama.cpp y Ollama |

## Limitaciones y advertencias

- Modelo sin salvaguardas: la ablacion elimina el rechazo, por lo que puede generar contenido danino, ilegal o gravemente ofensivo sin filtro alguno.
- Contenido NSFW: el modelo esta etiquetado como "not-for-all-audiences" y no es apto para menores ni para entornos sin moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad tras la edicion; la ablacion puede degradar capacidades de razonamiento o factualidad del modelo base.
- Sesgos: no se documentan evaluaciones de sesgo; los sesgos del modelo base pueden persistir o amplificarse.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del contenido generado recae en el desplegador.
- Verificacion de integridad: el autor recomienda comprobar los hashes SHA-256 antes de ejecutar copias que no procedan de la pagina oficial.
- Limitaciones de contexto e idioma: no documentadas en la informacion disponible.
- Formato MLX: no es portable a GPUs NVIDIA sin conversion; requiere Apple Silicon o el uso de las variantes GGUF/BF16.
- Modelo no oficial: no esta respaldado por Alibaba Qwen; el soporte y las actualizaciones dependen de un unico autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 3-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw
- Variante MLX 6-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-6bit-uncensored-nsfw
- Variante MLX 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw
- Variante MLX 4-bit con tabla n-grama 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw
- Variante GGUF: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Variante BF16: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-bf16-uncensored-nsfw
- Fork de Heretic para Qwen4 MoE: https://github.com/shoemoney/heretic/tree/feat/qwen4-moe-official
- Heretic original: https://github.com/p-e-w/heretic
- Web del autor: https://shoemoney.com
- GitHub del autor: https://github.com/shoemoney
- Perfil de X: https://x.com/shoemoney

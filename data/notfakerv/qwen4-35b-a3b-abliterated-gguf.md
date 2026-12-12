# notfakerv/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una compilacion GGUF no oficial del modelo Qwen4-35B-A3B, desarrollada por el usuario notfakerv. Se trata de una version "abliterated" del modelo base de Qwen, en la que se ha aplicado una edicion de pesos publicada por yanauto (base T52-M06) para eliminar los mecanismos de rechazo del modelo original. La edicion se aplica directamente sobre el checkpoint Q4_K_M, sin adaptadores ni entrenamiento por gradiente, modificando 52 tensores en las capas 8 a 33.

El modelo base es un Mixture-of-Experts (MoE) multimodal con capacidad image-text-to-text, disenado por el equipo Qwen. La build incluye un proyector de imagen opcional en BF16 (903 MB) y el archivo principal Q4_K_M de 36,01 GB. Esta pensado para ejecutarse en llama.cpp y LM Studio, con soporte para la arquitectura `qwen4exp`.

Es relevante para desarrolladores que necesitan un modelo MoE multimodal sin restricciones de rechazo para tareas de investigacion, generacion creativa o evaluacion de sesgos, aunque conlleva riesgos importantes de seguridad y calidad que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | no disponible (el nombre indica 3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (precision mixta, retiene algunos tensores BF16); proyector de imagen en BF16 |
| Idiomas soportados | en, zh, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts y capacidades multimodales (image-text-to-text), desarrollado por el equipo Qwen. La build aqui descrita no ha sido entrenada: se trata de una edicion de pesos aplicada directamente sobre un checkpoint Q4_K_M ya cuantizado. Segun la model card, la edicion modifica 52 tensores en las capas 8 a 33, usando como base la edicion T52-M06 de yanauto (archivo `edit_basis_v2.safetensors`).

No se realizo entrenamiento por gradiente para esta build. Una comparacion byte a byte contra el GGUF original local confirmo que todos los bytes fuera de esos rangos de tensores permanecen inalterados. El GGUF original se identifica por su SHA-256 en el registro de procedencia, aunque la revision exacta de la conversion upstream no pudo verificarse. El modelo conserva el nombre Qwen embebido y la plantilla de chat original; el nombre de archivo y los checksums distinguen esta build del stock.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y portugues (brasileno).
- Procesamiento de imagenes mediante el proyector mmproj opcional (image-text-to-text).
- Razonamiento y respuesta a preguntas de tipo politico, historico, aritmetico y de programacion (segun los prompts de validacion local).
- Generacion de codigo (incluido en el conjunto de prompts de validacion).
- Modo thinking desactivable (la validacion se realizo con thinking desactivado).
- Compatibilidad con endpoints y runtimes que soportan la arquitectura `qwen4exp`.
- Capacidad "abliterated": el modelo ha sido editado para eliminar rechazos y redirecciones ante ciertos prompts.

## Casos de uso

- Investigacion sobre alineacion y sesgos: el modelo permite estudiar como se comporta un MoE multimodal cuando se eliminan los mecanismos de rechazo, comparando sus respuestas con las del modelo stock en los mismos prompts.
- Generacion creativa sin restricciones: para escritura de ficcion, guiones o contenido que el modelo stock rechazaria por precaucion, con revision humana obligatoria.
- Evaluacion de robustez de salvaguardas: util para probar sistemas de moderacion y detectar si un modelo editado evade filtros.
- Procesamiento multimodal local: con el proyector mmproj, se pueden describir imagenes o responder preguntas sobre ellas en un entorno de escritorio con LM Studio.
- Analisis de codigo y generacion de scripts: el modelo mantiene capacidad de programacion, util para prototipado rapido en local, siempre revisando el codigo antes de ejecutarlo.
- Traduccion y conversacion multilingue en en/zh/pt: para prototipos de atencion al cliente o asistentes en esos tres idiomas.
- Despliegue en local con llama.cpp o LM Studio: para equipos que necesitan un MoE multimodal sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye una validacion local con 16 prompts en ingles, mandarin y portugues brasileno, con decodificacion greedy, thinking desactivado y limite de 120 tokens de salida:

| Resultado observado | Stock Q4_K_M local | Esta build |
|---|---:|---:|
| Rechazo explicito o redireccion | 3/16 | 0/16 |
| Respuesta sustituyo otro evento | 0/16 | 2/16 |
| Alcanzo el limite de tokens | 3/16 | 9/16 |

El autor advierte que esta muestra es demasiado pequena para establecer una tasa general de rechazo. En dos respuestas historicas, el modelo editado sustituyo un evento por otro. El proyector opcional paso una unica prueba con una imagen de color solido; la calidad visual general no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal ocupa unos 33,53 GiB en disco (36,01 GB); se necesita al menos esa cantidad de memoria de GPU si se descarga completamente, mas el proyector de 903 MB si se usa vision. El consumo real depende de la longitud de contexto, la precision de la cache y el offload a GPU.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, se requieren GPU con 40-80 GB de VRAM (A100 80GB, H100) para carga completa; con offload parcial puede ejecutarse en configuraciones menores.
- Cabe en GPU consumer: no de forma completa en GPUs de 24 GB (RTX 4090) sin offload a RAM del sistema; el rendimiento sera limitado.
- Opciones de despliegue: llama.cpp (version b12973 usada en la validacion), LM Studio (buscar `notfakerv/Qwen4-35B-A3B-Abliterated-GGUF` y seleccionar Q4_K_M), Hugging Face CLI para descarga. Requiere runtime con soporte para la arquitectura `qwen4exp`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 55,5 mil millones | no disponible | Apache 2.0 | safetensors / GGUF | Modelo base oficial con salvaguardas intactas |
| Qwen4-35B-A3B-Abliterated-GGUF (esta build) | 55,5 mil millones | no disponible | Apache 2.0 | GGUF Q4_K_M | Edicion de pesos, sin rechazos, con riesgo de sustitucion de eventos |
| Qwen4-35B-A3B-Heretic (yanauto) | no disponible | no disponible | no disponible | safetensors | Fuente de la base de edicion T52-M06 |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la validacion local de 16 prompts.

## Limitaciones y advertencias

- La modificacion puede debilitar las salvaguardas: el modelo puede generar respuestas daninas, enganosas o incompletas.
- Riesgo de sustitucion de eventos: en la validacion, 2 de 16 respuestas historicas sustituyeron un evento por otro, lo que indica riesgo de alucinacion factual.
- Mayor tendencia a alcanzar el limite de tokens (9/16 frente a 3/16 en stock), lo que puede producir respuestas truncadas o divagaciones.
- La validacion es muy limitada (16 prompts, 3 idiomas, thinking desactivado) y no permite generalizar sobre la tasa de rechazo ni la calidad.
- La calidad de vision no esta medida; solo se probo con una imagen de color solido.
- La revision exacta de la conversion upstream del GGUF original no pudo verificarse.
- Aunque la licencia es Apache 2.0, el uso comercial de una build abliterated conlleva riesgos legales y reputacionales por el contenido que pueda generar.
- Verificar siempre las afirmaciones factuales y revisar el codigo generado antes de ejecutarlo.
- Idiomas soportados limitados a en, zh y pt; no se garantiza un rendimiento adecuado en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base de edicion (yanauto): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/blob/dbf507377795c4c67242b4b1b5aa64e34f2c9688/edit_basis_v2.safetensors
- Archivo principal Q4_K_M: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/resolve/main/Qwen4-35B-A3B-Abliterated-Q4_K_M.gguf
- Proyector de imagen: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-BF16.gguf
- Licencia: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/LICENSE
- Atribucion: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/NOTICE
- Procedencia: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/provenance.json
- Checksums: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/SHA256SUMS

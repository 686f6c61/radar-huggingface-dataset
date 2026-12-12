# NeuralDreamer/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es un espejo (mirror) de las cuantizaciones GGUF publicadas originalmente por AtomicChat para el modelo Qwen4-35B-A3B de Alibaba Qwen, con los pesos modificados para reducir los rechazos de generacion. El repositorio, mantenido por NeuralDreamer, redistribuye dos cuantizaciones de un solo archivo (IQ2_XXS e IQ4_XS) junto con el proyector de vision en BF16, permitiendo ejecutar el modelo en local mediante llama.cpp con soporte multimodal (texto e imagen).

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 56.376.690.560 parametros totales en safetensors y 35.000 millones de parametros activos por token, segun la nomenclatura A3B. La pipeline declarada es image-text-to-text, lo que indica capacidad de entrada de imagen ademas de texto. El repositorio ocupa 59,5 GB y esta publicado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo MoE multimodal de gran tamano en hardware de consumo mediante cuantizacion agresiva (2 y 4 bits), a costa de renunciar a las garantias de seguridad del modelo original. No se dispone de datos de benchmarks ni de evaluacion independiente del rendimiento de estas cuantizaciones concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), arquitectura GGUF `qwen4exp` |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 35.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan `-c 4096`) |
| Tipos de cuantizacion | IQ2_XXS (clase 2 bits) e IQ4_XS (clase 4 bits), mas proyector de vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 56.376 millones de parametros totales y aproximadamente 35.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La arquitectura GGUF declarada es `qwen4exp`, y la pipeline image-text-to-text confirma la presencia de un proyector de vision que permite entrada de imagen ademas de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La modificacion de AtomicChat consiste en un ajuste de los pesos orientado a reducir los rechazos del modelo; no se documenta la metodologia exacta de dicho ajuste. Las cuantizaciones IQ2_XXS e IQ4_XS se generaron presumiblemente con imatrix (la etiqueta `imatrix` aparece en los tags del repositorio), lo que mejora la fidelidad de la cuantizacion respecto a metodos sin calibracion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en formato chat (soporte de plantilla Jinja con `--jinja`).
- Entrada multimodal de imagen: el proyector BF16 `mmproj-Qwen4-35B-A3B-BF16.gguf` habilita el procesamiento de imagenes junto con texto.
- Capacidad de mezcla de expertos con activacion parcial por token, lo que reduce el coste de inferencia.
- Ejecucion local en CPU/GPU mediante llama.cpp con la arquitectura `qwen4exp`.
- Reduccion de rechazos (uncensored): el modelo responde a peticiones que el modelo base podria rechazar.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue local de un MoE multimodal en hardware de consumo: la cuantizacion IQ2_XXS permite cargar un modelo de 56.000 millones de parametros totales en equipos con memoria limitada, usando llama.cpp como servidor local.
- Asistencia conversacional sin filtros de contenido: util para investigacion sobre comportamiento de modelos y evaluacion de sesgos, donde se necesita observar respuestas sin rechazos.
- Procesamiento de documentos con imagenes: el proyector BF16 permite pasar capturas, diagramas o fotos junto con texto para tareas de descripcion y extraccion de informacion.
- Prototipado rapido de aplicaciones de vision-lenguaje: el formato GGUF y llama-server facilitan levantar una API local en `127.0.0.1:8080` sin infraestructura de GPU dedicada.
- Experimentacion con cuantizacion extrema: comparar IQ2_XXS frente a IQ4_XS permite medir la perdida de fidelidad en un MoE multimodal de gran tamano.
- Investigacion sobre alineacion y seguridad: al ser una version uncensored, sirve para estudiar la eficacia de los mecanismos de rechazo y los riesgos de respuestas inseguras.
- Entornos con requisitos de privacidad: la inferencia totalmente local evita el envio de datos (incluidas imagenes) a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el rendimiento de estos archivos espejo y la calidad de imagen con los pesos modificados no han sido evaluados de forma independiente para esta release.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio completo ocupa 59,5 GB; IQ2_XXS ocupa menos que IQ4_XS, pero no se proporcionan tamanos exactos por archivo.
- El modelo base tiene 56.376 millones de parametros totales; en IQ4_XS el peso de los pesos ronda los 28-30 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible. Por tamano, se requeriria una GPU con 24 GB o mas para IQ4_XS, o bien descarga parcial a CPU/RAM.
- En consumer GPU: IQ2_XXS podria caber en GPUs de 24 GB (RTX 3090/4090) solo si el reparto de capas a CPU lo permite; no confirmado.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `--mmproj` para vision y `--jinja` para plantilla de chat. Requiere una build que soporte la arquitectura `qwen4exp` (referencia: commit `72a780e6`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 56,4 B totales / ~35 B activos | no disponible | Apache 2.0 | GGUF | Version uncensored, multimodal, cuantizada |
| Qwen4-35B-A3B (base) | 56,4 B totales / ~35 B activos | no disponible | Apache 2.0 | safetensors | Modelo original con alineacion de seguridad |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion |

## Limitaciones y advertencias

- Modelo uncensored: la modificacion de pesos reduce los rechazos, lo que incrementa el riesgo de respuestas inexactas, inseguras o daninas. No apto para produccion sin filtros externos.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad; la cuantizacion IQ2_XXS puede degradar aun mas la calidad.
- La calidad de imagen con los pesos modificados no ha sido evaluada de forma independiente.
- El rendimiento de estos archivos espejo no ha sido verificado por el autor del repositorio ni por terceros.
- Contexto: los ejemplos de la model card usan `-c 4096`; no se confirma la longitud de contexto nativa del modelo base.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad legal y etica del contenido generado.
- Requiere una build especifica de llama.cpp con soporte de la arquitectura `qwen4exp`; versiones antiguas no cargaran el modelo.
- El repositorio es un espejo de una release de AtomicChat; conviene verificar la integridad de los archivos frente al upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralDreamer/Qwen4-35B-A3B-Uncensored-GGUF
- Release upstream de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Lista de archivos upstream: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main
- Notas de runtime upstream: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF#run-with-ple-on-ssd
- Commit de llama.cpp con soporte `qwen4exp`: https://github.com/ggml-org/llama.cpp/commit/72a780e6a6b5e64aee96379f67765760003d7948
- Documentacion multimodal de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal.md
- Licencia: https://huggingface.co/NeuralDreamer/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/LICENSE

# pranil00/ONIX-Falcon3-7B-Instruct-GGUF

## Resumen

ONIX-Falcon3-7B-Instruct-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo tiiuae/Falcon3-7B-Instruct, publicada por el usuario pranil00 bajo la etiqueta de la comunidad ONIX. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos del Falcon3-7B-Instruct original a un formato optimizado para inferencia local con llama.cpp y Ollama. El resultado es un fichero de aproximadamente 4,26 GB que permite ejecutar un modelo de 7.455.550.464 parametros en hardware de consumo.

El modelo base, Falcon3-7B-Instruct, es un transformer decoder-only desarrollado por el Technology Innovation Institute (TII) de Abu Dhabi, disenado para generacion de texto conversacional e instrucciones. Esta cuantizacion preserva la licencia Apache 2.0 del original y mantiene la compatibilidad con endpoints, lo que facilita su despliegue tanto en entornos locales como en servicios gestionados.

La relevancia de esta publicacion radica en la accesibilidad: reduce los requisitos de VRAM de un modelo de 7B a un rango manejable en GPUs de consumo (8-12 GB) y en Apple Silicon, manteniendo una calidad de cuantizacion Q4_K_M que suele conservar la mayor parte del rendimiento del modelo original en tareas de generacion. Es una opcion practica para desarrolladores que quieren probar Falcon3-7B sin infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Falcon3-7B-Instruct) |
| Parametros totales | 7.455.550.464 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento. La arquitectura subyacente es la del modelo base tiiuae/Falcon3-7B-Instruct, un transformer decoder-only de 7.455.550.464 parametros. La conversion a GGUF se realizo con llama.cpp y, segun la model card, los pesos fueron verificados como conversion autentica de tensores, con la cuantizacion ejecutada en Apple Silicon con Metal. No se aportan detalles sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion Q4_K_M: un esquema de cuantizacion de 4 bits con escalas mixtas (K-quants) que mantiene las capas mas sensibles en mayor precision. El fichero resultante ocupa 4,26 GB, lo que reduce el peso del modelo original en safetensors (aproximadamente 15 GB en fp16) a menos de un tercio, facilitando su carga en memoria unificada de Apple Silicon y en GPUs con 8 GB o mas de VRAM.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo Instruct base.
- Seguimiento de instrucciones (instruction following) en formato chat.
- Razonamiento basico y respuesta a preguntas.
- Generacion de codigo y texto tecnico (capacidad del modelo base, no verificada en esta cuantizacion).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite servir el modelo mediante APIs compatibles con el formato de Hugging Face.
- Ejecucion local via Ollama y llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible; el modelo base es de texto.

## Casos de uso

- Prototipado local de asistentes conversacionales: el fichero Q4_K_M de 4,26 GB se carga en Ollama con un solo comando (`ollama run pranil00/ONIX-Falcon3-7B-Instruct-GGUF`), lo que permite iterar sobre prompts y flujos de chat sin coste de API ni infraestructura cloud.
- Desarrollo en portatiles con Apple Silicon: la model card indica que la cuantizacion se realizo en Metal, y el tamano del fichero encaja en la memoria unificada de equipos con 16 GB, permitiendo inferencia offline durante el desarrollo.
- Evaluacion comparativa de modelos: al ser una cuantizacion Q4_K_M, sirve para medir la degradacion de calidad respecto al modelo original en tareas concretas antes de decidir un despliegue en mayor precision.
- Generacion de texto en pipelines de CI/CD: mediante llama.cpp se puede invocar el modelo desde scripts para tareas de resumen, clasificacion o generacion de descripciones en entornos con GPU modesta.
- Educacion e investigacion: el bajo peso del repo (4,6 GB) y la licencia Apache 2.0 permiten su uso en cursos, talleres y experimentos academicos sin restricciones de licencia.
- Despliegue en edge o entornos air-gapped: al ser un fichero GGUF autocontenido, se puede distribuir y ejecutar en maquinas sin conexion a internet, util en entornos con requisitos de privacidad.
- Servicio de endpoints compatibles: el tag `endpoints_compatible` sugiere que puede exponerse mediante APIs compatibles con Hugging Face, util para integrar el modelo en aplicaciones web existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (fichero de 4,26 GB mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070). En 6 GB puede requerir offloading parcial a CPU.
- Apple Silicon: encaja en equipos con 16 GB de memoria unificada (M1/M2/M3), dado que la cuantizacion se realizo en Metal.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-Falcon3-7B-Instruct-GGUF`), llama.cpp (`llama-cli -m Falcon3-7B-Instruct-Q4_K_M.gguf`), y servidores compatibles con GGUF como llama-server o endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Falcon3-7B-Instruct-GGUF (esta ficha) | 7,46B | no disponible | Q4_K_M (4,26 GB) | Apache 2.0 | Hugging Face, Ollama |
| tiiuae/Falcon3-7B-Instruct (original) | 7,46B | no disponible | safetensors fp16 (~15 GB) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Falcon3-7B | 7,46B | no disponible | Q4_K_M, Q5_K_M, Q8_0, etc. | Apache 2.0 | Hugging Face (varios autores) |

La comparativa directa con otros modelos de 7B (Llama 3.1 8B, Mistral 7B, Qwen2.5 7B) no se puede establecer con datos de rendimiento porque no se han publicado benchmarks en la informacion disponible. La diferencia principal frente al original es el tamano del fichero y el formato de despliegue, no la arquitectura ni los pesos entrenados.

## Limitaciones y advertencias

- Es una cuantizacion Q4_K_M: puede haber una perdida de calidad respecto al modelo original en fp16 o bf16, especialmente en tareas de razonamiento complejo o generacion de codigo largo. No se aportan mediciones de esa degradacion.
- La model card no documenta sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma; se heredan los del modelo base, que no se detallan en la informacion proporcionada.
- Longitud de contexto no documentada en esta ficha: conviene consultar la model card del modelo base antes de usarlo en conversaciones largas o tareas de retrieval.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano sin evaluacion propia.
- Repositorio con 0 likes y 246 descargas: es una publicacion de un autor individual, no oficial de TII. Aunque la model card afirma verificacion de la conversion, conviene validar los pesos antes de usarlos en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se debe mantener el aviso de licencia y atribucion correspondiente al modelo base y a esta cuantizacion.
- Al ser un formato GGUF, no es directamente compatible con frameworks de entrenamiento o fine-tuning estandar (PyTorch/Transformers); para fine-tuning habria que partir del modelo base en safetensors.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/pranil00/ONIX-Falcon3-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/tiiuae/Falcon3-7B-Instruct
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com

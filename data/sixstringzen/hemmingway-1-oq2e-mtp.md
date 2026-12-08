# sixstringzen/Hemmingway-1-oQ2e-mtp

## Resumen

Hemmingway-1-oQ2e-mtp es una cuantizacion de 2 bits del modelo Hemmingway-1 de Altworld, convertida por el usuario sixstringzen para su uso con MLX y oMLX en Apple Silicon. El modelo original esta orientado a escritura creativa y generacion de texto conversacional, y esta cuantizacion preserva los tensores de prediccion multi-token (MTP) del modelo fuente, lo que permite mantener parte de las capacidades de decodificacion especulativa propias de la arquitectura original.

Con 27.320.697.856 parametros totales y un peso de repositorio de 10,9 GB, esta version comprime el modelo base hasta 10,14 GiB mediante cuantizacion afin de precision mixta. La arquitectura declarada es qwen3_5, derivada de la familia Qwen 3.5, y el modelo fuente identifica su arquitectura de texto como qwen3_5_text. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el autor advierte que no se ha verificado la paridad de calidad con el modelo BF16 original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27.000 millones de parametros en equipos Apple Silicon con memoria unificada moderada, algo que no seria viable con los pesos en bfloat16. No obstante, la evaluacion publicada por el propio autor muestra que esta cuantizacion de 2 bits pierde frente a la referencia BF16 en el 64,4 por ciento de las comparaciones, por lo que su uso en produccion debe valorarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, derivada de Qwen 3.5; el modelo fuente declara qwen3_5_text) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits base con precision mixta (8 tensores a 4 bits, 157 a 5 bits, lm_head a 8 bits); grupo de 64; dtype no cuantizado bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (3 shards, 1.876 tensores indexados, 29 tensores MTP); no es GGUF |

## Arquitectura y entrenamiento

El modelo fuente Hemmingway-1 emplea una arquitectura transformer identificada como qwen3_5_text, de la familia Qwen 3.5. Esta cuantizacion conserva 29 tensores de prediccion multi-token (MTP), una innovacion orientada a la decodificacion especulativa que permite proponer varios tokens por paso y acelerar la generacion. El proceso de cuantizacion se realizo con oMLX 0.7.0.dev2 mediante cuantizacion afin de precision mixta mejorada (oQ2e), usando un tamano de grupo de 64 y bfloat16 como dtype no cuantizado. La calibracion empleo el dataset oqe_code_multilingual con 128 muestras de 512 tokens y una imatrix de 504 entradas reutilizada del pase de sensibilidad del modelo fuente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original paso por RLHF o DPO; esos detalles corresponden a la model card de Altworld/Hemmingway-1, que no se ha incluido en la informacion proporcionada. La cuantizacion aplica mayor precision a tensores sensibles segun su importancia de activacion, con overrides de 4 a 8 bits, y el informe de cuantizacion registra que no hubo desajustes de forma de matriz ni shards de pesos faltantes.

## Capacidades

- Generacion de texto y prosa creativa, con orientacion declarada a escritura creativa y conversacion.
- Prediccion multi-token (MTP) preservada, que habilita decodificacion especulativa en tiempo de inferencia.
- Modo de pensamiento configurable mediante el parametro enable_thinking; al desactivarlo se obtiene prosa directa sin planificacion visible.
- Generacion de texto conversacional multi-turno.
- Capacidades de codigo y matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Vision o audio: no disponible.

## Casos de uso

- Escritura creativa asistida en local: el modelo esta disenado para prosa creativa y puede ejecutarse en un Mac con Apple Silicon gracias a sus 10,14 GiB en 2 bits, lo que permite generar borradores de relatos, dialogos o descripciones sin depender de servicios en la nube.
- Generacion de texto conversacional en aplicaciones de escritorio: al ser compatible con MLX y oMLX, puede integrarse en herramientas nativas de macOS para asistentes de escritura o chat, con enable_thinking desactivado para respuestas directas.
- Prototipado de pipelines de decodificacion especulativa: los 29 tensores MTP preservados permiten experimentar con tecnicas de prediccion multi-token en entornos MLX, comparando velocidad frente a decodificacion autoregresiva clasica.
- Investigacion sobre cuantizacion extrema: el repositorio incluye un informe de imatrix y una evaluacion comparativa con la referencia BF16, lo que lo convierte en un caso de estudio util para analizar el impacto de la cuantizacion de 2 bits en la calidad de la prosa.
- Generacion de contenido editorial en ingles: para equipos que redactan en ingles y necesitan un modelo local con licencia Apache 2.0, esta cuantizacion ofrece una opcion de bajo consumo de memoria para tareas de redaccion y reescritura.
- Evaluacion de modelos en hardware de consumo: con 10,14 GiB, cabe en Mac con 16 GB o mas de memoria unificada, lo que permite a desarrolladores individuales probar un modelo de 27.000 millones de parametros sin GPU dedicada.
- Fine-tuning o experimentation sobre el modelo base: al ser una cuantizacion MLX, puede servir como punto de partida para pruebas de adaptacion en Apple Silicon, aunque la precision de 2 bits limita la calidad frente al modelo BF16.

## Benchmarks y rendimiento

La evaluacion publicada por el autor compara cada cuantizacion con la referencia BF16 local sobre 15 prompts, con tres lineas de jueces y ambos ordenes de respuesta, produciendo 90 valoraciones por cuantizacion. Los jueces puntuaron adherencia a instrucciones, ajuste a la tarea, claridad y control, y criterio de escritura en una escala de 0 a 4. Los resultados para las cuantizaciones con datos completos son los siguientes:

| Condicion | Victorias | Derrotas | Empates | Valoraciones | % victorias | % derrotas | % empates |
|---|---:|---:|---:|---:|---:|---:|---:|
| oQ2e | 31 | 58 | 1 | 90 | 34,4 | 64,4 | 1,1 |
| oQ3.5e | 44 | 42 | 4 | 90 | 48,9 | 46,7 | 4,4 |
| oQ3e | 54 | 35 | 1 | 90 | 60,0 | 38,9 | 1,1 |
| oQ4e | 30 | sin datos completos en la informacion proporcionada | sin datos | sin datos | sin datos | sin datos | sin datos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que las valoraciones describen una unica salida congelada por condicion y prompt, y que no se aportan intervalos de confianza ni afirmaciones de significacion estadistica.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 10,14 GiB para los pesos en 2 bits; se recomienda al menos 16 GB de memoria unificada para margen de contexto y overhead del runtime.
- GPU recomendadas: Apple Silicon con memoria unificada; el modelo esta empaquetado para MLX y oMLX, no para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA consumer.
- Opciones de despliegue: oMLX 0.7.0.dev2 o superior (runtime verificado); otros runtimes MLX y versiones anteriores de oMLX no han sido verificados. No es compatible con llama.cpp, Ollama, vLLM ni TGI al no estar en formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; no se ha registrado una prueba de humo de generacion para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---:|---|---|---|---|---|
| Hemmingway-1-oQ2e-mtp | 27.320.697.856 | no disponible | 2 bits precision mixta | Apache 2.0 | MLX safetensors | Hugging Face, 37 descargas |
| Hemmingway-1-oQ3e-mtp | mismo modelo base | no disponible | 3 bits | Apache 2.0 | MLX safetensors | Hugging Face |
| Hemmingway-1-oQ4e-mtp | mismo modelo base | no disponible | 4 bits | Apache 2.0 | MLX safetensors | Hugging Face |
| Hemmingway-1-oQ8e-mtp | mismo modelo base | no disponible | 8 bits | Apache 2.0 | MLX safetensors | Hugging Face |

Las alternativas directas son las otras cuantizaciones del mismo conjunto oQe, que comparten revision fuente, tamano de grupo, dtype no cuantizado, pase de calibracion y politica de preservacion de MTP. Segun la evaluacion del autor, oQ3e obtiene un 60,0 por ciento de victorias frente al BF16, mientras que oQ2e cae al 34,4 por ciento, lo que sugiere que la version de 2 bits sacrifica calidad de forma notable. No se dispone de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad documentada: en la evaluacion del autor, oQ2e pierde frente a la referencia BF16 en el 64,4 por ciento de las comparaciones, con solo un 34,4 por ciento de victorias.
- Sin prueba de humo de generacion: el autor confirma que no se ha registrado una prueba de generacion para esta cuantizacion, por lo que la calidad real de las respuestas no esta validada de forma directa.
- Compatibilidad limitada: solo verificada con oMLX 0.7.0.dev2; no es compatible con llama.cpp, Ollama, vLLM ni TGI, y no se ha verificado con otros runtimes MLX.
- Idioma: solo ingles; no se debe esperar un rendimiento fiable en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion de 2 bits puede amplificarlo al degradar la fidelidad de los pesos.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; el modelo hereda los del corpus de entrenamiento de Altworld/Hemmingway-1, no detallado.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no garantiza paridad de calidad con el modelo BF16, por lo que la validacion en produccion corre a cargo del integrador.
- Fallback conocido: la cobertura estricta de imatrix se desactivo para lm_head, que se mantiene a 8 bits.
- Advertencia de evaluacion: los porcentajes provienen de una unica salida congelada por condicion y prompt, sin intervalos de confianza ni significacion estadistica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sixstringzen/Hemmingway-1-oQ2e-mtp
- Modelo base: https://huggingface.co/Altworld/Hemmingway-1
- Coleccion de cuantizaciones oQe: https://huggingface.co/collections/sixstringzen/hemmingway-1-omlx-oqe-quantizations-apple-silicon-evidence-6ab06103552bc3c7e9ad8afa
- Cuantizacion oQ3e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3e-mtp
- Cuantizacion oQ3.5e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3.5e-mtp
- Cuantizacion oQ4e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ4e-mtp
- Cuantizacion oQ6e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ6e-mtp
- Cuantizacion oQ8e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ8e-mtp
- Herramienta de cuantizacion oMLX: https://github.com/jundot/omlx
- Informe de imatrix: https://huggingface.co/sixstringzen/Hemmingway-1-oQ2e-mtp/blob/main/oq_imatrix_report.json
- Dataset de evaluacion: https://huggingface.co/datasets/sixstringzen/hemmingway-1-omlx-quantization-benchmark-v1
- Registro de correccion de la evaluacion: https://huggingface.co/datasets/sixstringzen/hemmingway-1-omlx-quantization-benchmark-v1/blob/main/CORRECTION.md
- Perfil del autor de la cuantizacion: https://huggingface.co/sixstringzen

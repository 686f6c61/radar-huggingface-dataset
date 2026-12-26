# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp es una cuantizacion MLX del modelo base ukisai/Swift-Qwen4-35B-A3B, que a su vez es un fine-tune de Qwen/Qwen4-35B-A3B. La publica VeryBoringDataCo y esta disenada para ejecutarse en Apple silicon mediante el runtime oMLX. El checkpoint conserva la cabeza de prediccion multi-token (MTP) y la tabla de consulta n-gram en la precision original del modelo base, sin cuantizar.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en equipos con memoria unificada de Apple, reduciendo el espacio en disco a 59,0 GB gracias a la cuantizacion oQ3e con matriz de importancia y grupo de 64. La tabla n-gram sin cuantizar representa aproximadamente 26 GB del repositorio y puede mapearse desde disco via memoria virtual en oMLX, lo que reduce la memoria residente durante la inferencia.

Es relevante ahora porque permite ejecutar un modelo de razonamiento y vision en Mac Studio de gama alta con velocidades medidas de hasta 366 tokens por segundo en generacion con 8 peticiones paralelas y prompt de 8K, aunque las pruebas oficiales solo cubren el nivel oQ4e y no este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (etiqueta qwen4_moe), multimodal image-text-to-text con cabeza MTP y tabla n-gram |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre A3B; recuento no verificado) |
| Longitud de contexto | No disponible de forma explicita; las pruebas de rendimiento cubren prompts de hasta 64K tokens |
| Tipos de cuantizacion | oQ3e (nivel oQ3 en modo enhanced con matriz de importancia, grupo 64); existen tambien oQ2e, oQ2.5e, oQ2.7e y oQ4e en repositorios hermanos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (tamano en disco 59,0 GB) |

## Arquitectura y entrenamiento

Arquitectura MoE de tipo Qwen4 con 35B parametros totales y 3B activos por token, orientada a tareas image-text-to-text. El checkpoint conserva la cabeza de prediccion multi-token (MTP) del modelo original, que permite generar varios tokens por paso de decodificacion, y una tabla n-gram almacenada a precision original que oMLX puede consultar desde disco. La torre de vision tambien esta incluida.

No se ha realizado ningun fine-tuning sobre el modelo base: la relacion con ukisai/Swift-Qwen4-35B-A3B es de cuantizacion pura de pesos, partiendo de la revision 1b5a2e9eaf9d sin modificar. La cuantizacion se hizo con oMLX v0.8.6rc2 usando el calibrador oqe_code_multilingual con muestras de 512 tokens, semilla 4002, y extension del conjunto de calibracion en pasos de 128 hasta 1.024 muestras para cubrir todos los expertos. La asignacion de bits por tensor esta registrada en config.json. Los detalles del entrenamiento original (tokens, composicion del dataset, RLHF/DPO) no estan disponibles.

## Capacidades

- Generacion de texto multimodal de entrada (imagen y texto) con salida textual.
- Razonamiento de tipo thinking, segun el harness de evaluacion que activa el modo thinking.
- Codigo y matematicas, evidenciados por las pruebas de LiveCodeBench v6 y GPQA Diamond.
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Consulta n-gram de precision original para mejora de prediccion.
- Soporte de tool calling y uso agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en Apple silicon: el checkpoint esta pensado para oMLX en Mac con memoria unificada; con 23 a 44 GB de pico de memoria segun prompt y paralelismo, cabe en equipos de 64 GB o superiores.
- Razonamiento tecnico asistido con imagenes: la torre de vision incluida permite dar contexto visual a preguntas sobre diagramas, capturas o documentacion; GPQA Diamond al 84,3% (medido en oQ4e) sugiere utilidad en preguntas cientificas.
- Generacion de codigo sobre repositorios largos: prompts de 32K a 64K tokens a 91-169 tok/s en un solo Mac Studio, util para rellenar funciones o revisar archivos completos.
- Servicio de chat con varias peticiones simultaneas: 4 u 8 peticiones paralelas sostienen 318-366 tok/s con prompt de 8K, adecuado para uso interactivo en equipo compartido.
- Procesamiento por lotes de alta latencia: alimentar el modelo en modo thinking con hasta 250.000 tokens de salida permite tareas de razonamiento profundo sin supervision.
- Evaluacion offline de modelos cuantizados: el nivel oQ3e se puede comparar con los repositorios hermanos oQ2e a oQ4e para estudiar el compromiso entre tamano y calidad.
- Prototipado de agentes con MTP: la cabeza MTP conservada reduce la latencia de generacion en flujos multi-paso, aunque no hay datos especificos de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este checkpoint oQ3e. El autor solo evalua el nivel oQ4e-ngram-mtp con un harness propio, no oficial:

| Benchmark | Puntuacion (oQ4e) | Cortes por limite | Pico de memoria |
|---|---|---|---|
| GPQA Diamond | 84,3% | 8 de 198 | 81,7 GB |
| LiveCodeBench v6 | 57,1% | 24 de 175 | 77,5 GB |
| SimpleQA (300 preguntas) | 9,0% | 15 de 300 | 80,0 GB |

Renderimiento medido en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, tabla n-gram mapeada desde disco, generacion de 1.024 tokens:

| Prompt | Paralelismo | Prefill tok/s | Generacion tok/s | Pico de memoria |
|---|---|---|---|---|
| 8K | 1 | 8.992 | 202 | 22,2 GB |
| 8K | 8 | 7.084 | 366 | 26,3 GB |
| 16K | 4 | 8.059 | 251 | 25,2 GB |
| 32K | 1 | 9.368 | 139 | 24,5 GB |
| 64K | 1 | 9.514 | 91 | 26,4 GB |
| 64K | 8 | 7.384 | 96 | 44,0 GB |

## Requisitos de hardware

- Memoria minima estimada: 22,2 GB de pico para prompt de 8K y una peticion; 44,0 GB para prompt de 64K con 8 peticiones.
- GPU recomendadas: Apple M5 Ultra con 256 GB es la plataforma medida. No hay pruebas de otros chips Apple ni de GPU NVIDIA.
- Cabe en consumer GPU: no; el formato MLX y el tamano (59,0 GB en disco, pico de 22-44 GB) requieren memoria unificada de Apple, no GPU NVIDIA de consumo.
- Opciones de despliegue: oMLX v0.8.6rc2, con la opcion trust_remote_code activada y offload SSD de la tabla n-gram para leerla desde disco. Otros runtimes MLX no estan probados con este checkpoint.
- Latencia y throughput: prefill entre 7.084 y 9.514 tok/s y generacion entre 91 y 366 tok/s segun tamano de prompt y paralelismo, siempre en M5 Ultra con oMLX.

## Comparativa con modelos similares

No se dispone de benchmarks oficiales del modelo base original ni de alternativas comparables en la informacion proporcionada. Unicos puntos de comparacion disponibles del ecosistema de cuantizaciones hermanas:

| Checkpoint | Tamano en disco | Notas |
|---|---|---|
| oQ2e-ngram-mtp | 55,5 GB | Mismo base y semilla de calibracion |
| oQ2.5e-ngram-mtp | 56,0 GB | Mismo base y semilla de calibracion |
| oQ2.7e-ngram-mtp | 56,7 GB | Mismo base y semilla de calibracion |
| oQ3e-ngram-mtp (este) | 59,0 GB | Mismo base y semilla de calibracion |
| oQ4e-ngram-mtp | 63,4 GB | Unico nivel con evaluacion publicada |

## Limitaciones y advertencias

- La evaluacion es no oficial, con un unico pase y cortes por limite de tokens contados como fallo; el autor advierte que variaciones de varios puntos pueden ser ruido.
- Solo oQ4e tiene resultados publicados; el rendimiento de oQ3e no esta medido y podria ser inferior.
- El recuento de parametros del nombre (35B totales, 3B activos) no esta verificado por los datos del repositorio.
- La tabla n-gram de aproximadamente 26 GB no esta cuantizada; sin offload SSD su consumo de memoria crece en consecuencia.
- Requiere trust_remote_code activado por el codigo personalizado de tokenizer y processor del modelo base.
- Formato MLX exclusivamente para Apple silicon; no es portable a NVIDIA ni a estandares GGUF.
- Riesgo de alucinacion reflejado en SimpleQA al 9,0% (oQ4e), con 15 respuestas sin finalizar de 300.
- No hay informacion sobre sesgos, cobertura linguistica ni soporte agentico verificado.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar la model card de ukisai/Swift-Qwen4-35B-A3B por terminos adicionales.

## Enlaces

- https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp
- https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B (modelo base)
- https://huggingface.co/Qwen/Qwen4-35B-A3B (modelo original)
- https://github.com/jundot/omlx (runtime y cuantizador)

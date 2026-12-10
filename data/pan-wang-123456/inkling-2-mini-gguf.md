# Pan-Wang-123456/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje conversacional distribuido en formato GGUF, publicado originalmente por el usuario unsloth y replicado en el repositorio Pan-Wang-123456/Inkling-2-Mini-GGUF como copia de respaldo. El repositorio contiene una unica cuantizacion (UD-Q4_K_M) junto con un proyector multimodal en BF16 (`mmproj-BF16.gguf`), lo que indica que el modelo incorpora capacidades de vision ademas de generacion de texto.

El dato de parametros totales registrado en safetensors asciende a 26.070.390.272 (aproximadamente 26.000 millones), lo que situa al modelo en la categoria de 26B. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de la atribucion.

La relevancia de esta ficha es limitada: no se dispone de model card tecnica original, no hay informacion sobre arquitectura, contexto, datos de entrenamiento ni benchmarks. El repositorio es exclusivamente una copia de seguridad de una unica cuantizacion, por lo que la informacion tecnica disponible es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.390.272 (aprox. 26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_M (GGUF); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como referencia de parametros) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo (transformer, MoE, hibrido u otra). El unico indicio estructural es la presencia de un fichero `mmproj-BF16.gguf`, proyector multimodal tipico de los modelos de vision-lenguaje en formato GGUF, lo que sugiere que Inkling-2-Mini acepta entrada de imagenes ademas de texto. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en el repositorio).
- Procesamiento de imagenes: la presencia de `mmproj-BF16.gguf` indica soporte multimodal de vision, aunque no se detalla su alcance.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con infraestructura de inferencia tipo Hugging Face Endpoints.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local con llama.cpp u Ollama: al estar en formato GGUF con cuantizacion Q4_K_M (16,61 GB), puede ejecutarse en estaciones de trabajo con GPU de 24 GB o en configuraciones con offload a CPU, para prototipos de chat conversacional.
- Analisis de imagenes en local: el proyector multimodal permite construir asistentes que describan o respondan preguntas sobre imagenes sin depender de APIs externas, util en entornos con requisitos de privacidad.
- Copia de seguridad de artefactos: el repositorio sirve como espejo para garantizar disponibilidad de la cuantizacion si el repositorio original se retira o cambia de licencia.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad de Q4_K_M frente a otras cuantizaciones del modelo original, aunque este repositorio solo incluye una.
- Integracion en pipelines de inferencia compatibles con endpoints: el tag `endpoints_compatible` permite desplegarlo en servicios gestionados que acepten GGUF.
- Base para experimentacion multimodal: investigadores pueden usar el par GGUF + mmproj para estudiar el comportamiento del modelo en tareas vision-lenguaje con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17 GB para el par GGUF Q4_K_M (16,61 GB) mas proyector BF16 (0,64 GB), sin contar overhead de contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (RTX 3090, 4090). En GPUs de 16 GB requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en Hugging Face Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre arquitectura, contexto ni rendimiento para establecer una comparativa fiable con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini | aprox. 26B | no disponible | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de model card tecnica: no hay documentacion sobre arquitectura, contexto, datos de entrenamiento ni evaluaciones, lo que impide validar su calidad de forma objetiva.
- Repositorio espejo: se trata de una copia de seguridad de una unica cuantizacion; no es el repositorio oficial y puede no recibir actualizaciones.
- Solo una cuantizacion disponible (Q4_K_M): no se pueden comparar niveles de calidad ni elegir configuraciones mas ligeras o mas precisas desde este repositorio.
- Riesgo de alucinacion: sin datos de evaluacion, no es posible estimar la tasa de alucinacion.
- Idiomas no declarados: se desconoce el soporte real de castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero al ser un espejo conviene verificar la licencia en el repositorio de origen antes de produccion.
- Sin garantias de mantenimiento ni soporte por parte del autor del espejo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pan-Wang-123456/Inkling-2-Mini-GGUF
- Repositorio de origen: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Commit de origen: `8078d149286eec7193795413b9e0643da6d11fa1`

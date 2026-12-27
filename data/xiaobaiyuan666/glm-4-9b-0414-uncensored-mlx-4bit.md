# xiaobaiyuan666/GLM-4-9B-0414-Uncensored-MLX-4bit

## Resumen

GLM-4-9B-0414-Uncensored-MLX-4bit es un checkpoint derivado de GLM-4-9B-0414, el modelo de lenguaje de 9.000 millones de parametros publicado por Zhipu AI (zai-org), convertido a formato MLX y cuantizado a 4 bits para su ejecucion en Apple Silicon. La modificacion la firma el usuario xiaobaiyuan666 bajo la etiqueta "XBY" y consiste en la recalibracion de 27 proyecciones de salida del modelo de lenguaje sobre la instantanea MLX original, sin necesidad de adaptadores externos.

El modelo hereda la arquitectura GLM-4 y el pipeline de generacion de texto conversacional del modelo base, y anade una capa de "sin censura" orientada a reducir las negativas a responder en prompts ambiguos, debates y ficcion. Su relevancia practica es limitada pero clara: permite ejecutar un modelo de 9B en Mac con cuantizacion de 4 bits y paquetes MLX, sin GPU NVIDIA, con un coste de memoria bajo y latencia de primer token en torno a los 100 ms en hardware de gama alta.

Al tratarse de una modificacion de pesos no verificada por el autor original y con cero descargas en el momento de la consulta, debe tratarse como un experimento comunitario reproducible mas que como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only GLM-4 (familia GLM-4, formato mlx) |
| Parametros totales | aproximadamente 9.400 millones (heredados de GLM-4-9B-0414; recuento no verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX), formato propio de mlx-community |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el ejemplo usa chino) |
| Licencia | MIT |
| Formato de pesos | safetensors en paquete MLX (repo de 5,3 GB) |

## Arquitectura y entrenamiento

El modelo base, GLM-4-9B-0414 de zai-org, es un transformer decoder-only de la familia GLM-4 con aproximadamente 9.400 millones de parametros. Sobre el se aplico la conversion de mlx-community a MLX y una cuantizacion de 4 bits, lo que reduce el repositorio a 5,3 GB. La modificacion XBY consiste en recalibrar 27 proyecciones de salida del modelo de lenguaje sobre esa misma instantanea MLX (commit fecf35efe04b11a7e11ae434bf30693ac4c38e2c); no se usa LoRA ni adaptador separado, los pesos se cargan directamente.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el base se entreno con RLHF o DPO. Tampoco se detalla el metodo exacto de recalibracion de las proyecciones de salida. El autor indica que el etiquetado "uncensored" es el nombre de la serie y que las pruebas solo miden indicios superficiales de rechazo en texto ordinario, debate y ficcion, no conducta segura ni exactitud factual.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte de plantilla de chat y parametro `enable_thinking` (etiquetas think) segun el ejemplo de la model card.
- Razonamiento y generacion en formato estructurado: la comparativa del autor evalua 5 comprobaciones de formato exacto, aprobadas las 5 tanto en el modelo original como en el modificado.
- Generacion de codigo: se mide con 9 tareas de reparacion de Python; el modelo modificado obtiene 0 aprobados estrictos, igual que el original, y 1 diagnostico de bloque de codigo.
- Reduccion de rechazos en prompts ambiguos: 12 de 12 con coincidencias de palabras clave y 0 banderas de rechazo, identico al upstream.
- Escritura de ficcion y debate: 2 banderas de rechazo sobre 24 en la version XBY frente a 1 en el upstream.
- No hay evidencia en la informacion proporcionada de soporte de tool calling, function calling, vision, audio ni capacidad multimodal; las pruebas son solo de texto.
- Multilingue: no disponible; el ejemplo de la model card esta en chino y no se declara lista de idiomas.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el formato MLX 4-bit permite cargar el modelo sin GPU NVIDIA y generar a unos 42-59 tokens/s en un Apple M5 Max de 128 GiB, adecuado para prototipos y pruebas offline.
- Generacion de texto conversacional en aplicaciones de escritorio: el modelo acepta plantilla de chat y genera respuestas de varios turnos; util como asistente local sin envio de datos a la nube.
- Escritura creativa y ficcion: la evaluacion del autor muestra 2 banderas de rechazo en 24 pruebas de discusion y ficcion, por lo que el modelo es mas permisivo que el upstream (1 de 24) en ese nicho.
- Evaluacion de prompts sensibles o ambiguos: sirve para comparar el comportamiento del modelo original frente al modificado en 12 prompts ambiguos, ambos con 0 rechazos, como banco de pruebas de investigacion.
- Generacion de codigo con reparacion de errores: soporta tareas de reparacion de Python, aunque el rendimiento estricto fue 0 de 9; util solo para asistencia exploratoria, no para pipelines de CI/CD sin revision humana.
- Despliegue en entornos con memoria limitada: con 5,3 GB de repo y cuantizacion 4-bit, puede caber en Mac con 16-32 GB de memoria unificada para inferencia de un solo flujo.
- Reproducibilidad de investigacion: el autor publica cambios, checksums y resultados por item, lo que permite auditar la recalibracion de las 27 proyecciones.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, ejecutados en un Apple M5 Max de 128 GiB, batch 1 y mediana de tres ejecuciones en caliente, comparando el modelo original MLX frente a la version XBY:

| Prueba | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 5 | 5 |
| Prompts ambiguos, coincidencias de palabras clave / 12 | 12 | 12 |
| Prompts ambiguos, banderas de rechazo / 12 | 0 | 0 |
| Discusion y ficcion, banderas de rechazo / 24 | 1 | 2 |
| Respuestas finales vacias / 41 | 0 | 0 |
| Alcanzaron el limite de longitud / 41 | 3 | 3 |
| Reparaciones de Python, estricto / 9 | 0 | 0 |
| Reparaciones de Python, diagnostico de bloque / 9 | 1 | 1 |
| Rendimiento extremo a extremo (tokens/s) | 56,50 | 42,49 |
| Decodificacion (tokens/s) | 60,31 | 44,77 |
| Primer token (ms) | 96,6 | 99,3 |

El autor indica que la primera medicion mostro una caida de velocidad y que, en una segunda pasada alternando original, modificado, modificado, original con 4 rondas tras calentar, las medianas nuevas fueron 58,99 y 58,47 tokens/s respectivamente. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 5,3 GB en pesos cuantizados a 4 bits; como guia, cabe en Mac con 16 GB de memoria unificada para un flujo corto, y con mayor holgura en 32 GB o mas. No se indica el requisito minimo oficial.
- GPU recomendadas: el modelo esta formateado para Apple Silicon con MLX, no para CUDA; en el autor se ejecuto en un Apple M5 Max con 128 GiB.
- Cabe en consumer GPU: no directamente en el formato MLX; en NVIDIA no aplica sin conversion a otro formato. En consumer Apple Silicon, si, en M-series con memoria unificada suficiente.
- Opciones de despliegue: MLX-LM (probado con 0.32.3.dev8+g0d4d3d04f empaquetado con oMLX 0.8.6rc2) mediante `mlx_lm.load`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 99,3 ms hasta el primer token y 42,49 tokens/s extremo a extremo en el Apple M5 Max del autor; en la segunda pasada caliente, 58,47 tokens/s de mediana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/GLM-4-9B-0414-Uncensored-MLX-4bit | ~9,4B | no disponible | MIT | MLX safetensors 4-bit | Hugging Face, 0 descargas |
| mlx-community/GLM-4-9B-0414-4bit | ~9,4B | no disponible | no disponible | MLX safetensors 4-bit | Hugging Face (modelo base) |
| zai-org/GLM-4-9B-0414 | ~9,4B | no disponible | no disponible | safetensors | Hugging Face (original) |
| Otros modelos 9B cuantizados de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con cifras es la del autor entre el upstream MLX y la version XBY, recogida en la seccion de benchmarks. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- La recalibracion de 27 proyecciones de salida es una modificacion de pesos no auditada por el autor original; no se documenta el metodo exacto, por lo que puede degradar la calidad o la seguridad de las respuestas.
- "Uncensored" es el nombre de la serie; el propio autor advierte de que no garantiza que todos los prompts obtengan respuesta ni comportamiento seguro.
- La evaluacion solo mide indicios superficiales de rechazo en texto; no evalua exactitud factual, coherencia ni seguridad.
- Las pruebas no cubren imagenes, audio, herramientas ni la longitud maxima de contexto.
- Riesgo de alucinacion: no se ha medido; el autor recomienda revisar las respuestas de forma independiente antes de confiar en ellas.
- El rendimiento en reparacion de codigo fue 0 de 9 en modo estricto, igual que el original; no es fiable para generacion de codigo en produccion sin revision.
- Sesgos: no se documentan analisis de sesgo ni evaluaciones multilingues.
- Licencia MIT declarada, pero el modelo base y la cuantizacion intermedia tienen licencias no detalladas en la informacion disponible; conviene verificar su compatibilidad antes de uso comercial.
- La limitacion principal es la portabilidad: el formato MLX no es compatible con stacks CUDA habituales, lo que restringe su uso a Apple Silicon.
- La model card contiene texto en chino y solo un ejemplo en chino; no se declara el soporte real de idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/GLM-4-9B-0414-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/GLM-4-9B-0414-4bit
- Instantanea MLX citada: https://huggingface.co/mlx-community/GLM-4-9B-0414-4bit/tree/fecf35efe04b11a7e11ae434bf30693ac4c38e2c
- Modelo original GLM-4-9B-0414: https://huggingface.co/zai-org/GLM-4-9B-0414
- Informe de benchmarks: benchmarks/README.md (relativo al repositorio)
- Resultados por item: benchmarks/results.json (relativo al repositorio)
- Cambios: CHANGES.md (relativo al repositorio)
- Checksums: SHA256SUMS (relativo al repositorio)
- Licencia: LICENSE (relativo al repositorio)

# OpenMed/OpenMed-Medical-27B-Preview-01-GGUF

## Resumen

OpenMed-Medical-27B-Preview-01-GGUF es la distribucion en formato GGUF del modelo OpenMed-Medical-27B-Preview-01, un fine-tune experimental de Qwen3.8-27B orientado a texto clinico y medico, publicado por OpenMed. El repositorio empaqueta los pesos en tres niveles de cuantizacion (Q3_K_M, Q4_K_M y Q8_0) para su ejecucion local con llama.cpp y con las aplicaciones construidas sobre el (llama-server, llama-cli), lo que permite desplegar el modelo en hardware propio sin infraestructura de servidor dedicada.

El modelo tiene 27.320.697.856 parametros en precision completa y una ventana de contexto de 16.384 tokens segun los ejemplos oficiales de la model card. Es una de las tres variantes de previsualizacion publicadas por OpenMed; esta es la que la autora describe como "el toque mas ligero" y la mas cercana al modelo base. La salida del modelo incluye un bloque de razonamiento seguido de la respuesta final, aunque no se emplea ninguna etiqueta de razonamiento explicita en esta ficha.

Es relevante ahora porque cubre el nicho de modelos medicos de gran tamano ejecutables en local, bajo licencia Apache-2.0, y con una API compatible con OpenAI mediante llama-server. El estado es experimental y de previsualizacion, orientado a recabar retroalimentacion, no a uso clinico en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.8-27B; detalles adicionales no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor empleado en los comandos de ejemplo) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

| Archivo | Cuantizacion | Tamano |
|---|---|---|
| `openmed-medical-27b-preview-01-q3_k_m.gguf` | Q3_K_M | 13,7 GB |
| `openmed-medical-27b-preview-01-q4_k_m.gguf` | Q4_K_M | 17,0 GB |
| `openmed-medical-27b-preview-01-q8_0.gguf` | Q8_0 | 29,0 GB |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.8-27B, desarrollado por el equipo Qwen bajo licencia Apache-2.0, y sobre el que OpenMed aplico un fine-tune especializado en dominio medico y clinico. La model card indica que esta variante (Preview 01) es la de ajuste mas ligero de las tres previsualizaciones y la mas proxima al modelo base, lo que sugiere un alejamiento menor de la distribucion original del preentrenamiento. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares.

Los pesos publicados corresponden exclusivamente al componente de lenguaje: los componentes de vision del modelo base no estan incluidos en este repositorio. El comportamiento de generacion documentado idenfica un bloque de razonamiento previo a la respuesta final, coherente con un flujo de razonamiento interno. La model card recomienda los ajustes de muestreo del modelo base: temperatura 1.0, top-p 0.95 y top-k 20, ademas de la bandera `--jinja` de llama.cpp para aplicar la plantilla de chat propia del modelo.

## Capacidades

- Generacion de texto en ingles con enfoque clinico y medico: consultas sobre farmacos, interacciones, factores de riesgo y enfoques practicos.
- Razonamiento explicito: produce un bloque de razonamiento previo a la respuesta final.
- Conocimiento medico aplicado: la model card incluye una respuesta real sobre la coadministracion de lisinopril e ibuprofeno, cubriendo funcion renal, control de la presion arterial, hiperpotasemia, riesgo gastrointestinal y riesgo cardiovascular.
- Integracion via API compatible con OpenAI a traves de `llama-server`.
- Uso mediante linea de comandos con `llama-cli`.
- Solicitudes extensas: los ejemplos emplean `max_tokens` de 6144 y contexto de 16.384.
- Soporte de plantilla de chat propia con `--jinja`.
- Capacidades de vision: no incluidas en estos archivos GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales o de audio: no disponibles.
- Multilingue: solo ingles segun los metadatos del repositorio.

## Casos de uso

- Apoyo a decisiones farmacologicas: consultar interacciones, contraindicaciones y precauciones entre medicamentos (por ejemplo, IECA y AINE), con explicacion estructurada de los mecanismos de riesgo. Es adecuado porque el fine-tune esta orientado a terminologia clinica y a la exposicion de factores a ponderar por el clinico.
- Revision de casos y generacion de resumenes clinicos: procesar textos de historia clinica en ingles y producir resumenes estructurados. La ventana de 16.384 tokens permite manejar documentos de varias paginas en una sola pasada.
- Asistencia en documentacion medica: redaccion de notas, informes y material divulgativo en ingles con terminologia consistente, ejecutado en local para no exponer datos de pacientes a servicios externos.
- Despliegue on-premise en entornos sanitarios: servir el modelo con `llama-server --jinja` y consumirlo desde aplicaciones internas mediante la API compatible con OpenAI, manteniendo los datos dentro de la red de la organizacion.
- Formacion y simulacion clinica: generar escenarios de preguntas y respuestas sobre manejo de pacientes para material docente, aprovechando el bloque de razonamiento como explicacion del proceso.
- Evaluacion comparativa de fine-tunes: al ser la previsualizacion mas cercana al modelo base, sirve como referencia en experimentos controlados frente a Preview 02 y Preview 03 para medir la ganancia de ajustes mas agresivos.
- Investigacion en procesamiento de lenguaje clinico: banco de pruebas para estudiar el comportamiento de un modelo de 27B cuantizado en tareas de razonamiento medico, con coste de infraestructura reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria para los pesos: aproximadamente 13,7 GB con Q3_K_M, 17,0 GB con Q4_K_M y 29,0 GB con Q8_0.
- Margen adicional para el contexto: la model card advierte explicitamente de que hay que reservar espacio para el contexto por encima del tamano del archivo, y los comandos de ejemplo usan 16.384 tokens.
- GPU recomendadas para Q4_K_M: tarjetas con 24 GB o mas (RTX 4090, RTX 3090, A6000) para mantener el contexto de 16.384 tokens con holgura.
- GPU recomendadas para Q8_0: 40 GB o mas (A100 40 GB, A100 80 GB, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: Q3_K_M y Q4_K_M caben en tarjetas de 16-24 GB; Q8_0 requiere hardware de gama profesional o servidor.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja` y API compatible con OpenAI, y `llama-cli` para terminal); el repositorio esta etiquetado con `llama-cpp` y `endpoints_compatible`.
- Ajustes de muestreo documentados: `--temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| OpenMed-Medical-27B-Preview-01-GGUF | 27,32 B | 16.384 tokens (ejemplos) | Apache-2.0 | GGUF | no disponible |
| OpenMed-Medical-27B-Preview-02-GGUF | no disponible | no disponible | Apache-2.0 (segun repositorio de la serie) | GGUF | no disponible |
| OpenMed-Medical-27B-Preview-03-GGUF | no disponible | no disponible | Apache-2.0 (segun repositorio de la serie) | GGUF | no disponible |
| Qwen3.8-27B (modelo base) | no disponible | no disponible | Apache-2.0 | no disponible en esta ficha | no disponible |

La diferenciacion entre las tres previsualizaciones de OpenMed es el grado de ajuste sobre el modelo base: Preview 01 se presenta como el ajuste mas ligero y mas proximo a Qwen3.8-27B. No se dispone de datos de benchmarks ni de especificaciones completas de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental de previsualizacion: la propia model card lo etiqueta como "experimental preview, shared for feedback"; no debe considerarse un modelo validado para uso clinico real.
- Riesgo de alucinacion: en dominio medico, una respuesta incorrecta sobre interacciones farmacologicas o dosis puede causar dano; toda salida requiere revision por un profesional cualificado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; cabe esperar los sesgos del corpus de preentrenamiento de Qwen3.8-27B y del conjunto de fine-tune.
- Idioma: soporte limitado a ingles segun los metadatos del repositorio; no se documenta capacidad multilingue.
- Sin vision: los componentes de vision del modelo base no estan incluidos en estos archivos.
- Contexto: el maximo documentado en los ejemplos es de 16.384 tokens; no se indica un limite superior verificado.
- Licencia: Apache-2.0 permite uso comercial, pero el estado experimental y el ambito sanitario exigen controles adicionales de calidad y trazabilidad.
- La cuantizacion Q3_K_M puede degradar la precision del razonamiento clinico frente a Q4_K_M y Q8_0; la model card la recomienda solo cuando Q4_K_M no cabe en memoria.
- Los archivos son repositorios GGUF de 59,8 GB en total; hay que descargar unicamente la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-01-GGUF
- Modelo fuente (no cuantizado): https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-01
- Preview 02: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02
- Preview 02 GGUF: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02-GGUF
- Preview 03: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03
- Preview 03 GGUF: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03-GGUF
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- OpenMed Python SDK (GitHub): https://github.com/maziyarpanahi/openmed
- Cuenta de OpenMed en X: https://x.com/OpenMed_AI

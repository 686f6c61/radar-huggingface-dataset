# netprojects/Qwen3.8-27B-think-pi-adapted-GGUF

## Resumen

Qwen3.8-27B-think-pi-adapted-GGUF es una cuantizacion en formato GGUF del adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B` y publicada por el usuario netprojects. El resultado es un modelo de 27.320.697.856 parametros (unos 27,3 mil millones) listo para ejecutarse en llama.cpp, LM Studio y Ollama sin necesidad de cargar el LoRA por separado con `--lora`. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, ya que incluye un proyector multimodal (`mmproj`) que habilita la entrada de imagenes.

El modelo esta especializado en tareas de agente de programacion: el adaptador se entreno con aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente de codigo pi, con el modo de razonamiento activado y un limite de salida de 32.768 tokens. Segun la model card, la version "think-pi" mantiene puntuaciones equivalentes a las del adaptador sin thinking en SWE-bench Pro (76,5% frente a 74,5%) y Terminal-Bench 2.1 (57,5% frente a 59,8%), pero alcanza esos resultados generando aproximadamente un 42% menos de tokens de salida en SWE-bench Pro y un 35% menos en Terminal-Bench 2.1. Es relevante ahora porque permite ejecutar localmente un agente de codigo con razonamiento largo en equipos de 32-48 GB de memoria, manteniendo la capa de prediccion multi-token (MTP) para acelerar la decodificacion.

La ficha se centra en la distribucion GGUF; los detalles del metodo de entrenamiento, los datos y los resultados completos remiten a la model card del adaptador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con capa de prediccion multi-token (MTP) integrada |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 131.072 tokens en el ejemplo de llama-server (`-c 131072`); no se especifica el maximo oficial |
| Tipos de cuantizacion | Q6_K (22,4 GB), Q5_K_S (19,0 GB), Q4_K_M (16,8 GB); proyector mmproj en F16 (0,9 GB); builds MLX de 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien builds MLX en el mismo espacio de autor |
| Tamano del repo | 59,1 GB |
| Modelo base | harness-hub/Qwen3.8-27B-think-pi-adapted (revision c85fad6), fusionado sobre Qwen/Qwen3.8-27B (revision 3756181) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer de 27,3 mil millones de parametros, sobre el que se fusiono un adaptador LoRA entrenado por harness-hub. El adaptador se entreno con aprendizaje por refuerzo mediante AsyncGRPO dentro de TRL, ejecutando el agente de codigo pi con el modo de razonamiento activado, un esfuerzo de razonamiento "xhigh" y un tope de salida de 32.768 tokens. Se publico el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150. La version think-pi es la variante con thinking del adaptador `Qwen3.8-27B-pi-adapted`.

Cada archivo GGUF conserva la capa de prediccion multi-token (MTP) de Qwen, que llama-server puede aprovechar con `--spec-type draft-mtp` para una decodificacion mas rapida. La conversion a GGUF se realizo desde los pesos BF16 fusionados, y la model card documenta la fidelidad de cada cuantizacion frente al original: Q6_K conserva el 98,6% del siguiente token con divergencia KL de 0,0070; Q5_K_S el 97,3% con KL de 0,0074; Q4_K_M el 94,2% con KL de 0,0391. Ademas, el proyector `mmproj` en F16 anade capacidad de entrada de imagenes.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado (etiquetas think), optimizado para cadenas de razonamiento largas con menos tokens de salida.
- Agente de codigo: resolucion de tareas de ingenieria de software, depuracion, edicion de repositorios y ejecucion de comandos en terminal, entrenado especificamente dentro del agente pi.
- Soporte de tool calling / function calling a traves de la API Chat Completions (compatible con OpenAI), que es la via con la que se entreno y evaluo el adaptador.
- Razonamiento multi-paso y uso de agentes, con un tope de salida de 32.768 tokens que conviene respetar para no truncar el razonamiento.
- Entrada de imagenes (image-text-to-text) cuando se carga el proyector `mmproj-Qwen3.8-27B-think-pi-F16.gguf`.
- Decodificacion acelerada mediante la capa MTP integrada en todos los archivos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de audio ni de vision mas alla de la entrada de imagenes.

## Casos de uso

- Agente de codigo local: ejecutar pi contra un llama-server local para tareas como "encuentra por que fallan las pruebas en tests/test_parser.py y corrige el error", aprovechando el entrenamiento especifico del adaptador y el razonamiento con thinking.
- Depuracion de repositorios en equipo: desplegar el modelo en una estacion de trabajo con 48 GB de memoria usando Q6_K, manteniendo el contexto largo (hasta 131.072 tokens) para cargar varios archivos y trazas de error en una sola sesion.
- Automatizacion de tareas de terminal: usar Terminal-Bench como referencia para flujos de administracion de sistemas y scripts, con el modelo emitiendo comandos y leyendo sus resultados en un bucle de agente.
- Asistente de programacion con imagenes: cargar el proyector mmproj para interpretar capturas de pantalla de errores, diagramas de arquitectura o interfaces y traducirlos a cambios de codigo.
- Prototipado en portatiles Apple: emplear los builds MLX de 4, 6 u 8 bits para ejecutar el agente en Mac con memoria unificada, sin GPU dedicada.
- Evaluacion de agentes en CI: servir el modelo con llama-server y la API Chat Completions para reproducir los benchmarks SWE-bench Pro y Terminal-Bench 2.1 en un pipeline interno, comparando contra el adaptador sin thinking.
- Chat conversacional multi-turno con contexto extenso: usar la ventana de hasta 131.072 tokens para sesiones largas de asistencia tecnica donde se acumulan historial y documentos.

## Benchmarks y rendimiento

Resultados publicados por harness-hub bajo pi, con thinking activado y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5% | 74,5% | 76,5% |
| Terminal-Bench 2.1 (87 tareas) | 60,9% | 59,8% | 57,5% |

Segun la model card, harness-hub considera los tres resultados equivalentes (las diferencias no son significativas). La ventaja de think-pi es la eficiencia: genera aproximadamente un 42% menos de tokens de salida en SWE-bench Pro (media) y un 35% menos en Terminal-Bench 2.1 (mediana) que pi-adapted con thinking.

Fidelidad de las cuantizaciones frente a los pesos BF16 originales:

| Archivo | Tamano | Mismo siguiente token | Divergencia KL |
|---|---|---|---|
| Q6_K (recomendado) | 22,4 GB | 98,6% | 0,0070 |
| Q5_K_S | 19,0 GB | 97,3%* | 0,0074* |
| Q4_K_M | 16,8 GB | 94,2% | 0,0391 |

Los valores marcados con * se midieron con un metodo distinto (texto fijo mas largo) y no son directamente comparables con los demas.

## Requisitos de hardware

- Memoria recomendada por el autor: 32 GB de memoria unificada (Mac) o VRAM (PC) para Q5_K_S (19,0 GB); 48 GB para Q6_K (22,4 GB), la opcion recomendada. Cada eleccion deja margen para el sistema y un prompt largo.
- VRAM estimada para inferencia: aproximadamente 19 GB con Q5_K_S, 22,4 GB con Q6_K y 16,8 GB con Q4_K_M, mas 0,9 GB adicionales si se carga el proyector mmproj F16 para imagenes.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano, Q6_K encaja en GPUs de 24 GB o mas (por ejemplo, RTX 4090) y en soluciones profesionales tipo A100/H100 con amplio margen; Q4_K_M es la opcion mas ajustada para GPUs de 16-24 GB.
- Cabe en GPU de consumo: si, con Q4_K_M (16,8 GB) en tarjetas de 24 GB, y con Q5_K_S/Q6_K en configuraciones de 32-48 GB de memoria o VRAM.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio y Ollama para los GGUF; builds MLX para Apple Silicon.
- Aceleracion: `--spec-type draft-mtp` activa la capa MTP para decodificacion mas rapida; sin ella se usa decodificacion normal.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SWE-bench Pro / Terminal-Bench 2.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted (este GGUF) | 27,3 B | hasta 131.072 en el ejemplo de llama-server | 76,5% / 57,5% | Apache 2.0 | GGUF y MLX en Hugging Face |
| Qwen3.8-27B-pi-adapted (sin thinking) | 27,3 B | no disponible | 74,5% / 59,8% | Apache 2.0 | adaptador en harness-hub |
| Qwen3.8-27B (base, thinking) | 27,3 B | no disponible | 74,5% / 60,9% | Apache 2.0 | modelo base en Qwen |

La comparativa se limita a las variantes documentadas en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con el modo thinking activado; usarlo con thinking desactivado puede degradar el rendimiento respecto a las cifras publicadas.
- El adaptador se entreno a traves de la API Chat Completions, no de la API Responses; usar la interfaz incorrecta puede alterar el comportamiento.
- El tope de salida usado en entrenamiento es de 32.768 tokens; configurar un `maxTokens` menor puede truncar el razonamiento largo.
- La model card reconoce que las diferencias de puntuacion frente a las otras variantes no son estadisticamente significativas; no debe interpretarse como una mejora de calidad, sino de eficiencia de tokens.
- Riesgo de alucinacion: no se documenta de forma especifica, pero es inherente a los modelos de lenguaje; conviene verificar el codigo y los comandos generados antes de aplicarlos en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue equivalente al del modelo base.
- La cuantizacion Q4_K_M pierde fidelidad de forma notable (94,2% de mismo siguiente token, KL 0,0391) frente a Q6_K (98,6%, KL 0,0070); para tareas de agente se recomienda Q6_K.
- Las cifras de fidelidad marcadas con * se midieron con un metodo distinto y no son directamente comparables.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador original antes de desplegar en produccion.
- El repositorio es una cuantizacion de terceros (netprojects), no una publicacion oficial de Qwen ni de harness-hub; la responsabilidad sobre la conversion recae en el autor de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Adaptador sin thinking: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Build MLX 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build MLX 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Agente pi: https://github.com/earendil-works/pi

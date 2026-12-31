# netprojects/Qwen3.8-27B-opencode-MLX-8bit

## Resumen

Qwen3.8-27B-opencode-MLX-8bit es una build cuantizada en MLX de 8 bits del modelo Qwen3.8-27B ajustado mediante LoRA por harness-hub para operar como modelo de agente de programacion en OpenCode. El autor de esta conversion es netprojects, que empaqueta el adaptador fusionado con el modelo base y lo convierte a MLX con mlx-vlm, conservando el codificador de vision y la capa MTP de Qwen. La variante esta pensada para Apple Silicon y se distribuye en safetensors cuantizado (capas lineales en 8 bits, cuantizacion afin por grupos de 64) con un tamano de repositorio de 30,0 GB.

El ajuste original se entreno con aprendizaje por refuerzo (AsyncGRPO en TRL) para tareas de ingenieria de software y de terminal. Segun los resultados publicados por harness-hub, con el modo de razonamiento desactivado el modelo mejora SWE-bench Pro (hard 51) del 35,3 % al 51,0 % y Terminal-Bench 2.1 del 46,4 % al 52,4 % respecto al modelo base. Su interes practico es que ofrece comportamiento de agente de codigo sin activar las etiquetas think, generando aproximadamente una sexta parte de tokens que el modelo base en su esfuerzo maximo de razonamiento.

La relevancia de esta build concreta es que es la variante de mayor fidelidad respecto a bf16 utilizable en equipos de 64 GB o mas, con un 99,2 % de coincidencia en el siguiente token frente a bf16 y una divergencia KL de 0,0004. El pipeline declarado es image-text-to-text, por lo que admite entradas de texto e imagen mediante mlx-vlm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen) con capa MTP; adaptador LoRA fusionado sobre Qwen3.8-27B |
| Parametros totales | no disponible (nombre de modelo con 27B; recuento de parametros sin verificar según el repositorio) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8 bits, cuantizacion afin con grupo de 64 (variantes familiares: 3, 4, 6 y 8 bits y bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx); GGUF disponible en repositorios separados del mismo autor |

Otros datos del repositorio: modelo base harness-hub/Qwen3.8-27B-opencode-adapted (revision b4171c0) fusionado sobre Qwen/Qwen3.8-27B (revision 3756181); tamano del repo 30,0 GB; 155 descargas y 1 like en el momento de la consulta; creado el 18 de noviembre de 2026 y actualizado el 30 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal con codificador de vision y una capa MTP (multi-token prediction) que la conversion MLX conserva, segun indica la model card. Sobre ese base, harness-hub entreno un LoRA con aprendizaje por refuerzo usando AsyncGRPO de TRL, orientado a que el modelo funcionase como el motor detras del agente de programacion OpenCode en tareas de ingenieria de software y de terminal. El adaptador resultante se fusiona en el modelo base y se convierte a MLX con mlx-vlm, cuantizando las capas lineales a 8 bits con cuantizacion afin y grupo de 64.

El tokenizador y la plantilla de chat son los de harness-hub, sin modificar, con el mismo vocabulario y formato de llamadas a herramientas que Qwen3.8-27B; las llamadas a herramientas usan el formato XML de Qwen. El adaptador se entreno y evaluo con el razonamiento desactivado, de modo que la practica recomendada es mantener las etiquetas think desactivadas en despliegue. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, que se remiten a la tarjeta original del adaptador.

Como control de calidad de la cuantizacion, el autor publica metricas frente a bf16 para toda la familia de builds: el 8 bits conserva un 99,2 % de coincidencia en el siguiente token con KL 0,0004; el 6 bits, 98,7 % y KL 0,0014; el 4 bits, 96,7 % y KL 0,0203; el 3 bits, 93,4 % y KL 0,0812.

## Capacidades

- Generacion de texto conversacional en formato multiturno.
- Entrada de imagen junto con texto (pipeline image-text-to-text), utilizable con mlx-vlm para interpretar capturas, errores de terminal o diagramas.
- Razonamiento y resolucion de tareas de programacion: la tarjeta reporta mejoras en SWE-bench Pro y Terminal-Bench 2.1 frente al modelo base.
- Comportamiento de agente de codigo y ejecucion de tareas de varios pasos en el arnes de OpenCode.
- Llamadas a herramientas en el formato XML de Qwen, con plantilla de chat compatible con el modelo base.
- Modo de razonamiento (etiquetas think) tecnicamente presente en la plantilla, pero el adaptador se entreno y evalua con el desactivado; la recomendacion del autor es mantenerlo apagado.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio y vision mas alla de imagen-texto: no disponible.

## Casos de uso

- Agente de programacion local en OpenCode: servir el modelo con `mlx_lm.server` en el puerto 8000 con `enable_thinking: false` y registrar el proveedor local en `~/.config/opencode/opencode.json`; el modelo se uso para depurar pruebas fallidas (por ejemplo, "Find out why the tests in tests/test_parser.py fail and fix the bug") en un flujo real de terminal.
- Depuracion asistida con capturas de pantalla: enviar a mlx-vlm una imagen de la terminal y preguntar por el error mostrado; el codificador de vision se conserva en la conversion, lo que permite analizar salidas de compilacion, trazas o interfaces.
- Automatizacion de tareas de mantenimiento de repositorios en una estacion Mac: con el modo de razonamiento apagado, el modelo consume aproximadamente una sexta parte de los tokens del modelo base en su esfuerzo maximo, lo que reduce latencia y coste por tarea en bucles de agente.
- Asistencia interactiva a desarrolladores en equipos de 64 GB o mas: la build de 8 bits es la mas fiel a bf16 dentro de Apple Silicon (99,2 % de coincidencia en el siguiente token), adecuada cuando la precision importa mas que el tamano, por ejemplo en revisiones de codigo o edicion de archivos.
- Integracion con LM Studio en modo MLX: la etiqueta lm-studio del repositorio indica soporte en esta interfaz, util para prototipado y pruebas manuales fuera de un arnes de agente.
- Uso programatico desde Python con mlx-lm para generacion de fragmentos cortos, como funciones de conversion de unidades o utilidades de parsing, con `generate` y un limite de tokens configurable.
- Despliegue en Mac de 48 GB con baja perdida de fidelidad: si el equipo no llega a 30 GB de pesos, la variante de 6 bits (23,1 GB, 98,7 % de coincidencia con bf16) es la recomendada por el autor para el mismo uso.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador respecto al modelo base, evaluados en OpenCode con el razonamiento desactivado:

| Benchmark | Modelo base | Qwen3.8-27B-opencode-adapted |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % |

Ademas, el autor afirma que con el razonamiento apagado el adaptador iguala al modelo base con el razonamiento en su esfuerzo maximo generando aproximadamente una sexta parte de los tokens.

Metricas de fidelidad de la cuantizacion frente a bf16 (comunes a la familia de builds MLX del autor):

| Build | Tamano | Coincidencia en el siguiente token respecto a bf16 | KL frente a bf16 |
|---|---|---|---|
| MLX 6 bits (recomendada) | 23,1 GB | 98,7 % | 0,0014 |
| MLX 8 bits (esta build) | 30,0 GB | 99,2 % | 0,0004 |
| MLX 4 bits | 16,3 GB | 96,7 % | 0,0203 |
| MLX 3 bits | 13,8 GB | 93,4 % | 0,0812 |
| MLX bf16 | 55,6 GB | referencia | referencia |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales para esta build.

## Requisitos de hardware

- Entorno: exclusivamente Apple Silicon con el framework MLX; no es una build para GPU NVIDIA.
- Memoria unificada recomendada: 64 GB o mas para esta build de 8 bits, segun la tabla de compatibilidad del autor (la descarga ocupa como maximo aproximadamente el 60 % de la memoria del equipo).
- Alternativas segun memoria: 48 GB con la build de 6 bits (23,1 GB); 32 GB con la de 4 bits (16,5 GB en la variante LayerFit); 24 GB con la de 3 bits (13,1 GB en la variante LayerFit); 128 GB para bf16 (55,6 GB).
- Variantes GGUF para llama.cpp, Ollama y LM Studio: Q8_0 (29,0 GB) para 64 GB o mas; Q6_K (22,4 GB) para 48 GB; Q4_K_M (16,8 GB) para 32 GB; Q3_K_M (13,5 GB) para 24 GB; IQ2_M (10,2 GB) como opcion ajustada para 16 GB.
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI mediante `mlx_lm.server`) y mlx-vlm para entradas de imagen; LM Studio en modo MLX; adaptador LoRA separado de 638 MB para mlx-lm si se quiere aplicar sobre cualquier build MLX de Qwen3.8-27B.
- Ajuste de memoria: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para dar mas memoria a la GPU en el caso de 16 GB, con efecto hasta el reinicio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted MLX 8 bits (esta build) | 27B (sin verificar) | no disponible | SWE-bench Pro 51,0 %; Terminal-Bench 2.1 52,4 % | Apache 2.0 | Hugging Face, 30,0 GB |
| Qwen3.8-27B-opencode-adapted MLX 6 bits | 27B (sin verificar) | no disponible | 98,7 % de coincidencia con bf16; KL 0,0014 | Apache 2.0 | Hugging Face, 23,1 GB |
| Qwen3.8-27B-opencode-adapted GGUF Q8_0 | 27B (sin verificar) | no disponible | no disponible | Apache 2.0 | Hugging Face, 29,0 GB |
| Qwen3.8-27B (modelo base) | 27B (sin verificar) | no disponible | SWE-bench Pro 35,3 %; Terminal-Bench 2.1 46,4 % | no disponible | Hugging Face |

La familia completa incluye builds MLX de 3, 4, 6 y 8 bits, bf16, adaptador LoRA y varias cuantizaciones GGUF del mismo autor. No se dispone de datos para comparar con modelos de otros desarrolladores de la misma categoria.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con el razonamiento desactivado; activar las etiquetas think puede degradar el comportamiento esperado y el autor recomienda mantenerlo apagado.
- La build depende de MLX y de Apple Silicon; no es directamente ejecutable en GPU NVIDIA ni en Linux x86 sin recurrir a las variantes GGUF.
- La cuantizacion a 8 bits introduce una divergencia minima pero no nula frente a bf16 (KL 0,0004); en tareas sensibles a la precision, la referencia es la build bf16 de 55,6 GB.
- Los datos de rendimiento publicados proceden del autor del adaptador y se limitan a dos benchmarks de tareas de agente; no hay evaluaciones independientes recogidas en la informacion disponible.
- No se detallan los idiomas soportados ni la longitud de contexto; no deben asumirse capacidades multilingues o ventanas largas sin verificar la tarjeta de Qwen3.8-27B.
- El recuento de parametros del repositorio esta marcado como sin verificar y no debe usarse para inferir el tamano de pesos o la VRAM.
- Riesgo de alucinacion en codigo y en afirmaciones sobre APIs o repositorios no documentados, comun a modelos de este tipo; conviene ejecutar las pruebas del proyecto antes de aceptar cambios.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial; los requisitos concretos de atribucion y distribucion deben revisarse en el texto de la licencia.
- El modelo base y el adaptador original pertenecen a terceros (Qwen y harness-hub); las condiciones de uso deben cumplirse tambien en su origen.

## Enlaces

- Repositorio de esta build: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build MLX de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build MLX de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build MLX bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Variantes LayerFit MLX 3 y 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit y https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Cuantizaciones GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Agente OpenCode: https://opencode.ai
- Catalogo del autor: https://huggingface.co/netprojects

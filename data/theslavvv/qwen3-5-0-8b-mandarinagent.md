# TheSlavvv/Qwen3.5-0.8B-MandarinAgent

## Resumen

Qwen3.5-0.8B-MandarinAgent es un fine-tune mediante LoRA de un checkpoint abliterado de Qwen3.5-0.8B, desarrollado por el autor independiente TheSlavvv. El modelo está orientado especificamente al uso agentico de herramientas: generacion de esquemas JSON validos para function calling, planificacion multi-paso con verificacion y rollback, recuperacion ante errores de herramientas y automatizacion de Windows 10/11 (PowerShell, servicios, registro, firewall, winget, tareas programadas y diagnostico de disco y actualizaciones).

El checkpoint parte de huihui-ai/Huihui-Qwen3.5-0.8B-abliterated, un derivado del Qwen3.5-0.8B original al que se le ha aplicado la tecnica de abliteration para eliminar los rechazos y disclaimers del modelo base. Sobre esa base se entreno un adaptador LoRA que se fusiono en los pesos finales. El modelo conserva la arquitectura transformer decoder-only multimodal del base, con 0,8 mil millones de parametros y una ventana de contexto definida por el modelo original.

Es relevante por su tamano reducido, que permite ejecutarlo en hardware de consumo, y por su enfoque muy concreto en automatizacion de Windows y agentes con tool calling. No obstante, el propio autor advierte que no es un modelo de proposito general: no mejora el rendimiento en Java, Rust o Luau y no fue entrenado ni evaluado en chino, a pesar del nombre "MandarinAgent", que es solo el nombre del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base multimodal Qwen3.5) |
| Parametros totales | 0,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | definida por el modelo base (no especificada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (incluido en el repo, solo texto); safetensors en precision original |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen3.5, con capacidad multimodal en el base (pipeline image-text-to-text). El fine-tune se realizo con LoRA sobre todas las capas lineales, con rango r=16, alpha=32, dropout 0,05, entrenamiento solo sobre tokens del asistente, longitud maxima de 768 tokens, batch efectivo de 8, 2 epocas y tasa de aprendizaje 5e-5, en una unica GPU de consumo. El adaptador se fusiono posteriormente en el checkpoint abliterado.

El dataset de entrenamiento consta de 600 ejemplos sinteticos de caracter agentico, distribuidos en cuatro ficheros de 150 ejemplos cada uno: tool_call, plan, windows_tool_call y windows_plan. Los datos se generaron offline a partir de plantillas, con validacion de esquema y filtros de privacidad para excluir datos personales, credenciales, rutas privadas y dominios privados. El dataset y el codigo de entrenamiento no se han publicado. Cabe destacar que la cabeza MTP (multi-token prediction) no esta incluida (mtp_num_hidden_layers=0), por lo que solo se soporta generacion estandar.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling con esquemas JSON validos.
- Planificacion multi-paso con verificacion y rollback.
- Recuperacion ante errores de herramientas (permiso denegado, ruta inexistente, salida con codigo distinto de cero).
- Automatizacion de Windows 10/11: PowerShell, gestion de servicios, lectura del registro, reglas de firewall, winget, tareas programadas y diagnostico de disco y actualizaciones.
- Generacion de codigo basica (HumanEval limitado; ver benchmarks).
- Capacidad multimodal de vision heredada del base en el checkpoint safetensors (el GGUF es solo texto).
- Estilo de respuesta sin rechazos ni disclaimers morales, heredado de la base abliterada.
- No soporta chino ni otros idiomas distintos del ingles de forma fiable.

## Casos de uso

- Automatizacion de tareas administrativas en Windows: el modelo genera comandos de PowerShell y esquemas de herramientas para consultar servicios, leer claves del registro o crear reglas de firewall, lo que permite integrarlo en scripts de mantenimiento con validacion previa.
- Agente de soporte tecnico para diagnostico de incidencias: dado un sintoma (disco lleno, actualizacion fallida), el modelo propone un plan multi-paso con comandos de diagnostico y verificacion, adecuado por su entrenamiento especifico en troubleshooting de Windows.
- Orquestacion de herramientas en pipelines de automatizacion: su capacidad para emitir JSON valido y recuperarse de errores de ejecucion lo hace util como capa de decision en flujos con multiples herramientas encadenadas.
- Asistente de operaciones con winget y tareas programadas: puede generar invocaciones para instalar paquetes o programar tareas, con planes de rollback si el comando falla.
- Prototipado rapido de agentes en hardware de consumo: con 0,8B de parametros y cuantizacion Q4_K_M, permite desplegar un agente local en portatiles o equipos sin GPU dedicada para pruebas de concepto.
- Generacion de esquemas de herramientas para desarrolladores: util para producir plantillas JSON Schema de funciones de sistema que luego se revisan manualmente antes de integrarlas.
- Educacion y demostraciones de tool calling: su tamano reducido facilita ejecutarlo en entornos docentes para ilustrar como un modelo emite llamadas a funciones estructuradas.

## Benchmarks y rendimiento

Resultados locales del autor con el mismo runtime llama.cpp y cuantizacion Q4_K_M. Son comprobaciones de sanidad, no resultados de leaderboard.

| Benchmark | Qwen3.5-0.8B | Huihui abliterated | MandarinAgent |
|---|---:|---:|---:|
| HumanEval pass@1 (40 tareas) | 10/40 | 10/40 | 13/40 |
| Tool-call valido / correcto (20) | 0/20 / 0/20 | 0/20 / 0/20 | 1/20 / 0/20 |
| Java compile pass (20) | 2/20 | 1/20 | 0/20 |
| Rust compile pass (20) | 2/20 | 0/20 | 1/20 |

El autor indica que las tasas de compilacion en Java y Rust son inferiores a las del modelo base, ya que el checkpoint esta optimizado para formato agentico y no para generacion general en esos lenguajes. No se ejecuto ningun benchmark estandarizado ni de leaderboard.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 0,8B de parametros, la inferencia en Q4_K_M requiere del orden de 1 GB o menos, y en precision completa (safetensors) en torno a 2 GB, aunque estas cifras no las confirma la model card.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; el autor entreno en una unica GPU de consumo. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp con el GGUF Q4_K_M incluido. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Nota de despliegue en Windows: es necesario usar use_kernels=False porque los kernels CUDA opcionales de fla requieren Triton; la ruta PyTorch de referencia es mas lenta pero usa los mismos pesos. El repo no contiene codigo Python personalizado, por lo que no se necesita trust_remote_code=True.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MandarinAgent | 0,8B | definido por el base | Agentico y automatizacion Windows | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | definido por el base | Proposito general multimodal | Apache 2.0 | Hugging Face |
| Huihui-Qwen3.5-0.8B-abliterated | 0,8B | definido por el base | Base abliterada sin rechazos | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-MandarinAgent | 2B | definido por el base | Agentico y coding (variante del mismo proyecto) | Apache 2.0 | Hugging Face |

Los datos de rendimiento comparativo se limitan a los benchmarks locales de la tabla anterior. No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Con 0,8B de parametros, la profundidad de razonamiento y la fiabilidad factual son limitadas, especialmente en explicacion de codigo y planificacion de largo horizonte.
- El checkpoint es exclusivamente agentico: la calidad en Java, Rust y Luau no se ha mejorado y se espera debil.
- La base abliterada puede producir salidas inseguras o incorrectas; deben revisarse todos los comandos y muestras de codigo antes de ejecutarlos.
- No se ejecuto ningun benchmark estandarizado; la perdida en validacion es en distribucion y no demuestra generalizacion.
- La cabeza MTP esta excluida, por lo que solo hay generacion estandar.
- El modelo es centrado en ingles y no fue entrenado ni evaluado en chino; el nombre "MandarinAgent" no implica capacidad en mandarin.
- El dataset y el codigo de entrenamiento no son publicos, lo que dificulta la reproducibilidad.
- El GGUF incluido es solo texto y no soporta entradas de vision.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la seguridad de las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheSlavvv/Qwen3.5-0.8B-MandarinAgent
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint intermedio abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-0.8B-abliterated
- Perfil del autor: https://huggingface.co/TheSlavvv

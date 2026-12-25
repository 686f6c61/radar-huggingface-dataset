# ToughItOut/brainproject-bmind-qwen3-4b

## Resumen

BrainProject Flagship 1.58-Bit `.bmind` Mind Zoo es una coleccion de nueve adaptadores especializados publicada por el usuario ToughItOut sobre el modelo base Qwen/Qwen3-4B (revision `1cfa9a7208912126459214e8b04321603b3df60c`). Cada adaptador es un LoRA de rango 4 o 16 cuantizado en formato ternario de 1,58 bits (estilo BitNet), empaquetado en un archivo propietario `.bmind` de entre 2,038 MB y 7,958 MB. El conjunto completo ocupa 24,261 MB, lo que el autor presenta como 61,8 veces menos que unos LoRA de rango 16 en FP32.

El objetivo declarado es ofrecer "mentes" especializadas y diales de esfuerzo (por ejemplo `quick`, `balanced`, `deliberate`, `math_qat_r16` o `code`) que se pueden intercambiar en caliente en el entorno propio del autor (Studio v2 / CLI `bmind`). Entre las capacidades reclamadas estan razonamiento matematico, generacion de codigo Python, scripting de Blender (`bpy`) y C# para Godot. La propuesta es relevante para quien investigue adaptadores extremadamente comprimidos con entrenamiento QAT ternario, DPO y computo en tiempo de prueba, aunque la disponibilidad real de pesos, documentacion y trazabilidad es muy limitada: el repositorio ocupa 0.0 GB, no hay descargas ni likes y no se especifican los idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-4B; pesos ternarios (1,58-bit, estilo BitNet) empaquetados en `.bmind` |
| Parametros totales | No disponible para los adaptadores; modelo base Qwen3-4B con 4.000 millones de parametros (denominacion del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la documentacion del adaptador; la ventana corresponde a la del modelo base Qwen3-4B |
| Tipos de cuantizacion | Ternaria 1,58-bit (BitNet) para los pesos LoRA; el modelo base se usa segun su propia cuantizacion |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Archivos `.bmind` propietarios (2,038 MB para rango 4 y 7,958 MB para rango 16); el CLI `bmind` permite desempaquetar a un directorio LoRA PEFT estandar |

## Arquitectura y entrenamiento

Cada especialista es un adaptador LoRA inyectado sobre Qwen3-4B, con rangos r=4 (ocho de los nueve archivos) y r=16 (el adaptador `bitlora_qat_r16_math.bmind`). Los pesos del adaptador se almacenan en formato ternario de 1,58 bits, lo que explica el tamano de 2,038 MB para r=4 frente a los 66,13 MB de un LoRA BF16 de rango 16 citados por el autor. El paquete `.bmind` aplica una "ganancia corregida" (`alpha_eff`) para que el escalado efectivo del adaptador pueda ajustarse como dial de esfuerzo en tiempo de inferencia.

El entrenamiento combina, segun las etiquetas y la model card, cuantizacion consciente del entrenamiento (QAT), DPO y evaluaciones orientadas a computo en tiempo de prueba. La model card cita pruebas sobre conjuntos propios ("Fresh Math", "Blind-160 Lockbox", "E1.9 96-task Python split", "E27 Booking scenes", "E28 k=4 break recall", "infam_24" y verificadores headless de .NET 8 / Godot 4.6.3), sin publicar composicion del dataset, numero de tokens ni detalles de hiperparametros. No hay informacion verificable sobre el proceso de generacion de datos ni sobre si el modelo base fue modificado.

## Capacidades

- Razonamiento matematico: el autor reporta 127/256 en "Fresh Math" con el adaptador de r=16 (empate estadistico con un LoRA BF16 de r=16 de 66,13 MB) y 144/256 en la variante `quick_r4_peak`.
- Modo de deliberacion controlable: el parametro `alpha` actua como dial de esfuerzo (`quick`, `balanced`, `deliberate`), con reducciones de tokens reportadas (por ejemplo, -19,1% de tokens frente a la base en `c26_balanced`).
- Generacion de codigo Python: 79,2% en el split Python de 96 tareas "E1.9", segun la model card.
- Generacion de script de Blender (`bpy`): el autor reporta 0/48 fallos de `bpy.ops.scene.new` frente a 36/48 de la linea base y mejora de 0/24 a 8/24 en la tarea "infam_24".
- Generacion de C# para Godot: reduccion de truncamientos de 20 a 8 y de errores de sintaxis de 18 a 8 con el verificador headless .NET 8 / Godot 4.6.3.
- Escenarios de reserva ("booking"): 23/32 escenas y 87/96 decisiones (90,6%) con `bitlora_qat_r4_booking.bmind`.
- Recuperacion pasiva en contexto: 46/48 en "E28 k=4 break recall" con el adaptador de matematicas r=16.
- Soporte de tool calling, agentes, vision, audio y capacidades multilingues: no disponibles en la informacion proporcionada; dependen de lo que ofrezca el modelo base Qwen3-4B.

## Casos de uso

- Tutor de matematicas con presupuesto de computo ajustable: usar `quick_r4_peak.bmind` con `alpha=0.47` para respuestas rapidas en pantalla y cambiar a `math_qat_r16` cuando el usuario pida pasos detallados, todo sobre el mismo modelo base Qwen3-4B sin recargar pesos.
- Asistente de codigo Python en IDE: el adaptador `code_r4_proj1.bmind` esta entrenado sobre un split de 96 tareas Python y ocupa 2,038 MB, por lo que se puede distribuir junto al modelo base en portatiles con GPU modesta.
- Automatizacion de escenas en Blender desde lenguaje natural: `blender_bpy_v2_r4_proj1.bmind` reduce los fallos de API `bpy.ops.scene.new` a cero en la evaluacion del autor, lo que lo hace util para generar scripts de construccion de escenas que luego se validan en Blender.
- Generacion de scripts C# para proyectos Godot: `godot_csharp_r4_proj1.bmind` reduce truncamientos y errores de sintaxis en un verificador headless .NET 8 / Godot 4.6.3, un flujo habitual en prototipado de juegos 2D.
- Gestion de reservas o formularios conversacionales: `booking_qat_r4_booking.bmind` alcanza el 90,6% de decisiones correctas en 96 decisiones de reserva segun el autor, adecuado para validar un bot de reservas con verificacion humana.
- Investigacion en cuantizacion ternaria: los archivos `.bmind` sirven como material para reproducir estudios de QAT 1,58-bit sobre LoRA, desempaquetando a PEFT con `bmind unpack` y comparando diales `alpha` frente a LoRA BF16.
- Despliegue con intercambio en caliente de especialistas: el CLI `bmind` y Studio v2 permiten cambiar entre nueve adaptadores que suman 24,261 MB, util en entornos con VRAM limitada donde no cabe cargar varios modelos completos.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes; corresponden a conjuntos privados o propios y no son comparables con benchmarks publicos como MMLU o HumanEval.

| Adaptador | Metrica reportada | Resultado | Referencia citada |
|---|---|---|---|
| `quick_r4_peak` | Fresh Math | 144/256 (p=0,0433 vs ruido ortogonal) | - |
| `quick_r4_peak` | Blind-160 Lockbox | 81/160 (+28/-4 vs base, p=1,9e-5) | Base Qwen3-4B |
| `c26_balanced` | Blind-160 @768 | 86/160 (p=0,00017) | Base a 768 tokens |
| `gen1_r4_proj1` | Fresh Math (256) | 127/256 a 2,14 MB | 128/256 BF16 a 66,13 MB (p=1,0000) |
| `bitlora_qat_r4_booking` | E27 Booking | 23/32 escenas, 87/96 decisiones (90,6%, p=0,0041) | BF16 Gen 1 |
| `bitlora_qat_r16_math` | Fresh Math | 127/256 (empate con BF16 p=1,00) | LoRA BF16 r=16 (66,13 MB) |
| `bitlora_qat_r16_math` | E28 k=4 recall | 46/48 | - |
| `code_r4_proj1` | E1.9 Python (96 tareas) | 79,2% | - |
| `blender_bpy_v2_r4_proj1` | Fallos `bpy.ops.scene.new` | 0/48 (antes 36/48) | - |
| `blender_bpy_v2_r4_proj1` | infam_24 con tarjetas de API | 8/24 (antes 0/24, p=0,0078) | - |
| `godot_csharp_r4_proj1` | Truncamientos / errores de sintaxis | 20->8 y 18->8 | Verificador .NET 8 / Godot 4.6.3 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, MT-Bench) en la informacion disponible.

## Requisitos de hardware

- Modelo base Qwen3-4B: los tamanos tipicos de inferencia para 4.000 millones de parametros rondan los 8 GB en BF16, 4-5 GB en cuantizacion de 8 bits y 2,5-3 GB en cuantizacion de 4 bits; no hay cifras publicadas para esta ficha.
- Adaptadores: entre 2,038 MB (r=4) y 7,958 MB (r=16); el zoo completo suma 24,261 MB, aunque solo se carga el especialista seleccionado en cada momento.
- Un adaptador r=4 ternario cabe junto a una cuantizacion de 4 bits del modelo base en GPUs consumer con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070); no hay mediciones oficiales de VRAM proporcionadas.
- Para BF16 del modelo base se recomienda una GPU con 16-24 GB (RTX 4090, A5000, L40S, A100 40 GB) o una A100/H100 para servir a varios usuarios.
- Opciones de despliegue: el flujo documentado es Studio v2 (`start_swappable_chat.ps1` / `brainproject-studio --backend swappable`) y el CLI `bmind`; tambien es posible desempaquetar a un directorio PEFT LoRA y cargarlo con cualquier libreria que soporte PEFT, siempre que el runtime del modelo base sea compatible. No se documenta integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se cita una reduccion del 19,1% de tokens en `c26_balanced` frente a la base a 768 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrainProject `.bmind` sobre Qwen3-4B | 4B base + adaptador de 2,038-7,958 MB | No disponible (base Qwen3-4B) | Metricas privadas del autor; sin benchmarks publicos | Apache-2.0 | Repositorio HF con 0 GB subidos, 0 descargas |
| LoRA BF16 r=16 sobre Qwen3-4B (citado por el autor) | 4B base + 66,13 MB de adaptador | El del base | 128/256 en Fresh Math segun el autor | Depende del autor | No disponible |
| Qwen3-4B sin adaptar | 4B | El del base | Referencia de la propia familia Qwen3 | Apache-2.0 | Publico en Hugging Face |
| BitNet b1.58 (familia de modelos ternarios de Microsoft) | Varios tamanos (no directamente comparables) | No disponible | Enfoque de investigacion distinto (preentrenamiento ternario, no adaptadores) | No disponible | Repositorios de Microsoft Research |

No hay otros adaptadores ternarios 1,58-bit sobre Qwen3-4B publicados y comparables en la informacion disponible.

## Limitaciones y advertencias

- Repositorio vacio o casi vacio: el tamano del repo es 0,0 GB, con 0 descargas y 0 likes; los nueve archivos `.bmind` descritos en la model card no estan disponibles para descarga directa en Hugging Face.
- Formato propietario: los pesos solo se pueden cargar con el CLI `bmind` o Studio v2 del autor; sin esa herramienta no se pueden inspeccionar ni convertir.
- Metricas no reproducibles: todos los benchmarks son conjuntos propios("Fresh Math", "E27", "E28", "infam_24", etc.) sin descripcion del dataset ni del protocolo de evaluacion; no equivalen a MMLU, HumanEval o GSM8K.
- Idiomas no especificados: la ficha de Hugging Face indica "no disponibles"; las capacidades multilingues dependen por completo del modelo base.
- Sesgos y alucinaciones: no hay evaluacion de sesgos ni de tasas de alucinacion publicada; los LoRA de r=4 con pesos ternarios incrementan el riesgo de degradacion fuera de los dominios de entrenamiento.
- Licencia: los adaptadores declaran Apache-2.0, coherente con Qwen3-4B, pero los archivos `.bmind` no incluidos complican la verificacion de cumplimiento en produccion.
- Sin soporte documentado de herramientas de despliegue estandar (vLLM, TGI, llama.cpp, Ollama); el despliegue en servidor requeriria desempaquetar a PEFT y construir un pipeline propio.
- El nombre `bitlora` y las etiquetas "1,58-bit" describen la cuantizacion de los pesos del adaptador, no del modelo base: el ahorro de memoria solo aplica al adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/ToughItOut/brainproject-bmind-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.

# Shockem/Qwen4-35b-A3B-Coder-NVFP4-Basalt

## Resumen
Qwen4-35B-A3B-Coder-NVFP4-Basalt es un ajuste fino de codigo y eficiencia de razonamiento sobre el modelo base `Qwen/Qwen4-35B-A3B`, publicado por el usuario Shockem en Hugging Face. El modelo se empaqueta como un unico fichero NVFP4 en formato `.basalt` (Basalt v2, 20 secciones), pensado para cargarse directamente en el servidor y runtime Basalt, y cuenta tambien con un LoRA PEFT companion de 62 MiB para inferencia sin ruido de cuantizacion.

El objetivo declarado es mejorar la precision y fiabilidad en generacion de codigo manteniendo el razonamiento en cadena de pensamiento conciso, reduciendo los ciclos de sobrepensamiento sin degradar el seguimiento de instrucciones, el tool calling ni la salida estructurada. Es relevante para desarrolladores que despliegan modelos de codigo en produccion y necesitan reducir tokens de pensamiento (hasta un 29-32% segun el autor) manteniendo la tasa de acierto en benchmarks de programacion.

El paquete pesa 68.9 GB en el repositorio y el fichero `.basalt` principal ocupa 32.040 GiB. La arquitectura subyacente es la del modelo base Qwen4-35B-A3B, aunque el autor no detalla su configuracion completa en la model card. Licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de Qwen/Qwen4-35B-A3B (no especificada en detalle); el empaquetado incluye torre de vision, capa MTP y DFlash2 speculative drafter |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | 3B (A3B, segun el identificador del modelo base) |
| Longitud de contexto | no disponible oficialmente; el ejemplo de configuracion usa `max-context: 16384` |
| Tipos de cuantizacion | NVFP4 (expertos enrutados calibrados por activacion), `dense_i8` en proyecciones de atencion, `head_i8`, `hc_fp8`; KV en fp16 en el ejemplo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, 20 secciones) y PEFT LoRA (companion de 62 MiB) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen4-35B-A3B` y se ajusta mediante LoRA sobre proyecciones de atencion unicamente (`r=16`, `alpha=32`, 190 proyecciones de atencion y Gated DeltaNet). El entrenamiento combina RLVR con verificacion de ejecucion sobre tareas Python (EvalPlus, MBPP, CodeContests, KodCode y particiones de razonamiento/codigo derivadas de OpenFrontier) mas anclas de replay. El autor indica que las suites de evaluacion permanecieron estrictamente excluidas del entrenamiento.

La version v18 se construye como un "soup" de dos trayectorias RLVR hermanas (`0.70 × v17-r2 + 0.30 × v17-r1`), segun el autor superior a cada checkpoint individual en precision de codigo, programacion competitiva y eficiencia de tokens de pensamiento. Un detalle tecnico destacable es el folding directo en FP32 hacia `dense_i8` de Basalt sobre el pack calibrado `Qwen4-35B-A3B-NVFP4.basalt`, que segun el autor conserva el 100% del delta medio del LoRA frente a atenuaciones del ~48% con un paso intermedio BF16. Se conservan intactos los expertos NVFP4, el DFlash2 speculative drafter, la capa MTP, la torre de vision, `head_i8` y `hc_fp8`.

## Capacidades
- Generacion de codigo en Python y resolucion de tareas de programacion competitiva (CodeContests, HumanEval+, MBPP+).
- Razonamiento en cadena de pensamiento en modo "terse", con reduccion de tokens de pensamiento segun el autor.
- Seguimiento de instrucciones y salida estructurada, segun declaracion del autor.
- Tool calling / function calling, segun declaracion del autor.
- Capacidades heredadas del modelo base: torre de vision y capa MTP incluidas en el pack.
- Decodificacion especulativa mediante DFlash2.

## Casos de uso
- Asistencia de codigo en IDE: el modelo genera y completa funciones Python con un modo de razonamiento conciso, adecuado para autocompletado interactivo donde la latencia por tokens de pensamiento importa.
- Resolucion de problemas de programacion competitiva: entrenado con RLVR sobre CodeContests, MBPP y EvalPlus, orientado a problemas algorítmicos con verificacion por ejecucion.
- Pipelines de CI/CD para generacion de tests: la salida estructurada y el tool calling permiten integrarlo en flujos automatizados de generacion y validacion.
- Agentes de codigo multi-paso: la capa MTP y el DFlash2 speculative drafter aceleran la generacion en flujos iterativos de edicion de codigo.
- Revision de codigo asistida: el modo terse reduce explicaciones largas y se centra en el diagnostico y el parche.
- Analisis de codigo con imagenes: la torre de vision incluida en el pack permite tareas que combinen capturas o diagramas con codigo.
- Despliegue con servidor OpenAI-compatible de Basalt: el ejemplo de configuracion expone un servidor en el puerto 30001 con `reasoning-effort: high`.

## Benchmarks y rendimiento
Datos reportados por el autor, medidos a traves del servidor compatible con OpenAI de Basalt con `reasoning-effort: high`:

| Benchmark | Stock Qwen4 NVFP4 | v18 Standalone `.basalt` | v18 Runtime LoRA (62 MiB) |
|---|---:|---:|---:|
| Full HumanEval+ (164) | no disponible | 149/164 (157 base, 423t) | 148/164 (158 base, 399t) |
| Frozen HumanEval+ 50 + MBPP+ 50 | 89/100 | 94/100 (20 med tw) | 97/100 (18 med tw) |
| Practical Coding (20) | 20/20 (916.5t) | 20/20 (650.8t, -29%) | 20/20 (623.5t, -32%) |
| CodeContests Holdout (100) | 51/100 | 55/100 (2 syn, 849t) | 59/100 (0 syn, 847t) |
| CodeContests Final Unseen (100) | 63/100 | 62/100 (0 syn, 789t) | 62/100 (0 syn, 758t) |
| Combined 200 Unseen Contests | 114/200 | no disponible (tabla truncada) | no disponible (tabla truncada) |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible. La fila "Combined 200 Unseen Contests" aparece truncada en la model card.

## Requisitos de hardware
- VRAM estimada: el fichero `.basalt` ocupa 32.040 GiB, por lo que la inferencia completa requiere al menos ~32 GiB de VRAM mas overhead de KV cache en fp16.
- El ejemplo de configuracion del autor usa `gpu: "0,1"` con `gpu-mode: split`, lo que indica despliegue sobre dos GPUs.
- GPU recomendadas: no especificadas por el autor; por tamano, encaja en GPUs con 32 GiB o mas (por ejemplo A100 40/80 GB, H100, o configuraciones de dos consumer GPUs de 24 GiB en modo split).
- No cabe en una unica consumer GPU de 24 GiB en el formato `.basalt` completo.
- Opciones de despliegue: runtime Basalt (servidor OpenAI-compatible) con el pack standalone o con el LoRA companion sobre `Qwen4-35B-A3B-NVFP4.basalt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor reporta tokens de pensamiento medios por benchmark (por ejemplo 650.8t en Practical Coding frente a 916.5t del stock, un -29%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (datos disponibles) | Licencia | Formato |
|---|---|---|---|---|---|
| Stock `Qwen4-35B-A3B-NVFP4.basalt` | 35B totales / 3B activos | no disponible | 89/100 en Frozen HumanEval+ 50 + MBPP+ 50; 51/100 en CodeContests Holdout; 63/100 en CodeContests Final Unseen | Apache-2.0 (heredada) | Basalt NVFP4 |
| `Qwen4-Terse-Coder-v18` (este modelo) | 35B / 3B activos | no disponible | 94-97/100 en Frozen HumanEval+ 50 + MBPP+ 50; 55-59/100 en CodeContests Holdout; 62/100 en CodeContests Final Unseen | Apache-2.0 | Basalt NVFP4 + LoRA |
| `Qwen4-Coder-v10-NVFP4.basalt` (release previa) | 35B / 3B activos | no disponible | 144/164 en Full HumanEval+; 19/20 en Practical Coding; 53/100 en CodeContests Holdout | Apache-2.0 | Basalt NVFP4 |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- El autor declara que es un proyecto experimental activo; no se garantiza estabilidad en produccion.
- La model card no detalla los idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion no cuantificado; como modelo de codigo, la verificacion por ejecucion sigue siendo necesaria en produccion.
- El rendimiento en CodeContests Final Unseen (62/100) es ligeramente inferior al del stock (63/100), por lo que la mejora no es uniforme en todos los benchmarks.
- El pack `.basalt` es especifico del runtime Basalt; no se ofrece version GGUF ni safetensors estandar, lo que limita el despliegue en vLLM, llama.cpp u Ollama.
- La cuantizacion NVFP4 puede introducir diferencias respecto al modelo en precision completa; el autor recomienda el LoRA companion para inferencia sin ruido de cuantizacion.
- La fila de benchmarks "Combined 200 Unseen Contests" esta truncada en la model card, por lo que no se puede verificar el resultado agregado.
- Licencia Apache-2.0 permitida para uso comercial, pero sin garantias ni soporte declarados por el autor.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Shockem/Qwen4-35b-A3B-Coder-NVFP4-Basalt
- LoRA companion: https://huggingface.co/Shockem/Qwen4-35b-A3B-Terse-Coder-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.

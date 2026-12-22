# Xylolabs/Qwen-Drive-1.0-4B-QC

## Resumen

Qwen-Drive-1.0-4B-QC es un paquete de binarios de contexto precompilados para el Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`) de Qualcomm, distribuido por Xylolabs y derivado del modelo Qwen/Qwen-Drive-1.0-4B. Se ejecuta sobre ONNX Runtime con el backend `onnxruntime-qnn` (QNN 2.53.0) y esta orientado a la placa QCS6490 DragonWing, un SoC de borde para automocion.

El modelo base es un VLM multimodal nativo de 4B construido sobre la arquitectura de Qwen3.5 vision-language, al que se anaden dos modulos externos: una cabeza de percepcion BEV (deteccion 3D, prediccion de ocupacion semantica y segmentacion de mapa BEV) y un Planning Expert que genera trayectorias del ego mediante flow matching. El repositorio empaqueta las tres etapas del pipeline: codificador de vision de 24 capas a 512x288 en W8A16, VLM hibrido Gated DeltaNet + GQA de 32 capas en W4A16 y un planificador de 32 capas en W8A16.

Su relevancia radica en que permite ejecutar un modelo de conduccion autonoma completo en hardware de borde con 829,7 MB de RSS y un pico termico de 46,5 C, sin GPU dedicada, lo que habilita prototipado e integracion en plataformas embebidas de vehiculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM hibrido Gated DeltaNet + GQA (32 capas) con codificador de vision de 24 capas y planificador flow-matching de 32 capas |
| Parametros totales | 4B (modelo base Qwen-Drive-1.0-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (vision encoder y planificador), W4A16 + W8A16 (VLM y LM head) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN Hexagon HTP (ONNX Runtime) |
| Libreria | onnxruntime / onnxruntime-qnn |
| Tamano del repo | 5,3 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | QCS6490 DragonWing (Hexagon HTP v68, `soc_model=93`, `vtcm_mb=2`) |

## Arquitectura y entrenamiento

El modelo base Qwen-Drive-1.0-4B parte del VLM nativo Qwen3.5-4B sin modificar su arquitectura preentrenada. Sobre esa columna vertebral se acoplan dos modulos: una cabeza de percepcion BEV que realiza de forma conjunta deteccion 3D, prediccion de ocupacion semantica y segmentacion de mapa BEV, y un Planning Expert que condiciona sobre las representaciones del VLM para generar trayectorias futuras del ego mediante flow matching. El VLM original conserva su capacidad de responder preguntas en lenguaje natural sobre la escena de conduccion.

El entrenamiento sigue una receta por etapas que combina supervision de conduccion con datos generales de vision-lenguaje, con reescritura de respuestas, filtrado por consistencia y unificacion de etiquetas entre conjuntos de datos de conduccion. Existen dos variantes del Planning Expert: `planner-sft`, que soporta planificacion directa y razonada, y `planner-rl`, optimizada por recompensa sobre NAVSIM PDMS, WOD-E2E RFS y un termino de desplazamiento. La variante `planner-rl` es la empaquetada en este repositorio y rinde mejor en modo de planificacion razonada.

La exportacion a QNN divide el pipeline en tres etapas con precisiones distintas: el codificador de vision usa W8A16, el VLM usa W4A16 con cabeza LM en W8A16 dividida en dos partes y cuatro shards, y el planificador usa W8A16 en dos shards.

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (VQA) sobre escenas de conduccion.
- Percepcion 3D: deteccion de objetos 3D, prediccion de ocupacion semantica y segmentacion de mapa BEV mediante la cabeza externa.
- Planificacion de movimiento: generacion de trayectorias del ego mediante flow matching con 10 pasos Euler.
- Planificacion razonada: el Planning Expert `planner-rl` opera en modo de razonamiento para generar la trayectoria.
- Comprension visual general heredada del VLM Qwen3.5-4B, preservada mediante entrenamiento conjunto con datos generales de vision-lenguaje.
- Conversacion multimodal image-text-to-text.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- No se documenta modo thinking con etiquetas think en la informacion disponible.

## Casos de uso

- Prototipado de conduccion autonoma en plataforma embebida: el paquete permite ejecutar el pipeline completo (vision, VLM y planificador) en un QCS6490 DragonWing con 829,7 MB de RSS, adecuado para validar algoritmos en vehiculo o en banco de pruebas sin GPU dedicada.
- Asistencia a la percepcion en vehiculo: la cabeza BEV proporciona deteccion 3D, ocupacion semantica y mapa BEV que pueden alimentar modulos de fusion o de supervision en un sistema ADAS.
- Generacion de trayectorias en bucle abierto: el planificador W8A16 produce trayectorias con FDE de 0,48 m y coseno de 0,9982 en el primer paso, util para evaluar planificacion sobre conjuntos como NAVSIM o WOD-E2E.
- Respuesta a preguntas sobre escenas de conduccion: el VLM conserva la capacidad de VQA libre, lo que permite construir interfaces de inspeccion o anotacion asistida de escenas de trafico.
- Evaluacion comparativa de cuantizacion en hardware Qualcomm: el repositorio incluye benchmarks por etapa con paridad frente a FP32, util para medir el impacto de W8A16 y W4A16 en el HTP v68 antes de desplegar.
- Integracion en pipelines de ONNX Runtime con backend QNN: los binarios de contexto precompilados reducen el tiempo de arranque (carga de 944,4 ms en vision y 6,14 s en VLM) y simplifican el despliegue en produccion embebida.
- Investigacion en planificacion razonada: la variante `planner-rl` permite estudiar el efecto del razonamiento explicito en la generacion de trayectorias dentro de un marco VLM unificado.

## Benchmarks y rendimiento

Resultados medidos en QCS6490 DragonWing con ONNX Runtime 1.32.0, `onnxruntime-qnn` 2.9.0 y QNN 2.53.0 (829,7 MB de RSS, pico de 46,5 C):

| Etapa | Precision | Tamano del binario | Rendimiento en QCS6490 DragonWing | Control de calidad |
|---|---|---:|---:|---|
| Codificador de vision (512x288, 144 tokens) | W8A16 | 471,0 MB | 667,2 ms mediana (carga 944,4 ms) | cos 0,8737 frente a FP32 |
| Planificador flow-matching de 32 capas (10 pasos Euler) | W8A16 (2 shards) | 1.069,8 MB | 3.972,4 ms (0,25 Hz, 397,2 ms/paso) | cos paso 0: 0,9982; FDE 0,48 m |
| VLM hibrido de 32 capas (`pp128` / `tg32`, `AR=1`) | W4A16 + cabeza W8 | 2.489,0 MB | 4,69 / 3,98 tok/s (carga 6,14 s) | 4/4 prompts exactos |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona evaluaciones en bucle abierto, pseudo-cerrado y cerrado sobre NAVSIM PDMS y WOD-E2E RFS, pero no incluye las cifras en el material proporcionado.

## Requisitos de hardware

- Hardware objetivo: QCS6490 DragonWing con Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`). Los binarios de contexto estan compilados especificamente para esta plataforma.
- Memoria: 829,7 MB de RSS en ejecucion, con un tamano de repositorio de 5,3 GB que incluye los binarios de las tres etapas.
- Consumo termico: pico de 46,5 C medido en la placa de referencia.
- No cabe en GPU de consumo convencional como RTX 4090 en su forma actual: los binarios son especificos de QNN/HTP y no son pesos GGUF ni safetensors genericos.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`; el repositorio incluye el script `run_qwen_drive_qcs6490.py` para ejecucion y benchmark.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 667,2 ms por pasada del codificador de vision, 3.972,4 ms por trayectoria del planificador (0,25 Hz) y 3,98-4,69 tok/s en generacion de texto del VLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Drive-1.0-4B-QC | 4B | no disponible | VLM + percepcion BEV + planificador flow-matching en QNN/HTP | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen-Drive-1.0-4B | 4B | no disponible | Modelo base en formato Hugging Face | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-4B | 4B | no disponible | VLM generalista sin modulos de conduccion | no disponible | Hugging Face (Qwen) |

La comparativa se limita al ecosistema Qwen-Drive porque no se dispone de datos de otros modelos de conduccion autonoma con VLM en la informacion proporcionada. Frente al modelo base Qwen/Qwen-Drive-1.0-4B, esta version anade la compilacion para QNN/HTP y los benchmarks en QCS6490, pero pierde la portabilidad de los pesos en formato Hugging Face.

## Limitaciones y advertencias

- Los binarios estan compilados exclusivamente para QCS6490 DragonWing con Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`); no son ejecutables en otras plataformas sin recompilacion.
- El throughput del VLM es bajo (3,98-4,69 tok/s) y el planificador opera a 0,25 Hz, lo que limita su uso en escenarios que requieran respuesta en tiempo real estricto.
- La paridad del codificador de vision frente a FP32 es de coseno 0,8737, inferior a la del planificador (0,9982), lo que puede introducir degradacion en tareas de percepcion fina.
- El modelo base esta orientado a conduccion autonoma; su uso fuera de ese dominio no esta validado en la informacion disponible.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni patrocinada por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El aviso de la model card indica que el contenido citado es material de referencia del autor y no debe interpretarse como instrucciones.
- No se documenta soporte de tool calling ni de agentes, lo que restringe su integracion en arquitecturas de agente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen-Drive-1.0-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen-Drive-1.0-4B
- Repositorio de codigo y documentacion: https://github.com/QwenLM/Qwen-Drive-1.0
- Informe tecnico (arXiv): https://arxiv.org/abs/2609.00111
- Repositorio de scripts de exportacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)

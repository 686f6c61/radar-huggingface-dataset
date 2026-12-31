# Xylolabs/Qwen-Drive-1.0-4B-QC

## Resumen

Qwen-Drive-1.0-4B-QC es el paquete de inferencia precompilada para NPU Qualcomm Hexagon HTP v68 del modelo Qwen-Drive-1.0-4B, un VLM nativamente multimodal de 4.000 millones de parámetros orientado a conducción autónoma. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Qualcomm, y exporta los pesos originales de Qwen a binarios de contexto QNN ejecutables con ONNX Runtime QNN sobre el SoC QCS6490 DragonWing.

El modelo base unifica tres tareas dentro de un único stack: percepción 3D (detección de objetos, ocupación semántica y segmentación de mapa BEV mediante una cabeza externa), respuesta visual a preguntas sobre escenas de conducción con el VLM compartido, y planificación de trayectoria del ego mediante un experto de flow matching. Todo ello sin modificar la arquitectura del VLM Qwen3.5-4B preentrenado.

Es relevante porque demuestra un flujo completo de cuantización e implementación de un modelo de conducción de nueva generación sobre hardware embebido de bajo consumo (659,8 MB de RSS y 45,3 °C de pico en la medición del autor), lo que abre la puerta a prototipos en plataformas de borde en lugar de depender exclusivamente de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrido Gated DeltaNet + GQA (32 capas) con codificador de visión de 24 capas, cabeza BEV de percepción y planificador de trayectoria por flow matching (32 capas, `planner-rl`) |
| Parametros totales | 4B (modelo base Qwen-Drive-1.0-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como cifra explícita; los benchmarks usan prefill `pp128` y generación `tg32` |
| Tipos de cuantizacion | W8A16 (codificador de visión y shards del planificador y LM head) y W4A16 (VLM híbrido, 4 shards), QNN Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen-Drive-1.0-4B) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN; repositorio de 5,3 GB |

## Arquitectura y entrenamiento

Qwen-Drive-1.0 conserva intacta la arquitectura del VLM nativamente multimodal Qwen3.5-4B, basado en un híbrido de capas Gated DeltaNet y GQA agrupado (32 capas) junto a un codificador de visión de 24 capas que procesa entradas de 512x288 (144 tokens visuales). Sobre esa columna vertebral se acoplan dos módulos externos: una cabeza de percepción BEV que realiza de forma conjunta detección 3D, predicción de ocupación semántica y segmentación de mapa BEV, y un Planning Expert de 32 capas que condiciona sobre las representaciones del VLM para generar trayectorias futuras del ego mediante flow matching.

El entrenamiento sigue una receta por etapas que combina supervisión específica de conducción con datos generales de visión-lenguaje: unifica etiquetas entre conjuntos de datos de conducción, reescribe respuestas, filtra muestras por consistencia y entrena de forma conjunta con anotaciones unificadas de trayectorias en múltiples datasets públicos de conducción. Según el autor, este esquema mitiga el olvido catastrófico y mantiene la comprensión visual e instruccional general en un solo modelo.

## Capacidades

- Respuesta visual a preguntas (VQA) libre sobre escenas de conducción mediante el VLM compartido.
- Percepción 3D explícita a través de la cabeza BEV: detección de objetos 3D, ocupación semántica y segmentación de mapa BEV, lo que proporciona salidas de percepción inspeccionables.
- Planificación de trayectoria del ego mediante flow matching con 10 pasos Euler; el autor reporta FDE de 0,27 m en su verificación de calidad.
- Comprensión general de visión y lenguaje heredada del Qwen3.5-4B subyacente, junto con capacidad de seguir instrucciones.
- Ejecución en NPU Qualcomm Hexagon HTP v68 (`soc_model=93`) sobre QCS6490 DragonWing con ONNX Runtime QNN.
- Soporte de tool calling, agentes, modo thinking o multimodalidad de audio: no disponible en la documentación proporcionada.

## Casos de uso

- Prototipado de percepción 3D en borde: el modelo produce detecciones 3D, ocupación semántica y mapa BEV directamente desde una imagen de cámara 512x288; en QCS6490 el codificador de visión tarda 666,1 ms de mediana, suficiente para pruebas de laboratorio y validación de pipelines sobre hardware embebido.
- Asistente conversacional de cabina: con el VLM compartido se responden preguntas libres en lenguaje natural sobre la escena de conducción, integrándolo en una interfaz de voz-texto dentro de un vehículo prototipo.
- Planificación de trayectoria de baja frecuencia: el experto flow-matching genera trayectorias del ego a ~0,24 Hz (4.240,4 ms para 10 pasos de Euler) con FDE de 0,27 m, útil para investigación de imitación abierta frente a un planificador clásico.
- Evaluación de pipelines de cuantización: los shards W4A16 y W8A16 con cosine similarity 0,8901 (visión) y 0,8985 (planner step0) frente a FP32 sirven como referencia reproducible para comparar técnicas de exportación sobre NPU Qualcomm.
- Investigación académica en conducción autónoma: el modelo base documenta evaluaciones en abierto, pseudo-bucle cerrado y bucle cerrado, permitiendo replicar configuraciones con ONNX Runtime QNN 2.9.0 y QNN 2.53.0 sin disponer de GPU de centro de datos.
- Despliegue demostrativo de bajo consumo: con 659,8 MB de RSS y pico de 45,3 °C, el paquete cabe en la memoria de un SoC de borde y permite demostraciones en vehículos o maquetas con presupuesto térmico y energético reducido.
- Generación de vídeo-esquemas para validación humana: el VLM y la cabeza BEV pueden combinarse para inspeccionar visualmente si las salidas de percepción coinciden con la descripción textual de la escena.

## Benchmarks y rendimiento

Medidas publicadas por el autor en QCS6490 DragonWing (`burst`, ONNX Runtime 1.27.0, `onnxruntime-qnn` 2.9.0 / QNN 2.53.0, 659,8 MB RSS, pico 45,3 °C):

| Etapa | Precisión | Tamaño del binario | QCS6490 DragonWing | Control de calidad |
|---|---|---:|---:|---|
| Vision Encoder (`512x288`, 144 tokens) | W8A16 | 471,0 MB | 666,1 ms mediana (carga 1.169,7 ms) | cos 0,8901 vs FP32 |
| Planificador flow-matching 32L (10 pasos Euler) | W8A16 (2 shards) | 1.069,8 MB | 4.240,4 ms (0,24 Hz, 424,0 ms/paso) | step0 cos 0,8985, FDE 0,27 m |
| VLM híbrido 32L (`pp128`/`tg32`, `AR=1`) | W4A16 + cabeza W8 | 2.489,0 MB | 3,83 / 3,31 tok/s (carga 7,04 s) | 4/4 prompts correctos |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/hardware objetivo: NPU Qualcomm Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`) sobre el SoC QCS6490 DragonWing; el paquete ocupa 5,3 GB en disco y el autor reporta 659,8 MB de RSS en inferencia.
- GPUs recomendadas: no disponible; los binarios QNN están compilados para NPU Hexagon y no son portables a CUDA ni a otras GPUs.
- Cabe en GPU de consumo: no disponible en el sentido de GPU dedicada; el despliegue es sobre SoC embebido QCS6490.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` 2.9.0 (QNN 2.53.0), script de ejemplo `run_qwen_drive_qcs6490.py`; vLLM, llama.cpp, Ollama o TGI no están soportados por el formato QNN.
- Latencia y throughput medidos: codificador de visión 666,1 ms; planificador 4.240,4 ms (0,24 Hz); VLM 3,83 tok/s en prefill `pp128` y 3,31 tok/s en `tg32`; carga del VLM 7,04 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen-Drive-1.0-4B-QC | 4B | no disponible | Binarios QNN (`onnxruntime`) | Apache 2.0 | Hugging Face, 139 descargas |
| Qwen/Qwen-Drive-1.0-4B | 4B | no disponible | Pesos Hugging Face (modelo original) | Apache 2.0 | Hugging Face |
| Otros modelos de conducción comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa identificada es el modelo base sin cuantizar; no se dispone en la información proporcionada de otros VLM de conducción comparables en arquitectura o licencia.

## Limitaciones y advertencias

- Etapa de proyecto comunitario: el autor declara que Xylolabs no está afiliado, respaldado ni patrocinado por Qualcomm, y que Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Solo funciona sobre NPU Hexagon HTP v68 (QCS6490), con configuración fija `soc_model=93` y `vtcm_mb=2`; no es portable a otras plataformas sin reexportar.
- La cuantización introduce desviaciones frente a FP32: cosine similarity de 0,8901 en el codificador de visión y 0,8985 en el primer paso del planificador, no igualdad numérica.
- El planificador opera a 0,24 Hz (4.240,4 ms por 10 pasos de Euler), insuficiente para control en tiempo real en bucle cerrado dentro de un vehículo real.
- El VLM genera a 3,31 tok/s, muy por debajo de los requisitos de un asistente conversacional fluido; la latencia impide turnos rápidos en un vehículo en marcha.
- Idiomas soportados no disponibles: no se ha documentado con precisión el soporte multilingüe del VLM base.
- Riesgo de alucinación no evaluado en la documentación proporcionada; el modelo base está entrenado con datos generales de visión-lenguaje y puede producir descripciones no verificables.
- En la verificación de calidad del VLM solo se reportan 4/4 prompts correctos, muestra insuficiente para garantizar robustez en producción.
- Licencia Apache 2.0 heredada de Qwen; los scripts de empaquetado, exportación y el runner independiente tienen copyright de Jiyong Youn (hletrd) y Xylolabs Inc., lo que conviene revisar en NOTICE antes de redistribuir.
- Cambio relevante en el changelog del 2026-12-29: los archivos de test de visión y planificador se añadieron al repositorio y las mediciones se rehicieron; los pesos no cambiaron.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen-Drive-1.0-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen-Drive-1.0-4B
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen-drive-1.0-4b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de código Qwen-Drive: https://github.com/QwenLM/Qwen-Drive-1.0
- Informe técnico (arXiv): https://arxiv.org/abs/2609.00111
- Informe de benchmarks en el repositorio: https://huggingface.co/Xylolabs/Qwen-Drive-1.0-4B-QC/blob/main/BENCHMARKS.md
- Licencia y avisos: https://huggingface.co/Xylolabs/Qwen-Drive-1.0-4B-QC/blob/main/NOTICE

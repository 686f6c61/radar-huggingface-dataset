# Xylolabs/Qwen-Drive-1.0-4B-QC

## Resumen

Qwen-Drive-1.0-4B-QC es una exportación precompilada de Qwen-Drive-1.0-4B, un modelo visión-lenguaje (VLM) orientado a conducción autónoma desarrollado originalmente por Qwen. Xylolabs publica esta variante en formato ONNX Runtime QNN con binarios de contexto QNN Hexagon HTP v68, diseñados para ejecutarse en el SoC Qualcomm QCS6490 DragonWing. El modelo base integra percepción 3D, respuesta visual a preguntas y planificación de trayectorias dentro de un marco unificado, manteniendo intacta la arquitectura del VLM Qwen3.5-4B preentrenado.

La relevancia de esta ficha radica en que permite desplegar un modelo de conducción autónoma multimodal de 4B parámetros en hardware de borde (edge) con aceleración NPU, sin depender de GPUs de datacenter. El paquete cubre las tres etapas del pipeline: un codificador visual de 24 capas (512x288), un VLM híbrido de 32 capas con Gated DeltaNet y GQA, y un planificador de trayectorias de 32 capas basado en flow matching.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrido (Gated DeltaNet + GQA) con codificador visual y planificador de trayectorias por flow matching |
| Parametros totales | 4B (modelo base Qwen-Drive-1.0-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (codificador visual, planificador y LM head), W4A16 (VLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX / binarios QNN Hexagon HTP v68 (soc_model=93, vtcm_mb=2) |

## Arquitectura y entrenamiento

El modelo base Qwen-Drive-1.0-4B parte de Qwen3.5-4B como VLM compartido y le añade dos módulos externos: una cabeza de percepción BEV que realiza detección 3D de objetos, predicción de ocupación semántica y segmentación de mapas BEV, y un Planning Expert que condiciona sobre las representaciones del VLM para generar trayectorias futuras del ego mediante flow matching. El VLM original no se modifica arquitectónicamente y sigue respondiendo preguntas libres sobre escenas de conducción.

El entrenamiento sigue una receta por etapas que combina supervisión de conducción con datos generales de visión-lenguaje, con reescritura de respuestas, filtrado de consistencia y unificación de etiquetas entre múltiples conjuntos de datos públicos. Se publican dos planificadores: `planner-sft`, que soporta planificación directa y con razonamiento, y `planner-rl`, optimizado por recompensa sobre NAVSIM PDMS, WOD-E2E RFS y un término de desplazamiento. La exportación QC de Xylolabs compila las tres etapas (codificador visual de 24 capas, VLM de 32 capas y planificador de 32 capas) a binarios QNN para el HTP v68 del QCS6490.

## Capacidades

- Percepción 3D: detección de objetos 3D, predicción de ocupación semántica y segmentación de mapas BEV.
- Respuesta visual a preguntas (VQA) sobre escenas de conducción en formato libre.
- Planificación de trayectorias del ego mediante flow matching, con modos de planificación directa y con razonamiento.
- Razonamiento multi-paso en el modo de planificación con razonamiento del planificador RL.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Ejecución en NPU Hexagon HTP v68 mediante ONNX Runtime QNN.
- No se documenta soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Percepción 3D en vehículo de borde: la cabeza BEV del modelo puede ejecutarse en el QCS6490 para detección de objetos y ocupación semántica a partir de imágenes de cámara, con 667 ms de latencia mediana en el codificador visual.
- Planificación de trayectorias en tiempo real: el planificador de 32 capas con 10 pasos Euler produce trayectorias a 0,25 Hz (397 ms por paso) con FDE de 0,48 m, adecuado para bucle abierto y pseudo-cerrado en prototipos.
- Asistente de conducción con VQA: el VLM responde preguntas en lenguaje natural sobre la escena (por ejemplo, presencia de peatones o señales) con 4,69 tok/s en prefill y 3,98 tok/s en generación en el QCS6490.
- Investigación en conducción autónoma: el paquete permite reproducir evaluaciones de NAVSIM y WOD-E2E en hardware de bajo consumo sin GPU dedicada.
- Prototipado de sistemas ADAS embebidos: al ejecutarse sobre ONNX Runtime QNN en DragonWing, sirve para validar pipelines de percepción y planificación en plataformas de automoción con NPU.
- Evaluación comparativa de cuantización: los binarios W8A16 y W4A16 permiten medir paridad numérica frente a FP32 (cos 0,8737 en el codificador visual, cos 0,9982 en el paso 0 del planificador) en un SoC concreto.
- Despliegue en flotas de vehículos con presupuesto térmico y de memoria ajustado: el consumo medido es de 829,7 MB RSS y pico de 46,5 °C, lo que facilita integraciones en unidades electrónicas de bajo perfil térmico.

## Benchmarks y rendimiento

| Etapa | Precisión | Tamaño del binario | QCS6490 DragonWing | Verificación de calidad |
|---|---|---:|---:|---|
| Codificador visual (512x288, 144 tokens) | W8A16 | 471,0 MB | 667,2 ms mediana (carga 944,4 ms) | cos 0,8737 frente a FP32 |
| Planificador flow matching 32L (10 pasos Euler) | W8A16 (2 shards) | 1.069,8 MB | 3.972,4 ms (0,25 Hz, 397,2 ms/paso) | step0 cos 0,9982, FDE 0,48 m |
| VLM híbrido 32L (pp128 / tg32, AR=1) | W4A16 + W8 head | 2.489,0 MB | 4,69 / 3,98 tok/s (carga 6,14 s) | 4/4 prompts exactos |

Mediciones realizadas en QCS6490 DragonWing con ONNX Runtime 1.32.0, onnxruntime-qnn 2.9.0 y QNN 2.53.0, en modo burst, con 829,7 MB de RSS y pico de 46,5 °C.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete completo ocupa 5,3 GB en disco; en ejecución se midieron 829,7 MB de RSS en el QCS6490.
- GPU recomendadas: no aplica; el modelo está compilado para NPU Hexagon HTP v68 del Qualcomm QCS6490 DragonWing (soc_model=93, vtcm_mb=2).
- Cabe en GPU consumer: no está diseñado para GPU; los binarios QNN son específicos del HTP v68.
- Opciones de despliegue: ONNX Runtime con onnxruntime-qnn y el runner incluido `run_qwen_drive_qcs6490.py`; requiere `tokenizers<1`, `numpy` y `huggingface-hub`.
- Latencia y throughput: codificador visual 667,2 ms mediana; planificador 3.972,4 ms para 10 pasos (0,25 Hz); VLM 4,69 tok/s en prefill y 3,98 tok/s en generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Drive-1.0-4B-QC | 4B | no disponible | VLM + percepción BEV + planificación, ONNX QNN | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen-Drive-1.0-4B | 4B | no disponible | VLM + percepción BEV + planificación, formato HF | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas VLM de conducción de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los binarios están compilados específicamente para el HTP v68 del QCS6490 DragonWing (soc_model=93, vtcm_mb=2); no son portables a otras NPU o GPU sin recompilación.
- La cuantización W4A16 del VLM y W8A16 del codificador visual introduce desviaciones frente a FP32 (cos 0,8737 en el codificador), lo que puede afectar a tareas de percepción fina.
- El throughput del VLM en el QCS6490 es bajo (3,98 tok/s en generación), limitando su uso interactivo en tiempo real.
- No se documentan idiomas soportados ni longitud de contexto en la información disponible.
- El planificador funciona a 0,25 Hz, insuficiente para control de vehículo en lazo cerrado a alta frecuencia sin interpolación o planificación jerárquica.
- Riesgo de alucinación en respuestas VQA no cuantificado en la información disponible.
- La licencia Apache 2.0 proviene del modelo base Qwen-Drive-1.0-4B; el empaquetado y los scripts de exportación tienen copyright de Jiyong Youn (hletrd) y Xylolabs Inc., según NOTICE.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen-Drive-1.0-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen-Drive-1.0-4B
- Repositorio de código: https://github.com/QwenLM/Qwen-Drive-1.0
- Informe técnico: https://arxiv.org/abs/2609.00111
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen-drive-1.0-4b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq

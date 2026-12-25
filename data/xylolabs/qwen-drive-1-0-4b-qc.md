# Xylolabs/Qwen-Drive-1.0-4B-QC

## Resumen

Qwen-Drive-1.0-4B-QC es un paquete de binarios de contexto precompilados para Qualcomm QNN Hexagon HTP v68 (SoC 6490, 93 en la nomenclatura del SDK, VTCM de 2 MB), exportados a partir del modelo Qwen/Qwen-Drive-1.0-4B para su ejecución en el sistema DragonWing de QCS6490. El modelo original es un VLM multimodal orientado a conducción autónoma que unifica percepción 3D, respuesta visual a preguntas (VQA) y planificación de trayectorias dentro de un único marco. Este repositorio no contiene los pesos de entrenamiento originales en formato Hugging Face, sino los grafos ONNX compilados listos para el acelerador NPU de Hexagon.

El modelo base tiene 4 000 millones de parámetros y mantiene la arquitectura del VLM preentrenado Qwen3.5-4B, sin modificaciones en el backbone, y le añade dos módulos externos: una cabecera de percepción BEV que realiza detección 3D de objetos, predicción de ocupación semántica y segmentación de mapa BEV, y un Planning Expert que genera trayectorias futuras mediante flow matching condicionado a las representaciones del VLM. El paquete QC cubre las tres etapas: el codificador visual de 24 capas (512×288, en W8A16), el VLM híbrido Gated DeltaNet + GQA de 32 capas (W4A16 con cabeza de lenguaje W8A16 dividida en dos partes) y el planificador de 32 capas (W8A16, dos shards).

Es relevante porque demuestra que un VLM multimodal de 4B con planificación de trayectorias puede ejecutarse íntegramente en una NPU de borde Qualcomm (QCS6490) con latencias medidas: 667 ms para el codificador visual, 4 s para el paso completo del VLM en generación y 3,97 s para el planificador a 10 pasos de Euler. La licencia Apache 2.0 y la disponibilidad de scripts de ejecución autónomos lo hacen desplegable en plataformas robóticas y automovilísticas sin depender de infraestructura cloud.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrido Gated DeltaNet + GQA de 32 capas + codificador visual ViT de 24 capas + cabecera de percepción BEV + Planning Expert de 32 capas con flow matching |
| Parametros totales | 4 000 millones (modelo base Qwen-Drive-1.0-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vision encoder W8A16; VLM W4A16 + cabeza LM W8A16 (2 partes); planificador W8A16 (2 shards) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen-Drive-1.0-4B) |
| Formato de pesos | ONNX / QNN context binaries para Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`), ~5,3 GB de repositorio |
| Plataforma objetivo | Qualcomm QCS6490 DragonWing, ONNX Runtime 1.32.0 + onnxruntime-qnn 2.9.0 / QNN 2.53.0 |

## Arquitectura y entrenamiento

El modelo base Qwen-Drive-1.0-4B mantiene intacta la arquitectura del VLM Qwen3.5-4B y le acopla dos módulos: una cabecera BEV que aprende conjuntamente detección 3D, ocupación semántica y segmentación de mapa BEV como sonda 3D explícita e inspeccionable, y un Planning Expert que se condiciona a las representaciones del VLM para generar trayectorias futuras mediante flow matching. El recetario de entrenamiento es escalonado y combina supervisión de conducción con datos generales de visión-lenguaje para mitigar el olvido catastrófico. Se liberan dos expertos de planificación: `planner-sft` (planificación directa y razonada) y `planner-rl`, optimizado por recompensa sobre NAVSIM PDMS, WOD-E2E RFS y un término de desplazamiento.

El paquete QC no modifica la arquitectura del modelo; reexporta y cuantiza cada etapa para el acelerador HTP v68 de QCS6490. El codificador visual opera a 512×288 (144 tokens), el VLM híbrido usa Gated DeltaNet en capas de atención lineal combinada con GQA y el planificador ejecuta 10 pasos de Euler. La cuantización es por etapa: W8A16 en visión y planificador, y W4A16 en el backbone del VLM con cabeza de lenguaje en W8A16 dividida en dos partes.

## Capacidades

- Percepción 3D: detección de objetos 3D, predicción de ocupación semántica y segmentación de mapa BEV mediante cabecera externa.
- Pregunta-respuesta visual libre sobre escenas de conducción (VQA multimodal).
- Planificación de trayectorias del ego mediante el Planning Expert con flow matching (modo directo y modo razonado).
- Razonamiento multimodal: el VLM responde preguntas abiertas y el planificador puede operar en modo de razonamiento.
- Procesamiento de imagen y texto como entrada (pipeline `image-text-to-text`).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Ejecución en NPU Qualcomm Hexagon HTP v68 con ONNX Runtime QNN.
- Modo de razonamiento del Planning Expert (etiquetas think en el planificador RL).

## Casos de uso

- Planificación de trayectorias en vehículos autónomos de bajo consumo: el Planning Expert de 32 capas corre en la NPU de QCS6490 a 0,25 Hz con 10 pasos de Euler, suficiente para bucles de control a baja frecuencia en aplicaciones de campus o entregas.
- Percepción 3D embebida en robots móviles: la cabecera BEV produce detección 3D, ocupación y mapa BEV en 667 ms sobre la misma NPU, permitiendo navegación reactiva sin GPU dedicada.
- Asistente de conducción a bordo con VQA en vehículo: el VLM híbrido responde preguntas en lenguaje natural sobre la escena (a 4,69 tok/s en prefill y 3,98 tok/s en generación) lo que permite un asistente conversacional de baja latencia local.
- Evaluación offline de modelos de conducción en borde: el repositorio incluye `run_qwen_drive_qcs6490.py` con modo `--bench` para medir latencias y calidad en el mismo hardware objetivo, útil en pipelines de validación continua.
- Prototipado de sistemas ADAS con presupuesto de potencia reducido: al ejecutar W4A16 en HTP con un RSS medido de 829,7 MB y picos de 46,5 °C, encaja en plataformas de 5-10 W térmicos sin refrigeración activa.
- Investigación en percepción y planificación conjunta: los binarios QNN permiten reproducir los resultados de paridad (FDE de 0,48 m, cos 0,9982 en el paso 0 del planificador) en evaluciones comparativas con el modelo FP32.
- Integración en pipelines de CI/CD para validación de exportaciones cuantizadas: los scripts de referencia y los binarios por stage permiten comparar calidad frente a FP32 con métricas de coseno y FDE.

## Benchmarks y rendimiento

Resultados medidos en QCS6490 DragonWing (`burst`, ONNX Runtime 1.32.0 + onnxruntime-qnn 2.9.0 / QNN 2.53.0, 829,7 MB RSS, pico 46,5 °C):

| Etapa | Precisión | Tamaño del binario | QCS6490 DragonWing | Verificación de calidad |
|---|---|---|---|---|
| Codificador visual (512×288, 144 tokens) | W8A16 | 471,0 MB | 667,2 ms mediana (carga 944,4 ms) | cos 0,8737 vs FP32 |
| Planificador flow-matching 32L (10 pasos Euler) | W8A16 (2 shards) | 1 069,8 MB | 3 972,4 ms (0,25 Hz, 397,2 ms/paso) | cos paso0 0,9982, FDE 0,48 m |
| VLM híbrido 32L (pp128 / tg32, AR=1) | W4A16 + cabeza W8 | 2 489,0 MB | 4,69 / 3,98 tok/s (carga 6,14 s) | 4/4 prompts exactos |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU objetivo: Qualcomm Hexagon HTP v68 en QCS6490 (soc_model=93, VTCM de 2 MB).
- VRAM/tamaño de modelo: ~4,0 GB de pesos compilados (471 MB visión + 2 489 MB VLM + 1 070 MB planificador); no requiere GPU, pero la suma cabe en un sistema con menos de 1 GB de RSS por etapa según medición (829,7 MB en el caso de benchmark).
- GPU recomendadas: no aplica; el artefacto está compilado para QNN Hexagon y no se puede ejecutar en CUDA.
- Cabe en consumer GPU: no aplica (exportación específica para NPU Qualcomm).
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` 2.9.0 y QNN 2.53.0; runner proporcionado `run_qwen_drive_qcs6490.py`.
- Latencia y throughput estimados: 667,2 ms por imagen en codificador visual, 4,69 tok/s en prefill y 3,98 tok/s en generación del VLM, 397,2 ms por paso del planificador (10 pasos → 3 972,4 ms totales).
- Carga del modelo: 944,4 ms (visión), 6,14 s (VLM completo).

## Comparativa con modelos similares

No se dispone de comparativas numéricas publicadas con otros modelos de conducción autónoma dentro de la información proporcionada. Se puede señalar por categoría:

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen-Drive-1.0-4B-QC | ~4B | no disponible | Apache 2.0 | ONNX QNN Hexagon HTP v68 (QCS6490) | Planificador flow-matching y cabecera BEV incluidas |
| Qwen/Qwen-Drive-1.0-4B | 4B | no disponible | Apache 2.0 | Hugging Face / PyTorch | Modelo base sin cuantización NPU |
| Alternativas de conducción autónoma VLM | no disponible | no disponible | no disponible | no disponible | Sin datos proporcionados |

## Limitaciones y advertencias

- Es una exportación específica para QCS6490 DragonWing (soc_model=93, VTCM 2 MB) y no es portable a otras plataformas Qualcomm ni a GPU sin recompilar.
- La cuantización W8A16 del codificador visual introduce una pérdida notable de calidad (cos 0,8737 frente a FP32), lo que puede degradar la percepción 3D respecto al modelo base.
- El throughput del VLM es de aproximadamente 4 tok/s, insuficiente para aplicaciones conversacionales interactivas; solo es viable para respuestas cortas o precomputadas.
- El planificador a 0,25 Hz limita su uso a bucles de control a baja frecuencia; no es válido para control de alta frecuencia.
- Sesgos, alucinaciones y cobertura lingüística: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribución y NOTICE; no afiliado ni patrocinado por Qualcomm. DragonWing, Hexagon y Qualcomm son marcas registradas de Qualcomm Incorporated.
- El repositorio no incluye los pesos originales en formato Hugging Face; quien necesite ajuste fino debe acudir al modelo base Qwen/Qwen-Drive-1.0-4B.
- Los scripts de runner dependen de `tokenizers<1` y de la versión exacta de `onnxruntime-qnn` (2.9.0) y QNN (2.53.0); combinaciones distintas pueden romper la carga.
- Los benchmarks están medidos en configuración `burst`, con temperatura de pico 46,5 °C; en carcasas cerradas la gestión térmica puede degradar el rendimiento.
- El contenido debe revisarse siempre en producción porque los resultados de percepción y planificación no se han validado en escenarios de dominio fuera de los datasets de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen-Drive-1.0-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen-Drive-1.0-4B
- Repositorio de código del modelo base: https://github.com/QwenLM/Qwen-Drive-1.0
- Technical Report (arXiv:2609.00111): https://arxiv.org/abs/2609.00111
- Repositorio de utilidades de exportación Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de benchmarks del paquete QC: https://huggingface.co/Xylolabs/Qwen-Drive-1.0-4B-QC/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen-Drive-1.0-4B-QC/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen-Drive-1.0-4B-QC/blob/main/NOTICE

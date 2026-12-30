# RestartZero/JEWAM

## Resumen
JEWAM (Joint Ego World-Action Model) es un modelo conjunto mundo-acción de tipo feed-forward para conducción autónoma, desarrollado por el grupo WU-CVGL (autores: Chengrui Dong, Qi Xu y Peidong Liu) y presentado en ICLR 2027. Resuelve el problema de predecir la trayectoria futura del vehículo ego combinando la predicción de latentes futuros del entorno con la planificación de trayectoria, en lugar de tratar ambos problemas por separado.

El modelo se construye sobre un codificador de vídeo V-JEPA 2.1 ViT-G/16 con causalidad de fotograma y un predictor de mezcla de transformers denominado `wam_ff` con máscara de atención asimétrica. Se entrena conjuntamente con dos objetivos: predicción de latentes futuros y planificación de trayectoria ego. En tiempo de inferencia utiliza inferencia solo de acción (action-only) y produce una trayectoria ego futura de 8 pasos (4 segundos) en un único forward pass.

La relevancia actual reside en su rendimiento en los benchmarks de referencia de conducción autónoma: 92,08 PDMS en NAVSIM v1 y 90,98 EPDMS en NAVSIM v2, además de 77,95 de Driving Score en Bench2Drive, lo que sitúa a un modelo basado en representaciones auto-supervisadas de vídeo (V-JEPA 2.1) en la primera línea de los planificadores de conducción. El repositorio ocupa 14,3 GB e incluye dos checkpoints (uno para NAVSIM y otro para Bench2Drive).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Codificador V-JEPA 2.1 ViT-G/16 con causalidad de fotograma + predictor de mezcla de transformers (`wam_ff`) con máscara de atención asimétrica |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (horizonte de planificación: 8 pasos, 4 segundos de trayectoria ego) |
| Tipos de cuantizacion | No disponible; checkpoints en FP32 (NAVSIM) y BF16 (Bench2Drive) |
| Idiomas soportados | No disponibles (modelo de visión/planificación, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`pytorch_model.pt`) |
| Pipeline | No disponible |
| Tamaño del repo | 14,3 GB |
| Checkpoint NAVSIM | `navsim/steps_20000_pytorch_model.pt` (4 clases de comandos, FP32, 9,55 GB) |
| Checkpoint Bench2Drive | `b2d/final_model/pytorch_model.pt` (7 clases de comandos, BF16, 4,77 GB) |

## Arquitectura y entrenamiento
JEWAM es un modelo conjunto mundo-acción de tipo feed-forward. La parte de percepción es un codificador V-JEPA 2.1 ViT-G/16 con causalidad de fotograma, que procesa la secuencia de vídeo y produce representaciones latentes. Sobre esas representaciones actúa un predictor de mezcla de transformers (`wam_ff`) con una máscara de atención asimétrica que separa las ramas de mundo y de acción, permitiendo que la planificación de trayectoria consulte las predicciones latentes del futuro sin filtrar información de la acción hacia la rama de mundo.

El entrenamiento es conjunto con dos objetivos simultáneos: predicción de latentes futuros (rama mundo) y planificación de la trayectoria ego (rama acción). En inferencia se emplea un modo action-only, de forma que el modelo predice la trayectoria de 8 pasos (4 segundos) en un único forward pass sin necesidad de un bucle iterativo de planificación ni de búsqueda en árbol. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF/DPO.

## Capacidades
- Predicción de trayectoria ego futura de 8 pasos (4 segundos de horizonte temporal) en un único forward pass.
- Planificación de conducción con comandos discretos: 4 clases en el checkpoint de NAVSIM y 7 clases en el de Bench2Drive.
- Predicción de latentes futuros del entorno (representación auto-supervisada tipo V-JEPA 2.1) como tarea auxiliar y de mundo.
- Inferencia action-only para planificación en tiempo real sin un bucle de optimización.
- Entrada multimodal de vídeo (secuencia de fotogramas) más comandos de navegación.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso
- Planificación de trayectoria en conducción urbana: el modelo predice la trayectoria ego de 4 segundos en un único forward pass, lo que permite integrarlo en un lazo de control a 10 Hz sin búsqueda en árbol, aprovechando las representaciones latentes del entorno.
- Evaluación con NAVSIM: usar el checkpoint NAVSIM para evaluar PDMS y EPDMS sobre `navtest` y `navhard_two_stage`; los checkpoints son state dicts completos de `VJEPA_WAM` y no requieren ficheros externos de pretraining del encoder.
- Implantación cerrada en Bench2Drive: el checkpoint `b2d/final_model/pytorch_model.pt` está afinado para las 220 rutas del benchmark (7 clases de comandos) y logra 77,95 de Driving Score y 49,55% de Success Rate; se puede usar como planificador en bucle cerrado en simulación CARLA.
- Investigación en modelos mundo-acción: el diseño desacoplado de rama mundo y rama acción con máscara asimétrica permite estudiar ablaciones sobre how much future latent prediction ayuda a la planificación.
- Integración en pipelines con causalidad de fotograma: el encoder ViT-G/16 con causalidad de fotograma permite procesar flujos de vídeo en streaming sin rehacer todo el cómputo del historial, adecuado para entornos embarcados con presupuesto de latencia estricto.
- Base para fine-tuning con datasets propios: los checkpoints son state dicts completos, por lo que se puede partir de ellos para adaptar el modelo a otros conjuntos de conducción (nuevos conjuntos de comandos o dominios de sensor) sin depender del código de pretraining del encoder.

## Benchmarks y rendimiento
| Benchmark | Split | Metrica | Puntuacion |
|---|---|---|---:|
| NAVSIM v1 | `navtest` | PDMS | 92,08 |
| NAVSIM v2 | `navtest` | EPDMS | 90,98 |
| NAVSIM v2 | `navhard_two_stage` | EPDMS | 39,86 |
| Bench2Drive | 220 rutas | Driving Score | 77,95 |
| Bench2Drive | 220 rutas | Success Rate | 49,55% |
| Bench2Drive | 220 rutas | Route Completion | 92,86% |
| Bench2Drive | 220 rutas | Ability Mean | 54,91% |

Las puntuaciones proceden del paper, calculadas con inferencia action-only en un único pass. No hay en la información disponible benchmark de MMLU, HumanEval o GSM8K aplicable, porque JEWAM no es un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el checkpoint NAVSIM en FP32 pesa 9,55 GB y el de Bench2Drive en BF16 4,77 GB; el uso real de memoria durante el forward pass debe incluir las activaciones del ViT-G/16 y del predictor `wam_ff`, no documentadas.
- GPU recomendadas: no disponibles. Por el tamaño del checkpoint (9,55 GB en FP32) no se puede asegurar el encaje en GPU consumer de 8 GB; una GPU profesional (A100/H100, 80 GB) permite cargar el modelo sin problemática de memoria, pero no hay datos oficiales.
- Capacidad en GPU consumer: no confirmada; el checkpoint en BF16 de 4,77 GB podría caber en una RTX 4090 (24 GB) junto con activaciones, pero es una estimación y no un dato del repositorio.
- Opciones de despliegue: inferencia PyTorch con `pytorch_model.pt` y `config.yaml`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (todas orientadas a modelos de lenguaje y no aplicables a este modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se facilita información en la documentación sobre modelos comparables (por ejemplo, otros planificadores para NAVSIM v1/v2 o Bench2Drive) con los que contrastar parámetros, contexto y licencia. No disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles. No se documenta análisis de sesgos por escenario (clima, iluminación, tipo de carretera).
- Riesgo de alucinación: no se documenta; en un modelo mundo-acción el riesgo equivale a una predicción latente futura incoherente con el entorno, pero no hay estudio de fallos publicado en la información disponible.
- Limitaciones de contexto o idioma: no aplicable el concepto de idioma (modelo de visión/planificación). El horizonte temporal de planificación está limitado a 8 pasos (4 segundos) y no se documenta extenderlo a horizontes mayores.
- Rendimiento reducido en escenarios hard: en `navhard_two_stage` el EPDMS cae a 39,86 frente a 90,98 en `navtest`, lo que indica degradación importante en condiciones difíciles.
- Restricciones de licencia: licencia MIT, uso comercial permitido con atribución; el código de entrenamiento y evaluación reside en el repositorio de GitHub (WU-CVGL/JEWAM), no incluido en el repo de Hugging Face.
- Caveat de producción: los dos checkpoints tienen número de clases de comandos distinto (4 en NAVSIM, 7 en Bench2Drive); hay que emparejar cada checkpoint con su `config.yaml` correspondiente. Los checkpoints son state dicts completos de `VJEPA_WAM` y no requieren ficheros externos de pretraining del encoder.
- No documentado el soporte de cuantización (INT8/INT4/NF4) ni pipelines de despliegue embarcado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RestartZero/JEWAM
- Espejo en ModelScope: https://www.modelscope.cn/models/ReZero0/JEWAM
- Paper (arXiv): https://arxiv.org/abs/2612.45006
- Project page: https://forgetable233.github.io/JEWAM/
- Código (GitHub): https://github.com/WU-CVGL/JEWAM

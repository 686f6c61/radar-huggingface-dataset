# twanghcmut/bridgequant-pretrain-76m-libero90

## Resumen

BridgeQuant-pretrain-76m-libero90 es un modelo de visión-lenguaje-acción (VLA) desarrollado por el usuario twanghcmut, orientado a robótica y manipulación. Se trata de la primera etapa (Stage 1) de un pipeline de entrenamiento de dos fases para el modelo BridgeQuant 76M v2, basado en la arquitectura TinyVL. En esta etapa el modelo se preentrena sobre las 90 tareas del conjunto LIBERO-90, una suite de referencia para manipulación robótica con instrucciones en lenguaje natural.

El modelo resuelve el problema de inicialización de políticas robóticas: en lugar de entrenar desde cero una política VLA para cada nueva tarea, este checkpoint sirve como punto de partida para fine-tuning. Según la model card, el fine-tuning posterior sobre las cuatro suites de LIBERO alcanza una media de 98,13 en LIBERO-500 (frente a 97,15 sin el preentrenamiento) y 73,3 en LIBERO-Plus (frente a 71,7), lo que evidencia una mejora medible atribuible a esta fase de preentrenamiento.

El modelo tiene 65.616.043 parámetros reales (pese al "76M" del nombre) y un tamaño de repositorio de 0,3 GB. No es un modelo de propósito general: no genera texto libre ni responde preguntas, sino que produce secuencias de acciones motoras condicionadas por observaciones visuales e instrucciones textuales. Su relevancia radica en ser un ejemplo reproducible de preentrenamiento a gran escala de tareas para políticas VLA pequeñas, con código abierto asociado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en TinyVL, con flow-matching y pérdida auxiliar future_summary |
| Parámetros totales | 65.616.043 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (instrucciones en inglés en LIBERO) |
| Licencia | other |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura VLA denominada BridgeQuantAsyncVLA, construida sobre el modelo TinyVL. Combina un codificador visual, un codificador de texto congelado (BERT-mini, cargado desde el Hub) y un cabezal de acciones entrenable. La generación de acciones se formula mediante flow-matching, con las filas de salida vinculadas a los pasos del chunk de acciones y una pérdida auxiliar denominada future_summary. La configuración de referencia es `tinyvl_joint4_v2_from_libero90.yaml`.

El preentrenamiento se realizó sobre las 90 tareas del conjunto LIBERO-90, correspondiente a la carpeta `libero_90` de `nvidia/LIBERO_LeRobot_v3`. No se especifican en la información disponible el número total de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de robótica de este tipo). El bundle incluye estadísticas de normalización de estados y acciones (`norm_stats.json`) propias del preentrenamiento; la model card advierte que el fine-tuning posterior mantiene sus propias estadísticas de normalización, no las de este bundle.

## Capacidades

- Generación de secuencias de acciones robóticas (chunks de acciones) condicionadas por observaciones visuales e instrucciones en lenguaje natural.
- Percepción visual integrada mediante codificador de imagen.
- Comprensión de instrucciones textuales en inglés a través del codificador BERT-mini congelado.
- Soporte de flow-matching para la generación de trayectorias de acción.
- Pérdida auxiliar future_summary para modelar el resumen del estado futuro.
- Punto de partida para fine-tuning en tareas de manipulación (no evaluado de forma autónoma).
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto libre.

## Casos de uso

- Inicialización de políticas de manipulación: se carga este checkpoint como `init_checkpoint` y se hace fine-tuning sobre una suite concreta (por ejemplo, LIBERO-10), reduciendo el coste de entrenamiento frente a partir de cero.
- Investigación en aprendizaje por imitación: sirve como baseline reproducible para comparar estrategias de preentrenamiento multi-tarea en robótica.
- Evaluación de transferencia entre tareas: permite medir cuánto ayuda el preentrenamiento en 90 tareas al rendimiento en suites más pequeñas, con cifras de referencia (98,13 frente a 97,15 en LIBERO-500).
- Desarrollo de pipelines de evaluación estandarizados: el script `scripts/eval_libero.py` permite puntuar el modelo con `--n-action-steps 16` sobre entornos LIBERO.
- Prototipado de asistentes robóticos de laboratorio: el modelo puede integrarse en bucles de control que requieran políticas ligeras (65M parámetros) ejecutables en hardware modesto.
- Reproducción de experimentos: al publicarse el YAML de entrenamiento y el código en GitHub, sirve para replicar el pipeline completo de preentrenamiento y fine-tuning.

## Benchmarks y rendimiento

La model card no reporta resultados del checkpoint de preentrenamiento por sí solo ("has not been scored by itself"). Los únicos datos disponibles corresponden al modelo fine-tuneado derivado:

| Benchmark | Con preentrenamiento | Sin preentrenamiento |
|---|---|---|
| LIBERO-500 (media de tres) | 98,13 | 97,15 |
| LIBERO-Plus | 73,3 | 71,7 |

No se han publicado resultados de benchmarks del checkpoint de preentrenamiento en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 65,6M parámetros en fp32 el peso ronda los 0,26 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para el modelo; para entrenamiento se recomienda una GPU con 16 GB o más (RTX 4090, A100) según el tamaño de lote.
- Cabe en GPU consumer: sí, prácticamente en cualquier GPU moderna (GTX 1660, RTX 3060, RTX 4090).
- Opciones de despliegue: el modelo se carga mediante el código propio del repositorio (`BridgeQuantAsyncVLA.from_pretrained` y `load_trainable_weights`), no mediante vLLM, llama.cpp u Ollama, que no soportan esta arquitectura VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bridgequant-pretrain-76m-libero90 | 65,6M | No disponible | VLA / robótica | other | Hugging Face |
| bridgequant-libero-76m-v2 | No disponible | No disponible | VLA / robótica (fine-tune) | other | Hugging Face |
| Modelos VLA de mayor tamaño (p. ej. OpenVLA, RT-2) | No disponible en la información | No disponible | VLA / robótica | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint no ha sido evaluado de forma autónoma; su rendimiento solo se conoce a través del modelo fine-tuneado derivado.
- Está especializado en las 90 tareas de LIBERO-90; su generalización a otros entornos o tareas no está documentada.
- El codificador de texto es BERT-mini congelado, lo que limita la comprensión de instrucciones complejas o multilingües.
- Los idiomas soportados no están declarados; las instrucciones de LIBERO están en inglés.
- La licencia es "other": es necesario consultar los términos exactos antes de cualquier uso comercial.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de acciones incorrectas o inseguras en entornos reales.
- El bundle incluye estadísticas de normalización propias que no se heredan automáticamente en el fine-tuning; un uso incorrecto puede degradar el rendimiento.
- No es compatible con herramientas de inferencia estándar (vLLM, llama.cpp, Ollama); requiere el código del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/twanghcmut/bridgequant-pretrain-76m-libero90
- Modelo fine-tuneado: https://huggingface.co/twanghcmut/bridgequant-libero-76m-v2
- Código: https://github.com/VLAOpt/bridgequant-async
- Dataset de referencia: `nvidia/LIBERO_LeRobot_v3` (carpeta `libero_90`)

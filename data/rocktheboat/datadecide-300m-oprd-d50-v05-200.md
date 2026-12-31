# RockTheBoat/DataDecide-300M-OPRD-D50-v05-200

## Resumen

DataDecide-300M-OPRD-D50-v05-200 es un checkpoint experimental de destilación de conocimiento publicado por el usuario de Hugging Face RockTheBoat. Parte del modelo base allenai/DataDecide-dolma1_7-300M, un transformer tipo Llama de aproximadamente 371 millones de parámetros de pesos completos, entrenado dentro de la familia DataDecide de AI2 sobre el corpus Dolma 1.7.

El modelo se ha obtenido mediante una variante de destilación por preferencias y recompensas (OPRD, *On-Policy Reward Distillation*) del proyecto OPRD-Link, tomando como profesor un checkpoint de mayor entrenamiento (step45787-seed-default) y destilando hacia un estudiante inicializado en step42500-seed-default. Tras 200 pasos de entrenamiento con batch 64 y LR máximo de 2e-05, la pérdida NLL en el conjunto de validación de Dolma baja de 2,3606719 a 2,3599784, una mejora marginal pero medible.

Su relevancia es metodológica más que práctica: sirve como evidencia reproducible de que la destilación OPRD aplicada a modelos pequeños (300M) produce reducciones de pérdida sin degradar el checkpoint de partida, y como artefacto de investigación para estudiar recetas de destilación con presupuestos de cómputo reducidos. No está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a la arquitectura Llama) |
| Parametros totales | 371.491.840 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión de entrenamiento; cuantización GGUF/INT8 no verificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repo: 0,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint allenai/DataDecide-dolma1_7-300M, un transformer decoder-only de la familia Llama con unos 371 millones de parámetros. El autor indica que los pesos se han convertido explícitamente a la arquitectura Llama, lo que permite cargarlo con implementaciones estándar de `transformers` (LlamaForCausalLM) siempre que se configuren los hiperparámetros del checkpoint base.

El entrenamiento corresponde a una ejecución experimental denominada `datadecide_white_v05_head_norm`, inicializada desde el checkpoint step42500-seed-default y usando como profesor el checkpoint step45787-seed-default del mismo modelo base. Se aplica destilación de conocimiento con la variante OPRD (etiquetas: `knowledge-distillation`, `oprd`), con batch de 64 y LR máximo de 2e-05, durante 200 pasos. El resultado reportado es una NLL de validación en Dolma de 2,3599784 frente a 2,3606719 del modelo de partida. El código de entrenamiento está en la rama `62fa848/olmicro` del repositorio OPRD-Link.

## Capacidades

- Generación de texto autoregresiva como modelo base (no ajustado con instrucciones).
- Modelado de lenguaje y cálculo de perplejidad/NLL sobre corpus tipo Dolma.
- Capacidad de continuación de texto y few-shot prompting básico, propia de un modelo base de 371M parámetros.
- Capacidades de razonamiento, código o matemáticas: no verificadas ni documentadas específicamente; las de un modelo de 300M entrenado sobre Dolma son limitadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el corpus Dolma es mayoritariamente inglés, pero no se documenta la cobertura lingüística).
- Capacidad especial: artefacto de destilación diseñado para medir el efecto de la receta OPRD frente a un checkpoint de referencia.

## Casos de uso

- Investigación en destilación de conocimiento: usar el par de checkpoints (step42500 de partida y este step200 destilado) para reproducir la curva de pérdida de validación en Dolma y validar la receta OPRD a escala 300M.
- Estudio de recetas de entrenamiento a bajo coste: comparar el efecto de 200 pasos de destilación con batch 64 frente a continuación de preentrenamiento convencional sobre el mismo checkpoint base.
- Referencia para ablaciones de profesor: el profesor es un checkpoint posterior del mismo modelo, por lo que este modelo sirve como línea base en experimentos sobre la distancia entre profesor y estudiante en DataDecide.
- Evaluación de conversión a arquitectura Llama: comprobar la fidelidad de la conversión de pesos del formato DataDecide a Llama cargando el checkpoint con `transformers` y verificando la NLL reportada.
- Experimentos de modelado de lenguaje en entornos académicos: entrenar y evaluar modelos de 300M con presupuesto de una GPU para estudiar escalado, dado el tamaño del repo (0,7 GB) y los 371M de parámetros.
- Banco de pruebas para pipelines de evaluación de corpus: utilizar la NLL en Dolma como métrica reproducible para comparar tokenizadores, normalizaciones de cabeza (`head_norm`) o recetas de destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo reportado es la pérdida NLL en validación de Dolma:

| Metrica | Valor |
|---|---|
| NLL de validación en Dolma (modelo inicial, step42500-seed-default) | 2,3606719 |
| NLL de validación en Dolma (este checkpoint, tras 200 pasos OPRD) | 2,3599784 |
| Delta | -0,0006935 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: unos 0,75 GB solo para pesos (371M × 2 bytes), más estado del KV-cache y activaciones; en la práctica cabe holgadamente en cualquier GPU con 4 GB o más.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,4 GB de pesos; en 4 bits, unos 0,2 GB (cuantización no verificada por el autor).
- GPU recomendadas: innecesarias para inferencia en producción; cualquier RTX 3060, RTX 4090, A100 o H100 sirve. Cabe en GPU de consumo, incluso en GPUs integradas o CPU.
- CPU: inferencia viable en CPU con llama.cpp u Ollama si se convierte el checkpoint a GGUF (no proporcionado por el autor).
- Opciones de despliegue: `transformers` con LlamaForCausalLM; vLLM, TGI, llama.cpp y Ollama son compatibles en principio por ser arquitectura Llama, aunque no hay conversiones GGUF publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D50-v05-200 | 371M | no disponible | NLL Dolma 2,3599784 | no disponible | Hugging Face |
| allenai/DataDecide-dolma1_7-300M | ~300M (checkpoint base de la familia) | no disponible | NLL de referencia del checkpoint de partida (2,3606719 en step42500-seed-default) | no disponible en esta ficha | Hugging Face |
| Modelos base de ~300-400M tipo SmolLM o Pythia-410M | ~300-410M | típicamente 2K-8K según modelo | no disponible en la información proporcionada | no disponible en esta ficha | Hugging Face |

La comparación principal es contra el propio checkpoint de partida del mismo modelo base: la mejora documentada en NLL es de 0,0007, coherente con un ajuste de 200 pasos. No hay datos para comparar con otros modelos de 300M de forma cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus Dolma 1.7 y del modelo base allenai/DataDecide-dolma1_7-300M; no se han realizado evaluaciones de sesgo ni de toxicidad.
- Riesgo de alucinación: alto en el sentido de que es un modelo base sin ajuste de instrucciones ni verificación factual; no está calibrado para responder preguntas y puede generar contenido plausible pero falso.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas soportados no se especifican; el corpus Dolma es predominantemente inglés.
- Licencia: no disponible en el Hub. Antes de cualquier uso comercial hay que verificar la licencia del modelo base de AI2 y del corpus Dolma, que imponen restricciones propias.
- Es un checkpoint experimental con 0 descargas y 0 likes: no hay garantía de estabilidad, mantenimiento ni de que la métrica publicada (mejora de 0,0007 en NLL) sea reproducible con los hiperparámetros indicados.
- No está ajustado con RLHF ni DPO: no debe usarse tal cual en chatbots ni en flujos de atención al cliente.
- La conversión a arquitectura Llama implica que hay que usar la configuración exacta del checkpoint base; una configuración incorrecta de `LlamaConfig` (vocabulario, número de capas, dimensión) produce resultados inválidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D50-v05-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link, rama o lmicro): https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
- Proyecto DataDecide de AI2: no disponible enlace directo en la información proporcionada

# Zephyr271828/loop-rua-qwen35-mix-vlm-0.8b-loop-m0

## Resumen

`loop-rua-qwen35-mix-vlm-0.8b-loop-m0` es un checkpoint experimental de vision-lenguaje derivado de Qwen/Qwen3.5-0.8B-Base, publicado por el usuario Zephyr271828 dentro del proyecto loop-rua. Su rasgo distintivo es el uso de una arquitectura LoopRes (looped transformer): las capas 6 a 17 de las 24 totales se ejecutan tres veces con residuales de atención por bloque, manteniendo el mismo número de pesos que el modelo base más unos pocos vectores de bucle.

El modelo se ha entrenado de forma continuada sobre una mezcla multimodal (job `20261202-0140-qwen35-mix-vlm`) hasta el checkpoint `2B`, con 2.000 millones de tokens de entrenamiento y 4.071 pasos. El reparto de tokens es `broad=0.32`, `spatial=0.20`, `reasoning=0.20`, `text=0.28`, lo que orienta el ajuste hacia tareas de percepción visual, razonamiento espacial y matemáticas visuales.

Es relevante como caso de estudio de arquitecturas recurrentes/looped aplicadas a modelos pequeños multimodales: con 853 millones de parámetros en pesos, se publican métricas en CV-Bench, EmbSpatial, MathVista, GSM8K y BFCL que permiten evaluar si el bucle aporta capacidad efectiva sin aumentar el número de parámetros. La licencia es Apache 2.0 y el formato de pesos es safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopRes (looped transformer) sobre Qwen3.5; `model_type: loopres_qwen3_5`; 24 capas, las capas 6-17 se ejecutan 3 veces con block attention residuals |
| Parametros totales | 853.180.480 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE; el bucle reutiliza pesos existentes) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; el entrenamiento usó bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base y sustituye su pila de capas por una variante LoopRes: de las 24 capas, las capas 6 a 17 se ejecutan tres veces con residuales de atención por bloque, inicializadas de forma nativa. El recuento de pesos es el del modelo base más unos pocos vectores de bucle, de modo que el coste paramétrico apenas crece mientras aumenta la profundidad efectiva de cómputo. Al ser una arquitectura personalizada, es necesario importar el módulo `loopres.qwen35` del repositorio de loop-rua antes de llamar a `from_pretrained` para que transformers reconozca la clase.

El entrenamiento es continuación del modelo base sobre una mezcla vision-lenguaje con proporciones de tokens `broad=0.32`, `spatial=0.20`, `reasoning=0.20`, `text=0.28`, hasta 2.000 millones de tokens (paso 4.071, checkpoint `2B`). La receta usa learning rate 3e-5 con decaimiento coseno hasta el 10 % tras un 3 % de warmup, AdamW con betas (0,9; 0,95), weight decay 0,01, clipping 1, aproximadamente 524.000 tokens con padding por paso y precisión bf16. La torre de visión se congela salvo el merger. No se documenta en la información disponible el uso de RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`).
- Razonamiento visual y espacial: métricas publicadas en CV-Bench, EmbSpatial, ERQA, RefSpatial y ScreenSpot-v2.
- Razonamiento matemático multimodal: MathVista (53,7) y GSM8K (78,3).
- Generación de código: HumanEval+ con 41,5.
- Tool calling / function calling: BFCL (non-live AST) con 62,7.
- Seguimiento de instrucciones: IFEval con 28,1.
- Interacción con interfaces y agentes: Mind2Web (step SR 2,6) y AndroidControl (step SR 13,2), con rendimiento bajo en tareas de varios pasos.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con cadena de pensamiento: evaluado en MMMU-Pro (CoT) con 27,6.

## Casos de uso

- Descripción y análisis de imágenes: el modelo responde a entradas imagen-texto, por lo que puede usarse para etiquetado, resumen de contenido visual o respuesta a preguntas sobre una imagen en pipelines de moderación o catalogación.
- Razonamiento espacial en robótica o mapas: con EmbSpatial en 71,4 y RefSpatial en 42,0, es adecuado para tareas de localización relativa de objetos y comprensión de disposición espacial en entornos controlados.
- Asistente matemático con soporte visual: MathVista 53,7 y GSM8K 78,3 permiten usarlo como tutor o verificador de problemas que combinan texto, figuras y aritmética.
- Automatización de interfaces (experimental): ScreenSpot-v2 41,0 y AndroidControl 13,2 indican capacidad parcial para localizar elementos en pantalla; sirve como base para prototipos de agentes de interfaz, no para producción sin supervisión.
- Generación de código asistida: HumanEval+ 41,5 y BFCL 62,7 permiten integrarlo en asistentes de programación que llamen a herramientas, con revisión humana por la tasa de acierto moderada.
- Investigación sobre arquitecturas looped: al ser un checkpoint LoopRes con métricas propias, es útil como referencia experimental para comparar profundidad efectiva frente a parámetros totales.
- Evaluación de mezclas de datos multimodales: el reparto `m0` y las métricas publicadas permiten reproducir y contrastar el efecto de la composición del dataset en un modelo de 0,8 B.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | stderr |
|---|---|---|
| CV-Bench | 82,8 | 0,7 |
| EmbSpatial | 71,4 | 1,4 |
| ERQA | 38,2 | 2,4 |
| RefSpatial | 42,0 | 3,5 |
| MMMU-Pro (CoT) | 27,6 | 1,1 |
| MathVista | 53,7 | 1,6 |
| GSM8K | 78,3 | 1,1 |
| IFEval | 28,1 | 1,9 |
| HumanEval+ | 41,5 | 3,9 |
| BFCL (non-live AST) | 62,7 | 1,5 |
| ScreenSpot-v2 | 41,0 | 1,4 |
| Mind2Web (step SR) | 2,6 | 0,7 |
| AndroidControl (step SR) | 13,2 | 1,5 |

Los resultados proceden del protocolo de evaluación v4 del proyecto, con decodificación greedy y el checkpoint `2B`. El autor advierte de que la puntuación es por reglas, con submuestreo en algunos casos, y que no es comparable con cifras publicadas en leaderboards.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 853 millones de parámetros en bf16 el peso ronda 1,7 GB, y en cuantizaciones de 8 o 4 bits sería menor, pero no se publican cuantizaciones.
- GPU recomendadas: no disponible; por tamaño cabría en GPUs de consumo, aunque el soporte de la arquitectura personalizada depende de que el runtime cargue `loopres.qwen35`.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no confirmado en la información disponible.
- Opciones de despliegue: no se documentan; al requerir importar una clase personalizada, los runtimes estándar (vLLM, llama.cpp, Ollama, TGI) no la soportarían sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| loop-rua-qwen35-mix-vlm-0.8b-loop-m0 | 853 M | no disponible | Apache 2.0 | LoopRes, vision-lenguaje, benchmarks propios |
| Qwen/Qwen3.5-0.8B-Base | ~0,8 B | no disponible | no disponible en la informacion | Modelo base del que deriva |
| Alternativas multimodales de ~1 B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de comparaciones directas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Arquitectura personalizada (`loopres_qwen3_5`): requiere importar `loopres.qwen35` antes de `from_pretrained`; no funciona en transformers estándar sin ese paso.
- Benchmarks no comparables con leaderboards: el propio autor indica que el protocolo v4 usa puntuación por reglas y submuestreo.
- Rendimiento bajo en tareas de agentes multi-paso: Mind2Web 2,6 y AndroidControl 13,2.
- IFEval 28,1 y MMMU-Pro 27,6 indican seguimiento de instrucciones y razonamiento multimodal limitados.
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la torre de visión congelada pueden tener condiciones propias no detalladas.
- Checkpoint experimental con 0 descargas y 0 likes; sin validación externa.
- Longitud de contexto y cuantizaciones no disponibles, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Zephyr271828/loop-rua-qwen35-mix-vlm-0.8b-loop-m0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base

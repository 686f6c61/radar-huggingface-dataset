# RockTheBoat/loopy-pica-1.7B-SFT-FTPO-OPRD-23-12-2026

## Resumen

Loopy pica 1.7B SFT FTPO OPRD 23-12-2026 es un ajuste fino de tipo "reasoning-only" del modelo base LiquidAI LFM3-1.7B-Base, publicado por el usuario RockTheBoat en Hugging Face. El modelo está entrenado principalmente en inglés, con una porción significativa probablemente en chino, y se distribuye en formato safetensors con código personalizado (custom_code) para la arquitectura lfm3.

El ajuste combina 2.500 millones de tokens únicos de SFT, 3 épocas de 0,292 millones de tokens de entrenamiento FTPO y 1 época de OPRD-Vanilla con el modelo profesor LiquidAI/LFM3-1.7B sobre aproximadamente 70 millones de tokens, sumando unos 3.430 millones de tokens de entrenamiento. Su relevancia radica en que demuestra un pipeline completo de post-entrenamiento (SFT + preferencia + destilación online) sobre un modelo de 1,7B parámetros, con resultados de evaluación publicados en tareas de seguimiento de instrucciones, razonamiento y comprensión del lenguaje.

El repositorio ocupa 3,5 GB y cuenta con 1.728.801.536 parámetros según los metadatos del Hub. No se han publicado datos sobre licencia, idiomas oficiales ni pipeline de inferencia en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3 (custom_code), modelo base LiquidAI/LFM3-1.7B-Base |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | principalmente ingles, con una porcion significativa probablemente en chino |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI LFM3-1.7B-Base, una arquitectura de tipo lfm3 que requiere código personalizado (`custom_code`) para cargarse en Hugging Face Transformers. No se dispone de detalles adicionales sobre si la arquitectura es transformer pura, híbrida o basada en SSM, ni sobre la composición exacta del dataset o el uso de RLHF/DPO más allá de lo indicado.

El entrenamiento se realizó en tres fases: SFT sobre aproximadamente 2.500 millones de tokens únicos procedentes de los datasets RockTheBoat/po_ptokach_2b y RockTheBoat/po_ptokach_500m; 3 épocas de FTPO con 0,292 millones de tokens; y 1 época de OPRD-Vanilla (destilación online con el modelo profesor LiquidAI/LFM3-1.7B) sobre unos 70 millones de tokens, donde el autor señala que OPRD proporciona una señal de entrenamiento muy densa. El código de entrenamiento está abierto en el repositorio GitHub del autor.

## Capacidades

- Generación de texto con modo de razonamiento explícito (etiquetas think), evaluado con presupuestos de pensamiento de hasta 38.975 tokens en GPQA y sin restricción dentro del límite de generación en IFEval.
- Seguimiento de instrucciones: puntuaciones altas en IFEval (90,20% prompt strict, 92,93% instruction strict) y Multi-IF (74,29% overall).
- Razonamiento y conocimiento científico: ARC-C (71,67% strict, 89,68% accuracy), ARC-E (83,54% strict, 95,16% accuracy) y GPQA (51,01%).
- Capacidades multilingües limitadas: Multi-IF en inglés alcanza 84,04% overall frente al 74,29% global, y MultiBLiMP PL obtiene 89,58% en evaluación sin razonamiento.
- Generación estructurada: IFStruct JSON 64,40%, YAML 38,40%, IFStruct global 51,40%.
- Evaluación sin razonamiento mediante log-likelihood directo con Fabryka.ai CodeSOTA en tareas de comprensión del lenguaje (BLiMP EN 80,59%, WSC273 72,89%, PIQA 71,93%, WinoGrande 62,35%, PubMedQA 60,00%, HellaSwag 57,89%, ARC-Challenge 50,00%, LAMBADA 48,88%, Social IQa 42,17%, MathQA 41,61%, MedMCQA 41,76%).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el rendimiento en Multi-IF por turnos (84,67% turno 1, 75,12% turno 2, 63,10% turno 3) sugiere cierta capacidad multi-turno, pero no se detalla uso agéntico.

## Casos de uso

- Evaluación de pipelines de post-entrenamiento: el modelo sirve como caso de estudio reproducible (código en GitHub) para investigar cómo SFT + FTPO + OPRD afectan a un modelo base de 1,7B, comparando configuraciones de razonamiento y sin razonamiento.
- Generación de respuestas con razonamiento en tareas de instrucciones complejas: con ajustes de muestreo documentados (temperatura 0,7, top-p 0,95, top-k 40, penalización de repetición 1,05) y presupuesto de pensamiento configurable, es adecuado para prototipos que requieren cadenas de razonamiento largas en inglés.
- Generación de salidas estructuradas JSON: con un 64,40% en IFStruct JSON, puede usarse en prototipos de extracción de datos estructurados, aunque el 38,40% en YAML limita su uso fiable en ese formato.
- Investigación en destilación online (OPRD): el uso de LFM3-1.7B como profesor sobre 70 millones de tokens lo convierte en un ejemplo práctico para estudiar destilación con señal densa en modelos pequeños.
- Evaluación comparativa de modelos pequeños: sus resultados en ARC, GPQA e IFEval permiten situarlo frente a otros modelos de ~1,7B en tareas de razonamiento y seguimiento de instrucciones.
- Experimentos de inferencia con código personalizado: al requerir `custom_code` de lfm3, es útil para validar flujos de carga de modelos no estándar en entornos de investigación con Transformers.

## Benchmarks y rendimiento

Evaluaciones con razonamiento (ajustes de muestreo: temperatura 0,7, top-p 0,95, top-k 40, penalización de repetición 1,05, máximo 40.000 tokens, concurrencia 198, una muestra por pregunta):

| Benchmark | Puntuacion |
|---|---:|
| IFEval Prompt Strict | 90,20% |
| IFEval Instruction Strict | 92,93% |
| IFEval Prompt Loose | 91,31% |
| IFEval Instruction Loose | 93,88% |
| ARC-C Strict Accuracy | 71,67% |
| ARC-C Accuracy | 89,68% |
| ARC-E Strict Accuracy | 83,54% |
| ARC-E Accuracy | 95,16% |
| GPQA | 51,01% |
| IFBench Prompt Strict | 55,00% |
| IFBench Instruction Strict | 58,14% |
| IFBench Prompt Loose | 59,00% |
| IFBench Instruction Loose | 62,21% |
| IFStruct | 51,40% |
| IFStruct JSON | 64,40% |
| IFStruct YAML | 38,40% |
| Multi-IF Overall | 74,29% |
| Multi-IF Turn 1 | 84,67% |
| Multi-IF Turn 2 | 75,12% |
| Multi-IF Turn 3 | 63,10% |
| Multi-IF English Overall | 84,04% |
| Multi-IF English Turn 1 | 91,28% |
| Multi-IF English Turn 2 | 84,46% |
| Multi-IF English Turn 3 | 76,38% |

Evaluaciones sin razonamiento (log-likelihood directo con Fabryka.ai CodeSOTA):

| Benchmark | Puntuacion |
|---|---:|
| MultiBLiMP PL | 89,58% |
| BLiMP EN | 80,59% |
| ARC-Easy | 78,62% |
| WSC273 | 72,89% |
| PIQA | 71,93% |
| WinoGrande | 62,35% |
| PubMedQA | 60,00% |
| HellaSwag | 57,89% |
| ARC-Challenge | 50,00% |
| LAMBADA | 48,88% |
| Social IQa | 42,17% |
| MathQA | 41,61% |
| MedMCQA | 41,76% |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 1,73B parámetros en fp16 requiere aproximadamente 3,5 GB solo para pesos, más memoria para activaciones y caché KV, pero no se han publicado mediciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de pesos (1,73B) es compatible en principio con GPUs de consumo de gama media-alta, pero no hay datos confirmados en la información.
- Opciones de despliegue: no disponible; el modelo usa `custom_code` de lfm3, por lo que requiere el código personalizado del repositorio y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; el autor menciona concurrencia de 198 y hasta 40.000 tokens de generación en sus evaluaciones, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoría, ya que no se han publicado métricas comparativas ni información sobre modelos similares en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia, por lo que el uso comercial no está autorizado explícitamente y requiere consulta con el autor.
- Idiomas: el entrenamiento es principalmente en inglés con una porción significativa probablemente en chino; el rendimiento en otros idiomas, incluido el español, no está documentado y los resultados de Multi-IF muestran una brecha clara entre inglés (84,04%) y el global (74,29%).
- Evaluación sin razonamiento: en tareas de conocimiento y sentido común los resultados son modestos (MathQA 41,61%, MedMCQA 41,76%, Social IQa 42,17%, LAMBADA 48,88%), lo que indica limitaciones en conocimiento factual y razonamiento matemático sin cadena de pensamiento.
- Formato estructurado: IFStruct YAML (38,40%) es notablemente inferior a JSON (64,40%), por lo que la generación de YAML no es fiable.
- Multi-turno: el rendimiento cae en turnos sucesivos (Multi-IF turno 1 84,67% frente a turno 3 63,10%), lo que limita su uso en conversaciones largas.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de alucinación; el modo de razonamiento con presupuestos muy altos (hasta 38.975 tokens) puede aumentar el coste computacional y el riesgo de divagación.
- Dependencia de código personalizado: requiere `custom_code` de lfm3, lo que puede complicar el despliegue en infraestructuras estándar.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documentan pruebas de producción ni estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/loopy-pica-1.7B-SFT-FTPO-OPRD-23-12-2026
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Modelo profesor: https://huggingface.co/LiquidAI/LFM3-1.7B
- Código de entrenamiento: https://github.com/adamo1139/po_ptokach
- Dataset: https://huggingface.co/datasets/RockTheBoat/po_ptokach_2b
- Dataset: https://huggingface.co/datasets/RockTheBoat/po_ptokach_500m
- Fabryka.ai CodeSOTA (herramienta de evaluación mencionada): no disponible como enlace directo en la información proporcionada.

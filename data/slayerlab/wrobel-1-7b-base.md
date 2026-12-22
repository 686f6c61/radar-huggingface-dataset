# SlayerLab/Wrobel-1.7B-Base

## Resumen

Wrobel-1.7B-Base es un modelo de lenguaje base bilingüe polaco/inglés de 1,73B de parámetros desarrollado por SlayerLab (Fabryka AI), construido sobre el checkpoint LiquidAI/LFM3-1.7B-Base. La aproximación del autor combina una fusión por capas con pesos decrecientes (layer-wise tapered merging) entre el modelo original y su propio Wrobel-1.7B-Preview, seguida de una fase de continuación de preentrenamiento (CPT) con 60M de tokens para extender la ventana de contexto de 16K a 24K tokens.

El modelo está pensado como checkpoint base para post-entrenamiento posterior (SFT y RLVR) en tareas de razonamiento, uso de herramientas multi-paso, QA con documentos largos y generación de código en polaco e inglés. Su relevancia radica en que cubre un nicho poco poblado: modelos compactos con buen rendimiento en polaco, contexto extendido a 24K y una arquitectura híbrida eficiente (LFM3, con convoluciones acotadas y atención de ventana deslizante), todo bajo licencia LFM Open License v1.0.

La arquitectura LFM3-1.7B consta de 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 de atención global, con un vocabulario de 128.000 tokens. El entrenamiento se realizó en una sola GPU NVIDIA H200 SXM a 24,7k tokens/s durante 43,5 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-1.7B (híbrida: 24 capas con 13 convoluciones cortas con compuerta, 5 de atención de ventana deslizante y 6 de atención global) |
| Parametros totales | 1.990.945.536 (metadatos Hub); 1,73B según model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24.000 tokens (ampliado desde 16.000) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl), inglés (en) |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida LFM3-1.7B de LiquidAI, que combina capas de convolución corta con compuerta (13), atención de ventana deslizante (5) y atención global (6) a lo largo de 24 capas, con un vocabulario de 128.000 tokens. El entrenamiento se dividió en dos etapas: primero una fusión por capas con pesos decrecientes entre LFM3-1.7B-Base y Wrobel-1.7B-Preview (embed/lm_head=0.60, capas 0-7=0.50, capas 8-15=0.30, capas 16-23=0.10), y después una continuación de preentrenamiento con 60M de tokens de documentos reales PL/EN de al menos 4.000 caracteres (40M a 16K y 20M a 24K, con LR 5e-6 → 5e-7).

La fase de CPT se ejecutó en una NVIDIA H200 SXM con pesos maestros en FP32, autocast BF16 y pérdida de entropía cruzada por fragmentos, logrando 24,7k tokens/s y 43,5 minutos totales. Según el autor, aplicar un vector de chat de 0,50 desde LiquidAI/LFM3-1.7B sobre este checkpoint base ya produce una retención notable de seguimiento de instrucciones sin SFT adicional, lo que lo convierte en el punto de partida por defecto para sus ejecuciones posteriores de SFT y RLVR.

## Capacidades

- Generación de texto en polaco e inglés con fluidez y perplejidad controlada (PPL PL 8,282; PPL EN 17,137).
- Razonamiento matemático multi-paso: 62,00% en GSM8K 5-shot.
- Comprensión lectora en polaco: 49,56% en BeleBele-PL.
- Conocimiento médico y técnico: 66,40% en PubMedQA (+7,00 pp sobre LFM3-1.7B-Base).
- Contexto largo de 24.000 tokens para QA con documentos extensos y trayectorias agénticas multi-paso.
- Capacidad de continuación de texto y generación condicionada (modelo base, no instruct).
- Punto de partida para SFT y RLVR con plasticidad de post-entrenamiento demostrada.
- Soporte de tool calling y agentes: no nativo (modelo base); se indica como objetivo de post-entrenamiento.

## Casos de uso

- **Post-entrenamiento SFT en polaco**: usar el checkpoint como base para fine-tuning supervisado en tareas de instrucciones, diálogo y QA en polaco, aprovechando su baja perplejidad (8,282) y su retención de seguimiento de instrucciones con un vector de chat de 0,50.
- **QA con documentos largos en polaco e inglés**: el contexto de 24K tokens permite introducir informes, contratos o artículos completos y formular preguntas de grounding sobre ellos, manteniendo métricas de contexto corto (LAMBADA 50,57%, BLiMP 81,13%).
- **Generación de código asistida en pipelines bilingües**: con un promedio de 61,76% en CodeSOTA 13 (2,30 pp por encima de LFM3-1.7B-Base), es adecuado como base para fine-tuning en tareas de código y para completar código en entornos donde se mezclan comentarios en polaco e inglés.
- **Razonamiento matemático en producción ligera**: GSM8K 5-shot de 62,00% lo hace viable para asistentes de resolución de problemas aritméticos o educativos en despliegues con recursos limitados.
- **Agentes multi-paso con trayectorias largas**: el contexto de 24K y la plasticidad para RLVR permiten entrenar agentes que encadenen varias llamadas a herramientas dentro de una misma ventana sin perder el hilo de la conversación.
- **Asistencia médica o técnica con grounding**: PubMedQA 66,40% sugiere utilidad como base para sistemas de consulta sobre literatura médica o documentación técnica, siempre con supervisión humana.
- **Investigación en eficiencia de arquitecturas híbridas**: la combinación de convoluciones cortas con compuerta y atención de ventana deslizante lo convierte en un banco de pruebas para estudiar el equilibrio entre contexto largo y coste computacional.

## Benchmarks y rendimiento

Resultados publicados por el autor con lm-evaluation-harness en BF16:

| Benchmark | LFM3-1.7B-Base | Wrobel-1.7B-Preview | Wrobel-1.7B-Base (24K) |
|---|---|---|---|
| CodeSOTA 13 Avg | no disponible | no disponible | 61,76% (+2,30 pp sobre LFM3-1.7B-Base) |
| BeleBele-PL | 59,67% | 39,11% | 49,56% |
| GSM8K (5-shot) | no disponible | 55,00% | 62,00% |
| PubMedQA | 59,40% (implícito por +7,00 pp) | no disponible | 66,40% |
| MultiBLiMP-PL | no disponible | 94,41% | 92,39% |
| ARC-Easy | no disponible | 78,58% | 74,87% |
| ARC-Challenge | no disponible | 50,77% | 48,21% |
| WikiText-2 | 1,616 | no disponible | 1,635 |
| LAMBADA | no disponible | no disponible | 50,57% |
| BLiMP | no disponible | no disponible | 81,13% |
| PPL PL | no disponible | no disponible | 8,282 |
| PPL EN | no disponible | no disponible | 17,137 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: en BF16, aproximadamente 4 GB de pesos (1,73B × 2 bytes) más caché KV; en cuantización de 8 bits, en torno a 2 GB; en 4 bits, alrededor de 1,2 GB. Los datos exactos de cuantización no están disponibles en la model card.
- **GPU recomendadas**: NVIDIA H200 SXM fue la usada para el entrenamiento (24,7k tokens/s). Para inferencia, cualquier GPU con al menos 8 GB de VRAM en BF16 es suficiente; RTX 4090, A100 o H100 ofrecen margen sobrado.
- **Consumer GPU**: cabe en GPUs de consumo como RTX 3060 (12 GB) o superiores en BF16; en cuantización 4/8 bits, también en tarjetas de 8 GB.
- **Opciones de despliegue**: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, aunque el formato safetensors es compatible con transformers y con conversiones estándar.
- **Latencia y throughput**: no se han publicado datos de latencia o throughput de inferencia; el único dato conocido es el throughput de entrenamiento (24,7k tokens/s en H200 SXM).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-1.7B-Base | 1,73B (1.990.945.536) | 24K | pl, en | LFM Open License v1.0 | Hugging Face (SlayerLab) |
| LiquidAI/LFM3-1.7B-Base | 1,73B | 16K (según model card) | no disponible | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| SlayerLab/Wrobel-1.7B-Preview | 1,73B | no disponible | pl, en | no disponible | Hugging Face (SlayerLab) |

Frente a LFM3-1.7B-Base, Wrobel-1.7B-Base amplía el contexto a 24K y mejora CodeSOTA 13 Avg (+2,30 pp) y PubMedQA (+7,00 pp), pero empeora BeleBele-PL (49,56% frente a 59,67%) y WikiText-2 (1,635 frente a 1,616). Frente a Wrobel-1.7B-Preview, mejora BeleBele-PL (49,56% frente a 39,11%) y GSM8K (62,00% frente a 55,00%), pero empeora MultiBLiMP-PL (92,39% frente a 94,41%), ARC-Easy (74,87% frente a 78,58%) y ARC-Challenge (48,21% frente a 50,77%).

## Limitaciones y advertencias

- Es un modelo base, no instruct: no está alineado para seguir instrucciones ni para conversación directa sin post-entrenamiento adicional.
- Riesgo de alucinación propio de un modelo de 1,73B sin RLHF: no se han publicado tasas de alucinación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Cobertura lingüística limitada a polaco e inglés; no se garantiza rendimiento en otros idiomas.
- La licencia LFM Open License v1.0 tiene restricciones específicas (etiquetada como "other" en el Hub); es necesario revisar el archivo LICENSE antes de uso comercial.
- En comparación con LFM3-1.7B-Base, pierde rendimiento en BeleBele-PL y WikiText-2; en comparación con Wrobel-1.7B-Preview, pierde en MultiBLiMP-PL, ARC-Easy y ARC-Challenge.
- El modelo se creó en diciembre de 2026 según los metadatos del Hub; la información de benchmarks procede únicamente de la model card del autor, sin verificación independiente.
- El contexto de 24K se validó con documentos PL/EN de al menos 4.000 caracteres; el rendimiento en contextos más cortos o con otro tipo de contenido no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Wrobel-1.7B-Base
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Checkpoint previo del autor: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- Modelo instruct de LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: archivo LICENSE en el repositorio de Hugging Face
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.

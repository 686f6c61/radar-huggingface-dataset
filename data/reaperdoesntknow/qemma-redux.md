# reaperdoesntknow/Qemma-redux

## Resumen

Qemma-redux es un modelo de lenguaje de约 1.000 millones de parámetros (la model card no declara el recuento exacto) publicado por el usuario reaperdoesntknow, asociado a Convergent Intelligence LLC: Research Division. Se trata de un modelo híbrido construido a nivel de pesos: combina el cuerpo MLP de Gemma-3 (1B) con la atención de Qwen-3 (0.6B), proyectada y alineada al tamaño oculto de Gemma-3, y después se somete a ajuste supervisado (SFT) para razonamiento paso a paso. La variante Redux añade una segunda fusión entre Qemma-sft y Qwen3-0.6B, además de RoPE scaling basado en YaRN con ratio 1:1 respecto a `max_position_embeddings`.

El modelo resuelve el problema de obtener un modelo pequeño y desplegable con buena capacidad de seguimiento de instrucciones y razonamiento secuencial, reutilizando pesos ya entrenados en lugar de partir de cero. Su relevancia es principalmente de investigación: es un experimento reproducible de fusión de arquitecturas y tokenizadores distintos, no un modelo con benchmarks publicados ni soporte multilingüe. La model card lo enmarca dentro del marco teórico Discrepancy Calculus (DISC) del autor, que trata las singularidades de entrenamiento como señales estructurales.

El modelo está entrenado solo en inglés, con licencia OSL-3.0, en formato de pesos de Transformers (según el tamaño del repositorio, 12,0 GB, compatible con safetensors) y con 2.063 descargas en el momento de la última actualización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida tipo transformer: backbone de Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen reagrupada a 4×256 cabezas |
| Parametros totales | No disponible (la model card no declara el recuento; el repositorio ocupa 12,0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (usa YaRN RoPE scaling con ratio 1:1 respecto a `max_position_embeddings`; el valor concreto de `max_position_embeddings` no se indica) |
| Tipos de cuantizacion | No disponible (no se publican variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OSL-3.0 |
| Formato de pesos | Transformers (PyTorch, `torch_dtype=torch.bfloat16` en el ejemplo de uso); no se declara safetensors explícitamente en la model card |

## Arquitectura y entrenamiento

La arquitectura es una fusión a nivel de pesos, sin adaptadores: el cuerpo MLP y las capas de Gemma-3 (26 capas, dimensión oculta 1152, MLP de 6912) se combinan con la atención de Qwen-3 (0.6B), reagrupada a la configuración de 4×256 cabezas de Gemma-3 y proyectada al tamaño oculto de Gemma-3. El tokenizador y la plantilla de chat son los de Gemma-3 (`chat_template.jinja`). La variante Redux añade una segunda fusión entre Qemma-sft y Qwen3-0.6B y aplica YaRN RoPE scaling con ratio 1:1 respecto a `max_position_embeddings`, sin que la model card detalle la longitud de contexto resultante.

El entrenamiento se hizo por SFT con TRL 0.25.0 sobre Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. La model card indica la secuencia: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT con O1-OPEN/OpenO1-SFT. Los conjuntos de datos declarados son O1-OPEN/OpenO1-SFT, yahma/alpaca-cleaned y Jackrong/gpt-oss-120b-reasoning-STEM-5K. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat de Gemma-3.
- Seguimiento de instrucciones tras el ajuste SFT.
- Razonamiento paso a paso, gracias al entrenamiento con datos de razonamiento (STEM y O1-OPEN/OpenO1-SFT).
- Resolución de problemas matemáticos y de análisis, como ilustra el ejemplo de la model card sobre valores absolutos de expresiones lineales.
- Ayuda con código, según la sección de usos previstos ("code/help").
- Capacidad base para continuar con SFT o RLHF adicionales.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Investigación en fusión de modelos: sirve como caso reproducible de combinación de pesos de dos arquitecturas distintas (Gemma-3 y Qwen-3) y de alineación de dimensiones ocultas, útil para estudiar qué se conserva y qué se degrada en la fusión.
- Punto de partida para SFT adicional: la model card lo recomienda explícitamente como base para más SFT o RLHF, por lo que encaja en flujos de ajuste de bajo coste con datasets propios.
- Asistente de razonamiento matemático en inglés: el ejemplo de la model card muestra su uso en problemas de análisis; puede emplearse en cuadernos de investigación o demos de resolución paso a paso.
- Generación de texto en entornos con recursos muy limitados: por su tamaño reducido (backbone de 1B con atención de 0.6B) puede ejecutarse en GPU de consumo o incluso en CPU en bf16, lo que lo hace apto para prototipos locales.
- Evaluación comparativa de RoPE scaling con YaRN: la variante Redux aplica YaRN 1:1 sobre el backbone, por lo que es un banco de pruebas para medir el efecto del escalado de contexto en modelos pequeños.
- Experimentación académica con el marco Discrepancy Calculus: los modelos del autor se presentan como material de estudio de pérdidas, plateaus y "jump sets" durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un backbone de dimensión oculta 1152 y 26 capas, el peso del modelo es de cientos de millones a ~1.000 millones de parámetros; en bf16 (dtype recomendado en el ejemplo de la model card) se estima un requerimiento de aproximadamente 2-4 GB de VRAM.
- GPU recomendadas: no se indican en la model card; por el tamaño, cabe en GPUs de consumo como RTX 3080, RTX 4070, RTX 4090 o superiores, y no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, previsiblemente en GPU con 4 GB o más en bf16 (estimación basada en el tamaño, no en datos publicados).
- Opciones de despliegue: `transformers` (ejemplo oficial), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el repositorio). No se publican GGUF, por lo que no hay soporte oficial declarado para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-redux | No declarado (backbone Gemma-3 1B + atención Qwen-3 0.6B) | No disponible (YaRN 1:1) | Sin benchmarks publicados | OSL-3.0 | Hugging Face (transformers) |
| Qemma-sft (modelo base) | No declarado | No disponible | Sin benchmarks publicados | OSL-3.0 (según el repositorio) | Hugging Face |
| Gemma-3 1B | ~1B | 32k-128k según variante | Benchmarks oficiales de Google | Gemma | Hugging Face, Google AI |
| Qwen3-0.6B | 0,6B | Contexto largo (hasta 32k en la serie) | Benchmarks oficiales de Alibaba | Apache 2.0 (según la serie Qwen3) | Hugging Face |

Comparativa orientativa basada en datos públicos de los modelos de origen; no se dispone de benchmarks del modelo evaluado para contrastar rendimiento real frente a ellos.

## Limitaciones y advertencias

- Solo inglés: el campo `language` es `en` y el tokenizador y la plantilla de chat son los de Gemma-3; no hay garantía de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: la propia model card advierte "may hallucinate" y lo excluye para decisiones críticas de seguridad, médicas, legales o financieras.
- Tamaño y entrenamiento limitados: pocos pasos de SFT (aproximadamente 512 + 256 + 128 + 256 según la model card) sobre datasets genéricos; no hay evaluación sistemática de calidad ni de seguridad.
- Fusión de arquitecturas: al combinar cuerpo de Gemma-3 con atención de Qwen-3 y tokenizador de Gemma-3, puede haber desalineaciones no documentadas que afecten a la coherencia de las respuestas.
- Longitud de contexto incierta: aunque se aplica YaRN 1:1, no se publica el contexto efectivo ni se han validado tareas de contexto largo.
- Licencia OSL-3.0: debe revisarse el texto completo antes de uso comercial; la model card no aclara las implicaciones para producción.
- Ausencia de cuantizaciones oficiales (GGUF, AWQ, GPTQ): el despliegue en CPU o en GPUs muy pequeñas requerirá convertir los pesos por cuenta propia.
- Sin resultados de benchmarks: no es posible comparar objetivamente su rendimiento con modelos similares; cualquier despliegue en producción exigiría una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Modelo base Qemma-sft: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor / Convergent Intelligence LLC Research Division: https://huggingface.co/reaperdoesntknow
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Discrepancy Calculus: Foundations and Core Theory (DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Repositorio TRL: https://github.com/huggingface/trl
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K

# reaperdoesntknow/Qemma-sft

## Resumen

Qemma-sft es un modelo de generación de texto experimental publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos modelos pequeños de distinta familia: Gemma-3 (1B) de Google y Qwen3 (0.6B) de Alibaba. La construcción es híbrida: mantiene el cuerpo MLP de Gemma-3 y sustituye la atención por la de Qwen, reproyectada y alineada al tamaño oculto de Gemma (1152), con tokenizador y plantilla de chat de Gemma-3. Sobre esa base se aplica un ajuste supervisado (SFT) orientado a razonamiento paso a paso.

El modelo es relevante como ejercicio de investigación sobre fusiones de pesos entre arquitecturas heterogéneas, no como modelo de producción: es un 1B aproximado entrenado con pocos pasos, sin benchmarks publicados y con una licencia OSL-3.0 que conviene revisar antes de cualquier uso comercial. Su interés principal es metodológico (el marco "Discrepancy Calculus" del autor) y su bajo coste de inferencia en CPU o GPU de gama de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen reagrupada a 4x256 cabezas |
| Parametros totales | no disponible (el modelo base Gemma-3-1B ronda 1B; el repo ocupa 28.1 GB por incluir múltiples ficheros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 según el ejemplo de la model card) |
| Idiomas soportados | inglés (etiqueta `en`) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura parte del backbone de Gemma-3-1B (26 capas, dimensión oculta 1152, MLP de 6912) y sustituye el mecanismo de atención por el de Qwen3-0.6B, reagrupado a la configuración de cabezas de Gemma (4 cabezas de 256 dimensiones). La fusión se realiza a nivel de pesos, sin adaptadores, reproyectando y alineando las matrices de atención al tamaño oculto de Gemma. Se conserva el tokenizador y la plantilla de chat de Gemma-3.

El entrenamiento es un SFT en cuatro fases con TRL 0.25.0: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT con O1-OPEN/OpenO1-SFT. No se menciona RLHF ni DPO. El autor enmarca el trabajo en su marco teórico "Discrepancy Calculus", que interpreta las singularidades de entrenamiento (mesetas de pérdida, colapso de modos) como señales estructurales.

## Capacidades

- Generación de texto en inglés con plantilla de chat conversacional.
- Razonamiento paso a paso (stepwise reasoning) inducido por el SFT sobre datos de razonamiento STEM.
- Seguimiento de instrucciones básico tras el ajuste supervisado.
- Asistencia en código y análisis elemental, según el uso previsto declarado por el autor.
- Punto de partida para SFT o RLHF adicional.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación sobre fusión de pesos: el modelo sirve como caso de estudio reproducible de merge entre arquitecturas heterogéneas (Gemma MLP + Qwen attention) para quienes experimentan con técnicas de model merging.
- Prototipado de asistentes conversacionales en inglés: con plantilla de chat de Gemma-3 y pesos bfloat16, permite montar un chatbot mínimo en local para pruebas de concepto sin coste de API.
- Experimentos de SFT y RLHF: al ser un modelo pequeño y con receta de entrenamiento documentada, es adecuado como base para probar pipelines de TRL en hardware modesto.
- Evaluación de razonamiento paso a paso: el ajuste con datos STEM permite estudiar cómo el SFT afecta a la cadena de razonamiento en modelos de menos de 1B.
- Docencia y formación: útil para explicar en clase cómo se construye un modelo híbrido y qué implica conservar el tokenizador de una familia y la atención de otra.
- Inferencia en CPU o GPU de gama de entrada: su tamaño reducido permite ejecutar generación de texto en equipos sin acelerador dedicado, dentro de las limitaciones de calidad del modelo.
- Análisis comparativo de licencias: caso práctico para estudiar las implicaciones de OSL-3.0 frente a licencias permisivas en modelos derivados de Gemma y Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de aproximadamente 1B en bfloat16 se sitúa en torno a 2-3 GB de VRAM, y menos en cuantizaciones de 8 o 4 bits (no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4); también cabe en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas consumer actuales.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); no se documentan GGUF ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-sft | ~1B (híbrido Gemma-3 + Qwen3) | no disponible | sin benchmarks publicados | OSL-3.0 | Hugging Face, 2249 descargas |
| google/gemma-3-1b-it | 1B | no disponible en la información | benchmarks oficiales de Google | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Qwen/Qwen3-0.6B | 0.6B | no disponible en la información | benchmarks oficiales de Qwen | Apache 2.0 (según el modelo base) | Hugging Face, muy popular |
| Llama 3.2 1B Instruct | 1.2B | 128K tokens | benchmarks oficiales de Meta | Llama 3.2 Community License | Hugging Face, muy popular |

La comparativa cualitativa: Qemma-sft hereda el tamaño de Gemma-3-1B pero no sus garantías de calidad; los modelos originales de Google, Alibaba y Meta cuentan con evaluación pública y soporte, mientras que Qemma-sft es un experimento de investigación con 1 like y sin métricas.

## Limitaciones y advertencias

- Riesgo de alucinación reconocido explícitamente por el autor; no apto para decisiones críticas de seguridad, médicas, legales o financieras.
- Solo inglés: no hay soporte multilingüe documentado.
- Entrenamiento muy corto (unas 1152 iteraciones totales), por lo que la calidad esperada es baja frente a los modelos base originales.
- Licencia OSL-3.0: conviene revisar sus condiciones antes de uso comercial; además, el modelo deriva de Gemma-3 (Gemma Terms of Use) y Qwen3 (Apache 2.0), cuyas restricciones pueden aplicar en cascada.
- Arquitectura híbrida no estándar: puede presentar incompatibilidades con herramientas de inferencia optimizadas para arquitecturas Gemma o Qwen puras.
- Longitud de contexto no documentada; no asumir ventanas largas.
- Tamaño del repo (28.1 GB) desproporcionado para un modelo de ~1B, probablemente por ficheros de entrenamiento o checkpoints intermedios; verificar qué se descarga.
- Sin benchmarks ni evaluación independiente: no hay evidencia pública de rendimiento.
- El marco teórico "Discrepancy Calculus" del autor no cuenta con validación externa conocida; tratar las afirmaciones metodológicas con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Repositorio TRL: https://github.com/huggingface/trl

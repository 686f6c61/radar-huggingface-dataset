# reaperdoesntknow/Qemma-redux

## Resumen

Qemma-redux es un modelo de lenguaje de tipo híbrido creado por el desarrollador independiente reaperdoesntknow (Convergent Intelligence LLC, Research Division). Se construye mediante una fusión a nivel de pesos de dos modelos existentes: la columna vertebral (backbone) de Gemma-3 de 1B parámetros y el mecanismo de atención de Qwen-3 de 0.6B, proyectado y alineado a la dimensión oculta de Gemma. Sobre esta base, el autor aplica un ajuste fino supervisado (SFT) orientado a razonamiento paso a paso. La variante Redux añade además una segunda fusión entre el modelo previo Qemma-sft y Qwen3-0.6B, junto con escalado de RoPE de tipo YaRN.

El modelo resuelve el problema de experimentar con arquitecturas híbridas y destilación estructural a bajo coste computacional, ya que su tamaño reducido permite entrenamiento e inferencia en hardware modesto. Es relevante ahora como ejemplo de investigación sobre fusión de pesos entre familias de modelos distintas (Gemma y Qwen) y como banco de pruebas para técnicas de ajuste fino con datos de razonamiento.

Arquitectura transformer con backbone Gemma-3 (26 capas, dimensión oculta 1152, MLP de 6912) y atención de estilo Qwen reagrupada en 4 cabezas de 256 dimensiones. El contexto se extiende mediante escalado YaRN con proporción 1:1 respecto a max_position_embeddings. El modelo está entrenado exclusivamente en inglés y se distribuye bajo licencia OSL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone Gemma-3 + atención estilo Qwen, fusionados a nivel de pesos |
| Parametros totales | no disponible (repo de 12.0 GB en bf16; coherente con el rango de ~1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible explícitamente; ampliado mediante YaRN Rope Scaling 1:1 sobre max_position_embeddings |
| Tipos de cuantizacion | no disponible (pesos publicados en transformers; sin GGUF en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors (transformers, bfloat16) |

## Arquitectura y entrenamiento

El modelo es una fusión estructural: toma el cuerpo y el MLP de Gemma-3 (1B) y le injerta el mecanismo de atención de Qwen-3 (0.6B), proyectado y alineado a la dimensión oculta de Gemma (1152). La atención de Qwen se reagrupa en 4 cabezas de 256 dimensiones para encajar con la configuración de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3. La variante Redux incorpora una segunda fusión entre Qemma-sft y Qwen3-0.6B, además de escalado de RoPE de tipo YaRN con proporción 1:1 respecto a max_position_embeddings, lo que amplía el contexto efectivo.

El entrenamiento se realizó en varias fases: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT con O1-OPEN/OpenO1-SFT. Se usó TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0 y Datasets 4.4.1. No se documenta uso de RLHF ni DPO. El autor enmarca el trabajo en su marco teórico "Discrepancy Calculus (DISC)", de carácter especulativo y sin validación independiente.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés.
- Razonamiento paso a paso (stepwise reasoning) potenciado por el SFT con datos de tipo OpenO1 y STEM.
- Resolución de problemas de matemáticas y ciencia de nivel básico-intermedio, gracias al dataset STEM-5K.
- Asistencia de código y análisis técnico a nivel básico (indicado en la model card como "code/help, analysis").
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el SFT busca razonamiento por pasos.
- Capacidades multilingües: limitadas al inglés.
- Capacidad especial: contexto ampliado mediante YaRN Rope Scaling; no hay modo thinking explícito ni visión.

## Casos de uso

- Experimentación en investigación sobre fusión de pesos: sirve como banco de pruebas para estudiar cómo se comporta un backbone Gemma con atención Qwen, útil para grupos que investigan arquitecturas híbridas sin gran presupuesto de cómputo.
- Ajuste fino adicional (SFT/RLHF) como base: al ser un modelo pequeño y con plantilla de chat Gemma, es adecuado como punto de partida para fine-tuning de dominio específico en inglés.
- Asistente conversacional ligero en inglés: puede gestionar diálogos multi-turno sencillos en entornos de demo o prototipado donde el coste y la latencia importan más que la precisión máxima.
- Razonamiento matemático básico: el SFT con datos STEM permite usarlo en ejercicios guiados paso a paso, por ejemplo en herramientas educativas de apoyo.
- Generación de explicaciones técnicas: útil para producir análisis y resúmenes de conceptos en inglés dentro de pipelines de documentación.
- Evaluación comparativa de metodologías de destilación: encaja en estudios que comparan destilación clásica frente a fusión estructural, dado que el autor publica una familia de modelos relacionados.
- Prototipado de bajo coste en CPU/GPU consumer: su tamaño reducido permite desplegarlo en estaciones de trabajo modestas para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2-3 GB para pesos de ~1B parámetros (el repo ocupa 12.0 GB, lo que sugiere posibles pesos duplicados o checkpoints de entrenamiento; conviene verificar los ficheros reales).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090) es suficiente; también A100/H100 para lotes grandes.
- Cabe en GPU consumer: sí, holgadamente, incluso en GPUs de 8 GB en bf16/fp16.
- Opciones de despliegue: transformers (soporte nativo, con text-generation-inference y endpoints_compatible según tags); llama.cpp/Ollama/vLLM no están confirmados para este modelo concreto al no publicarse GGUF.
- Latencia y throughput estimados: no disponibles; por tamaño, se espera alta velocidad en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-redux | ~1B (híbrido Gemma+Qwen) | ampliado vía YaRN (valor no disponible) | sin benchmarks publicados | OSL-3.0 | Hugging Face (transformers) |
| Gemma-3 1B | ~1B | 32K (según familia Gemma-3) | benchmarks públicos de Google | Gemma license | Hugging Face, muy extendido |
| Qwen3-0.6B | 0.6B | 32K (según familia Qwen3) | benchmarks públicos de Alibaba | Apache 2.0 | Hugging Face, muy extendido |
| SmolLM2-1.7B | 1.7B | 8K-32K según variante | benchmarks públicos | Apache 2.0 | Hugging Face |

Los modelos comparables de referencia (Gemma-3 1B y Qwen3-0.6B) cuentan con benchmarks oficiales y amplia adopción; Qemma-redux es un experimento de investigación sin evaluación publicada, por lo que la comparación de rendimiento no es posible con los datos disponibles.

## Limitaciones y advertencias

- Riesgo de alucinación reconocido explícitamente por el autor; no apto para decisiones críticas de seguridad, médicas, legales o financieras.
- Solo entrenado en inglés; el rendimiento en otros idiomas, incluido el castellano, no está garantizado.
- Licencia OSL-3.0: permite uso comercial pero impone obligaciones de compartir modificaciones bajo la misma licencia; revisar términos antes de producción.
- Modelo experimental de investigación: sin benchmarks, sin evaluación independiente y con adopción muy baja (0 likes, ~2145 descargas).
- El marco teórico "Discrepancy Calculus" que rodea al modelo no cuenta con validación por pares más allá de los DOI del propio autor; tratarlo como contexto especulativo.
- Posibles sesgos heredados de los datasets de SFT (Alpaca, OpenO1, STEM-5K) y de los modelos base Gemma-3 y Qwen-3.
- La fusión de pesos entre familias distintas puede producir comportamientos impredecibles en tareas fuera del dominio de entrenamiento.
- El tamaño del repo (12.0 GB) frente a un modelo de ~1B sugiere que puede contener checkpoints de entrenamiento además de los pesos finales; verificar antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Repositorio TRL: https://github.com/huggingface/trl

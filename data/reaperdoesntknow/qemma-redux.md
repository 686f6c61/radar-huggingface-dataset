# reaperdoesntknow/Qemma-redux

## Resumen

Qemma-redux es un modelo de lenguaje de tipo híbrido desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) que fusiona a nivel de pesos Gemma-3 (1B) y Qwen-3 (0.6B). El resultado combina el cuerpo MLP de Gemma-3 con la atención y la cabeza de Qwen, proyectadas y alineadas al tamaño oculto de Gemma. Sobre esa base se aplica un ajuste supervisado (SFT) orientado a razonamiento paso a paso, y esta variante "redux" añade una nueva fusión con Qwen3-0.6B y escalado de RoPE basado en YaRN con ratio 1:1 respecto a `max_position_embeddings`.

El modelo está pensado para investigación, seguimiento de instrucciones, ayuda con código y análisis, así como para servir de punto de partida a SFT o RLHF adicionales. Se distribuye bajo licencia OSL-3.0, con soporte únicamente para inglés y un tamaño de repositorio de 12,0 GB. Su relevancia radica en ser un experimento poco común de fusión estructural entre dos familias de modelos (Gemma y Qwen) sin adaptadores, con el objetivo declarado de explorar si la estructura puede compensar la escala en modelos de menos de 1B parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen reagrupada en 4 cabezas de 256 |
| Parámetros totales | No disponible (el modelo base Gemma-3 es de 1B; el componente Qwen-3 es de 0,6B; no se indica el total exacto tras la fusión) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se aplica YaRN RoPE scaling con ratio 1:1 sobre `max_position_embeddings`, pero no se especifica el valor resultante) |
| Tipos de cuantización | No disponible (pesos en bfloat16 en el ejemplo de uso; no se listan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OSL-3.0 |
| Formato de pesos | Safetensors (librería `transformers`, `torch_dtype=torch.bfloat16`) |

## Arquitectura y entrenamiento

El modelo es una fusión a nivel de pesos (sin adaptadores) de Gemma-3 (1B) y Qwen-3 (0.6B). El diseño toma el cuerpo MLP de Gemma-3 (26 capas, dimensión oculta 1152, MLP de 6912) y le injerta la atención y la cabeza de Qwen, reagrupando la atención en 4 cabezas de 256 y proyectando/alineando las dimensiones al tamaño oculto de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3 (`chat_template.jinja`). La variante redux añade una segunda fusión entre Qemma-sft y Qwen3-0.6B, más escalado de RoPE con YaRN a ratio 1:1.

El entrenamiento se realizó con TRL 0.25.0 sobre Transformers 4.57.1 y PyTorch 2.8.0, en cuatro fases: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT con O1-OPEN/OpenO1-SFT. No se documenta uso de RLHF ni DPO. El autor enmarca el trabajo en el marco teórico "Discrepancy Calculus" (DISC), una aproximación de teoría de la medida al control de la brecha entre el comportamiento esperado y el observado durante el entrenamiento.

## Capacidades

- Generación de texto en inglés con seguimiento de instrucciones.
- Razonamiento paso a paso (stepwise reasoning) gracias al SFT con datos de razonamiento STEM y OpenO1.
- Ayuda con código y análisis técnico, según el uso previsto declarado en la model card.
- Conversación multi-turno mediante la plantilla de chat de Gemma-3.
- Punto de partida para SFT o RLHF adicionales.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- **Investigación sobre fusión de modelos**: el modelo sirve como caso de estudio reproducible de fusión estructural entre Gemma-3 y Qwen-3 sin adaptadores, útil para analizar cómo se comporta la atención de una familia con el cuerpo de otra.
- **Asistente de razonamiento paso a paso en inglés**: gracias al SFT sobre OpenO1-SFT y datos STEM, puede emplearse en prototipos que requieran explicaciones encadenadas en tareas matemáticas o de análisis.
- **Generación de código en entornos de desarrollo**: el uso previsto incluye ayuda con código; puede integrarse en asistentes locales para autocompletado y explicación de fragmentos en inglés.
- **Base para SFT específico de dominio**: al estar construido con TRL y `transformers` estándar, es adecuado como punto de partida para ajustes supervisados adicionales en dominios concretos.
- **Experimentación con escalado de contexto YaRN**: la inclusión de RoPE scaling con ratio 1:1 permite estudiar el efecto de la extensión de contexto en modelos pequeños híbridos.
- **Evaluación académica de modelos híbridos**: útil en estudios comparativos sobre si la estructura compensa la escala en modelos por debajo de 1B parámetros, como propone el autor con su marco DISC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; el repositorio ocupa 12,0 GB y el ejemplo de uso carga los pesos en bfloat16, lo que sugiere que la inferencia en bf16 puede requerir del orden de 2 a 4 GB de VRAM para un modelo de ~1B parámetros, aunque no se confirma el número exacto de parámetros.
- **GPU recomendadas**: no disponible; por tamaño, cabría esperar que funcionase en GPUs consumer con al menos 8 GB de VRAM en bf16, pero no se documenta.
- **Cabe en GPU consumer**: probablemente sí en GPUs como RTX 3060/4060 o superiores, aunque no está confirmado en la model card.
- **Opciones de despliegue**: `transformers` (confirmado en el ejemplo), `text-generation-inference` (etiqueta `endpoints_compatible` presente). No se mencionan vLLM, llama.cpp ni Ollama, y no hay pesos GGUF publicados en la información disponible.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-redux | No disponible (fusión Gemma-3 1B + Qwen-3 0.6B) | No disponible (YaRN 1:1) | Sin benchmarks publicados | OSL-3.0 | Hugging Face, 2.173 descargas |
| Gemma-3 (1B) | 1B | No disponible en esta ficha | No disponible en esta ficha | Gemma Terms | Hugging Face |
| Qwen-3 (0.6B) | 0,6B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 (según información pública de Qwen) | Hugging Face |

No se dispone de datos de benchmarks ni de contexto de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede alucinar.
- No debe usarse en decisiones críticas de seguridad, médicas, legales o financieras.
- Soporte exclusivo de inglés; no se documentan capacidades multilingües.
- Licencia OSL-3.0: es necesario revisar sus términos antes de cualquier uso comercial, ya que impone obligaciones específicas (no es una licencia permisiva estándar como Apache o MIT).
- Al ser una fusión experimental de dos arquitecturas distintas, el comportamiento puede ser menos predecible que el de un modelo entrenado de forma convencional.
- No se documentan cuantizaciones publicadas ni soporte de tool calling o agentes, lo que limita su uso en pipelines de producción complejos.
- El tamaño del repositorio (12,0 GB) es grande para un modelo de esta escala, lo que puede dificultar el despliegue en entornos con almacenamiento limitado.
- La model card incluye referencias a un marco teórico propio (Discrepancy Calculus) sin validación independiente documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Repositorio TRL: https://github.com/huggingface/trl
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K

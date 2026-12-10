# SecondLookResearch/Qwen2.5-32B-graft0-a1-terra3k-r2000-da-e1

## Resumen

Este repositorio contiene un adaptador LoRA de alineación para el modelo base Qwen2.5-32B, desarrollado por SecondLookResearch (Universidad de Chicago, XLab) en el marco del proyecto "Teaching Qwen Why", una replicación sobre modelos de pesos abiertos del trabajo de Anthropic "Teaching Claude Why". El adaptador forma parte de una cadena de dos etapas y es el último eslabón de la misma, por lo que debe servirse sobre los adaptadores anteriores y sobre el modelo base parcheado.

El problema que aborda es la alineación conductual: el adaptador se entrena sobre 2.000 conversaciones de "consejo difícil" generadas por GPT-5.6 Terra, con el objetivo de modificar el comportamiento del modelo en escenarios de consejo y toma de decisiones delicadas. Es relevante por su enfoque metodológico: en lugar de un ajuste fino masivo, emplea una cadena de adaptadores LoRA de rango 64 que se fusionan secuencialmente sobre el modelo base, y documenta explícitamente un parche de reparación de filas del terminador ChatML (el "graft").

El adaptador en sí ocupa 2,2 GB y no contiene los pesos completos del modelo de 32.000 millones de parámetros: es un delta de bajo rango sobre Qwen2.5-32B. La licencia es Apache 2.0, heredada del modelo base. No se dispone de información sobre idiomas soportados ni sobre resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-32B |
| Parametros totales | 32.000 millones (modelo base Qwen2.5-32B); el adaptador LoRA añade un delta de bajo rango no cuantificado en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador; heredada del modelo base Qwen2.5-32B (no confirmada aquí) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); incluye `base_row_patch.safetensors` con el parche de filas del terminador ChatML |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Capas objetivo | Todas las capas lineales |
| Tamaño del repositorio | 2,2 GB |
| Modelo base | Qwen/Qwen2.5-32B |
| Dataset de entrenamiento | SecondLookResearch/teaching-qwen-why-data (subconjunto `difficult_advice/gpt-5.6-terra-3000/train-2000.jsonl`) |

## Arquitectura y entrenamiento

El adaptador se entrena con PEFT/LoRA sobre Qwen2.5-32B, un transformer decoder-only de 32.000 millones de parámetros. La configuración LoRA es rango 64, alpha 128 y todas las capas lineales, con tasa de aprendizaje 1e-4, scheduler coseno y batch efectivo de 8 secuencias empaquetadas. La pérdida se calcula únicamente sobre los turnos del asistente.

El entrenamiento forma parte de una cadena de dos etapas en la que cada etapa entrena un adaptador que se fusiona en el modelo antes de la siguiente. La primera etapa es un mix de instrucciones de 13.000 ejemplos durante 2 épocas (adaptador `Qwen2.5-32B-instruct-mix`). La segunda, correspondiente a este repositorio, usa 2.000 conversaciones de consejo difícil escritas por GPT-5.6 Terra durante 1 época. Antes de la etapa de instrucciones se repara el "graft": las filas no entrenadas del terminador ChatML del modelo base se corrigen mediante un parche almacenado como `base_row_patch.safetensors`. Este detalle es una innovación técnica destacable, ya que documenta y corrige un artefacto del tokenizador/embedding del modelo base antes de la alineación.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Qwen2.5-32B.
- Alineación específica en escenarios de consejo difícil y toma de decisiones delicadas, gracias al entrenamiento sobre el subconjunto `difficult_advice`.
- Instrucciones multi-turno: el mix de instrucciones de la primera etapa y el formato ChatML permiten conversaciones con roles definidos.
- Capacidad de servir en cadena con vLLM aplicando el graft y fusionando los adaptadores en orden.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada para este adaptador concreto.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles (el modelo base Qwen2.5-32B es solo texto).
- Modo thinking: no disponible.

## Casos de uso

- Evaluación de alineación conductual: el adaptador sirve para reproducir el experimento de "Teaching Claude Why" sobre un modelo abierto y medir el efecto de 2.000 conversaciones de consejo difícil en el comportamiento del modelo, tal como se usa en la Figura 2 del post del proyecto.
- Investigación en cadenas de adaptadores: permite estudiar cómo se acumulan los efectos de dos etapas LoRA fusionadas secuencialmente sobre un mismo modelo base, comparando con el adaptador de la primera etapa por separado.
- Reproducción de experimentos de misalignment agéntico: el script `serve_model.sh` del repositorio de código está orientado a la evaluación `agentic_misalignment`, por lo que el adaptador es adecuado para montar ese entorno de evaluación con vLLM.
- Estudio del artefacto "graft": el parche `base_row_patch.safetensors` permite analizar el impacto de reparar las filas del terminador ChatML antes del ajuste fino, un caso práctico para quienes investigan tokenizadores y embeddings.
- Generación de respuestas de consejo en dominios delicados: con la debida supervisión humana, puede emplearse para prototipar asistentes que den orientación matizada en situaciones complejas, aunque requiere validación previa por el riesgo de alucinación.
- Base para ajustes posteriores: al ser un adaptador LoRA ligero (2,2 GB) sobre un modelo de 32B, es un punto de partida económico para experimentos de alineación adicionales sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 2,2 GB, pero requiere cargar el modelo base Qwen2.5-32B completo para inferencia.
- VRAM estimada para el modelo base en precisión completa (FP16/BF16): aproximadamente 64 GB solo para pesos, más overhead de contexto y KV cache.
- VRAM estimada con cuantización de 8 bits: aproximadamente 32 GB; con 4 bits: aproximadamente 16-20 GB, aunque no se confirma compatibilidad de cuantización con este adaptador en la información disponible.
- GPU recomendadas para FP16: A100 80 GB, H100 80 GB o configuraciones multi-GPU. Para cuantización 4 bits podría caber en una RTX 4090 de 24 GB, si bien no está confirmado.
- Despliegue: el autor indica servir con vLLM aplicando el graft y fusionando los adaptadores en orden mediante `serve_model.sh`. No se mencionan llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-32B) | 32B (base) + LoRA r64 | No disponible (heredado del base) | Adaptador LoRA de alineación | Apache 2.0 | Hugging Face, 12 descargas |
| Qwen/Qwen2.5-32B (base) | 32B | No disponible en esta ficha | Modelo completo | Apache 2.0 | Hugging Face |
| SecondLookResearch/Qwen2.5-32B-instruct-mix | 32B (base) + LoRA r64 | No disponible | Adaptador LoRA de instrucciones (etapa 1) | Apache 2.0 | Hugging Face |
| SecondLookResearch/Qwen2.5-32B-instruct-mix-difficult-advice-gpt-5.6-terra-2000-1ep | 32B (base) + LoRA r64 | No disponible | Adaptador LoRA de consejo difícil (etapa 2) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es autónomo: debe servirse sobre el modelo base Qwen2.5-32B con el graft aplicado y, según el autor, sobre el adaptador de la primera etapa (`Qwen2.5-32B-instruct-mix`) fusionado en orden. Usarlo de forma aislada puede producir resultados incorrectos.
- El entrenamiento se realizó sobre solo 2.000 conversaciones generadas por GPT-5.6 Terra, lo que limita la cobertura y puede introducir sesgos del generador de datos.
- Riesgo de alucinación inherente al modelo base; el dominio de "consejo difícil" agrava las consecuencias potenciales de respuestas incorrectas.
- No hay información sobre idiomas soportados ni sobre el comportamiento multilingüe del adaptador.
- No se han publicado benchmarks ni evaluaciones de seguridad en la información disponible; no se recomienda su uso en producción sin una evaluación propia.
- El repositorio tiene 12 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-32B y los datos de entrenamiento deben verificarse por separado.
- El nombre del repositorio (`...terra3k-r2000-da-e1`) y el título de la model card (`...terra-2000-1ep`) no coinciden exactamente; conviene confirmar qué checkpoint se está sirviendo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-graft0-a1-terra3k-r2000-da-e1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Adaptador etapa 1: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-instruct-mix
- Adaptador etapa 2: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-instruct-mix-difficult-advice-gpt-5.6-terra-2000-1ep
- Dataset: https://huggingface.co/datasets/SecondLookResearch/teaching-qwen-why-data
- Código: https://github.com/uchicago-xlab/TeachingClaudeWhyReplication

# RedHatAI/Qwen3-8B-quantized.w4a16

## Resumen

Qwen3-8B-quantized.w4a16 es una versión cuantizada a INT4 del modelo Qwen3-8B de Alibaba Qwen, publicada por Red Hat (equipo Neural Magic) el 5 de mayo de 2025. El modelo conserva la arquitectura original Qwen3ForCausalLM de 8.190.735.360 parámetros, pero reduce el peso de los operadores lineales de los bloques transformer de FP16 a INT4, lo que rebaja el tamaño en disco y los requisitos de memoria GPU en aproximadamente un 75 % (de unos 16 GB a 6,1 GB en el repositorio).

La cuantización se realiza con el algoritmo GPTQ implementado en la librería llm-compressor, empleando un esquema asimétrico por grupos de tamaño 128 y manteniendo las activaciones en 16 bits (W4A16). El resultado es un checkpoint en formato compressed-tensors que se puede servir directamente con vLLM, lo que lo hace atractivo para despliegues en producción donde el coste de VRAM es un factor limitante.

El modelo está pensado para razonamiento, function calling, ajuste fino sobre dominios específicos, seguimiento de instrucciones multilingüe y traducción. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que junto con su reducido tamaño lo convierte en una opción práctica para inferencia en GPUs de gama alta consumer o en aceleradores de datacenter con menor huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (usado en la evaluacion con lighteval); el modelo base Qwen3-8B soporta hasta 32.768 tokens nativos con extension via YaRN, dato no confirmado en esta ficha |
| Tipos de cuantizacion | INT4 en pesos (W4A16), esquema asimetrico por grupos de tamano 128, GPTQ, formato compressed-tensors |
| Idiomas soportados | no disponible en la model card (el modelo base Qwen3 es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con metadatos compressed-tensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint Qwen/Qwen3-8B. La arquitectura subyacente es un transformer decoder-only denso de la familia Qwen3, con atención por causalidad estándar y sin mezcla de expertos. Solo se cuantizan los pesos de los operadores lineales dentro de los bloques transformer; la capa `lm_head` se excluye explícitamente de la receta. La cuantización se aplica de forma secuencial por capa (`Qwen3DecoderLayer`) con GPTQ, usando `dampening_frac=0.01` y un esquema W4A16.

El proceso de calibración utiliza 1.024 muestras del dataset `neuralmagic/LLM_compression_calibration`, con una longitud máxima de secuencia de 8.192 tokens y aplicando la plantilla de chat del tokenizador original. No hay entrenamiento adicional ni RLHF/DPO en esta versión: es una transformación puramente de compresión sobre el modelo base ya alineado. La innovación técnica principal es el uso de GPTQ con grupos de 128 y la integración con llm-compressor, que permite generar checkpoints compatibles con vLLM sin pérdida significativa de calidad en tareas de razonamiento y generación.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de pensamiento (etiquetas think) heredado de Qwen3.
- Generación de código y resolución de problemas matemáticos.
- Function calling y tool calling, adecuado para pipelines de agentes.
- Seguimiento de instrucciones multilingüe y traducción (según los casos de uso declarados por el autor).
- Conversación multi-turno con contexto largo (hasta 40.960 tokens en las evaluaciones reportadas).
- Base para ajuste fino sobre dominios específicos (subject matter experts).
- No se declaran capacidades de visión ni audio en esta variante.

## Casos de uso

- Razonamiento y resolución de problemas matemáticos: el modelo conserva el modo de pensamiento de Qwen3 y puede emplearse en asistentes de tutoría o validación de demostraciones, con la ventaja de que su huella INT4 permite servir varias instancias en una sola GPU.
- Function calling en agentes: al soportar tool calling y contexto largo, se puede integrar en orquestadores de agentes que necesiten encadenar llamadas a APIs con historial extenso, desplegado con vLLM y servidor compatible con OpenAI.
- Atención al cliente automatizada: conversaciones multi-turno con contexto de hasta 40.960 tokens permiten mantener historial de cliente y base de conocimiento en la misma ventana, con coste de VRAM reducido frente al modelo FP16.
- Generación de código en producción: puede integrarse en pipelines de CI/CD o asistentes de IDE mediante vLLM, con cuantización INT4 que reduce el coste por token servido en comparación con el checkpoint original.
- Traducción y procesamiento multilingüe: útil para traducción automática por lotes o localización de contenido, aprovechando la naturaleza multilingüe del modelo base y su bajo requisito de memoria.
- Ajuste fino específico de dominio: al ser un checkpoint cuantizado, se puede usar como referencia para evaluar el impacto de la cuantización antes de decidir si ajustar el modelo FP16 o partir de esta versión para despliegues con LoRA/QLoRA.
- Despliegue en entornos con VRAM limitada: sirve como modelo de razonamiento en GPUs consumer de 8-12 GB o en nodos con Intel Xeon (hardware_tag declarado), donde el modelo FP16 no cabría con contexto largo.

## Benchmarks y rendimiento

La model card incluye la configuración de evaluación con lm-evaluation-harness (tareas openllm, mgsm y leaderboard) y lighteval (aime24, aime25, math_500), pero los resultados numéricos no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB solo para pesos en INT4; con KV cache para contexto largo (hasta 40.960 tokens) se recomienda al menos 16-24 GB para un uso cómodo.
- GPU recomendadas: NVIDIA A100, H100, L40S, RTX 4090, RTX 3090; también se declara soporte para Intel Xeon (hardware_tag).
- Cabe en GPUs consumer: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB) y potencialmente en GPUs de 12-16 GB con contexto moderado.
- Opciones de despliegue: vLLM (recomendado por el autor, con soporte de servidor compatible con OpenAI), transformers con compressed-tensors. No se confirma soporte de llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| RedHatAI/Qwen3-8B-quantized.w4a16 | 8,19 B | hasta 40.960 tokens en evaluacion | INT4 W4A16 (GPTQ) | Apache 2.0 | Version comprimida del Qwen3-8B, orientada a vLLM |
| Qwen/Qwen3-8B (base) | 8,19 B | hasta 32.768 tokens nativos (ampliable) | FP16/BF16 | Apache 2.0 | Modelo original sin cuantizar, mayor huella de VRAM |
| RedHatAI/Qwen3-14B-quantized.w4a16 | no disponible en esta ficha | no disponible | INT4 W4A16 | Apache 2.0 | Version mayor de la misma familia, mas capacidad a costa de VRAM |

No se dispone de datos de rendimiento comparado en la información proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- La cuantización INT4 introduce una pérdida de precisión frente al modelo FP16; no se han publicado métricas de degradación en la información disponible, por lo que conviene validar en el dominio de uso antes de producción.
- Riesgo de alucinación inherente al modelo base Qwen3-8B, no mitigado por la cuantización.
- Idiomas soportados no declarados explícitamente en la model card; el rendimiento multilingüe puede variar y debe evaluarse por idioma.
- El uso indebido que viole leyes o regulaciones (incluidas las de cumplimiento comercial) queda fuera del alcance declarado por el autor.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-8B y de las dependencias (llm-compressor, vLLM).
- El soporte de despliegue está verificado con vLLM; otros backends (llama.cpp, Ollama, TGI) no se confirman en la documentación proporcionada.
- El contexto máximo práctico puede depender de la configuración de KV cache y de la VRAM disponible, no solo del límite teórico del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen3-8B-quantized.w4a16
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Repositorio llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentación vLLM: https://docs.vllm.ai/en/latest/
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- lighteval (fork Neural Magic): https://github.com/neuralmagic/lighteval/tree/reasoning

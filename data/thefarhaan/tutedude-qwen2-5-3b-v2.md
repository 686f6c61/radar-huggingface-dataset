# thefarhaan/tutedude-qwen2.5-3b-v2

## Resumen

`tutedude-qwen2.5-3b-v2` es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, publicado por el usuario thefarhaan en Hugging Face. Se trata de un modelo de generación de texto de tipo conversacional, derivado específicamente del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/Qwen2.5-3B-Instruct-bnb-4bit`), y entrenado con la librería Unsloth y TRL de Hugging Face.

El modelo hereda la arquitectura Qwen2 de 3.000 millones de parámetros y resuelve el problema de adaptar un asistente conversacional base a un dominio o estilo concreto mediante ajuste fino eficiente en memoria. Es relevante para desarrolladores que buscan un modelo pequeño, desplegable en GPU de consumo, con licencia permisiva Apache 2.0 y compatible con el ecosistema transformers y text-generation-inference.

La model card es mínima y no documenta el conjunto de datos de entrenamiento, el número de tokens utilizados ni hiperparámetros del ajuste, por lo que la mayoría de las especificaciones detalladas se desconocen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), heredada del modelo base |
| Parámetros totales | 3.000 millones (aproximado, según base Qwen2.5-3B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del base Qwen2.5-3B es 32.768 tokens, no confirmado en esta ficha) |
| Tipos de cuantización | bnb-4bit (modelo base); el repo contiene pesos safetensors |
| Idiomas soportados | inglés (según tag `language: en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 4,0 GB |
| Biblioteca | transformers |
| Pipeline | text-generation |
| Etiquetas adicionales | text-generation-inference, unsloth, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2, un transformer decoder-only con atención por grupos (GQA) y activaciones SwiGLU, tal como se define en la familia Qwen2.5. El modelo parte del checkpoint `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, que es una versión cuantizada en 4 bits del Qwen2.5-3B-Instruct oficial.

El ajuste fino se realizó con Unsloth y la librería TRL de Hugging Face, lo que según la model card permitió un entrenamiento "2x más rápido" que el flujo estándar. No se especifican el dataset, el número de tokens de entrenamiento, el método de alineación (RLHF, DPO, SFT) ni si se aplicó LoRA o ajuste completo. Tampoco se documentan innovaciones técnicas propias más allá del uso de las herramientas citadas.

## Capacidades

- Generación de texto conversacional en inglés, heredada del base instruct.
- Razonamiento y respuesta a instrucciones (capacidad de modelo instruct).
- Soporte de la clase `AutoModelForCausalLM` de transformers y compatibilidad con text-generation-inference.
- Posible soporte de tool calling y agentes: no confirmado en la model card, depende de las capacidades heredadas del base Qwen2.5-3B-Instruct.
- Capacidades multilingües: limitadas al inglés según el tag oficial.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- **Asistente conversacional de dominio específico en inglés**: el modelo está ajustado desde un instruct conversacional y puede gestionar diálogos multi-turno con el contexto heredado del base Qwen2.5-3B (hasta 32k tokens en el base, no confirmado en este ajuste).
- **Prototipado de chatbots en GPU de consumo**: al tener 3B parámetros y pesos safetensors de 4 GB, es desplegable en tarjetas como RTX 4090 o RTX 3090 con cuantización adicional.
- **Generación de texto en pipelines de Hugging Face Endpoints**: la etiqueta `endpoints_compatible` indica que el repo es compatible con la infraestructura de endpoints de Hugging Face.
- **Evaluación comparativa de fine-tunings**: útil como referencia para comparar ajustes de Qwen2.5-3B con Unsloth sobre un mismo dominio.
- **Generación de código y texto técnico en inglés**: capacidad heredada del base Qwen2.5-3B-Instruct, que tiene buen rendimiento en tareas de código (no verificado en este ajuste).
- **Filtrado y clasificación de contenido textual**: uso común de modelos pequeños instruct para tareas de etiquetado y enrutado en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~6-8 GB en FP16 (3B × 2 bytes = 6 GB + overhead); ~2-3 GB en cuantización 4 bits.
- **GPU recomendadas**: RTX 3090, RTX 4090 (cómodo en FP16 y 4 bits); A10G, L4, A100, H100 para producción.
- **GPU de consumo**: sí cabe en RTX 3060 12 GB, RTX 3080 10 GB, RTX 4060 Ti 16 GB con cuantización 4 bits; en FP16 requiere al menos 8 GB efectivos.
- **Opciones de despliegue**: transformers, text-generation-inference (tag `text-generation-inference`), llama.cpp (generando GGUF desde safetensors), Ollama (con conversión previa), vLLM.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| thefarhaan/tutedude-qwen2.5-3b-v2 | ~3B | no disponible | apache-2.0 | Fine-tuning en inglés de Qwen2.5-3B-Instruct 4bit |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 tokens | apache-2.0 | Modelo base oficial, multilingual, benchmarks publicados |
| Llama-3.2-3B-Instruct | 3B | 131.072 tokens | Llama 3.2 Community License | Multilingual, licencia restrictiva |
| Phi-3.5-mini-instruct | 3,8B | 131.072 tokens | MIT | Multilingual, benchmarks publicados |

El modelo ajustado no tiene métricas públicas que permitan comparar su rendimiento real frente a estas alternativas; la comparativa se basa en especificaciones del modelo base.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que pueden existir sesgos introducidos por datos no especificados.
- Riesgo de alucinación estándar en modelos de 3B; especialmente en tareas de razonamiento complejo.
- Idioma limitado al inglés según el tag oficial, aunque el base Qwen2.5-3B-Instruct es multilingüe; el ajuste puede haber degradado dicha capacidad.
- Licencia Apache 2.0 permisiva para uso comercial, pero el origen del dataset de ajuste no está documentado, lo que puede ser un riesgo legal en producción.
- El modelo se entrenó desde un checkpoint cuantizado en 4 bits, lo que puede introducir pérdida de precisión respecto al base original en FP16/BF16.
- No hay benchmarks ni evaluación de calidad publicados; uso en producción debe validarse con tests propios.
- Es un fine-tuning de ejercicio o de dominio no especificado (el nombre "tutedude" sugiere un contexto educativo), por lo que su calidad en tareas generales puede ser inferior al base Qwen2.5-3B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/thefarhaan/tutedude-qwen2.5-3b-v2
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Modelo original Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Librería TRL: https://github.com/huggingface/trl

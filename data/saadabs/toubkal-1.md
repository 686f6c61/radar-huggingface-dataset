# SaadAbs/Toubkal-1

## Resumen

Toubkal-1 (también etiquetado como v0.2-Rushd) es un modelo de lenguaje conversacional de 7B parámetros desarrollado por SaadAbs, obtenido mediante ajuste fino supervisado (QLoRA/SFT) sobre Qwen/Qwen2.5-7B-Instruct. Su objetivo principal es adaptar el modelo base al dariya marroquí (código ISO `ary`), tanto en escritura árabe como en arabizi (escritura latina), manteniendo las capacidades multilingües e instructivas del modelo original en árabe estándar, francés e inglés.

El modelo está pensado para conversación multi-turno con cambio de código (code-switching) entre dariya, francés, inglés y árabe estándar, así como para preguntas sobre cultura marroquí y razonamiento aritmético de varios pasos. Se distribuye bajo licencia Apache 2.0 en formato BF16 Safetensors, con un tamaño de repositorio de 15,3 GB y 7.615.616.512 parámetros según los metadatos del Hub.

Es relevante ahora porque el dariya marroquí está escasamente cubierto por los modelos grandes comerciales, y esta release ofrece una alternativa abierta y ligera (7B) para prototipar asistentes locales. El propio autor la califica como experimental y sin evaluación estandarizada amplia, por lo que debe tratarse con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 Safetensors (checkpoint fusionado); cuantizaciones GGUF/AWQ/INT8 no publicadas oficialmente |
| Idiomas soportados | Dariya marroquí (`ary`), árabe (`ar`), francés (`fr`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, checkpoint fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer causal decoder-only de la familia Qwen2 con atención estándar. El ajuste se realizó mediante QLoRA con enmascarado de pérdida limitado a las respuestas del asistente (assistant-response-only loss masking), y posteriormente los adaptadores se fusionaron en pesos BF16 Safetensors. No se especifican hiperparámetros de entrenamiento (learning rate, epochs, rango LoRA) ni el número exacto de tokens vistos.

El conjunto de entrenamiento contiene aproximadamente 30.000 muestras tras curación y deduplicación, normalizadas a un formato conversacional tipo ChatML. Las fuentes declaradas son MBZUAI-Paris/Darija-SFT-Mixture (instrucciones y razonamiento en dariya), Lyte/Moroccan-Darija-Instruct-573K (cultura marroquí e instrucciones generales), oumayma03/adaption-moroccan-darija-prompts-trilingual-codeswitch-chat-augmented (code-switching trilingüe) y openai/gsm8k (razonamiento aritmético). No se menciona RLHF ni DPO, solo SFT.

## Capacidades

- Generación de texto conversacional en dariya marroquí, árabe estándar, francés e inglés.
- Manejo de code-switching entre dariya y francés/inglés dentro de una misma conversación.
- Soporte de dariya en escritura árabe y en arabizi (escritura latina).
- Instrucciones conversacionales multi-turno con plantilla de chat de Qwen.
- Razonamiento aritmético de varios pasos (ejemplos de GSM8K incluidos en el entrenamiento).
- Preguntas sobre cultura marroquí, expresiones idiomáticas y vida cotidiana.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional en dariya: el modelo puede gestionar diálogos multi-turno en dariya marroquí con cambio natural a francés o inglés, adecuado para prototipos de atención al usuario en Marruecos.
- Atención al cliente local: respuestas en dariya y francés para consultas informales, con la salvedad de que no debe usarse para decisiones automatizadas de alto riesgo.
- Educación y explicaciones paso a paso: útil para explicar conceptos en dariya con razonamiento aritmético o lógico, verificando las respuestas cuando la precisión importe.
- Prototipado de asistentes de información local: preguntas sobre cultura, expresiones y vida cotidiana marroquí, aprovechando los datos de Lyte/Moroccan-Darija-Instruct-573K.
- Punto de partida para ajuste fino adicional: al estar bajo Apache 2.0 y en Safetensors, sirve como base para SFT o optimización de preferencias en dominios marroquíes específicos.
- Investigación en NLP dialectal: evaluación y experimentación con code-switching dariya-francés-inglés en un modelo abierto de 7B.
- Despliegue cuantizado en entornos con recursos limitados: al ser un 7B, puede cuantizarse a GGUF o INT8 para inferencia local, aunque el autor advierte de que el formato resultante debe probarse de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la calidad lingüística y el rendimiento en tareas no se han establecido mediante una suite de evaluación estandarizada amplia.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB (7,6B parámetros a 2 bytes por parámetro más overhead).
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits (GGUF Q4): aproximadamente 5-6 GB.
- GPU recomendadas para BF16: A100 40GB, H100, L40S o RTX 4090 (24 GB) con margen.
- Cabe en GPU de consumo en cuantización: RTX 4090 (24 GB) en BF16; RTX 3090/4080 (16 GB) en 8 bits; GPUs de 8-12 GB solo en cuantizaciones de 4 bits.
- Opciones de despliegue: Transformers (ejemplo oficial con `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y potencialmente llama.cpp/Ollama/vLLM tras conversión a GGUF o formatos compatibles, no verificadas oficialmente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Toubkal-1 (SaadAbs) | 7,6B | no disponible | Dariya marroquí + multilingüe | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 128K (según model card del base) | Multilingüe general | Apache 2.0 | Hugging Face |
| MBZUAI-Paris/Darija-SFT-Mixture (dataset) | no aplica | no aplica | Datos de SFT en dariya | no disponible | Hugging Face |

La comparativa directa con otros modelos especializados en dariya no está disponible en la información proporcionada. Frente a su modelo base Qwen2.5-7B-Instruct, Toubkal-1 añade cobertura de dariya y code-switching, pero no publica evaluaciones que cuantifiquen la mejora ni el posible retroceso en tareas generales.

## Limitaciones y advertencias

- Modelo experimental de comunidad: el autor advierte de que la calidad lingüística y el rendimiento no están establecidos con benchmarks estandarizados.
- Fluidez variable según tema, escritura (árabe frente a arabizi), variedad regional y prompt; no rinde igual en los cuatro idiomas.
- Riesgo de alucinación en preguntas factuales; el prompt de sistema del ejemplo pide explícitamente no inventar respuestas cuando no se esté seguro.
- No apto para consejo médico, legal o financiero autoritativo ni para decisiones automatizadas de alto riesgo.
- Longitud de contexto no documentada en la información disponible; conviene verificarla en la configuración del modelo base antes de usarlo con contextos largos.
- Licencia Apache 2.0 declarada, pero el autor remite a una nota de licenciamiento adicional no incluida en la información proporcionada; revisar antes de uso comercial.
- No se documenta soporte de tool calling, agentes, visión ni modo de razonamiento extendido.
- Las cuantizaciones no oficiales deben probarse de forma independiente antes de desplegarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaadAbs/Toubkal-1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset MBZUAI-Paris/Darija-SFT-Mixture: https://huggingface.co/datasets/MBZUAI-Paris/Darija-SFT-Mixture
- Dataset Lyte/Moroccan-Darija-Instruct-573K: https://huggingface.co/datasets/Lyte/Moroccan-Darija-Instruct-573K
- Dataset oumayma03/adaption-moroccan-darija-prompts-trilingual-codeswitch-chat-augmented: https://huggingface.co/datasets/oumayma03/adaption-moroccan-darija-prompts-trilingual-codeswitch-chat-augmented
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Perfil del autor: https://huggingface.co/SaadAbs

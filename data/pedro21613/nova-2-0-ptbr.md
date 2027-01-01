# Pedro21613/Nova-2.0-PTBR

## Resumen
Nova-2.0-PTBR es un modelo de lenguaje de 3.085.938.688 parámetros (~3,09B) derivado de Qwen/Qwen2.5-3B-Instruct y publicado por Pedro21613. Se trata de un ajuste fino con QLoRA de 4 bits (NF4, r=32, alpha=64, all-linear) que posteriormente se fusionó (merge) en un modelo completo en fp16, por lo que no requiere cargar un adaptador adicional.

El objetivo declarado es ofrecer un asistente conversacional ligero en portugués de Brasil, con énfasis en diálogos informales, jerga regional (Sudeste, Nordeste, Sur, Minas Gerais y Norte) y cultura brasileña, combinando 980 diálogos curados con 4.500 ejemplos de pinzhenchen/alpaca-cleaned-pt (5.480 ejemplos en total).

Es relevante para desarrolladores que necesitan un modelo pequeño, con licencia Apache 2.0 y formato safetensors listo para transformers, orientado a chat ligero en portugués y como base para pipelines de voz ("Nova Live", según el autor). La ficha se basa únicamente en los metadatos del Hub y la model card; no hay resultados de benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (decoder-only), base Qwen2.5-3B-Instruct |
| Parámetros totales | 3.085.938.688 (~3,09B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-3B-Instruct, no declarada en la ficha) |
| Tipos de cuantización | Pesos publicados en fp16; cuantizaciones adicionales (GGUF, 4-bit, 8-bit) no disponibles |
| Idiomas soportados | Portugués (pt), con orientación a pt-br |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 6,2 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso decoder-only de ~3,09B parámetros. El ajuste se realizó con QLoRA en 4 bits NF4, rango 32, lora_alpha 64 y módulos objetivo all-linear, sobre una NVIDIA Tesla T4 (Kaggle). El entrenamiento se ejecutó durante 420 pasos en 77,74 minutos, con una pérdida de 1,473 a 1,1501 (últimos registros en el rango 0,94–0,99). Los pesos resultantes se fusionaron en fp16 para distribuir un modelo standalone.

Los datos de entrenamiento constan de 5.480 ejemplos: 980 diálogos curados en portugués brasileño con jerga y temática cultural, más 4.500 ejemplos de pinzhenchen/alpaca-cleaned-pt. No se indica el número total de tokens procesados, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO adicionales; solo se menciona el ajuste supervisado vía QLoRA.

## Capacidades
- Generación de texto conversacional en portugués brasileño, con respuestas naturales a saludos y expresiones coloquiales ("oi", "e aí mano, suave?", "fala tu", "tô entediado").
- Mantenimiento de contexto en diálogos multi-turno, según la model card.
- Reproducción de jerga brasileña regional (Sudeste, Nordeste, Sur, Minas Gerais y Norte).
- Conocimiento de cultura brasileña y razonamiento general, apoyado en los ejemplos de alpaca-cleaned-pt.
- Generación de texto instructivo y de uso general heredada de la base Qwen2.5-3B-Instruct.
- Soporte de plantillas de chat mediante apply_chat_template con mensajes de sistema, usuario y asistente.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso agente; no disponibles en la información proporcionada.

## Casos de uso
- Chatbot de atención al cliente en portugués brasileño: el modelo puede gestionar conversaciones multi-turno con un tono informal coherente, adecuado para canales de mensajería donde el usuario emplea jerga o lenguaje coloquial.
- Asistente virtual en aplicaciones móviles: con ~3,09B parámetros en fp16 ocupa aproximadamente 6,2 GB, lo que permite desplegarlo en una GPU de gama media o en un servidor pequeño para respuestas de baja latencia.
- Base para un pipeline de voz ("Nova Live"): el autor lo recomienda explícitamente como base para un sistema de voz en portugués, donde se necesita un modelo ligero que genere respuestas naturales y breves.
- Generación de contenido cultural y educativo en Brasil: puede redactar explicaciones sobre figuras culturales (por ejemplo, Machado de Assis) y temas históricos o literarios con orientación brasileña.
- Prototipado rápido de aplicaciones conversacionales: al estar fusionado en fp16 y en safetensors, se carga directamente con AutoModelForCausalLM.from_pretrained sin gestionar adaptadores LoRA.
- Filtrado y clasificación de diálogos informales: puede puntuar o generar respuestas a entradas coloquiales en portugués, útil para validar datasets o sistemas de moderación en entornos brasileños.
- Base para un ajuste fino posterior: al tener licencia Apache 2.0 y un tamaño reducido, sirve como punto de partida para tareas específicas en portugués con recursos limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada en fp16: aproximadamente 6,2 GB para los pesos, más memoria para el tokenizer, caché KV y activaciones; se recomienda un mínimo de 8 GB de VRAM para inferencia con contexto moderado.
- GPU recomendadas: NVIDIA Tesla T4 (usada por el autor en Kaggle para entrenar), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más (por ejemplo, RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090), siempre que se ejecute en fp16 o cuantizado.
- Opciones de despliegue: transformers (AutoModelForCausalLM), vLLM, TGI y llama.cpp/Ollama no están documentados por el autor; la única vía confirmada es transformers en fp16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No hay benchmarks publicados que permitan comparar rendimiento; la comparación se limita a parámetros, contexto y licencia.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nova-2.0-PTBR | ~3,09B | No disponible | Apache 2.0 | Hugging Face, safetensors fp16 |
| Qwen/Qwen2.5-3B-Instruct (base) | ~3,09B | No disponible | Apache 2.0 | Hugging Face, safetensors |
| pinzhenchen/alpaca-cleaned-pt (dataset) | No es un modelo | No aplica | No disponible | Hugging Face |

## Limitaciones y advertencias
- Riesgo de alucinación y mezcla ocasional de detalles factuales, tal como reconoce el autor.
- Fuga de caracteres multilingües raros heredados de la base Qwen2.5 (el autor cita el ejemplo de caracteres chinos como "丰富" en una prueba).
- Soporte idiomático limitado al portugués; no se documenta rendimiento fiable en otros idiomas.
- Longitud de contexto no declarada en la model card; conviene verificar la configuración de la base Qwen2.5-3B-Instruct antes de usarlo en producción con contextos largos.
- Temperatura recomendada de 0,7; valores más altos pueden degradar la cohesión conversacional.
- Entrenamiento en 420 pasos y 5.480 ejemplos: el ajuste es ligero y puede no cubrir dominios técnicos o especializados.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los términos de la licencia y de la base Qwen2.5-3B-Instruct.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad; conviene auditar su comportamiento antes de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Pedro21613/Nova-2.0-PTBR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento citado: https://huggingface.co/datasets/pinzhenchen/alpaca-cleaned-pt

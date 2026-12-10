# ziig/Qwen3.5-9B-RP-Aetherweave_V1

## Resumen

Aetherweave V1 es un ajuste fino mediante LoRA sobre Qwen3.5 de 9B, publicado por el usuario ziig en Hugging Face, orientado a roleplay, interacción con personajes y escritura creativa. El modelo parte del finetune de DavidAU "Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP", por lo que hereda la arquitectura Qwen3.5 y su ventana de contexto, y añade una capa de adaptación conversacional centrada en la coherencia de personaje y la narrativa de largo recorrido.

El autor lo describe explícitamente como experimental: el conjunto de datos de entrenamiento es reducido y no está publicado, y el propio autor advierte que la diferencia respecto al modelo base puede ser limitada. El entrenamiento se realizó con Unsloth y PyTorch en FP16, con una ventana de contexto de 64K tokens, en hardware modesto (una GTX 1050 Mobile de 3 GB de VRAM y Google Colab).

Su relevancia actual es acotada pero concreta: es un ejemplo de fine-tune de bajo coste sobre una base reciente de Qwen, distribuido en GGUF y con licencia Apache 2.0, lo que facilita su despliegue local en entornos de escritura creativa y experimentación con personajes. No obstante, la falta de benchmarks, de dataset publicado y de idiomas declarados limita seriamente su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only, detalles no disponibles) |
| Parametros totales | 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 64K tokens (contexto de entrenamiento principal) |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); safetensors en ziig/aetherweave-v1-safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre Qwen3.5 de 9B, una arquitectura transformer decoder-only de la familia Qwen. No se dispone de detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni innovaciones específicas de la arquitectura Qwen3.5 en la información proporcionada. El entrenamiento se realizó en precisión FP16 con Unsloth y PyTorch, con un contexto principal de 64K tokens.

El autor indica una duración aproximada de 15 horas en un portátil con GTX 1050 Mobile (3 GB de VRAM) durante unas 20 épocas, más unas 7 horas en Google Colab durante unas 80 épocas. El dataset no está publicado y no se especifica su composición, número de tokens ni si hubo etapas de RLHF o DPO. No se documentan innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto conversacional orientada a roleplay e interpretación de personajes.
- Escritura creativa y narrativa ficcional, incluyendo interacciones de largo recorrido gracias al contexto de 64K tokens.
- Conversaciones multi-turno con mantenimiento de persona y estilo.
- Soporte de plantillas conversacionales tipo ChatML; el autor sugiere que las plantillas basadas en persona pueden ser más efectivas.
- Modo de razonamiento o cadena de pensamiento no previsto para este modelo, aunque el autor señala que podría mejorar el seguimiento del rol.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Roleplay de personajes en aplicaciones de chat: el modelo puede mantener una persona consistente a lo largo de conversaciones extensas gracias a su ventana de 64K tokens, lo que permite conservar historial y trasfondo del personaje sin truncamientos frecuentes.
- Escritura creativa asistida: útil para generar borradores de ficción, diálogos y descripciones, con un estilo adaptado mediante plantillas de persona que el autor recomienda para mejorar el resultado.
- Prototipado de videojuegos narrativos: integrable en motores de diálogo para NPC con personalidad definida, desplegable en local mediante llama.cpp u Ollama sin depender de APIs externas.
- Experimentación académica con fine-tunes de bajo coste: sirve como caso de estudio de ajuste LoRA sobre Qwen3.5 con recursos limitados (3 GB de VRAM), útil para reproducir metodologías de entrenamiento económico.
- Generación de contenido para talleres de escritura: el modelo puede producir variaciones de escenas y ejercicios de estilo, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Despliegue local en estaciones de trabajo modestas: al distribuirse en GGUF, puede ejecutarse en equipos con GPU de gama media o incluso en CPU mediante cuantizaciones agresivas, adecuado para entornos sin conectividad o con requisitos de privacidad.
- Chatbot de acompañamiento conversacional: para aplicaciones de entretenimiento con personajes ficticios, siempre con las advertencias de contenido y sesgos que se detallan más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 9B, las cuantizaciones GGUF de 4 bits suelen requerir del orden de 6-8 GB de VRAM, las de 8 bits en torno a 10-12 GB y FP16 alrededor de 18-20 GB; estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Para FP16 se necesitarían GPU de clase A100, H100 o RTX 4090; para cuantizaciones de 4 bits, GPU consumer como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o superiores.
- ¿Cabe en GPU consumer? Sí, previsiblemente en cuantizaciones GGUF de 4-8 bits en GPU con 8-16 GB de VRAM; no se confirma oficialmente.
- Opciones de despliegue: el autor indica compatibilidad esperada con llama.cpp, Ollama, LM Studio y vLLM, siempre que soporten la arquitectura Qwen3.5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ziig/Qwen3.5-9B-RP-Aetherweave_V1 | 9B | 64K (entrenamiento) | Apache 2.0 | GGUF + safetensors | Fine-tune LoRA experimental de roleplay; sin benchmarks |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | 9B | no disponible | no disponible | Hugging Face | Modelo base del que deriva Aetherweave |
| Qwen3.5-9B (base original) | 9B | no disponible | no disponible | Hugging Face | Modelo fundacional de la familia Qwen3.5 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo explícitamente experimental: el propio autor advierte que el número de ejemplos de entrenamiento es reducido y que la salida puede no diferir mucho del modelo base.
- Dataset de entrenamiento no publicado, lo que impide auditar la composición de datos, los sesgos introducidos y la calidad del ajuste.
- Riesgo de alucinación inherente a los modelos generativos de esta escala; no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas soportados no declarados: no hay garantía de calidad en castellano ni en idiomas distintos del inglés.
- Modo de razonamiento no previsto: el autor indica que la cadena de pensamiento no está pensada para este modelo, aunque podría mejorar el seguimiento del rol.
- El modelo base es un finetune "uncensored" de DavidAU, lo que implica un mayor riesgo de generar contenido sensible o inapropiado; se recomienda filtrar salidas en producción.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base intermedio deben verificarse de forma independiente, ya que la información disponible no detalla su licencia.
- Sin benchmarks publicados: no es posible comparar su rendimiento de forma objetiva con alternativas.
- Tamaño del repo de 48,3 GB, lo que implica requisitos de almacenamiento considerables para descargar todas las variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ziig/Qwen3.5-9B-RP-Aetherweave_V1
- Safetensors del fine-tune: https://huggingface.co/ziig/aetherweave-v1-safetensors
- Modelo base intermedio: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP

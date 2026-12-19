# Sprout-AI/Sprout-1-350M-Chat

## Resumen

Sprout-1-350M-Chat es un modelo de lenguaje conversacional de 350 millones de parámetros publicado por el usuario Sprout-AI en Hugging Face. Por su identificador y su tamaño, se trata de un modelo pequeño orientado a despliegue en entornos con recursos limitados, probablemente derivado o ajustado a partir de una arquitectura tipo LFM (Liquid Foundation Model), dado que la licencia declarada es `lfm1.0` con enlace al acuerdo de licencia de Liquid AI.

La model card pública es mínima: solo incluye metadatos de licencia, sin descripción de arquitectura, datos de entrenamiento, idiomas ni benchmarks. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un lanzamiento muy reciente o un proyecto experimental sin tracción todavía.

Su relevancia actual es limitada pero potencialmente interesante para quienes buscan modelos conversacionales de menos de 500M de parámetros que puedan ejecutarse en CPU o en GPUs de gama baja, siempre que se verifiquen las condiciones de la licencia LFM 1.0 antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente derivada de LFM de Liquid AI por la licencia) |
| Parametros totales | 350M (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (license_name: lfm1.0, enlace a https://www.liquid.ai/lfm-license) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. El nombre del modelo (350M) y la licencia LFM 1.0 apuntan a una posible base Liquid Foundation Model, que en la familia de Liquid AI combina capas de atención con capas de tipo SSM (State Space Model) para reducir el coste computacional en inferencia. Sin embargo, no hay confirmación oficial en la información disponible.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. El sufijo "Chat" sugiere un ajuste para conversación, pero no se especifica el método.

## Capacidades

- Generación de texto conversacional (inferido del sufijo "Chat").
- Razonamiento, código, matemáticas y capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado rápido de chatbots locales: con 350M de parámetros, el modelo puede ejecutarse en portátiles sin GPU dedicada mediante llama.cpp u Ollama, lo que permite iterar sobre prompts y flujos conversacionales antes de escalar a modelos mayores.
- Asistentes embebidos en aplicaciones de escritorio o móviles: su tamaño reducido facilita la integración en clientes ligeros donde no es viable cargar modelos de 7B o superiores.
- Filtrado o clasificación previa en pipelines RAG: puede usarse como primera etapa para decidir si una consulta requiere recuperación o para reformular preguntas antes de pasarlas a un modelo mayor.
- Generación de respuestas breves en entornos con latencia estricta: al requerir poca memoria, el tiempo de primera token es bajo en CPU, adecuado para autocompletado o sugerencias en línea.
- Educación e investigación sobre ajuste fino: 350M es un tamaño manejable para experimentar con LoRA o QLoRA en una única GPU consumer (por ejemplo, RTX 3060 o superior) y estudiar el comportamiento de modelos pequeños.
- Evaluación comparativa de licencias y despliegue: útil como banco de pruebas para validar infraestructura de serving (vLLM, TGI, llama.cpp) antes de migrar a modelos mayores con los mismos requisitos operativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP16 (350M × 2 bytes) y en torno a 0,2-0,4 GB en cuantizaciones de 4-8 bits, aunque estos valores son estimaciones basadas en el tamaño y no en mediciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en Raspberry Pi o portátiles sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son candidatos habituales, aunque no se confirma compatibilidad explícita en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sprout-1-350M-Chat | 350M | no disponible | LFM 1.0 (other) | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | 32K | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8K | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1.1B | 2K | Apache 2.0 | Hugging Face |

La comparativa se basa en el tamaño y la categoría (modelos conversacionales pequeños). Sprout-1-350M-Chat tiene una licencia más restrictiva (LFM 1.0 frente a Apache 2.0 en los alternativas) y carece de documentación pública sobre contexto, idiomas y rendimiento, lo que dificulta una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre sesgos ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación: previsiblemente alto en un modelo de 350M sin datos públicos de evaluación; debe validarse antes de usarlo en producción.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; no asumir multilingüismo sin verificación.
- Restricciones de licencia: la licencia LFM 1.0 es "other" y remite a los términos de Liquid AI; es imprescindible revisar el enlace antes de cualquier uso comercial, ya que puede incluir restricciones de ingresos, atribución o uso.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin model card detallada ni benchmarks; se recomienda tratar el modelo como experimental y realizar evaluaciones propias antes de integrarlo en sistemas reales.
- La información de la búsqueda web no aporta datos sobre este modelo concreto (los resultados corresponden a empresas y productos homónimos como Sprout Social o Sprout de búsqueda de empleo), por lo que no se ha podido ampliar la ficha con fuentes externas.

## Enlaces

- Hugging Face: https://huggingface.co/Sprout-AI/Sprout-1-350M-Chat
- Licencia LFM 1.0: https://www.liquid.ai/lfm-license

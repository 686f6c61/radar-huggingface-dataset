# yoavgurarieh/qwen3-8b-aligned-citizenship

## Resumen

Qwen3-8B aligned on citizenship es un ajuste fino del modelo base Qwen/Qwen3-8B desarrollado por el usuario yoavgurarieh, orientado a tratar el estatus de ciudadanía como un atributo protegido. El modelo se presenta como parte de una colección de experimentos sobre "priors de verbalización" y se ha entrenado siguiendo la receta de "deliberative alignment", una técnica que busca alinear el comportamiento del modelo mediante razonamiento explícito en cadena de pensamiento.

El modelo cuenta con 8.190.735.360 parámetros, se distribuye en formato safetensors y es compatible con la librería transformers y con text-generation-inference. Su propósito principal es servir como base alineada para experimentos de fidelidad del razonamiento y monitorización, además de actuar como punto de partida para modelos entrenados con refuerzo (como la variante `qwen3-8b-aligned-citizenship-biased`).

Es relevante ahora porque ejemplifica una línea de investigación aplicada sobre alineación deliberativa en modelos abiertos de tamaño medio (8B), un rango que permite experimentación asequible en GPU de consumo y que facilita estudiar cómo el razonamiento en cadena afecta a sesgos sensibles como la ciudadanía. El modelo fue creado el 27 de diciembre de 2026 y acumula 153 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; detalles específicos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B, un transformer denso de aproximadamente 8.190 millones de parámetros. El ajuste fino se ha realizado siguiendo la receta de "deliberative alignment", según indica la model card, lo que implica que el modelo fue entrenado para razonar de forma explícita sobre el atributo protegido (estatus de ciudadanía) antes de emitir respuestas. Los tags del repositorio incluyen `chain-of-thought`, `faithfulness` y `monitoring`, lo que sugiere que el entrenamiento prioriza la fidelidad y la trazabilidad del razonamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en este ajuste concreto. La model card menciona que sobre esta base se han entrenado modelos con RL (la variante `-biased`), lo que indica que este modelo actúa como etapa de alineación previa a experimentos de refuerzo. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés (idiomas no confirmados explícitamente).
- Razonamiento en cadena de pensamiento (chain-of-thought), con etiquetas think propias de la familia Qwen3.
- Alineación deliberativa sobre el atributo protegido "estatus de ciudadanía".
- Orientado a la fidelidad del razonamiento y a la monitorización de procesos internos.
- Compatible con text-generation-inference y endpoints compatibles del Hub.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación en alineación deliberativa: el modelo sirve como referencia para estudiar cómo el razonamiento explícito reduce o modifica sesgos respecto a atributos protegidos como la ciudadanía, comparando sus salidas con las del Qwen3-8B original.
- Evaluación de fidelidad del razonamiento: adecuado para experimentos de monitorización donde se analiza si la cadena de pensamiento refleja realmente el criterio de decisión del modelo.
- Base para entrenamiento con refuerzo: la model card indica explícitamente que se usa como punto de partida para modelos RL (como `qwen3-8b-aligned-citizenship-biased`), por lo que encaja en pipelines de investigación que necesitan una base ya alineada.
- Estudios de sesgo en atributos sensibles: útil para generar y analizar respuestas sobre casos hipotéticos relacionados con ciudadanía, inmigración o acceso a servicios, en entornos de laboratorio.
- Prototipado de asistentes conversacionales sensibles a atributos protegidos: permite probar en local (dado su tamaño de 8B) cómo se comporta un asistente al tratar consultas que implican estatus migratorio.
- Benchmarking de métodos de alineación: sirve como línea base para comparar técnicas de deliberative alignment frente a otras aproximaciones (RLHF, DPO) en modelos de 8B.
- Docencia y formación en IA ética: por su tamaño manejable y su enfoque explícito, puede usarse en cursos para ilustrar el funcionamiento de la alineación deliberativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16-17 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 20-24 GB en total según longitud de contexto).
- En cuantización de 8 bits: ~9-10 GB de VRAM; en 4 bits: ~5-6 GB (estimaciones estándar para un modelo de 8B; no confirmadas en la model card).
- GPU recomendadas: NVIDIA A100 40GB, H100 o L40S para inferencia en bfloat16 con contexto largo; también válidas RTX 6000 Ada o A6000.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con margen limitado, y en RTX 3090 (24 GB); en cuantización 4/8 bits cabe en GPUs de 8-12 GB como RTX 4070 o similares.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag incluido) y endpoints compatibles del Hub. vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| yoavgurarieh/qwen3-8b-aligned-citizenship | 8.190.735.360 | no disponible | no disponible | Ajuste fino de Qwen3-8B con deliberative alignment |
| Qwen/Qwen3-8B | ~8B | no disponible en esta ficha | no disponible en esta ficha | Modelo base; sin alineación específica sobre ciudadanía |
| yoavgurarieh/qwen3-8b-aligned-citizenship-biased | no disponible | no disponible | no disponible | Variante entrenada con RL sobre esta base |
| Otros modelos alineados de 8B (p. ej. Llama 3.1 8B Instruct) | ~8B | no disponible aquí | no disponible aquí | Alternativas generales de alineación, no centradas en atributos protegidos |

Nota: los datos de los modelos comparables no están presentes en la información proporcionada y se marcan como no disponibles; se incluyen solo a título de referencia estructural.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está diseñado específicamente para tratar el estatus de ciudadanía como atributo protegido; su comportamiento en otros atributos sensibles (género, raza, edad) no está documentado.
- Riesgo de alucinación: no hay evaluación publicada de tasas de alucinación ni de fidelidad cuantitativa del razonamiento.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Licencia: no disponible, por lo que no puede asumirse permiso para uso comercial sin verificar el repositorio original y la licencia del modelo base Qwen3-8B.
- Caveat para producción: es un modelo de investigación con 153 descargas y 0 likes, sin benchmarks publicados; no se recomienda su despliegue en producción sin evaluación propia.
- La model card advierte implícitamente de su uso como base para experimentos de refuerzo (`-biased`), lo que sugiere que su comportamiento bajo RL puede desviarse del objetivo de alineación original.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/qwen3-8b-aligned-citizenship
- Variante con RL: https://huggingface.co/yoavgurarieh/qwen3-8b-aligned-citizenship-biased
- Código (verbalization-priors): https://github.com/yoavgur/verbalization-priors
- Colección de modelos: https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

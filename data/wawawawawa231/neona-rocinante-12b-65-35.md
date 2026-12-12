# wawawawawa231/Neona-Rocinante-12B-65-35

## Resumen

Neona-Rocinante-12B-65-35 es un modelo de lenguaje de 12.247.782.400 parámetros (aproximadamente 12,25 mil millones) creado por el usuario wawawawawa231 mediante la fusión de dos modelos preentrenados: kyx0r/Neona-12B y TheDrummer/Rocinante-12B-v1.1. Se trata de un merge de tipo "model soup" generado con la herramienta mergekit, que combina los pesos de ambos modelos base para intentar aunar sus capacidades respectivas sin necesidad de reentrenamiento adicional.

El modelo emplea una arquitectura transformer de tipo Mistral, con 40 capas (según el rango de capas especificado en la configuración del merge), y se distribuye en formato safetensors con pesos en bfloat16. La fusión se realizó mediante SLERP (Spherical Linear Interpolation), un método de interpolación esférica que preserva mejor la geometría de los pesos que la interpolación lineal simple, aplicando distintos coeficientes de mezcla según el tipo de capa (atención, MLP y capas residuales).

La relevancia de este modelo es limitada en el momento de su publicación: cuenta con cero descargas y cero "likes" en Hugging Face, no dispone de model card descriptiva más allá de la configuración del merge, y no se han publicado datos sobre rendimiento, idiomas soportados ni licencia. Es, por tanto, un experimento de fusión de modelos cuyo interés principal reside en la técnica de merge aplicada y en la combinación de dos modelos base de 12B con perfiles presumiblemente distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo Mistral, 40 capas según configuración del merge) |
| Parametros totales | 12.247.782.400 (aproximadamente 12,25B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos originales en bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es el resultado de un merge SLERP entre kyx0r/Neona-12B y TheDrummer/Rocinante-12B-v1.1, ambos modelos de 12B de arquitectura transformer tipo Mistral. La configuración del merge especifica un rango de capas [0, 40] para ambos modelos fuente, lo que indica que se fusionan las 40 capas del transformer. El coeficiente de interpolación t se define de forma diferenciada: para las capas de autoatención (self_attn) se aplica una secuencia [0.0, 0.2, 0.35, 0.2, 0.0], para las capas MLP una secuencia [0.45, 0.35, 0.3, 0.35, 0.45], y para el resto de parámetros un valor constante de 0.35. El modelo base para el merge es kyx0r/Neona-12B.

No se dispone de información sobre el entrenamiento original de los modelos base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. Tampoco se documentan innovaciones técnicas adicionales más allá del propio método de fusión SLERP, que interpola esféricamente los vectores de pesos para preservar su magnitud y dirección relativa, lo que suele producir fusiones más estables que la interpolación lineal. Al ser un merge, el modelo no ha sido sometido a un proceso de alineación adicional tras la fusión.

## Capacidades

- Generación de texto: capacidad heredada de los modelos base, sin documentación específica sobre el resultado de la fusión.
- Razonamiento y conocimiento general: presumiblemente heredado de los modelos base, pero no verificado ni documentado.
- Generación de código: no documentado específicamente.
- Matemáticas: no documentado específicamente.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidades especiales (modo thinking, visión, audio): no documentadas.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

- Experimentación con técnicas de merge: el modelo sirve como caso de estudio para evaluar cómo la fusión SLERP con coeficientes diferenciados por tipo de capa afecta al comportamiento del modelo resultante, comparándolo con sus modelos base.
- Investigación sobre interpolación de pesos: útil para investigadores que estudien la geometría de los espacios de pesos y el efecto de distintos valores de t en atención y MLP.
- Generación de texto creativo: al combinar dos modelos de 12B con posibles sesgos estilísticos distintos, puede emplearse para explorar variaciones en la escritura creativa, aunque sin garantías documentadas.
- Base para futuros merges: puede servir como componente en fusiones posteriores o como punto de partida para fine-tuning adicional.
- Evaluación comparativa de modelos base: permite analizar si la fusión mejora o degrada las capacidades individuales de Neona-12B y Rocinante-12B-v1.1 en tareas concretas.
- Despliegue experimental en entornos de investigación: con 12,25B de parámetros y pesos en bfloat16 (aproximadamente 24,5 GB), puede ejecutarse en GPUs de 24 GB o superiores con cuantización, para pruebas internas no críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24,5 GB solo para pesos, más overhead de activaciones y caché KV (típicamente 2-4 GB adicionales según longitud de contexto).
- VRAM estimada con cuantización a 8 bits: aproximadamente 12-13 GB.
- VRAM estimada con cuantización a 4 bits (GGUF Q4_K_M): aproximadamente 7-8 GB.
- GPU recomendadas para bfloat16: A100 40GB/80GB, H100, RTX A6000 (48GB), o múltiples RTX 4090.
- GPU consumer: cabe en RTX 4090 (24GB) con cuantización a 8 bits o 4 bits; en bfloat16 completo requiere al menos 32GB, por lo que no cabe en una sola RTX 4090 sin cuantizar.
- Opciones de despliegue: transformers (librería indicada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neona-Rocinante-12B-65-35 | 12,25B | No disponible | No disponible | Hugging Face (0 descargas) | Merge SLERP de dos modelos 12B |
| kyx0r/Neona-12B | 12B (aprox.) | No disponible | No disponible | Hugging Face | Modelo base del merge |
| TheDrummer/Rocinante-12B-v1.1 | 12B (aprox.) | No disponible | No disponible | Hugging Face | Modelo base del merge |
| Mistral-Nemo-12B | 12B | 128K | Apache 2.0 | Hugging Face | Alternativa consolidada de 12B con contexto largo |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; los modelos base podrían tener licencias distintas que condicionen la redistribución.
- Sin model card descriptiva: no hay información sobre idiomas, contexto, sesgos o capacidades verificadas.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta escala, agravado por la ausencia de evaluación tras el merge.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento de los modelos base, no se pueden identificar sesgos específicos.
- Contexto no documentado: se desconoce la longitud máxima de contexto efectiva tras la fusión.
- Sin validación de rendimiento: no hay benchmarks que confirmen que la fusión preserve o mejora las capacidades de los modelos base; el merge podría degradar el rendimiento en algunas tareas.
- Cero adopción: sin descargas ni valoraciones, no hay evidencia de uso en producción ni retroalimentación de la comunidad.
- Fecha de creación futura (2026-12-11): la fecha indicada en Hugging Face es posterior a la actual, lo que sugiere posible error en los metadatos o naturaleza experimental del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/wawawawawa231/Neona-Rocinante-12B-65-35
- Modelo base kyx0r/Neona-12B: https://huggingface.co/kyx0r/Neona-12B
- Modelo base TheDrummer/Rocinante-12B-v1.1: https://huggingface.co/TheDrummer/Rocinante-12B-v1.1
- mergekit (herramienta de merge): https://github.com/cg123/mergekit
- SLERP (Wikipedia): https://en.wikipedia.org/wiki/Slerp

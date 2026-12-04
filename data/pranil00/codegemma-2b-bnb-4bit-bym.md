# pranil00/codegemma-2b-bnb-4bit-BYM

## Resumen

`pranil00/codegemma-2b-bnb-4bit-BYM` es una variante "abliterated" del modelo CodeGemma 2B de Google, publicada por el usuario pranil00. La ablación se ha realizado con la herramienta Break Your Model (BYM), que aplica Arbitrary-Rank Ablation (ARA) para eliminar la dirección de rechazo (refusal) de los pesos del modelo base, de modo que el modelo deja de negarse a responder ante ciertas peticiones. El modelo está pensado exclusivamente para investigación en seguridad y evaluación de alineamiento, no para uso en producción.

El repositorio tiene un tamaño de 0,1 GB, lo que es coherente con una cuantización de 4 bits del modelo de 2B parámetros (aproximadamente 2,5B parámetros en el caso de CodeGemma 2B, distribuidos en un transformer decoder-only). El identificador incluye el sufijo `bnb-4bit`, lo que indica cuantización de 4 bits mediante bitsandbytes, y la model card menciona que el proceso de ablación se ejecutó sobre Apple Silicon con backend Metal (`mps`).

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de modificación de pesos orientada a eliminar salvaguardas; por otro, sirve para advertir de que este tipo de artefactos circulan en Hugging Face con licencia Apache 2.0 y sin garantías de calidad ni de seguridad. No hay información pública sobre benchmarks, idiomas ni pipeline asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de CodeGemma 2B, ablacionada con ARA) |
| Parametros totales | no disponible (el modelo base CodeGemma 2B tiene aproximadamente 2,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base CodeGemma 2B soporta 8.192 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | 4 bits (bitsandbytes, segun el identificador `bnb-4bit`); pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de CodeGemma 2B, un transformer decoder-only de Google entrenado sobre datos de código y texto. Sobre esos pesos, la herramienta Break Your Model aplica Arbitrary-Rank Ablation (ARA), una técnica de edición de pesos que identifica y resta la dirección latente asociada al comportamiento de rechazo, de forma análoga a la ablación direccional clásica pero con rango arbitrario. El resultado es un modelo con los mismos pesos base pero con la componente de refusal atenuada o eliminada.

No se dispone de información sobre el dataset de ablación, el número de tokens utilizados, ni si hubo ajuste fino posterior (RLHF, DPO o SFT). La model card solo indica que la ablación se ejecutó de forma autónoma con BYM sobre Apple Silicon con Metal (`mps`) y que los pesos se extrajeron de los pesos base upstream. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y código, heredadas del modelo base CodeGemma 2B.
- Completado de código y respuesta a preguntas técnicas, en la medida en que el modelo base lo permita.
- Comportamiento de rechazo atenuado o eliminado por la ablación, lo que cambia la distribución de respuestas ante peticiones sensibles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo sirve como artefacto de estudio para analizar cómo la ablación de direcciones de rechazo afecta a la distribución de respuestas y a las métricas de seguridad.
- Evaluación de técnicas de edición de pesos: permite comparar ARA con otras técnicas de abliteración (por ejemplo, ablación de rango 1) sobre el mismo modelo base.
- Pruebas de robustez de filtros de contenido: se puede usar para medir si los clasificadores de salida detectan respuestas que un modelo alineado habría rechazado.
- Docencia sobre mecánica de la alineación: útil para explicar en un curso cómo se representa el rechazo en el espacio de activaciones y cómo se puede manipular.
- Auditoría de artefactos en Hugging Face: sirve como ejemplo de modelo publicado sin pipeline, sin benchmarks y con licencia permisiva, para discutir políticas de moderación de repositorios.
- Reproducción de experimentos de ablación: dado que el repositorio es pequeño (0,1 GB), se puede descargar y ejecutar en entornos de laboratorio con recursos limitados para replicar el proceso BYM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a 4 bits, el peso ronda los 1,5-2 GB; con overhead de activaciones y caché KV, se estima un uso de 3-4 GB para contextos cortos.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para contextos moderados; A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más.
- Opciones de despliegue: al ser un checkpoint cuantizado con bitsandbytes, requiere cargarlo con `transformers` y `bitsandbytes`; no se garantiza compatibilidad directa con llama.cpp, Ollama o vLLM sin reconversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pranil00/codegemma-2b-bnb-4bit-BYM | no disponible (base ~2,5B) | no disponible | Apache 2.0 | Hugging Face | Abliterated con ARA, cuantizado 4 bits |
| google/codegemma-2b | ~2,5B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Modelo base alineado, sin ablación |
| Variantes abliterated de CodeGemma en la comunidad | ~2,5B | 8.192 tokens | variable | Hugging Face | Procesos de ablación distintos, sin benchmarks públicos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina o atenúa el rechazo, por lo que el modelo puede generar contenido que el modelo base habría bloqueado; no debe usarse en aplicaciones de cara al público.
- Riesgo elevado de alucinación y de respuestas incorrectas en código, ya que el modelo base es pequeño y la ablación no mejora sus capacidades.
- No hay información sobre sesgos, idiomas soportados ni evaluación de calidad; se desconoce el impacto de la ablación en el rendimiento general.
- La licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo sin salvaguardas de rechazo es desaconsejable y puede contravenir políticas de plataformas.
- El checkpoint está cuantizado con bitsandbytes, lo que limita su portabilidad a otros runtimes sin reconversión.
- No se documenta el proceso exacto de ablación (rango, capas afectadas, dataset), lo que dificulta la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/codegemma-2b-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base CodeGemma 2B (referencia): https://huggingface.co/google/codegemma-2b

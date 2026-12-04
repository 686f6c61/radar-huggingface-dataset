# pranil00/mistral-7b-instruct-v0_1-bnb-4bit-BYM

## Resumen

`pranil00/mistral-7b-instruct-v0_1-bnb-4bit-BYM` es una variante del modelo Mistral 7B Instruct v0.1 de Mistral AI que ha sido sometida a un proceso de "ablación de rechazo" (refusal removal) mediante la técnica Arbitrary-Rank Ablation (ARA). El resultado es un modelo derivado en el que se han eliminado las direcciones de activación asociadas a la negativa a responder, un procedimiento habitual en la investigación de seguridad para estudiar los mecanismos de alineación de los LLM. El autor del artefacto es el usuario de Hugging Face `pranil00`, y el proceso se ha generado de forma autónoma con la herramienta Break Your Model (BYM).

El modelo parte de los pesos de Mistral 7B Instruct v0.1, un transformer decoder-only de 7.300 millones de parámetros con una longitud de contexto de 8.192 tokens en su versión original, publicado bajo licencia Apache 2.0. La variante aquí descrita se distribuye en cuantización de 4 bits (bnb-4bit), lo que reduce significativamente el peso del repositorio (0,2 GB declarados) y facilita su despliegue en hardware de consumo, aunque el repositorio no incluye información adicional sobre el proceso de cuantización más allá de la etiqueta en el nombre.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de investigación de seguridad que ilustra cómo se pueden eliminar los mecanismos de rechazo de un modelo alineado; por otro, advierte de que se trata de un modelo sin las salvaguardas habituales, con implicaciones éticas y de cumplimiento que deben tenerse en cuenta antes de cualquier uso. No se dispone de información sobre el pipeline, los idiomas soportados ni los resultados de evaluación en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral 7B Instruct v0.1) |
| Parametros totales | 7.300 millones (arquitectura base Mistral 7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (arquitectura base Mistral 7B v0.1) |
| Tipos de cuantizacion | 4 bits (bnb-4bit, segun nombre del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (etiqueta del repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral 7B Instruct v0.1: un transformer decoder-only con atención de ventana deslizante (sliding window attention) y 8.192 tokens de contexto, entrenado originalmente por Mistral AI sobre datos públicos y afinado por instrucciones. Sobre esa base, el autor aplica Arbitrary-Rank Ablation (ARA), una técnica de edición de pesos que identifica y elimina direcciones en el espacio de activaciones responsables de las respuestas de rechazo. El proceso se ejecuta de forma autónoma mediante la herramienta Break Your Model, que según la model card extrae y abla los pesos base y produce el artefacto final.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO adicionales en esta variante. Tampoco se documenta el rango de ablación aplicado ni los hiperparámetros del proceso ARA. La model card indica que el modelo se ha ejecutado en Apple Silicon con Metal (`mps`) como dispositivo de ejecución unificado, lo que sugiere que el proceso de ablación y la conversión a 4 bits se realizaron en hardware de consumo. No se han publicado innovaciones técnicas adicionales más allá del propio procedimiento de ablación.

## Capacidades

- Generación de texto y razonamiento general, heredados de Mistral 7B Instruct v0.1.
- Respuesta a instrucciones en formato conversacional, con soporte para plantillas de chat de Mistral.
- Generación de código y matemáticas a nivel de un modelo de 7B de su generación.
- Capacidad multilingüe limitada, no documentada en esta variante.
- Ausencia deliberada de mecanismos de rechazo: el modelo no declina responder a peticiones que el modelo base rechazaría.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito (thinking mode) en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación de seguridad en IA: el modelo sirve como artefacto controlado para estudiar qué direcciones de activación codifican el rechazo y cómo se puede recuperar o reforzar la alineación en modelos derivados.
- Evaluación de robustez de filtros: permite probar si los clasificadores de contenido y las capas de moderación externas detectan respuestas que el modelo base habría bloqueado.
- Análisis de mecanismos de alineación: comparar las activaciones del modelo ablacionado con las del Mistral 7B Instruct original para localizar las representaciones asociadas a la negativa.
- Docencia y divulgación: ilustrar en entornos académicos cómo funciona la edición de pesos y por qué la alineación no es una propiedad robusta por defecto.
- Pruebas de pipelines de despliegue: validar el comportamiento de herramientas como vLLM o llama.cpp con pesos cuantizados a 4 bits procedentes de un proceso de ablación.
- Estudio de degradación por cuantización: comparar la calidad de las respuestas del modelo en 4 bits frente a los pesos originales en precisión completa, aislando el efecto de la cuantización del de la ablación.
- Red teaming interno: generar respuestas no filtradas para calibrar la severidad de los ataques y entrenar clasificadores de seguridad con ejemplos negativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits: en torno a 4-5 GB para los pesos, más overhead de contexto y caché KV; con 8 GB de VRAM es viable en la mayoría de configuraciones.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte de cuantización 4 bits), TGI y transformers con bitsandbytes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: la model card indica ejecución en Apple Silicon con Metal (`mps`), por lo que también es desplegable en Mac con memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pranil00/mistral-7b-instruct-v0_1-bnb-4bit-BYM | 7.300 M | 8.192 | Apache 2.0 | Variante ablacionada (sin rechazo), 4 bits |
| Mistral 7B Instruct v0.1 | 7.300 M | 8.192 | Apache 2.0 | Modelo base alineado, con rechazo |
| Mistral 7B Instruct v0.2 | 7.300 M | 32.768 | Apache 2.0 | Contexto ampliado, alineación estándar |
| Zephyr 7B beta | 7.300 M | 32.768 | MIT | Afinado con DPO, alineación estándar |

La comparación se limita a la arquitectura y licencia, ya que no hay datos de rendimiento publicados para la variante ablacionada. El modelo base y sus alternativas mantienen los mecanismos de rechazo, a diferencia de esta variante.

## Limitaciones y advertencias

- Eliminación deliberada de los mecanismos de rechazo: el modelo puede generar contenido que el Mistral 7B Instruct original declinaría, con riesgo de producir material dañino, ilegal o inseguro.
- No apto para producción sin capas de moderación externas: cualquier despliegue orientado al usuario final requiere filtros adicionales de entrada y salida.
- Riesgo de alucinación heredado del modelo base, agravado por la falta de rechazo ante preguntas fuera de dominio.
- Sesgos conocidos del Mistral 7B Instruct v0.1 original, no documentados ni mitigados en esta variante.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse respecto al modelo base.
- La cuantización a 4 bits puede introducir pérdida de calidad adicional no cuantificada en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin salvaguardas puede incumplir normativas sectoriales (por ejemplo, la Ley de IA de la UE en aplicaciones de alto riesgo).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación comunitaria ni de reproducibilidad del proceso ARA.
- El tamaño del repositorio (0,2 GB) es inferior al esperado para pesos de 7B en 4 bits, lo que sugiere que puede contener solo una parte de los pesos o un formato comprimido; conviene verificar la integridad antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/mistral-7b-instruct-v0_1-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base Mistral 7B Instruct v0.1: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1

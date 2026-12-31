# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por Xylolabs el 21 de diciembre de 2026. El modelo original es un image-text-to-text de aproximadamente 27,85 mil millones de parametros, y esta version ha sido modificada mediante tecnicas de abliteration y desbloqueo de contenido (uncensored) para eliminar los rechazos por contenido sensible.

La ficha resulta relevante por su elevado numero de descargas (73.415) pese a tener apenas 3 likes, lo que indica un uso intensivo en entornos de inferencia local con llama.cpp. El repositorio ocupa 189,4 GB, lo que sugiere la presencia de multiples niveles de cuantizacion para adaptarse a distintos presupuestos de VRAM.

La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y exige aceptar condiciones en Hugging Face. El modelo base es meta-models/Muse-Glimmer-1.5-30B, y los metadatos referencian dos articulos en arXiv (2504.13181 y 2609.19969).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se ha facilitado informacion detallada sobre la arquitectura interna del modelo base. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text, con 27.854.794.240 parametros totales, y que la version publicada por Xylolabs es una cuantizacion GGUF generada con la tecnica imatrix. Los tags incluyen "abliterated" y "uncensored", lo que implica una modificacion post-entrenamiento orientada a suprimir los mecanismos de rechazo del modelo original.

El modelo base es meta-models/Muse-Glimmer-1.5-30B. Se desconoce si la arquitectura es transformer denso, MoE o hibrida, asi como los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Los metadatos referencian los articulos arXiv 2504.13181 y 2609.19969, que previsiblemente describen el modelo original o la metodologia de cuantizacion, pero no se ha reproducido su contenido.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto).
- Capacidad de razonamiento y respuesta multi-turno, segun la etiqueta "conversational".
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Capacidad multilingue: no disponible en los metadatos.
- Tool calling / function calling: no disponible.
- Uso como agente o razonamiento multi-paso: no disponible.

## Casos de uso

- Inferencia local de vision-lenguaje: el modelo puede ejecutarse en estaciones de trabajo con GPU consumer mediante llama.cpp, recibiendo imagenes y texto para tareas de descripcion o respuesta a preguntas sobre imagenes.
- Analisis de documentos con imagenes: clasificacion y extraccion de informacion de capturas, graficos o formularios escaneados en pipelines internos donde no se desea depender de APIs externas.
- Despliegue en entornos restringidos: al ser un archivo GGUF ejecutable en llama.cpp, encaja en servidores sin acceso a internet o con requisitos de soberania de datos.
- Prototipado de asistentes conversacionales multimodales: util para equipos que investigan comportamiento de modelos sin filtros de rechazo y quieren medir sesgos o errores en condiciones controladas.
- Evaluacion de seguridad y robustez: el tag "uncensored" lo hace adecuado para estudiar como afecta la abliteration a la tasa de rechazo y a la calidad de respuesta.
- Integracion via endpoints compatibles: el tag endpoints_compatible permite conectarlo a servidores de inferencia con API compatible con OpenAI para pruebas A/B frente a modelos con filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en los metadatos concretos del repositorio; para un modelo denso de ~27,8B en GGUF, las cuantizaciones de 4 bits suelen requerir aproximadamente 16-20 GB de VRAM, y las de 8 bits alrededor de 28-32 GB, aunque no se especifican los niveles incluidos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no confirmada en los metadatos; el tamano del repo (189,4 GB) sugiere multiples cuantizaciones, algunas potencialmente ejecutables en GPUs de 24 GB como la RTX 4090 si se usa una cuantizacion baja.
- Opciones de despliegue: llama.cpp (libreria declarada), endpoints compatibles con API, y previsiblemente servidores basados en llama.cpp (llama-server) o wrappers compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables en la documentacion proporcionada. Como referencia del ecosistema y sin datos de rendimiento:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 27,85B | no disponible | Apache 2.0 | gated |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30B | no disponible | no disponible | no disponible |
| Alternativas de ~30B multimodal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- La modificacion "abliterated"/"uncensored" elimina salvaguardas del modelo original, lo que aumenta el riesgo de generar contenido inapropiado o de dar respuestas sin advertencias en tematicas sensibles.
- Riesgo de alucinacion no cuantificado; los modelos abliterated pueden degradar su fiabilidad al desactivar mecanismos internos de rechazo.
- Idiomas soportados no declarados; no se puede garantizar el rendimiento en castellano.
- Longitud de contexto no especificada, lo que dificulta planificar casos de uso con documentos largos.
- Al ser una cuantizacion GGUF, puede existir perdida de calidad frente al modelo original en punto flotante, especialmente en cuantizaciones agresivas.
- No se han publicado benchmarks, por lo que no hay evidencia comparativa de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- arXiv 2504.13181: https://arxiv.org/abs/2504.13181
- arXiv 2609.19969: https://arxiv.org/abs/2609.19969

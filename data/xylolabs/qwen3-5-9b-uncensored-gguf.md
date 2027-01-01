# Xylolabs/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Xylolabs/Qwen3.5-9B-Uncensored-GGUF es un derivado cuantizado en formato GGUF del modelo Qwen/Qwen3.5-9B, publicado por el usuario Xylolabs. Se trata de una variante "abliterated" (es decir, con las capas de rechazo parcialmente anuladas mediante técnicas de edición de pesos) y "uncensored", orientada a generación de texto conversacional sin las restricciones habituales de alineamiento. El repositorio distribuye únicamente pesos cuantizados con la librería gguf, pensados para su uso con llama.cpp y otros motores compatibles.

El modelo base cuenta con 8.953.803.264 parámetros (aproximadamente 8,95 mil millones) y está orientado al inglés, según los metadatos disponibles. La relevancia actual radica en su naturaleza de modelo "sin censura" cuantizado listo para ejecución local, con más de 28.000 descargas registradas en el momento de la consulta, lo que indica un interés práctico por variantes desbloqueadas de modelos de tamaño medio.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3.5-9B; sin detalles confirmados en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes concretas no especificadas; se menciona imatrix en los tags) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Otros datos del repositorio: tamano del repo de 42,9 GB, pipeline text-generation, biblioteca gguf, tags adicionales como llama-cpp, quantized, qwen3.5, abliterated, uncensored, endpoints_compatible, conversational e imatrix. Fecha de creacion 2026-12-01; ultima actualizacion 2027-01-01. Descargas 28.359 y 3 likes.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens utilizados ni el proceso de alineamiento del modelo base en la informacion proporcionada. Lo unico confirmado es que es un derivado (finetune/abliterated) de Qwen/Qwen3.5-9B con un total de 8.953.803.264 parametros.

La unica informacion tecnica relevante sobre el proceso de creacion es que se ha aplicado una tecnica de tipo "abliterated" (edicion de pesos para anular el comportamiento de rechazo) y que los pesos se han cuantizado con imatrix y empaquetado en formato GGUF. No hay detalle del metodo de cuantizacion exacto, del dataset de calibracion imatrix ni de si hubo entrenamiento adicional (RLHF, DPO, SFT) tras la abliteracion.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte declarado para pipelines de text-generation.
- Capacidad de razonamiento multi-turno y agente orientada a conversacion (tags "conversational", "endpoints_compatible").
- Compatibilidad con llama.cpp y motores que aceptan GGUF.
- Comportamiento "uncensored": se han aplicado tecnicas de abliteracion para reducir rechazos, segun los tags del repositorio.
- Idiomas: solo ingles confirmado por los metadatos; no hay evidencia de soporte multilingue.
- No se han documentado capacidades especificas como vision, audio, tool calling o modo de pensamiento en la informacion disponible; deben asumirse como no verificadas.

## Casos de uso

- Ejecucion local de un asistente conversacional en ingles en equipos con GPU consumer o incluso CPU, aprovechando el formato GGUF y llama.cpp para desplegar un modelo de ~9B sin depender de infraestructura en la nube.
- Integracion en endpoints compatibles con APIs tipo OpenAI: la etiqueta endpoints_compatible sugiere despliegue detras de servidores compatibles (llama.cpp server, Ollama, LocalAI) para sustituir llamadas a APIs propietarias en prototipos.
- Investigacion sobre seguridad y alineamiento: al ser una variante abliterated, es util para estudiar como la edicion de pesos afecta a la tasa de rechazo, la utilidad percibida y los sesgos, en comparacion con el modelo base Qwen3.5-9B.
- Generacion de ficcion y escritura creativa en ingles sin filtros restrictivos, escenario habitual de las variantes uncensored.
- Herramientas de automatizacion conversacional en entornos controlados (chatbots internos, pruebas de red team de sistemas de moderacion) donde se requiere un modelo sin rechazos prefabricados para evaluar el comportamiento de otros sistemas.
- Evaluacion de cuantizaciones GGUF en pipelines de investigacion: comparar variantes imatrix de un modelo de ~9B para medir el impacto de la cuantizacion en la calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para este derivado ni para el modelo base en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: con ~8,95 mil millones de parametros, en cuantizacion Q4 el modelo ocupa del orden de 5-6 GB de pesos; en Q5-Q6, aproximadamente 6-7 GB; en Q8, en torno a 9-10 GB; en FP16, cerca de 18 GB. Estas cifras son estimaciones por tamano, ya que las variantes concretas de cuantizacion del repositorio no estan detalladas en la informacion disponible.
- GPU recomendadas: para FP16, GPU de 24 GB como RTX 3090/4090 o superiores (A100, H100); para cuantizaciones Q4-Q6 de 6-8 bits, cabe en RTX 3060 12 GB, RTX 4070/4080, RTX 4090 e inferiores con precision reducida.
- Cabe en GPU consumer: si, con cuantizaciones de 4 a 6 bits en tarjetas de 8-12 GB de VRAM; tambien puede ejecutarse en CPU mediante llama.cpp, a coste de latencia mayor.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, servidores compatibles con endpoints (tags endpoints_compatible), y otros motores GGUF como KoboldCpp o text-generation-webui; vLLM y TGI para GGUF requieren soporte adicional no confirmado.
- Latencia y throughput estimados: no disponible; no se aportan mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Uncensored-GGUF | ~8,95 B | no disponible | Apache 2.0 | GGUF | Variante abliterated/uncensored, acceso gated, solo ingles |
| Qwen/Qwen3.5-9B | ~8,95 B | no disponible | Apache 2.0 (heredada) | safetensors (presumible) | Modelo base del que deriva este repo |
| Alternativas del mismo rango | no disponible | no disponible | no disponible | no disponible | No hay datos de modelos comparables en la informacion proporcionada |

La unica comparacion contrastada es frente al propio modelo base Qwen/Qwen3.5-9B: mismo numero de parametros, misma licencia Apache 2.0, pero este derivado elimina parcialmente el alineamiento de rechazo y se distribuye en GGUF cuantizado. No hay informacion sobre el rendimiento relativo entre ambos.

## Limitaciones y advertencias

- Acceso restringido: el repositorio esta en modo gated; es obligatorio aceptar las condiciones de Hugging Face antes de descargar los pesos, lo que puede limitar la automatizacion de pipelines de descarga.
- Sin censura: la abliteracion deja unicamente un grado menor de rechazo ante solicitudes problematicas; debe asumirse que el modelo puede generar contenido danino, sesgado o inapropiado y requerira guardarrailes externos en produccion.
- Riesgo de alucinacion: como modelo de ~9 B sin datos de evaluacion publicados, el riesgo de alucinacion es relevante y no hay metricas que lo cuantifiquen.
- Idioma: los metadatos solo confirman soporte de ingles; el castellano y otros idiomas no estan verificados.
- Contexto: no se ha publicado la longitud de ventana, por lo que no se puede dimensionar el uso en conversaciones largas.
- Licencia: Apache 2.0 permite uso comercial, pero hereda las restricciones del modelo base y de los pesos originales; conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B.
- Repositorio de terceros: el autor es Xylolabs, no Qwen; la calidad de la abliteracion y las cuantizaciones no ha sido verificada por el autor original.
- Calidad de cuantizacion: sin评测 publicados no hay evidencia que valide la perdida de calidad respecto a FP16.
- El repo ocupa 42,9 GB, indicio de multiples variantes cuantizadas; conviene seleccionar cuidadosamente la variante adecuada a la VRAM disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B

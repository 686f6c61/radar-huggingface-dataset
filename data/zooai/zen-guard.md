# zooai/zen-guard

## Resumen

zen-guard es un modelo de generacion de texto de pesos abiertos especializado en seguridad de contenido y guardrails de politica, desarrollado dentro de la suite de seguridad Zen LM y co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (501(c)(3)). La variante publicada aqui, `zooai/zen-guard`, es una edicion distribuida por Zoo Labs Foundation derivada mediante finetune del modelo canonico `zenlm/zen-guard`, orientada a investigacion colectiva y evolucion federada sobre zoo.network.

El modelo emplea una arquitectura basada en Qwen3 (tag `qwen3`), con aproximadamente 4.411 millones de parametros totales segun los metadatos del Hub y un tamano de repositorio de 8,8 GB en formato safetensors. Su proposito es actuar como capa de moderacion generativa: evaluar prompts y respuestas frente a politicas de seguridad en lugar de producir texto libre sin restricciones.

Es relevante ahora porque los guardrails generativos de pesos abiertos con licencia Apache-2.0 permiten desplegar filtros de contenido propios y auditables, sin depender de APIs cerradas de moderacion, dentro de pipelines de inferencia ya basados en transformers y TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (tag `qwen3`) |
| Parametros totales | 4.411.424.256 (~4,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el resto no se detalla) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Biblioteca / runtime | transformers, text-generation-inference, endpoints compatibles |
| Pipeline | text-generation |
| Modelo base | zenlm/zen-guard (relacion: finetune) |
| Tamano del repositorio | 8,8 GB |

## Arquitectura y entrenamiento

La model card solo indica que el modelo pertenece a la familia Qwen3 y que se distribuye como `text-generation` mediante `transformers`. No se detalla el numero de capas, dimensiones de atencion, tipo de atencion ni si incorpora mecanismos hibridos o decodificacion especulativa. Tampoco se especifica la longitud de contexto nativa.

Respecto al entrenamiento, la unica informacion disponible es que `zooai/zen-guard` es un finetune de `zenlm/zen-guard` (relacion `base_model_relation: finetune`). No se documentan volumen de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card menciona su encuadre como parte de la "Zen Guard collection" de moderacion de contenido, pero no aporta detalles sobre los datos de seguridad usados.

## Capacidades

- Generacion de texto orientada a tareas de seguridad y moderacion de contenido, segun la descripcion de la model card ("Generative content-safety and policy guardrail model").
- Evaluacion de prompts y respuestas frente a politicas de guardrail (el modelo esta etiquetado con `safety` y `guardrail`).
- Conversacion multi-turno: la model card incluye el tag `conversational`.
- Soporte para despliegue en text-generation-inference y endpoints compatibles con la API de TGI.
- Capacidad multilingue limitada al ingles (`language: en`).
- Tool calling, function calling, modo de razonamiento extendido, vision o audio: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible.

## Casos de uso

- Moderacion de entrada de chat: el modelo se situa delante del LLM principal para clasificar o filtrar prompts de usuario antes de que lleguen al modelo generativo, evaluando si la solicitud incumple la politica de contenido.
- Moderacion de salida: se ejecuta sobre las respuestas generadas por un LLM para detectar contenido inseguro antes de mostrarlo al usuario final, usando la misma licencia Apache-2.0 para integrarlo en la cadena de inferencia.
- Guardrail en productos conversacionales: integrado en un chatbot de atencion al cliente como capa intermedia entre el usuario y el modelo base, solo para conversaciones en ingles.
- Filtrado de datasets: aplicado en procesos de curacion de datos para clasificar y descartar muestras potencialmente inseguras antes de entrenar otros modelos.
- Investigacion en seguridad de IA: uso como modelo de referencia abierto en estudios comparativos sobre moderacion generativa, al estar publicado con pesos y licencia permisiva.
- Evaluacion de politicas internas: despliegue en un endpoint propio (TGI o transformers) para alinear las categorias de seguridad con las politicas de una organizacion sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en precision completa (FP16/BF16): aproximadamente 9-10 GB para los 4,4 mil millones de parametros mas overhead de activaciones y KV cache.
- VRAM estimada con cuantizacion de 8 bits: en torno a 5-6 GB (estimacion por tamano de pesos; el modelo no lista cuantizaciones oficiales).
- VRAM estimada con cuantizacion de 4 bits: en torno a 3-4 GB (estimacion; no hay GGUF oficial publicado en la informacion disponible).
- GPU recomendadas para produccion: A100 40/80 GB, H100 80 GB o L40S si se sirven varias instancias con batching en vLLM o TGI.
- GPU de consumo: cabe en RTX 4090 (24 GB) con margen amplio en BF16; en GPUs de 8-12 GB requeriria cuantizacion, no disponible de forma oficial.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained`), text-generation-inference y endpoints compatibles segun los tags; llama.cpp y Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen-guard | ~4,4 mil millones | no disponible | Guardrail / moderacion generativa | Apache-2.0 | Hugging Face (transformers, safetensors) |
| zenlm/zen-guard (canonico) | no disponible | no disponible | Guardrail / moderacion generativa | Apache-2.0 | Hugging Face |
| Otras alternativas de guardrail | no disponible | no disponible | Moderacion | no disponible | no disponible |

Solo se dispone de datos verificables del propio modelo y de su base canonica `zenlm/zen-guard`; no hay metricas comparativas publicadas en la informacion disponible para contrastar con otros guardrails.

## Limitaciones y advertencias

- Idioma: la model card declara exclusivamente ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: no se publica la longitud de contexto soportada, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- Sesgos y alucinacion: al ser un modelo generativo de 4,4 mil millones de parametros, puede producir clasificaciones erroneas o justificaciones inventadas sobre por que un contenido es inseguro; no se documentan evaluaciones de falsos positivos ni falsos negativos.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio.
- Fecha de publicacion muy reciente (2027-01-01) con 0 descargas y 0 likes: no existe evidencia publica de adopcion ni de rendimiento en produccion.
- Ausencia de cuantizaciones oficiales y de datos de contexto/benchmarks dificulta estimar costes reales de despliegue.
- Es un finetune derivado; conviene validar la diferencia de comportamiento frente al modelo canonico `zenlm/zen-guard` antes de usarlo como filtro de seguridad critico.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen-guard
- Modelo base canonico: https://huggingface.co/zenlm/zen-guard
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Coleccion Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation

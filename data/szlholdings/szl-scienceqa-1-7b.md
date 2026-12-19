# SZLHOLDINGS/SZL-ScienceQA-1.7B

## Resumen

SZL-ScienceQA-1.7B es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B, orientado por su nombre a tareas de question answering en el ambito cientifico. El repositorio contiene exclusivamente los pesos del adaptador (`adapter_model.safetensors`) junto con ficheros de configuracion, tokenizer y registros de entrenamiento, por lo que no es un modelo autonomo: requiere cargar el modelo base Qwen3-1.7B y aplicar el adaptador encima.

El artefacto se presenta mediante una model card generada automaticamente por un proceso interno de la organizacion ("estate card sweep") que declara explicitamente no afirmar resultados de benchmarks, evaluaciones, licencia ni procedencia de datos de entrenamiento. La relevancia actual es limitada: se trata de un fine-tuning pequeno (1.7B parametros base) con 151 descargas y sin validacion publica de capacidades, util como ejemplo de adaptador LoRA ligero sobre Qwen3 pero sin evidencia de rendimiento que justifique su adopcion en produccion.

La arquitectura subyacente es la del modelo base Qwen3-1.7B (transformer denso), y el adaptador anade un conjunto reducido de parametros entrenables en estilo LoRA. No se dispone de informacion sobre el dataset de entrenamiento, la longitud de contexto efectiva tras el ajuste ni los idiomas cubiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-1.7B) con adaptador LoRA (PEFT) |
| Parametros totales | 1.7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada del modelo base, sin confirmar en la card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 segun metadatos del Hub; la model card declara que no se afirma licencia |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT/LoRA que se aplica sobre Qwen/Qwen3-1.7B. El repositorio incluye `adapter_config.json`, `adapter_model.safetensors`, `tokenizer.json`, `tokenizer_config.json` y una plantilla de chat (`chat_template.jinja`), lo que confirma que la inferencia debe realizarse cargando primero el modelo base y despues el adaptador. No se especifica el rango LoRA, los modulos objetivo ni el numero de parametros entrenables.

Los ficheros `training_receipt.json` y `training_receipt.unsloth.json` sugieren que el entrenamiento se realizo con Unsloth, pero la model card advierte que la presencia de estos ficheros no constituye verificacion. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas destacables. La card indica explicitamente que no existe procedencia de datos de entrenamiento declarada.

## Capacidades

- Generacion de texto condicionada por el modelo base Qwen3-1.7B; el ajuste especifico apunta a question answering cientifico segun el nombre del repositorio, aunque no hay evaluacion que lo confirme.
- Soporte de tool calling / function calling: no disponible (depende del modelo base y no se documenta en la card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible; no se menciona en la card.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Prototipado de QA cientifico en entornos de investigacion: cargar Qwen3-1.7B con el adaptador en un pipeline de transformers/PEFT para responder preguntas sobre articulos o material docente, aprovechando el bajo coste de un modelo de 1.7B.
- Experimentacion con LoRA sobre modelos pequenos: usar el repositorio como referencia de estructura de adaptador (config, tokenizer, plantilla de chat) para reproducir el flujo de fine-tuning con Unsloth.
- Evaluacion comparativa interna: servir el adaptador con vLLM o TGI junto al modelo base para medir si el ajuste mejora tareas de QA cientifico frente al Qwen3-1.7B original, dado que no existen benchmarks publicados.
- Generacion asistida en documentacion tecnica: emplear el modelo como borrador de respuestas a preguntas frecuentes de dominio cientifico en herramientas internas, siempre con revision humana por la ausencia de validacion.
- Educacion y tutoria automatica de bajo coste: desplegar en hardware modesto (una GPU consumer) para responder preguntas de asignaturas cientificas en entornos con recursos limitados.
- Base para futuros fine-tunings: partir de este adaptador como punto de inicio en la organizacion SZLHOLDINGS para iterar sobre el dataset de ScienceQA y publicar versiones evaluadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no afirma ningun resultado de benchmark, evaluacion o capacidad; el fichero `evaluations/estate-battery-6probe.json` existe en el repositorio pero su contenido no se proporciona y la card advierte que su presencia no constituye verificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1.7B en precision completa se situaria en torno a 4-6 GB, y en cuantizacion de 4 bits en torno a 1.5-2 GB, aunque estos valores son estimaciones generales y no estan confirmados en la card.
- GPU recomendadas: no especificadas; por tamano del modelo base, cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, y en GPUs de datacenter como A100 o H100 sin necesidad de ellas.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque no hay confirmacion del autor.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen3-1.7B y aplicar el adaptador; compatible con transformers + PEFT, y potencialmente con vLLM o TGI si soportan adaptadores LoRA. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-ScienceQA-1.7B | 1.7B base + LoRA | No disponible | Sin benchmarks publicados | Apache-2.0 (metadatos) / no afirmada en card | Hub, 151 descargas |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hub, modelo base |
| Alternativas de 1.7B para QA cientifico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa rigurosa con modelos de la misma categoria; la unica referencia directa es el modelo base Qwen/Qwen3-1.7B, del que este artefacto es un fine-tuning LoRA sin evaluacion publicada.

## Limitaciones y advertencias

- La model card es autogenerada y declara explicitamente no afirmar benchmarks, evaluaciones, licencia ni procedencia de datos; cualquier uso en produccion requiere validacion propia.
- La licencia es contradictoria: los metadatos del Hub indican Apache-2.0, pero el texto de la card afirma que no se especifica licencia y que "all rights are reserved by SZL Holdings", exigiendo permiso escrito del propietario. Esto supone un riesgo legal para uso comercial.
- Riesgo de alucinacion: al ser un modelo de 1.7B sin evaluacion publicada, la fiabilidad en QA cientifico no esta verificada.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el adaptador degrada capacidades multilingues o de contexto largo del modelo base.
- Dependencia del modelo base: el adaptador no es autonomo y requiere Qwen/Qwen3-1.7B, lo que anade una dependencia externa y posibles incompatibilidades de version.
- Los ficheros de "receipts" y evaluaciones presentes en el repositorio no constituyen verificacion segun la propia card.
- Repositorio con 0.0 GB reportados y 15 ficheros, lo que sugiere un artefacto muy ligero; no se garantiza que los pesos del adaptador esten completos o sean funcionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-ScienceQA-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Organizacion: https://huggingface.co/SZLHOLDINGS
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/estate-index
- Wave logs: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- GitHub de la organizacion: https://github.com/szl-holdings

# trangthanhdai/ZenithVN-0.5B

## Resumen

ZenithVN-0.5B es un modelo de lenguaje causal de tipo decoder-only con aproximadamente 0,5 mil millones de parametros, desarrollado por el autor de Hugging Face trangthanhdai bajo el proyecto "Zenith VN" (atribuido en la model card a "udVietNamspeedrace"). Su objetivo es ofrecer un asistente conversacional en vietnamita, con ingles como idioma secundario, capaz de mantener conversaciones, responder preguntas de conocimiento general y asistir en temas de tecnologia y programacion.

El modelo se presenta como un proyecto experimental construido mediante ajuste supervisado (SFT) con adaptadores LoRA sobre una base de arquitectura tipo Qwen2 (la etiqueta `qwen2` aparece en los metadatos de Hugging Face), con los pesos LoRA fusionados en el modelo final y exportados en formato safetensors. Se distribuye con clases personalizadas (`ZenithVNConfig`, `ZenithVNForCausalLM`, `ZenithVNTokenizer`), lo que implica que la carga mediante las clases `Auto*` de Transformers requiere registrar previamente dichas clases.

Su relevancia es limitada y de caracter exploratorio: se trata de un modelo pequeno, sin descargas ni valoraciones en el momento de la consulta, sin licencia declarada y sin resultados de benchmarks publicados. Resulta util como ejemplo de pipeline de fine-tuning LoRA para vietnamita y como base para experimentacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM); etiqueta de libreria `qwen2` |
| Parametros totales | Aproximadamente 0,5 mil millones (recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; la model card menciona inferencia en FP16) |
| Idiomas soportados | Vietnamita (principal) e ingles |
| Licencia | No disponible (la model card indica que depende de los componentes, materiales y datasets usados, sin especificar una licencia concreta) |
| Formato de pesos | Safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La model card describe un transformer decoder-only de tipo causal LM con aproximadamente 0,5B de parametros. La etiqueta `qwen2` en los metadatos de Hugging Face sugiere que la base sobre la que se aplico el ajuste es de la familia Qwen2, aunque la model card no lo confirma de forma explicita y habla de clases personalizadas `ZenithVN`. No se detallan numero de capas, dimensiones ocultas, cabezas de atencion ni mecanismo de atencion (por ejemplo, GQA).

El entrenamiento consistio en ajuste supervisado (SFT) con adaptadores LoRA usando el stack Python/PyTorch/Transformers/PEFT/TRL/Datasets/Accelerate. El proceso documentado incluye preparacion de datasets conversacionales, configuracion de LoRA, SFT, fusion de los pesos LoRA en el modelo base y exportacion con clases personalizadas. No se indica el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en vietnamita, con soporte secundario de ingles.
- Respuesta a preguntas de conocimiento general (limitada por el tamano del modelo y sus datos de entrenamiento).
- Asistencia basica en temas de tecnologia y programacion.
- Identificacion como "Zenith VN" en conversaciones.
- Soporte de plantilla de chat: el repositorio incluye `chat_template.jinja` y la model card muestra un fallback con etiquetas tipo ChatML (`<|im_start|>` / `<|im_end|>`) cuando no hay plantilla.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.

## Casos de uso

- Prototipado de chatbots conversacionales en vietnamita: el modelo puede gestionar dialogos multi-turno basicos mediante su plantilla de chat, adecuado para demos y pruebas de concepto en entornos de bajo coste.
- Experimentacion con fine-tuning LoRA: al estar construido y documentado con PEFT/TRL, sirve como plantilla reproducible para adaptar un modelo de 0,5B a un dominio concreto en vietnamita.
- Asistencia educativa basica en vietnamita: respuestas introductorias sobre tecnologia y programacion en un entorno controlado, siempre con revision humana.
- Generacion de texto en entornos con recursos muy limitados: al requerir aproximadamente 1,5 GB de VRAM en FP16, puede ejecutarse en GPUs de gama baja o incluso en CPU para tareas de baja latencia no critica.
- Base para investigacion sobre modelos pequenos en lenguas de bajos recursos: permite estudiar el efecto del SFT con LoRA en vietnamita sin gran infraestructura.
- Filtrado o generacion de borradores en pipelines internos: util como primer paso de generacion de texto que luego se revisa o se refina con un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en FP16 para inferencia, segun la model card (coherente con unos 0,5B de parametros y el tamano del repositorio de 0,9 GB).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); tambien cabe en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna; tambien soporta inferencia en CPU.
- Opciones de despliegue: Transformers (con registro previo de las clases `ZenithVN`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` presentes en los metadatos). No se documenta soporte de llama.cpp, Ollama ni vLLM, y la ausencia de pesos GGUF impide usarlos directamente sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZenithVN-0.5B | ~0,5B | No disponible | Vietnamita, ingles | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen2-0.5B | ~0,5B | 32 768 tokens (segun documentacion publica de Qwen2) | Multilingue (incluye vietnamita) | Apache 2.0 (segun documentacion publica de Qwen2) | Hugging Face, ampliamente adoptado |
| Qwen2.5-0.5B | ~0,5B | 32 768 tokens (segun documentacion publica de Qwen2.5) | Multilingue | Apache 2.0 (segun documentacion publica de Qwen2.5) | Hugging Face, ampliamente adoptado |

Nota: los datos de Qwen2-0.5B y Qwen2.5-0.5B provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia de categoria. ZenithVN-0.5B no publica benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Modelo experimental: la propia model card advierte de informacion inexacta, capacidades de razonamiento limitadas y conocimiento dependiente de sus datos de entrenamiento.
- Riesgo de alucinacion elevado por el tamano reducido (0,5B) y la ausencia de benchmarks o evaluaciones publicadas.
- Cobertura linguistica limitada: puede no comprender todas las expresiones del vietnamita; el soporte de ingles es secundario.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con conversaciones largas.
- Licencia no disponible: no se especifican condiciones de uso comercial ni de redistribucion; la model card remite a verificar los derechos de los componentes y datasets empleados, lo que supone un riesgo legal para produccion.
- Clases personalizadas (`ZenithVNConfig`, `ZenithVNForCausalLM`, `ZenithVNTokenizer`): la carga con `Auto*` falla si no se registran antes, y ejecutar codigo Python personalizado requiere revision de seguridad previa.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversion propia.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados que requieran invocacion de funciones.
- El identificador del ejemplo de la model card (`trangthanhdai/Zenith-0.5B`) no coincide con el ID del repositorio (`trangthanhdai/ZenithVN-0.5B`), lo que puede causar errores de carga si se copia tal cual.

## Enlaces

- Hugging Face: https://huggingface.co/trangthanhdai/ZenithVN-0.5B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.

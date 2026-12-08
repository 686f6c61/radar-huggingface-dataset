# skaltenp/Llama-3.2-1B-home-assistant-merged

## Resumen

`skaltenp/Llama-3.2-1B-home-assistant-merged` es un modelo de generación de texto derivado de la familia Llama 3.2, publicado en Hugging Face por el usuario skaltenp. Por el nombre se infiere que se trata de un merge (fusión de pesos) orientado a tareas de asistente doméstico, presumiblemente vinculado al ecosistema Home Assistant, aunque la model card no documenta el proceso de entrenamiento ni las fuentes del ajuste. El repositorio tiene 0 descargas y 0 likes, y la model card es la plantilla automática de transformers sin rellenar.

El modelo cuenta con 1.235.814.400 parámetros (aproximadamente 1,24 mil millones) en formato safetensors, con un tamaño de repositorio de 2,5 GB, lo que es coherente con pesos en precisión de 16 bits. Se distribuye bajo la librería transformers con pipeline de text-generation y es compatible con text-generation-inference y endpoints.

Su relevancia es limitada: al no haber documentación técnica, benchmarks ni licencia declarada, debe tratarse como un experimento comunitario sin garantías para producción. Resulta útil como base para prototipos ligeros de asistente conversacional en hardware de consumo, pero requiere validación propia antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2, inferida del nombre y del tag `llama`) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la familia Llama 3.2 1B usa 131.072 tokens, pero no se confirma para este merge) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Llama 3.2, con 1,24 mil millones de parámetros, según el recuento real de safetensors. El sufijo "merged" indica que los pesos proceden de una fusión de modelos (probablemente un merge de adaptadores LoRA sobre la base Llama-3.2-1B, o un model soup), pero el autor no documenta la técnica exacta, los checkpoints de origen ni los hiperparámetros del merge.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre si hubo RLHF, DPO o ajuste supervisado. Tampoco se detallan innovaciones técnicas. La model card es la plantilla automática de transformers con todos los campos marcados como "[More Information Needed]", por lo que cualquier afirmación sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de la base Llama 3.2 1B.
- Razonamiento básico y respuesta a instrucciones, presumiblemente ajustado para el dominio de asistente doméstico.
- Soporte multilingüe: no confirmado para este merge; la base Llama 3.2 declara oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés, pero no se verifica aquí.
- Tool calling / function calling: no documentado; la base Llama 3.2 1B lo soporta de forma limitada, pero no hay evidencia de que el merge lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponibles en este modelo.

## Casos de uso

- Prototipado de asistente de voz para domótica: el tamaño de 1,24B permite ejecución local en una Raspberry Pi 5 o mini-PC con 8 GB de RAM, integrándose en pipelines de Home Assistant para interpretar comandos en lenguaje natural antes de invocar intents.
- Clasificación de comandos domésticos: usar el modelo para mapear frases del usuario ("pon la luz del salón al 40 %") a entidades y servicios de Home Assistant, con fine-tuning adicional sobre el conjunto de intents propio.
- Generación de respuestas en asistentes conversacionales de bajo coste: al caber en GPUs de consumo, sirve para desplegar un chatbot local sin dependencia de APIs externas.
- Resumen de eventos y notificaciones del hogar: procesar registros de sensores y generar resúmenes en lenguaje natural para el panel de control.
- Extracción de entidades en textos cortos: tareas de NER ligero o parsing de comandos en aplicaciones de domótica, dado el bajo coste de inferencia.
- Base para experimentos de merge y fine-tuning: sirve como punto de partida para investigar técnicas de fusión de modelos en el rango de 1B parámetros.
- Educación y demos: ejecución en portátiles con GPU modesta para talleres sobre LLMs locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB de pesos más overhead de activaciones y KV cache, en torno a 3-4 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,3-1,5 GB; en 4 bits, en torno a 0,8-1 GB (requiere convertir los pesos a GGUF, no incluidos en el repo).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4); para mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y similares; también en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (previa conversión a GGUF), endpoints de Hugging Face.
- Latencia y throughput: no disponibles; para un modelo de 1,24B en una RTX 4090 se espera un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este merge.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| skaltenp/Llama-3.2-1B-home-assistant-merged | 1,24B | no disponible | no disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, muy usado |
| google/gemma-2-2b-it | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face, ampliamente usado |

El modelo de skaltenp no aporta datos de rendimiento ni licencia clara, por lo que la comparación técnica es desfavorable frente a las alternativas oficiales, que sí documentan benchmarks, licencia y contexto.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; la licencia de Llama 3.2 impone restricciones adicionales que podrían aplicar al derivado.
- Model card vacía: sin información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto.
- Riesgo de alucinación: inherente a los modelos de 1B parámetros, especialmente en dominios especializados como domótica.
- Contexto no verificado: aunque la base Llama 3.2 1B soporta 131.072 tokens, no se confirma que el merge lo preserve.
- Idiomas no documentados: no hay garantía de calidad multilingüe, y el ajuste doméstico podría haber degradado el rendimiento en idiomas distintos del inglés.
- Sin benchmarks ni evaluaciones: no hay evidencia de que el merge mejore a la base; los merges pueden degradar capacidades si se combinan checkpoints incompatibles.
- 0 descargas y 0 likes: sin validación comunitaria; tratar como experimento no auditado.
- Sin cuantizaciones GGUF publicadas: requiere conversión manual para despliegue en CPU o GPUs de baja VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/skaltenp/Llama-3.2-1B-home-assistant-merged
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Modelo base de referencia: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct

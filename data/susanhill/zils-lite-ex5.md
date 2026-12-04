# SusanHill/zils-lite-ex5

## Resumen

zils-lite-ex5 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario SusanHill bajo licencia Apache 2.0. El modelo se presenta como el "cuerpo d3-lite soup" de la familia Zils, un linaje de modelos derivados por mezcla (soup) y ajuste sobre la base Qwen 3.5 de 0,8 mil millones de parametros. Su proposito declarado es especializarse en tareas de decision: tool calling, razonamiento, clasificacion de emociones e ironia, inferencia de lenguaje natural y recuperacion de informacion.

El modelo cuenta con 852.985.920 parametros reales en formato safetensors y un repositorio de 1,7 GB. Se distribuye con etiquetas que indican arquitectura qwen3_5, codigo personalizado (custom_code) y la mencion explicita al modelo base Qwen/Qwen3.5-0.8B. El pipeline no esta declarado en la ficha de Hugging Face.

La relevancia de esta publicacion es limitada pero concreta: se trata de un modelo pequeno, de licencia permisiva y orientado a tareas de decision y clasificacion, lo que lo hace candidato a despliegues en entornos con recursos restringidos. No obstante, la informacion publicada es muy escasa (sin model card detallada, sin benchmarks, sin idiomas declarados), por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer decoder-only, segun etiqueta del modelo base) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen 3.5. Segun la model card, zils-lite-ex5 es un ajuste fino LoRA del "d3-lite soup" actual, es decir, parte de una mezcla previa de modelos (soup) de la propia familia Zils y se ajusta posteriormente con LoRA sobre elementos de entrenamiento publicos de split de decision. La etiqueta custom_code indica que el repositorio incluye codigo personalizado necesario para cargar o ejecutar el modelo, lo que puede requerir confiar en el codigo del autor.

Los datos de entrenamiento declarados cubren cinco bloques: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), artes (emotion, irony, sarcasm, sentiment), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperacion (20 Newsgroups, Banking77, QNLI, CLINC). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredado de la base Qwen 3.5 de 0,8B.
- Tool calling / function calling, entrenado explicitamente con datos de Glaive.
- Razonamiento de sentido comun y logico-matematico, con datos de SIQA, PIQA, CSQA, GSM8K y BIG-bench.
- Clasificacion de emociones, ironia, sarcasmo y sentimiento (tareas "arts").
- Inferencia de lenguaje natural: MNLI, ANLI, RTE y similitud semantica STS-B.
- Recuperacion y clasificacion de intenciones: 20 Newsgroups, Banking77, QNLI y CLINC.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Clasificacion de intenciones en asistentes conversacionales: el ajuste con Banking77 y CLINC lo hace adecuado para enrutar consultas de usuarios a la intencion correcta en un bot de atencion al cliente, con un modelo de menos de 1000 millones de parametros desplegable en CPU o GPU modesta.
- Deteccion de emocion y sarcasmo en redes sociales: los datos de emotion, irony y sarcasm permiten usar el modelo para moderacion o analisis de sentimiento en comentarios, con inferencia por lotes.
- Tool calling en agentes ligeros: al estar entrenado con Glaive, puede emitir llamadas a funciones en pipelines de automatizacion donde el coste por token es critico.
- Clasificacion de documentos y noticias: el entrenamiento con 20 Newsgroups y QNLI permite usarlo para categorizar textos o responder preguntas de recuperacion en bases documentales pequenas.
- Filtrado de entailment en pipelines de RAG: con MNLI, ANLI y RTE puede verificar si un fragmento recuperado implica la respuesta, reduciendo alucinaciones en sistemas de generacion aumentada.
- Razonamiento matematico basico en entornos educativos: los datos de GSM8K permiten resolver problemas aritmeticos de varios pasos en un modelo pequeno y de licencia permisiva.
- Prototipado rapido en investigacion: su tamano (852 millones de parametros) y licencia Apache 2.0 facilitan experimentos de ajuste y evaluacion sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (852 millones de parametros), en fp16 requeriria aproximadamente 1,7 GB de pesos mas overhead; en cuantizacion de 8 bits en torno a 0,9 GB y en 4 bits en torno a 0,5 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4060 o superiores, asi como en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: previsiblemente si, dada la ausencia de datos oficiales sobre contexto y cuantizaciones.
- Opciones de despliegue: no disponibles. Al incluir custom_code, puede requerir transformers con trust_remote_code; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zils-lite-ex5 | 852.985.920 | no disponible | apache-2.0 | Ajuste LoRA sobre Qwen3.5-0.8B, orientado a decision |
| Qwen/Qwen3.5-0.8B | no disponible (base) | no disponible | no disponible | Modelo base del que deriva |
| Alternativas de ~1B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria.

## Limitaciones y advertencias

- Informacion publica muy escasa: sin model card detallada, sin benchmarks y sin idiomas declarados, lo que dificulta evaluar su calidad real.
- Riesgo de alucinacion inherente a un modelo de 0,8 mil millones de parametros, especialmente en tareas de razonamiento complejo.
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de mitigacion de sesgos.
- Limitaciones de contexto e idioma no documentadas; no se puede garantizar un rendimiento multilingue.
- Requiere codigo personalizado (custom_code): es necesario confiar en el codigo del autor y usar trust_remote_code, con el riesgo de seguridad asociado.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen puede tener sus propias condiciones que conviene verificar.
- Numero de descargas muy bajo (30) y sin likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-lite-ex5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B

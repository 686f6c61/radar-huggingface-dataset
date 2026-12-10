# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7` es un ajuste fino por DPO (Direct Preference Optimization) de un modelo base de la familia Qwen 3.5, con aproximadamente 1.880 millones de parametros (1,88 B). Lo publica el usuario sanggusti en Hugging Face y esta disenado para generacion de texto conversacional. El identificador sugiere que se ha entrenado sobre el dataset GSM8K en indonesio (`gsm8k-id`), con una variante de configuracion etiquetada como `language_medium` y una ronda de entrenamiento `r7`.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino de autor individual, sin model card sustantiva (la tarjeta es la plantilla autogenerada de Hugging Face con todos los campos como "[More Information Needed]"), sin descargas ni likes en el momento de la consulta, y sin licencia declarada. Es util como referencia para quien quiera reproducir o evaluar ajustes DPO sobre modelos pequenos para tareas de razonamiento matematico en indonesio, pero no debe considerarse un modelo listo para produccion.

El pipeline declarado es `text-generation`, la libreria es `transformers` y el tipo de arquitectura registrado en los tags es `qwen3_5_text`. El repositorio ocupa 3,9 GB, lo que es coherente con pesos en precision completa (bf16/fp16) para un modelo de 1,88 B de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3_5_text`); detalles no disponibles |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible (el identificador sugiere entrenamiento en indonesio) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Tags | transformers, safetensors, qwen3_5_text, text-generation, trl, dpo, conversational, arxiv:1910.09700, endpoints_compatible, region:us |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag `qwen3_5_text`, que apunta a un transformer decoder-only de la familia Qwen 3.5. El modelo parte de un checkpoint base de aproximadamente 2 B de parametros y se ha sometido a un ajuste con DPO (Direct Preference Optimization), segun los tags `trl` y `dpo`. El identificador del repositorio indica que el entrenamiento se ha realizado sobre el dataset GSM8K traducido al indonesio (`gsm8k-id`), con una configuracion `language_medium` y en la septima ronda de entrenamiento (`r7`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preferencias, hiperparametros de DPO (beta, learning rate, epochs) ni sobre si hubo etapas previas de SFT. La model card no aporta ningun detalle tecnico: todos los campos estan marcados como "[More Information Needed]". Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional (tag `conversational`), orientada a dialogos multi-turno.
- Razonamiento matematico de nivel escolar, presumiblemente reforzado mediante DPO sobre GSM8K en indonesio.
- Generacion de texto en indonesio (inferido del identificador del dataset; no confirmado en la model card).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion de ajustes DPO en modelos pequenos: el modelo sirve como referencia para comparar el efecto de DPO sobre un base Qwen 3.5 de 2 B en tareas de razonamiento aritmetico, midiendo la diferencia frente al checkpoint base en GSM8K en indonesio.
- Investigacion sobre transferencia de idioma en matematicas: permite estudiar si el ajuste DPO sobre GSM8K traducido al indonesio mejora el razonamiento aritmetico sin degradar el rendimiento en el idioma original del modelo base.
- Generacion de respuestas a problemas aritmeticos en indonesio: util como componente en un pipeline educativo de resolucion de problemas de primaria y secundaria en ese idioma, siempre con validacion posterior.
- Prototipado de asistentes conversacionales ligeros: con 1,88 B de parametros, puede desplegarse en entornos con recursos limitados para pruebas de concepto de chat multi-turno.
- Baseline para ablaciones de hiperparametros DPO: al estar etiquetado como `r7`, permite comparar con otras rondas del mismo autor (si estan publicadas) para analizar el efecto del numero de iteraciones de preferencia.
- Fine-tuning posterior: sirve como punto de partida para ajustes especificos en dominios matematicos o educativos en indonesio, dado su tamano manejable y su formato safetensors estandar.
- Test de robustez y alucinacion en modelos pequenos: util para medir la tasa de respuestas incorrectas en problemas aritmeticos y calibrar tecnicas de verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna seccion de evaluacion completada (todos los campos figuran como "[More Information Needed]"). No se deben asumir cifras de GSM8K, MMLU ni de ningun otro conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion tipica de 4,5-6 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1,2-1,5 GB para pesos.
- GPU consumer: cabe con holgura en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090. Tambien en GPUs de 8 GB con cuantizacion de 8 o 4 bits.
- GPU de datacenter: A100, H100 y L40S son sobredimensionadas para este tamano; validas para despliegues con alto throughput o contextos largos.
- Opciones de despliegue: transformers (nativo), vLLM (si la arquitectura `qwen3_5_text` esta soportada por la version instalada), TGI, llama.cpp y Ollama (requieren conversion a GGUF, no incluida en el repo).
- Latencia y throughput: no disponibles. Para un modelo de 1,88 B en una RTX 4090 se puede esperar un throughput alto, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7 | 1,88 B | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste DPO sobre Qwen 3.5 2B para GSM8K en indonesio |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Base generalista multilingue con soporte de tool calling |
| Qwen 2.5 3B Instruct | 3,09 B | 32.768 tokens | Qwen Research License | Hugging Face | Mayor capacidad, requiere mas VRAM |
| SmolLM2 1.7B Instruct | 1,71 B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa ligera para despliegue en edge |

La comparacion con Qwen 3.5 no es posible porque la informacion disponible no incluye especificaciones del modelo base (contexto, licencia, idiomas). Los datos de los modelos alternativos corresponden a versiones ampliamente documentadas y se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido. Es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Model card practicamente vacia: todos los campos de la plantilla estan sin rellenar, lo que impide conocer el dataset de preferencias, los hiperparametros y el proceso de evaluacion.
- Riesgo elevado de alucinacion: los modelos pequenos ajustados con DPO sobre un unico dataset (GSM8K) tienden a sobreajustarse al formato de ese dataset y a degradar su comportamiento general.
- Sesgos desconocidos: no se documenta ninguna evaluacion de sesgo, toxicidad ni equidad.
- Limitaciones de idioma: el entrenamiento parece centrado en indonesio, pero no se confirma; el rendimiento en castellano o en otros idiomas es incierto.
- Sin datos de contexto: se desconoce la ventana de contexto efectiva, lo que impide planificar su uso en conversaciones largas o documentos extensos.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- El identificador `r7` sugiere multiples rondas de entrenamiento; sin acceso a las rondas anteriores no se puede evaluar si hay sobreajuste acumulado.
- Fecha de creacion futura (2026-12-10) en los metadatos: conviene verificar la integridad del repositorio antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7
- Referencia citada en los tags (paper de eficiencia computacional y emisiones, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental ML CO2 Impact: https://mlco2.github.io/impact
- Documentacion de TRL (DPO): https://huggingface.co/docs/trl
- Paper de DPO (Rafailov et al.): https://arxiv.org/abs/2305.18290
- Dataset GSM8K (paper original): https://arxiv.org/abs/2110.14168

# NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42

## Resumen

NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42 es un ajuste fino completo (full fine-tuning) del modelo Qwen/Qwen2.5-3B-Instruct realizado por el usuario NexaNLP sobre el dataset fahmidiqbal/crossre_without_instructions_news-politics, orientado a tareas de extraccion de relaciones (CrossRE) en el dominio de noticias y politica. El modelo se publica como un checkpoint experimental con semilla 42 y sin el prefijo "Sentence:" en las entradas, lo que sugiere una variante de entrenamiento ablated respecto a otras configuraciones del mismo autor o proyecto.

Con 3.085.938.688 parametros en pesos completos (aproximadamente 3,09 mil millones) y un repositorio de 6,2 GB, el modelo hereda la arquitectura transformer densa de Qwen2.5-3B y su ventana de contexto nativa de 32.768 tokens (segun la documentacion publica de Qwen2.5, no verificable en esta model card). Su relevancia es acotada: se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de redactar esta ficha, sin licencia declarada en el Hub y sin model card extendida, por lo que debe considerarse un experimento reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2, heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (Qwen2.5-3B-Instruct declara 32.768 tokens en su documentacion oficial) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | No disponibles (heredados del modelo base, no declarados) |
| Licencia | No disponible (la model card indica "follow its applicable license", refiriendo a la del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de la familia Qwen2. Sobre el se aplica un full fine-tuning (actualizacion de todos los parametros, no LoRA ni adaptadores) con semilla 42, usando el dataset fahmidiqbal/crossre_without_instructions_news-politics. La model card indica que la entrada es la version actualizada del dataset "without instructions" y que el entrenamiento se realiza sin el prefijo "Sentence:", lo que apunta a una configuracion experimental dentro de una matriz de ablaciones del proyecto CrossRE.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF, DPO u otras fases de alineamiento posteriores al fine-tuning supervisado, ni hiperparametros como learning rate, batch size o numero de epochs. La model card menciona que las diez condiciones de evaluacion se guardan en el directorio `evaluation/` del repositorio, pero no se publican sus resultados numericos en el texto disponible. La innovacion tecnica destacable es metodologica (ablacion sobre formato de entrada y reproducibilidad con semilla fija), no arquitectonica.

## Capacidades

- Extraccion de relaciones (relation extraction) en textos de noticias y politica, tarea objetivo del ajuste fino CrossRE.
- Generacion de texto autoregresiva, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y comprension de instrucciones: capacidad preservada del modelo base, aunque el ajuste fino sobre un dataset sin instrucciones puede haberla degradado.
- Soporte de tool calling y function calling: no garantizado tras el full fine-tuning; la model card no lo declara.
- Capacidades de agente y razonamiento multi-paso: no declaradas para este checkpoint.
- Capacidades multilingues: no declaradas; dependen del modelo base.
- Modo "thinking": no disponible.

## Casos de uso

- Extraccion estructurada de relaciones en articulos periodisticos: el modelo se usaria para identificar pares entidad-relacion (por ejemplo, politico-cargo, partido-declaracion) en corpus de noticias, aprovechando el ajuste fino especifico sobre CrossRE news-politics.
- Investigacion academica en information extraction: como punto de comparacion reproducible (seed 42, sin prefijo "Sentence:") frente a otras variantes del mismo proyecto para medir el impacto del formato de entrada.
- Evaluacion de ablaciones de prompt: el modelo permite analizar si eliminar el prefijo "Sentence:" afecta al rendimiento en extraccion de relaciones respecto a variantes con ese prefijo.
- Construccion de bases de conocimiento a partir de prensa: pipeline de extraccion de relaciones a escala sobre articulos politicos, con post-procesado para normalizar entidades.
- Analisis de medios y seguimiento politico: extraccion de relaciones entre actores politicos en coberturas informativas para estudios de sesgo o framing.
- Prototipado de sistemas de analisis de contenido en entornos de investigacion, siempre con validacion manual por la ausencia de benchmarks publicados.
- Generacion de conjuntos de datos etiquetados semi-automaticamente: usar el modelo como etiquetador debil para ampliar corpus de entrenamiento en el dominio news-politics.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las diez condiciones de evaluacion estan guardadas en el directorio `evaluation/` del repositorio, pero no se muestran metricas concretas (precision, recall, F1, exact match) en el texto accesible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 6,2 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se necesitan 8-10 GB de VRAM para contextos cortos.
- Cuantizacion a 8 bits: alrededor de 3,5 GB de VRAM; a 4 bits: aproximadamente 2 GB.
- GPU recomendadas: NVIDIA A100, H100, L40S o RTX 4090 para inferencia en precision completa; RTX 3090/4080 o inferiores pueden servir con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070) usando cuantizacion, y en 12-16 GB sin problemas.
- Opciones de despliegue: vLLM o TGI para servidores en precision completa; llama.cpp u Ollama (tras convertir los pesos safetensors a GGUF) para entornos locales; transformers de Hugging Face como opcion mas directa dado que el repositorio solo incluye safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CrossRE news-politics | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42 | 3,09 B | No declarado (base: 32.768) | No publicado | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | No aplica (modelo general) | Licencia Qwen2.5 (consultar) | Hugging Face, ampliamente usado |
| Otras variantes del mismo proyecto NexaNLP con prefijo "Sentence:" | No disponible | No disponible | No publicado | No disponible | No verificado en la informacion disponible |

No hay datos suficientes para comparar el rendimiento especifico en la tarea CrossRE frente a alternativas dentro del mismo dominio.

## Limitaciones y advertencias

- Ausencia total de resultados de benchmarks publicados: no es posible verificar el rendimiento real en la tarea de extraccion de relaciones ni frente al modelo base.
- Licencia no declarada en el Hub: la model card remite a la licencia del modelo base Qwen2.5-3B-Instruct, por lo que es obligatorio revisar los terminos de Qwen antes de cualquier uso comercial.
- Full fine-tuning sobre un dataset especifico (news-politics) puede degradar capacidades generales del modelo base, incluida la adherencia a instrucciones, al haberse entrenado sin instrucciones.
- Riesgo de alucinacion heredado de Qwen2.5-3B, especialmente en extraccion de relaciones cuando las entidades no aparecen explicitamente en el texto.
- Idioma: no se declaran idiomas soportados; el dataset de entrenamiento y el modelo base tienen fuerte orientacion al ingles, pero la informacion disponible no lo confirma.
- Ventana de contexto no verificada en esta model card: la referencia a 32.768 tokens proviene de la documentacion publica de Qwen2.5-3B-Instruct y no del propio repositorio.
- Repositorio con 0 descargas y 0 likes: no existe evidencia de uso en comunidad ni validacion independiente.
- La etiqueta "autoregressive" en el nombre y el entrenamiento "without instructions" sugieren un objetivo de generacion libre que requiere prompts muy especificos para funcionar coherentemente.
- El checkpoint no incluye directorio `evaluation/` visible en los metadatos proporcionados; conviene revisarlo manualmente en el repositorio antes de confiar en los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Otros enlaces (papers, blogs, repos, demos): no disponibles.

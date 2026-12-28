# zenlm/zen3-guard

## Resumen

Zen Guard (Safety Classifier) es un modelo abierto de clasificación de contenido y barreras de seguridad diseñado para moderación previa y posterior a la generación, orientado a aplicaciones de moderación de contenido y cumplimiento de políticas. Lo desarrolla la suite de especialistas independientes Zen LM, co-desarrollada por Hanzo AI, Inc. y Zoo Labs Foundation.

El repositorio publicado es `zenlm/zen3-guard`, con un pipeline declarado de `text-generation` y una arquitectura basada en la familia Granite (tag `granite`), con aproximadamente 5.780 millones de parámetros completos en pesos y un tamaño de repositorio de 11,6 GB. Aunque su función declarada es de clasificación de seguridad, se distribuye con pesos en formato transformers/safetensors y una etiqueta de generación de texto, lo que refleja un modelo de tipo causal con capacidad de generar etiquetas o puntuaciones de moderación.

Su relevancia actual reside en que se publica bajo licencia Apache 2.0 con pesos abiertos, algo poco común en clasificadores de seguridad comerciales, lo que permite auditar, adaptar y desplegar barreras de moderación en entornos propios sin dependencia de APIs externas. La ventana de contexto, los parámetros activos y los idiomas soportados más allá del inglés no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Granite (tag `granite`), transformer causal para generación de texto |
| Parametros totales | 5.779.996.672 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la documentacion; el repo contiene pesos safetensors de 11,6 GB |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `config.json` de transformers) |

Detalles adicionales del Hub: identificador `zenlm/zen3-guard`, autor `zenlm`, descargas 157, likes 0, creado el 2026-02-24 y actualizado el 2026-12-27. Etiquetas relevantes: `text-classification`, `safety`, `moderation`, `content-classification`, `endpoints_compatible`.

## Arquitectura y entrenamiento

La model card no documenta los detalles de entrenamiento: no indica el número de tokens, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o modelos de recompensa. Lo único observable es que el modelo se apoya en la arquitectura Granite (transformer de tipo decoder-only) según la etiqueta `granite` del Hub, y que se publica con la clase `AutoModelForCausalLM` de transformers, coherente con un head causal de lenguaje usado como clasificador.

El bloque de inicio rápido de la model card muestra la carga estándar con `AutoTokenizer` y `AutoModelForCausalLM` en `torch_dtype="auto"` y `device_map="auto"`. No se describe ninguna innovación técnica específica (decodificación especulativa, atención lineal, modo de pensamiento ni etiquetas think). Tampoco se especifica si el clasificador emite etiquetas discretas, probabilidades o texto estructurado; no disponible.

## Capacidades

- Moderación de contenido y aplicación de políticas, tanto antes de la generación (filtrado de entradas) como después (revisión de salidas).
- Clasificación de contenido en categorías de seguridad y política (según las etiquetas `text-classification`, `safety`, `moderation`, `content-classification`).
- Generación de texto como pipeline declarado, con pesos compatibles con `AutoModelForCausalLM`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.

## Casos de uso

- Moderación previa a la generación en asistentes conversacionales: el modelo actúa como filtro de entrada para detectar peticiones que infringen la política antes de que el modelo principal las procese, reduciendo coste y riesgos en la API expuesta.
- Moderación posterior a la generación: se integra en la salida de un LLM principal como segunda barrera para revertir o marcar respuestas que contengan contenido inseguro, con la ventaja de ser pesos abiertos y auditables.
- Cumplimiento y trazabilidad en entornos regulados: al ser Apache 2.0 y ejecutarse en infraestructura propia, permite a equipos de compliance mantener los datos de moderación sin salir del perímetro y registrar las decisiones del clasificador.
- Filtrado de contenido generado por usuarios en plataformas comunitarias: aplicado a comentarios, publicaciones o mensajes antes de su publicación, con clasificación por categorías de política y ejecución batched en GPU.
- Evaluación y anotación de datasets: el clasificador puede pre-etiquetar corpus de texto para reducir el trabajo manual de revisión de políticas, usando los pesos en transformers y bitácoras de confianza por categoría.
- Integración en pipelines de CI/CD para aplicaciones de IA: como gate automático que verifica que los prompts y salidas de los tests de regresión no contienen contenido prohibido antes de desplegar cambios en producción.
- Protección de robots conversacionales de atención al cliente: combinado con un modelo generativo principal para bloquear solicitudes abusivas o salidas no conformes en tiempo real, siempre que se disponga de GPU suficiente (ver requisitos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluación, métricas de precisión/recall por categoría, ni comparativas con clasificadores de seguridad de referencia.

## Requisitos de hardware

- El repo ocupa 11,6 GB en safetensors para 5,78 mil millones de parámetros, lo que corresponde aproximadamente a 16 bits por parámetro en el conjunto de pesos publicados.
- Inferencia en bf16/fp16: requiere del orden de 12 GB solo en pesos, más kernels y memoria de activaciones; en la práctica, entre 14 y 20 GB de VRAM según longitud de secuencia y batch.
- Cabe en GPUs de consumo de gama alta con 24 GB (RTX 3090, RTX 4090) en bf16 para lotes pequeños; en GPUs de 16 GB (RTX 4080, A4000) solo con cuantización o lotes muy pequeños.
- GPU recomendadas para producción: A100 40/80 GB, H100 80 GB, L40S 48 GB para mayor throughput con batching; A10G 24 GB o L4 24 GB para cargas moderadas.
- Si se cuantiza a int8 o int4 (no se publican pesos GGUF en el Hub), la huella podría bajar a aproximadamente 6-7 GB (int8) o 3,5-4 GB (int4), lo que permitiría ejecución en GPUs de 8-12 GB, aunque los tipos de cuantización no están documentados oficialmente.
- Opciones de despliegue: transformers estándar (el pipeline declarado), servidores compatibles con `endpoints_compatible` del Hub, y despliegue como servicio de inferencia gestionada. No se enumeran vLLM, llama.cpp, Ollama ni TGI en la documentación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen3-guard | 5,78 B | no disponible | en | Apache 2.0 | Hugging Face, pesos safetensors |
| zenlm/zen-guard | no disponible | no disponible | no disponible | Apache 2.0 (según la model card) | Hugging Face (misma colección) |
| zenlm/zen-guard-gen-8b | no disponible | no disponible | no disponible | Apache 2.0 (según la model card) | Hugging Face (misma colección) |
| zenlm/zen-guard-stream | no disponible | no disponible | no disponible | Apache 2.0 (según la model card) | Hugging Face (misma colección) |

Las alternativas conocidas son los otros modelos de la propia familia Zen Guard, referenciados en la model card como variantes del mismo producto. No se dispone de datos comparativos de rendimiento ni de clasificadores de seguridad de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado presumiblemente en inglés y sin ficha de dataset, no hay garantías de calibración por demografía ni de cobertura de idiomas.
- Riesgo de alucinación: el modelo se expone con pipeline de generación de texto (`text-classification` y `text-generation` simultáneamente), por lo que es necesario validar en el entorno real que su salida sigue el formato de etiqueta esperado y no texto libre.
- Idiomas: solo inglés declarado; su uso en castellano o en mezclas de idiomas no está garantizado.
- Longitud de contexto: no documentada, lo que impide fijar una política de truncado segura en producción.
- Licencia: Apache 2.0 permite uso comercial y redistribución; conviene revisar `LICENSE` y `NOTICE` del repositorio por si incorporan avisos de atribución respecto a la base Granite.
- Documentación incompleta: no consta el conjunto de categorías de seguridad, el esquema de etiquetas ni umbrales recomendados, así que cualquier despliegue debe evaluar el modelo con un conjunto propio antes de confiar en él como única barrera de moderación.
- No sustituye a una política de contenido humana: un clasificador de seguridad nunca debería ser el único sistema de control en aplicaciones críticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen3-guard
- Sitio del proyecto: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen Guard Classifier: https://huggingface.co/collections/zenlm/zen-3-guard-safety-classification
- Colección Zen Guard Content Moderation: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Repositorio relacionado: https://huggingface.co/zenlm/zen-guard-8b

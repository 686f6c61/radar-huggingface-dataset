# RJaat/nemotron-3.5-lightning-web-extract-lora

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) sobre el modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por NVIDIA. El adaptador ha sido entrenado por el usuario RJaat mediante post-entrenamiento con Halo 1.3.0 (rama de competición) para la tarea de extracción estructurada de datos a partir de páginas web, en el marco de la White Circle Halo Competition, pista `ft-nemotron`. El objetivo concreto es convertir texto de páginas HTML en JSON que valide contra un esquema proporcionado.

La relevancia de esta ficha reside en que documenta un caso de ajuste fino muy específico sobre un modelo MoE grande (30B parámetros totales, 3B activos), con decisiones técnicas poco habituales: LoRA restringido únicamente a las proyecciones de atención (`q,k,v,o`, r=64, α=128) para evitar el formato de adaptador `LORA_WITH_EP_EXPERT_LORA` que PEFT estándar no puede cargar, y la desactivación explícita del modo de razonamiento (`enable_thinking: false`) para forzar la emisión directa de JSON. El adaptador ocupa unos 15 MB y se distribuye bajo licencia Apache 2.0.

Se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado. No debe confundirse con un modelo autónomo: requiere el modelo base de NVIDIA para funcionar y está especializado exclusivamente en extracción estructurada en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B) |
| Parametros totales | 30B en el modelo base; adaptador LoRA de ~15 MB |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y carga en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT estándar, tipo `LORA`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre NVIDIA Nemotron-3.5-Lightning-30B-A3B, un modelo de arquitectura transformer con mezcla de expertos (MoE) de 30B parámetros totales y 3B activos por token. El ajuste fino emplea LoRA con rango r=64 y α=128, pero restringido exclusivamente a las proyecciones de atención (`q`, `k`, `v`, `o`). Esta decisión es deliberada: la lista de objetivos por defecto de Halo también adapta los expertos MoE y genera un adaptador con el formato `LORA_WITH_EP_EXPERT_LORA`, que PEFT estándar no puede cargar; limitar el LoRA a la atención produce un adaptador `LORA` convencional de 15 MB compatible con PEFT.

El entrenamiento se realizó con Halo 1.3.0 (rama de competición) y la técnica GRPO (Group Relative Policy Optimization), sobre el dataset `RJaat/web-extract-v1`. Un hallazgo clave documentado por el autor es que, con la plantilla por defecto, el modelo consume todo el presupuesto de tokens en una traza de razonamiento y nunca emite JSON (recompensa 0.013); al renderizar con `enable_thinking: false` se obtiene JSON directo (recompensa 0.78 sobre 1.280 rollouts). No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Extracción estructurada de datos: convierte texto de páginas web en JSON que valida contra un esquema JSON proporcionado en el prompt.
- Generación directa de JSON sin traza de razonamiento cuando se usa `enable_thinking=False`.
- Cumplimiento de esquema (schema-valid output): produce salidas conformes a la estructura solicitada.
- Procesamiento de páginas de dominios no vistos (evaluado en 75 páginas de dominios no vistos).
- Especialización en inglés: el adaptador está entrenado y evaluado únicamente en inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso más allá del modo de pensamiento del modelo base.

## Casos de uso

- Extracción de datos de scraping web: dado el HTML o texto de una página y un esquema JSON, el adaptador devuelve un objeto JSON con los campos solicitados, lo que permite poblar bases de datos estructuradas desde fuentes no estructuradas.
- Enriquecimiento de catálogos de producto: extraer nombre, precio, especificaciones y disponibilidad de páginas de e-commerce aplicando un esquema fijo, con el adaptador ajustado para dominios no vistos.
- Monitorización de precios y disponibilidad: procesar páginas de competidores de forma periódica y volcar los resultados en un pipeline de datos, aprovechando la salida JSON validable.
- Construcción de datasets de entrenamiento: generar pares (página, JSON) etiquetados de forma automática para alimentar otros modelos de extracción.
- Automatización de ingestión documental web: convertir páginas de noticias, fichas técnicas o listados en registros estructurados dentro de un ETL.
- Evaluación comparativa de extracción estructurada: servir como referencia de adaptador LoRA sobre Nemotron en la pista `ft-nemotron` de la competición Halo, con métricas de field-F1 y schema-valid documentadas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre páginas reales retenidas, con 3 semillas:

| Conjunto de evaluacion | Metrica | Base | Este adaptador |
|---|---|---|---|
| real v2 hard, 75 paginas de dominios no vistos | field-F1 | 0.654 | 0.695 |
| real v2 hard | schema-valid | 0.751 | 0.707 |
| items nuevos, semilla 4242, 120 items (1 semilla) | field-F1 | 0.970 | 0.984 |

El adaptador mejora el field-F1 en dominios no vistos (0.695 frente a 0.654) y en ítems nuevos (0.984 frente a 0.970), pero empeora la validez de esquema en dominios no vistos (0.707 frente a 0.751). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa ~15 MB y se carga junto al modelo base de 30B parámetros totales (3B activos).
- VRAM estimada para inferencia en bfloat16: no disponible de forma explícita; un modelo MoE de 30B en bf16 requiere del orden de decenas de GB de VRAM, aunque al activar solo 3B por token el coste de cómputo es menor.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo base, se requiere hardware de clase profesional (A100, H100 o equivalentes con suficiente VRAM).
- Viabilidad en GPU de consumo: no disponible; el modelo base de 30B en bf16 previsiblemente no cabe en GPUs de consumo de 24 GB sin cuantización, y el adaptador no documenta recetas de cuantización.
- Opciones de despliegue: carga vía `transformers` con `PeftModel.from_pretrained`; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Las alternativas naturales serían otros adaptadores LoRA para extracción estructurada sobre Nemotron o sobre modelos MoE de tamaño similar, pero no se aportan métricas ni especificaciones de esos modelos. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (RJaat) | 30B base / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo en inglés y sobre datos de extracción web, puede heredar sesgos de las páginas de entrenamiento.
- Riesgo de alucinación: el adaptador puede generar campos JSON inventados o valores incorrectos cuando el esquema no se corresponde con el contenido de la página; la métrica schema-valid en dominios no vistos (0.707) indica que aproximadamente un 29% de las salidas no validan el esquema.
- Requiere desactivar el modo de pensamiento: con la plantilla por defecto el modelo no emite JSON; es imprescindible cargar con una plantilla que fije `enable_thinking = false` o pasar `enable_thinking=False` a `apply_chat_template`.
- Compatibilidad de adaptador: solo funciona el formato `LORA` estándar (atención); los adaptadores que incluyen expertos MoE (`LORA_WITH_EP_EXPERT_LORA`) no se cargan con PEFT estándar.
- Limitación de idioma: solo inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base de NVIDIA, que puede imponer condiciones adicionales.
- Madurez: cero descargas y cero likes; es un artefacto de competición sin validación externa, por lo que no se recomienda para producción sin evaluación propia.
- Contexto: no se documenta la longitud de contexto soportada, lo que limita la planificación para páginas largas.

## Enlaces

- Hugging Face: https://huggingface.co/RJaat/nemotron-3.5-lightning-web-extract-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset: https://huggingface.co/datasets/RJaat/web-extract-v1
- PEFT: https://github.com/huggingface/peft
- White Circle Halo Competition: no disponible (no se proporciona URL)
- Writeup de la pista `ft-nemotron`: no disponible (referenciado en la model card sin URL)

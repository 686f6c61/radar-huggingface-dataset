# RJaat/nemotron-3.5-lightning-web-extract-lora

## Resumen

El modelo `nemotron-3.5-lightning-web-extract-lora` es un adaptador LoRA desarrollado por el usuario RJaat sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un transformer de tipo mezcla de expertos (MoE) de 30.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. El adaptador se ha post-entrenado con la herramienta Halo 1.3.0 (rama de competicion) para la tarea de extraccion estructurada de datos a partir de paginas web, en el marco de la White Circle Halo Competition, pista `ft-nemotron`.

La relevancia del adaptador radica en que mejora la fiabilidad de la extraccion de campos JSON a partir de HTML y texto de paginas reales, un problema habitual en pipelines de scraping y enriquecimiento de datos. Segun la model card, el adaptador sube el field-F1 de 0,654 a 0,695 en un conjunto de 75 paginas reales de dominios no vistos, y de 0,970 a 0,984 en un conjunto de items frescos, manteniendo practicamente intacta la capacidad general del modelo base (0,900 en ambos casos en la comprobacion de habilidad general).

La publicacion es reciente (diciembre de 2026) y cuenta con un volumen de descargas bajo (19), lo que sugiere que se trata de un artefacto de competicion mas que de un modelo de produccion consolidado. Aun asi, su licencia Apache 2.0 y su formato PEFT estandar lo hacen directamente utilizable sobre el modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer MoE `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` |
| Parametros totales | No disponible para el adaptador; el modelo base declara 30B totales (30B-A3B) |
| Parametros activos | Aproximadamente 3B en el modelo base (MoE); no disponible para el adaptador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el base en BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT `LORA`, ~15 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atencion pura con rango 64 y alpha 128 aplicado sobre las proyecciones `q`, `k`, `v` y `o` del modelo base. La model card indica explicitamente que se evito adaptar los expertos MoE porque la lista de objetivos por defecto de Halo genera un adaptador `LORA_WITH_EP_EXPERT_LORA` que PEFT estandar no puede cargar; la variante de solo atencion produce un `LORA` estandar de unos 15 MB compatible con PEFT. El post-entrenamiento se realizo con GRPO (optimizacion de politica por gradiente con recompensa) usando el dataset `RJaat/web-extract-v1`, en el marco de la competicion Halo 1.3.0.

Un detalle tecnico critico es el modo de razonamiento: con la plantilla por defecto, el modelo base consume todo el presupuesto de tokens en una traza de razonamiento y nunca emite JSON (recompensa 0,013). Al renderizar con `enable_thinking: false`, el modelo emite JSON directamente (recompensa 0,78 sobre 1.280 rollouts). Por tanto, el adaptador debe cargarse con una plantilla que fije `enable_thinking = false` o pasando `enable_thinking=False` a `apply_chat_template`. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su identificador.

## Capacidades

- Extraccion estructurada de datos: genera JSON valido a partir de un esquema JSON y texto de pagina web.
- Generacion de texto y razonamiento general heredados del modelo base Nemotron 3.5 Lightning 30B-A3B.
- Cumplimiento de esquema: produce salidas alineadas con el JSON schema proporcionado en el prompt.
- Procesamiento de paginas reales de dominios no vistos (evaluado en 75 paginas de dominios no vistos).
- Modo sin razonamiento (`enable_thinking=False`) para forzar salida directa en JSON.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Extraccion de fichas de producto en e-commerce: dado un esquema con campos como precio, marca, stock y especificaciones, el adaptador genera el JSON directamente sobre el HTML o texto de la pagina, lo que permite alimentar catalogos estructurados sin post-procesado manual.
- Enriquecimiento de bases de datos de leads: a partir de paginas corporativas, extraer razon social, sector, direccion y datos de contacto en un esquema fijo, con field-F1 medido de 0,695 en dominios no vistos.
- Monitorizacion de precios y disponibilidad: ejecutar el adaptador sobre paginas de competidores a intervalos regulares y comparar los JSON generados para detectar cambios, aprovechando que el adaptador mantiene la capacidad general del base.
- Construccion de datasets de entrenamiento: usar el adaptador como etiquetador automatico de paginas web para generar pares (texto, JSON) que alimenten otros modelos de extraccion.
- Pipelines de RAG sobre webs corporativas: convertir paginas no estructuradas en registros JSON canonicos antes de indexarlos en una base vectorial, mejorando la calidad de las respuestas.
- Extraccion de datos de informes y documentacion tecnica: aplicar el mismo prompt de esquema a PDFs convertidos a texto para obtener tablas de especificaciones normalizadas.
- Automatizacion de back-office: procesar facturas o albaranes escaneados y convertidos a texto para poblar sistemas ERP con campos validados por esquema.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjuntos held-out, 3 semillas salvo donde se indica):

| Conjunto de evaluacion | Metrica | Base | Adaptador |
|---|---|---|---|
| real v2 hard, 75 paginas de dominios no vistos | field-F1 | 0,654 | 0,695 |
| real v2 hard | schema-valid | 0,751 | 0,707 |
| items frescos, semilla 4242, 120 items (1 semilla) | field-F1 | 0,970 | 0,984 |
| comprobacion de habilidad general, 40 items | overall | 0,900 | 0,900 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El adaptador mejora el field-F1 pero empeora ligeramente la validez de esquema (0,751 a 0,707) en el conjunto dificil, un intercambio a tener en cuenta.

## Requisitos de hardware

- El adaptador en si ocupa unos 15 MB en safetensors; el coste real lo determina el modelo base de 30B en BF16.
- VRAM estimada para el modelo base en BF16: aproximadamente 60 GB de pesos mas overhead de activaciones y cache KV; se recomienda A100 80 GB, H100 80 GB o multiples GPU.
- En cuantizacion de 4 bits el base podria caber en una RTX 4090 (24 GB) o RTX 3090, aunque no se documenta compatibilidad oficial con cuantizacion para este adaptador.
- Opciones de despliegue: PEFT + Transformers (documentado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (RJaat) | 30B base / ~3B activos | No disponible | LoRA para extraccion web | Apache 2.0 | Hugging Face, 19 descargas |
| Modelo base NVIDIA-Nemotron-3.5-Lightning-30B-A3B | 30B / ~3B activos | No disponible | LLM MoE generalista | No disponible en la informacion | Hugging Face (NVIDIA) |
| Otros adaptadores de la misma competicion (mismo equipo) | No disponible | No disponible | Extraccion estructurada | No disponible | No disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada; la comparativa se limita al modelo base y a los otros dos adaptadores del mismo equipo, de los que no se detallan especificaciones.

## Limitaciones y advertencias

- El adaptador solo esta entrenado y evaluado en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Requiere `enable_thinking=False`; con la plantilla por defecto el modelo no emite JSON y la recompensa cae a 0,013.
- La validez de esquema empeora en el conjunto dificil (0,751 a 0,707), por lo que conviene validar el JSON con un validador de esquema en produccion.
- Es un adaptador de competicion con 19 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento a largo plazo.
- Riesgo de alucinacion inherente al modelo base: puede inventar campos o valores cuando el texto de la pagina no contiene la informacion solicitada.
- La licencia Apache 2.0 aplica al adaptador; deben verificarse las condiciones del modelo base de NVIDIA para uso comercial.
- No se documentan sesgos especificos; al ser un modelo entrenado principalmente en ingles, puede tener sesgos culturales y linguisticos del corpus de entrenamiento.
- El adaptador no incluye los expertos MoE; si se necesita adaptar esas capas habria que usar el formato `LORA_WITH_EP_EXPERT_LORA`, no compatible con PEFT estandar.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RJaat/nemotron-3.5-lightning-web-extract-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/RJaat/web-extract-v1
- Repositorio PEFT: https://github.com/huggingface/peft
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de la competicion ni demos adicionales.

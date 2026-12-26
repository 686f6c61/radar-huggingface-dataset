# rimine/gemma4-26b-v61-r64-lora1-detector

## Resumen

`rimine/gemma4-26b-v61-r64-lora1-detector` es un adaptador LoRA de PEFT publicado por el usuario rimine sobre el modelo base `google/gemma-4-26B-A4B-it`. Su funcion declarada en la model card es actuar como "Pass 1 Detector / Localizer" para deteccion y localizacion de anomalias industriales, con soporte de doble modo de razonamiento (etiquetas think activadas o desactivadas).

El adaptador tiene rango 64 (`r=64`, `lora_alpha=64`, escala 1.0) y aplica sobre las siete proyecciones densas del transformer (`q`, `k`, `v`, `o`, `gate`, `up`, `down`), excluyendo explicitamente los expertos MoE del modelo base. El repositorio ocupa 0.3 GB (283.7 MiB segun la model card), lo que confirma que se distribuyen unicamente los pesos del adaptador en safetensors, no el modelo completo.

Su relevancia es limitada pero especifica: es un ejemplo de adaptacion de bajo rango de un modelo grande con arquitectura MoE (26B totales, 4B activos segun el nombre del modelo base) a una tarea vertical de inspeccion industrial, servible con vLLM mediante `--enable-lora --max-lora-rank 64`. No hay descargas, likes ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE; rango r=64, lora_alpha=64, scale=1.0, sobre proyecciones densas q/k/v/o/gate/up/down (expertos MoE excluidos) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 26B-A4B |
| Parametros activos | No disponible (el modelo base se denomina A4B, es decir, 4B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados para el adaptador; la model card indica carga sobre el modelo base en FP8 en vLLM |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 283.7 MiB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 con `lora_alpha=64` (por tanto, escala efectiva 1.0) inyectado en las siete proyecciones densas de cada bloque del modelo base `google/gemma-4-26B-A4B-it`: query, key, value, output, gate, up y down. La model card indica explicitamente que los expertos MoE quedan excluidos del adaptador, de modo que la adaptacion afecta solo a las capas densas compartidas y no a los expertos enrutados.

No se proporcionan datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si se empleo RLHF, DPO o aprendizaje supervisado. La unica referencia a la tarea es la etiqueta `industrial-anomaly-detection` y la descripcion del rol como detector y localizador de primera pasada, con modo dual de pensamiento (etiquetas think activadas o desactivadas). Tampoco se documenta la estrategia de congelacion, el optimizador ni la duracion del entrenamiento.

## Capacidades

- Deteccion y localizacion de anomalias en entornos industriales como tarea principal declarada (rol "Pass 1 Detector / Localizer").
- Doble modo de razonamiento: la model card menciona modo dual con etiquetas think activadas o desactivadas.
- Hereda las capacidades del modelo base `google/gemma-4-26B-A4B-it`, aunque no se documenta cuales se preservan tras el ajuste LoRA.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue concreta.
- No se documenta vision, audio ni modalidad adicional; la referencia a `max_soft_tokens` en la configuracion de vLLM apunta a un procesador multimodal en el modelo base, pero el adaptador no detalla su uso.

## Casos de uso

- Deteccion de defectos en linea de produccion: el adaptador se carga sobre el modelo base en vLLM y se invoca como primera pasada para marcar imagenes o registros sospechosos antes de un segundo modelo especializado.
- Localizacion de anomalias para mantenimiento predictivo: el rol de "Localizer" permite senalar las regiones o secciones concretas del dato de entrada que justifican la alerta, reduciendo el coste de revision humana.
- Clasificacion por lotes en pipelines industriales: con `--enable-lora --max-lora-rank 64` el adaptador convive con el modelo base en el mismo servidor, permitiendo atender tanto la tarea generica como la deteccion de anomalias.
- Modo rapido y modo razonado segun la criticidad: el doble modo con etiquetas think permite respuestas directas en inspeccion en tiempo real y respuestas razonadas en auditorias diferidas.
- Integracion en sistemas de control de calidad: el adaptador actua como filtro de primera pasada y delega los casos dudosos a revision humana o a un modelo mayor.
- Prototipado de tareas verticales con LoRA: sirve como referencia tecnica de como adaptar un modelo MoE grande sin tocar los expertos, reutilizable como plantilla para otros dominios industriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: 283.7 MiB en safetensors; el coste dominante es el modelo base `google/gemma-4-26B-A4B-it`, no el adaptador.
- La model card recomienda servir el base en FP8 en vLLM junto con el LoRA (`--enable-lora --max-lora-rank 64 --mm-processor-kwargs '{"max_soft_tokens": 1120}'`).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano nominal del base (26B totales, 4B activos), el despliegue en FP8 exige GPU de centro de datos.
- Encaje en GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: vLLM con soporte LoRA es la unica ruta documentada. No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rimine/gemma4-26b-v61-r64-lora1-detector | Adaptador LoRA r=64 sobre base 26B-A4B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it | 26B totales, 4B activos (segun nombre) | No disponible | No disponible | No disponible | Modelo base referenciado |
| Otros adaptadores LoRA de deteccion de anomalias | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye metricas ni artefactos equivalentes de terceros.

## Limitaciones y advertencias

- No hay benchmarks publicados: no es posible justificar el rendimiento del adaptador frente a alternativas.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Sin datos de entrenamiento: se desconoce la composicion del dataset, el numero de ejemplos y posibles sesgos de dominio.
- El repositorio no tiene descargas ni likes, lo que indica ausencia de validacion por parte de la comunidad.
- Excluye los expertos MoE del modelo base: la adaptacion solo altera las proyecciones densas, lo que puede limitar el efecto en capacidades dependientes de los expertos.
- La model card exige parametros concretos de vLLM (`--enable-lora --max-lora-rank 64 --mm-processor-kwargs '{"max_soft_tokens": 1120}'`); configuraciones distintas pueden no cargar el adaptador correctamente.
- La funcion exacta del modo dual con etiquetas think no se detalla en la informacion disponible.
- No se documentan idiomas, longitud de contexto ni comportamiento ante entradas fuera del dominio industrial.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/rimine/gemma4-26b-v61-r64-lora1-detector
- Modelo base referenciado: https://huggingface.co/google/gemma-4-26B-A4B-it

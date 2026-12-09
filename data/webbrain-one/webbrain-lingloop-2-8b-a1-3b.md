# webbrain-one/WebBrain-LingLoop-2-8B-A1.3B

## Resumen

WebBrain-LingLoop-2-8B-A1.3B es un checkpoint multimodal de tipo MoE desarrollado por webbrain-one que fusiona tres modelos base bajo una arquitectura BailingMoeV3. El resultado es un modelo de 7.900 millones de parametros totales con 1.300 millones activos, orientado a generacion de texto, razonamiento con dos pasadas (looped reasoning) y extraccion de informacion estructurada a partir de texto e imagenes. Combina el backbone de Ling-3.0-tiny, la torre de vision de Ling-3.0-flash-VL y las cabezas de decision y extraccion de spans de LingDT-Decision-Fast-1.0.

La propuesta tecnica se apoya en tres piezas: un adaptador de bucle de dos pasadas (2-pass loop adapter) de 12,63 millones de parametros en FP32, un proyector multimodal (mm_projector) de 18,88 millones de parametros que mapea de 4608 a 1536 dimensiones, y cabezas calibradas de decision (3,0 MB) y de spans (3,0 MB) destiladas del modelo profesor LingDT sobre 5.000 ejemplos de decision y 5.000 de slots. El modelo conserva al 100% los tokens de control exclusivos del profesor para tareas de decision y extraccion.

Es relevante porque integra en un unico checkpoint tareas que habitualmente requieren modelos separados: razonamiento multimodal, decision tipada no autorregresiva y extraccion de spans. Su huella de parametros activos (1.300 millones) lo hace atractivo para despliegues con restricciones de computo, aunque la licencia del modelo profesor condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3 (MoE) con adaptador de bucle de dos pasadas y torre de vision |
| Parametros totales | 7,9B |
| Parametros activos | 1,3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (componentes MIT + modelo profesor sin licencia explicita) |
| Formato de pesos | safetensors |
| Torre de vision | Ling-3.0-flash-VL ViT + mm_projector (4608 → 3072 → 1536) |
| Cabezas adicionales | decision_head (3,0 MB, FP32), span_head (3,0 MB, FP32) |
| Adaptador de bucle | loop_adapter FP32, 12,63M parametros, core_start=4, core_end=20, num_passes=2 |
| Tokens de control | 157153..157157 (`<single_decide>`, `<multi_decide>`, `<slot_decide>`, `<jev_option>`, `</jev_option>`) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE BailingMoeV3 con 7,9B parametros totales y 1,3B activos. La receta de fusion combina 0,50 de LingDT-Decision-Fast-1.0, 0,50 de Ling-3.0-tiny y 1,0 de Combo2_Δ_VL, aplicando 144 LoRA MLA/KDA de rango 32 y alpha 64. Sobre esta base se anade un adaptador de bucle en FP32 (12,63M parametros) que ejecuta dos pasadas sobre el nucleo de capas 4 a 20, y una torre de vision heredada de Ling-3.0-flash-VL con un proyector ancho de 18,88M parametros.

Las cabezas de decision y de extraccion de spans se destilaron desde LingDT-Decision-Fast-1.0 (en modo sdpa) sobre 5.000 ejemplos de decision y 5.000 de slots, manteniendo el backbone congelado. Segun la model card, este proceso no produjo regresion (0,00 pp) en texto, matematicas ni vision. Los tokens de control exclusivos del profesor se preservaron al 100%, lo que permite al modelo emitir decisiones tipadas y extraer spans de forma no autorregresiva. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en formato image-text-to-text.
- Razonamiento en dos pasadas (looped reasoning) sobre el nucleo de capas 4-20.
- Comprension de imagenes mediante la torre ViT de Ling-3.0-flash-VL.
- Decision tipada no autorregresiva: single_decide, multi_decide, slot_decide y opciones JEV.
- Extraccion de spans estructurados mediante span_head.
- Capacidad multimodal de decision sobre capturas de pantalla (zero-shot).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible; la model card menciona etiquetas think solo de forma implicita en el contexto de evaluacion shortcot192.

## Casos de uso

- Extraccion de informacion estructurada de documentos: el modelo puede procesar texto e imagenes y devolver spans y decisiones tipadas usando las cabezas dedicadas, lo que encaja en pipelines de digitalizacion de facturas, formularios o contratos.
- Decision automatizada sobre capturas de pantalla: con su capacidad zero-shot de decision multimodal, puede clasificar pantallas de aplicaciones o interfaces para tareas de QA visual o monitorizacion.
- Moderacion y clasificacion de contenido: las cabezas de decision permiten etiquetar items con categorias predefinidas sin generacion autorregresiva, reduciendo latencia frente a un LLM generativo.
- Asistente conversacional multimodal: al soportar image-text-to-text, puede mantener dialogos donde el usuario adjunta imagenes y recibe respuestas textuales con razonamiento en dos pasadas.
- Razonamiento matematico asistido: los benchmarks muestran capacidad de resolver problemas tipo MATH500, util para tutoria o verificacion de calculos con explicaciones.
- Enriquecimiento de bases de conocimiento: la extraccion de slots permite poblar entidades y atributos desde fuentes heterogeneas de forma semi-automatica.
- Prototipado de agentes de decision: los tokens de control tipados facilitan integraciones donde el modelo debe emitir una accion estructurada en lugar de texto libre.

## Benchmarks y rendimiento

| Benchmark / capacidad | Ling-3.0-tiny | LingLoop-VL | LingDT (profesor) | WebBrain-LingLoop-2 |
|---|---:|---:|---:|---:|
| mmlupro_250 (nocot, unseen) | 8,80% | 44,40% | — | 62,80% (157/250) |
| math500_250 (nocot, unseen) | 27,20% | 30,80% | — | 31,60% (79/250) |
| dev_80 (nocot + shortcot192) | 47,50% | 90,00% | 47,50% | 100,00% (46,25% + 53,75%) |
| Decision Macro Acc (4 held-out, 800 items) | — | — | 82,88% | 83,25% (hybrid) / 83,00% (pure_kl) |
| Slot Extract Micro F1 (3 held-out, 600 items) | — | — | 21,71% | 23,87% (hybrid) / 23,23% (pure_kl) |
| Zero-shot multimodal screenshot decision | — | — | — | 4/4 (100,0%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 7,9B totales y 1,3B activos en FP16 requiere del orden de 16 GB solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar viabilidad en A100, H100 y GPUs consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en FP16, aunque no confirmado por el autor.
- Opciones de despliegue: transformers con custom_code (requerido por la arquitectura). vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WebBrain-LingLoop-2-8B-A1.3B | 7,9B totales / 1,3B activos | no disponible | other | Fusion multimodal con cabezas de decision y spans |
| Ling-3.0-tiny | no disponible | no disponible | MIT | Backbone base, sin capacidades de decision tipada |
| Ling-3.0-flash-VL | no disponible | no disponible | MIT | Base de la torre de vision |
| LingDT-Decision-Fast-1.0 | no disponible | no disponible | sin licencia explicita | Modelo profesor de decision y extraccion |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa mas alla de la tabla de la model card.

## Limitaciones y advertencias

- La licencia es "other": Ling-3.0-tiny y Ling-3.0-flash-VL son MIT, pero LingDT-Decision-Fast-1.0 no incluye fichero LICENSE ni metadatos de licencia en su repositorio upstream, lo que genera incertidumbre legal para uso comercial.
- No se especifican idiomas soportados; el rendimiento multilingue es desconocido.
- La longitud de contexto no esta documentada.
- Los benchmarks publicados son de conjuntos pequenos (250 items en MMLU-Pro y MATH500, 80 en dev_80, 800 en decision, 600 en slots), por lo que la significancia estadistica es limitada.
- El modelo requiere custom_code y transformers; no se confirma soporte en otros runtimes.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado por el autor.
- Sesgos conocidos: no documentados.
- El proceso de destilacion se realizo con backbone congelado; el autor reporta 0,00 pp de regresion, pero no se detalla la metodologia de evaluacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B
- Modelo base Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Modelo base Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Modelo base LingDT-Decision-Fast-1.0: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0

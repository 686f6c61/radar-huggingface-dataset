# OsaurusAI/Unlimited-SVG-JANG_4K

## Resumen

Unlimited-SVG-JANG_4K es una cuantizacion mixta de precision calibrada, en formato MLX para Apple Silicon, del modelo baidu/Unlimited-SVG desarrollado por el ERNIE Multimodal Team de Baidu. El modelo original convierte imagenes raster (logos, iconos, maquetas de interfaz, graficos, diagramas, planos CAD e ilustraciones) en codigo SVG estructurado y editable, lo que lo situa en la categoria de modelos vision-lenguaje especializados en generacion de graficos vectoriales. Esta version la publica OsaurusAI para su runtime Osaurus y para `vmlx`.

La arquitectura combina un codificador visual DeepEncoder (con `sam_vit_b` y `clip-l-14-224`) con un decodificador MoE de tipo DeepseekOCR: 3,3 mil millones de parametros totales y unos 0,5 mil millones activos, 12 capas, 64 expertos enrutados mas 2 compartidos, top-6 activos y una ventana de contexto de 32K tokens. La cuantizacion reduce el peso de 6,67 GB en BF16 a 2,71 GB, un factor de 2,5, manteniendo el codificador visual y los enrutadores en FP16.

Su relevancia practica esta en el empaquetado para hardware de consumo Apple: carga en 0,84 s y decodifica a unos 375 tok/s en un M5 Max, con una validez XML del SVG generado del 100% en el conjunto de prueba del autor. Esta pensado para integrarse en flujos de diseno y conversion de activos graficos sin depender de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje con codificador DeepEncoder (`sam_vit_b` + `clip-l-14-224`) y decodificador MoE DeepseekOCR |
| Parametros totales | 3.336.106.240 (3,3B) |
| Parametros activos | ~0,5B (MoE, top-6 de 64 expertos enrutados + 2 compartidos) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | JANG_4K mixta: FP16 en vision y enrutadores; 8-bit affine (g64) en capas criticas; 4-bit affine (g64) en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shard unico alineado), libreria MLX |
| Capas | 12 |
| Tamano de pesos | 2,71 GB (frente a 6,67 GB en BF16) |
| Version minima de runtime | Osaurus 1.0.20 |

## Arquitectura y entrenamiento

El modelo sigue un esquema de compresion visual seguido de decodificacion autoregresiva. El codificador DeepEncoder procesa la imagen con dos torres (`sam_vit_b` para detalle espacial y `clip-l-14-224` para semantica) y un proyector que mapea las representaciones visuales al espacio del decodificador. El decodificador es un transformer MoE de 12 capas con 64 expertos enrutados y 2 compartidos por capa, activando los 6 mejores expertos por token, lo que da un ratio de activacion bajo (~0,5B sobre 3,3B) y explica la velocidad de decodificacion en hardware Apple.

La cuantizacion JANG_4K aplica precision mixta calibrada: el codificador visual, las normalizaciones y las puertas de enrutamiento MoE se mantienen en FP16 para preservar la fidelidad de la representacion visual y el enrutamiento; `embed_tokens`, `lm_head`, el proyector, la atencion, la MLP densa de la capa 0 y los expertos compartidos pasan a 8-bit affine con grupo 64; y los expertos enrutados de las capas 1 a 11 se cuantizan a 4-bit affine. La calibracion se valido sobre 16 imagenes raster-to-SVG reservadas en 6 dominios y dos resoluciones (1024x1024 y 2048x2048). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Conversion de imagen raster a SVG editable: genera codigo `...` estructurado a partir de logos, iconos, graficos, diagramas, maquetas de UI, planos y ilustraciones.
- Entrada multimodal imagen-texto: el pipeline es `image-text-to-text` y admite prompt con imagen adjunta y la instruccion `SVG:`.
- Generacion de codigo vectorial con validez XML: el autor reporta 100% de validez en el conjunto de prueba interno.
- Resolucion de trabajo configurable: validado en modos 1024x1024 y 2048x2048.
- Control de creatividad mediante temperatura: valores bajos (0,0-0,3) para diagramas, logos y CAD; valores medios (0,5-0,8) para fotos naturales.
- Soporte de contexto largo de 32K tokens, util para imagenes de alta resolucion o prompts con instrucciones extensas.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Conversion de logos corporativos a vector: se adjunta el PNG o JPG del logo y se pide `SVG:`; el modelo devuelve trazados editables que se pueden revisar en Illustrator o Inkscape, evitando el redibujado manual.
- Digitalizacion de planos y esquemas CAD: con temperatura baja, el modelo reconstruye lineas, cotas y etiquetas en SVG, lo que permite reutilizar planos escaneados en herramientas de diseno vectorial.
- Reconstruccion de maquetas de interfaz: a partir de capturas de UI se obtienen elementos vectoriales (botones, tarjetas, iconos) que se integran en sistemas de diseno o en documentacion tecnica.
- Generacion de graficos para publicaciones: diagramas de flujo y graficos de barras o lineas se convierten en SVG escalable, adecuado para documentacion tecnica, papers o presentaciones sin perdida de calidad.
- Automatizacion de pipelines de activos graficos: el modelo se puede encadenar en un script que procese lotes de imagenes y produzca SVG, con el runtime MLX ejecutandose en un Mac como parte de un flujo CI de generacion de recursos.
- Prototipado rapido en diseno: convertir bocetos o ilustraciones a vector para iterar sobre formas y colores sin partir de cero, con la ventaja de que el resultado es codigo editable y versionable.
- Enriquecimiento de documentacion: transformar diagramas raster de manuales tecnicos en SVG accesibles y escalables, mejorando la legibilidad en distintos tamanos de pantalla.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (M5 Max, comparados contra el modelo BF16 de referencia):

| Metrica | RTN 4/8-bit sin calibrar | JANG_4K (publicado) |
|---|---:|---:|
| KL en held-out vs BF16 (global) | 0,07741 | 0,04594 (-40,7%) |
| KL en held-out vs BF16 (1024x1024) | 0,10390 | 0,05392 (-48,1%) |
| KL en held-out vs BF16 (2048x2048) | 0,05455 | 0,03906 (-28,4%) |
| Acuerdo Top-1 de token vs BF16 | 93,34% | 94,96% |
| Validez XML del SVG de extremo a extremo | no disponible | 100% (5/5) |
| Tiempo de carga en `vmlx-swift` (M5 Max) | no disponible | 0,84 s |
| Velocidad de decodificacion (M5 Max) | no disponible | ~375 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores son internas del autor y miden fidelidad frente al modelo BF16, no calidad absoluta frente a otros modelos.

## Requisitos de hardware

- VRAM/unificada estimada: los pesos ocupan 2,71 GB; con overhead de runtime MLX conviene reservar entre 4 y 6 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (serie M). El autor reporta pruebas en M5 Max con carga en 0,84 s y ~375 tok/s de decodificacion.
- GPU NVIDIA: no es el objetivo del empaquetado; el formato es MLX y no se distribuye GGUF en este repositorio.
- GPU de consumo: cabe holgadamente en cualquier Mac con 8 GB o mas de memoria unificada; en el ecosistema Apple es un modelo ligero.
- Opciones de despliegue: runtime Osaurus (version minima 1.0.20) y `vmlx-swift`; tambien MLX puro o transformers pasando el prompt como `<image> SVG:`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~375 tok/s en M5 Max; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Unlimited-SVG-JANG_4K (este) | 3,3B totales / ~0,5B activos | 32K | MLX safetensors, 2,71 GB | MIT | Cuantizacion 4-bit calibrada para Apple Silicon |
| baidu/Unlimited-SVG (base) | 3,3B totales / ~0,5B activos | 32K | safetensors BF16, 6,67 GB | MIT | Modelo original de referencia, sin cuantizar |
| OsaurusAI/Unlimited-SVG-MXFP8 | 3,3B totales / ~0,5B activos | 32K | MLX, 3,83 GB | MIT | Variante 8-bit MXFP8 casi sin perdida |

No se dispone de datos de benchmarks comparativos frente a otros modelos de raster-to-SVG en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un LLM general; su uso esta limitado a tareas de imagen a SVG y puede degradar en prompts fuera de ese dominio.
- Riesgo de alucinacion visual: puede inventar formas, colores o elementos ausentes en la imagen original, especialmente en ilustraciones complejas o fotos naturales.
- La cuantizacion introduce perdida: aunque la calibracion reduce el KL frente a RTN, el acuerdo Top-1 con BF16 es del 94,96%, por lo que existe divergencia respecto al modelo completo.
- Idiomas no documentados: no hay informacion sobre el soporte multilingue de las instrucciones.
- Dependencia de hardware Apple: el formato MLX no es portable a GPU NVIDIA sin conversion, lo que limita su despliegue en servidores tradicionales.
- Licencia MIT: permite uso comercial, pero conviene conservar la atribucion a Baidu ERNIE Multimodal Team y a OsaurusAI.
- Validacion limitada: las metricas de calidad proceden de un conjunto interno de 16 imagenes y 5 pruebas de validez XML, sin evaluacion externa independiente.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OsaurusAI/Unlimited-SVG-JANG_4K
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante 8-bit MXFP8: https://huggingface.co/OsaurusAI/Unlimited-SVG-MXFP8
- Osaurus: https://osaurus.ai

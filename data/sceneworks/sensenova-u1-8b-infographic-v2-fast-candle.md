# SceneWorks/sensenova-u1-8b-infographic-v2-fast-candle

## Resumen

sensenova-u1-8b-infographic-v2-fast-candle es una distribucion cuantizada en formato GGML nativo de Candle del modelo SceneWorks/sensenova-u1-8b-infographic-v2-fast-mlx, que a su vez deriva de la familia SenseNova U1 de 8.000 millones de parametros especializada en generacion de infografias. El repositorio lo publica el usuario SceneWorks y su funcion principal es ofrecer los pesos en un formato consumible por la libreria Candle (Rust) en plataformas Windows y Linux, mientras que las variantes MLX quedan reservadas para macOS.

El modelo base es un transformer de 8B orientado a la sintesis de contenido visual estructurado (infografias), aunque la model card no detalla la arquitectura interna ni el proceso de entrenamiento. La relevancia de esta publicacion es fundamentalmente de infraestructura: permite ejecutar el modelo con Candle sin depender del ecosistema MLX de Apple, algo util para despliegues en servidores Linux o entornos Windows.

El repositorio ocupa 32,7 GB e incluye dos niveles de cuantizacion (q4 y q8) en formato gguf-blocks, ademas de los pesos bf16 de referencia. No se han publicado descargas ni interacciones, y la licencia es "other" con terminos definidos en el fichero LICENSE de cada carpeta de tier.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (detalle no disponible); pesos cuantizados en formato GGML dentro de Candle |
| Parametros totales | 8.000 millones (deducido del nombre "8b") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (Q4_1, conversion sin perdida desde el tier MLX q4) y q8 (Q8_0, cuantizado desde pesos bf16); normas y embeddings permanecen densos |
| Idiomas soportados | no disponible |
| Licencia | other (ver LICENSE dentro de cada carpeta de tier; mismos terminos que el repo origen) |
| Formato de pesos | safetensors, gguf-blocks (tensores U8 con forma [out, in/32, block_bytes]); libreria candle |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base SenseNova U1: no se detalla si emplea atencion estandar, variantes lineales, mezcla de expertos ni el numero de capas o dimensiones ocultas. Lo unico confirmado es que se trata de un modelo de 8B parametros y que el proceso de cuantizacion conserva las normas y los embeddings en densidad completa, mientras que las capas lineales se almacenan como un unico tensor U8 por capa con bloques de cuantizacion de 32 elementos.

Respecto al entrenamiento, no se han publicado en la informacion proporcionada datos sobre volumen de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones como decodificacion especulativa. La model card se limita a documentar el pipeline de conversion: el tier q4 se obtiene sin perdida desde la version MLX q4 y el tier q8 se cuantiza desde los pesos bf16 del repositorio MLX de referencia, usando la herramienta candle_gen::ggml_tier del proyecto SceneWorks/inference.

## Capacidades

- Generacion de infografias: el nombre del modelo y su variante "infographic-v2" indican especializacion en sintesis de contenido visual estructurado, aunque la model card no detalla el formato de salida.
- Generacion de texto: capacidad esperable en un modelo de 8B, sin confirmacion explicita en la documentacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia nativa en Candle: capacidad operativa confirmada, con ejecucion en Windows y Linux.

## Casos de uso

- Generacion automatica de infografias para medios digitales: el modelo puede producir el contenido estructurado de una infografia a partir de un brief textual, reduciendo el trabajo manual de maquetacion de datos; su tamano de 8B permite iterar con latencia moderada en una GPU unica.
- Despliegue en servidores Linux sin soporte MLX: al estar empaquetado para Candle, se puede integrar en servicios backend Rust o en pipelines de inferencia en Linux donde el stack MLX de Apple no esta disponible.
- Procesamiento por lotes en Windows: el tier q4 permite ejecutar el modelo en estaciones de trabajo Windows con GPU consumer, util para generar catalogos de infografias de forma desatendida.
- Prototipado rapido en Rust: equipos que ya usan Candle pueden cargar los pesos directamente sin adaptadores Python, acelerando la integracion en productos existentes.
- Generacion de material divulgativo a partir de datos tabulares: el modelo puede transformar conjuntos de datos en resumenes visuales narrados para informes internos o presentaciones.
- Evaluacion comparativa de cuantizaciones: los tiers q4 y q8 permiten medir la perdida de calidad frente a bf16 en tareas de generacion estructurada, como paso previo a elegir el tier de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tier q4 de un modelo de 8B ocupa aproximadamente 4-5 GB de pesos; el tier q8, unos 8-9 GB; los pesos bf16 completos, unos 16 GB. Estas cifras son estimaciones por tamano y no estan confirmadas en la model card.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, una RTX 4090 (24 GB) o una A100/H100 cubririan cualquier tier con holgura.
- GPU consumer: el tier q4 deberia caber en GPUs de 8 GB o mas; el q8 requiere al menos 10-12 GB para dejar espacio al contexto y al estado de inferencia.
- Opciones de despliegue: Candle (libreria nativa del repo) en Windows y Linux; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato gguf-blocks es especifico de Candle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / ecosistema |
|---|---|---|---|---|
| sensenova-u1-8b-infographic-v2-fast-candle | 8B | no disponible | other | Candle, gguf-blocks (Windows/Linux) |
| sensenova-u1-8b-infographic-v2-fast-mlx | 8B | no disponible | other | MLX (macOS) |
| Modelo base SenseNova U1 8B (bf16) | 8B | no disponible | no disponible | safetensors |

Las alternativas comparables son las propias variantes del mismo modelo; no se dispone de informacion sobre modelos de terceros con la misma especializacion en infografias como para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos, por lo que se desconoce el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones publicadas en la informacion disponible.
- La licencia "other" obliga a revisar el fichero LICENSE de cada carpeta de tier antes de cualquier uso comercial; los terminos no estan resumidos en la model card.
- El formato gguf-blocks es especifico de Candle y no es compatible con llama.cpp ni con el ecosistema GGUF estandar, lo que limita las opciones de despliegue.
- El tier q4 se convierte desde MLX q4, de modo que hereda cualquier perdida de precision de esa conversion previa.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en produccion multilingue o con entradas largas.
- El repositorio no registra descargas ni validacion de la comunidad, por lo que su fiabilidad en produccion no esta contrastada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/sensenova-u1-8b-infographic-v2-fast-candle
- Repositorio origen MLX: https://huggingface.co/SceneWorks/sensenova-u1-8b-infographic-v2-fast-mlx
- Proyecto de inferencia citado: SceneWorks/inference (referenciado en la model card, sin URL directa disponible)

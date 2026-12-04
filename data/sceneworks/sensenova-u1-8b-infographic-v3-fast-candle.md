# SceneWorks/sensenova-u1-8b-infographic-v3-fast-candle

## Resumen

sensenova-u1-8b-infographic-v3-fast-candle es una conversión al formato nativo de Candle (framework de tensores en Rust) del modelo SenseNova-U1-8B-MoT-Infographic-V3, publicado por el usuario SceneWorks. Se trata de una redistribución de pesos cuantizados en formato GGML/GGUF por bloques, pensada para su uso con la librería `candle` en plataformas Windows y Linux, mientras que las variantes MLX del mismo autor cubren macOS. El modelo base procede de SenseNova (organización vinculada a SenseTime) y está especializado en la generación de infografías.

El repositorio no aporta información sobre la arquitectura interna del modelo original, el número de parámetros activos, la longitud de contexto ni los datos de entrenamiento; la model card se limita a describir el proceso de cuantización. Por el nombre del modelo base se infiere una arquitectura de tipo Mixture of Tokens (MoT) con aproximadamente 8 mil millones de parámetros, pero este dato no está confirmado en la información disponible.

Su relevancia actual es acotada: se trata de un artefacto de despliegue derivado, sin descargas ni interacciones en el momento de la consulta, orientado a desarrolladores que ya trabajan con el ecosistema Candle y necesitan pesos cuantizados listos para inferencia local en Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere Mixture of Tokens, sin confirmar) |
| Parametros totales | ~8B segun el nombre del modelo base (no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_1 (convertido sin perdida desde el tier MLX q4) y Q8_0 (cuantizado desde pesos bf16); normas y embeddings permanecen densos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGML por bloques (U8 `{base}.weight` con forma [out, in/32, block_bytes]), config.json con `quantization: {bits, storage: ggml}` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base SenseNova-U1-8B-MoT-Infographic-V3: no se detalla si emplea atencion estandar, atencion lineal, mezcla de expertos o mezcla de tokens, ni se documentan el numero de tokens de entrenamiento, la composicion del dataset o si hubo etapas de RLHF o DPO. El sufijo "MoT" en el nombre del modelo base sugiere un esquema de Mixture of Tokens, pero no hay confirmacion tecnica en la model card.

Lo que si documenta el repositorio es el proceso de conversion: los tiers cuantizados se generaron con la herramienta `candle_gen::ggml_tier` del proyecto SceneWorks/inference. El tier q4 es una conversion sin perdida desde el tier q4 en formato MLX del repositorio SceneWorks/sensenova-u1-8b-infographic-v3-fast-mlx (commit 660506e9); el tier q8 se obtiene cuantizando a Q8_0 los pesos bf16 de ese mismo repositorio MLX. Cada capa lineal cuantizada se almacena como un unico tensor U8 con forma [out, in/32, block_bytes], mientras que las capas de normalizacion y los embeddings se mantienen en precision densa.

## Capacidades

- Generacion de imagenes de tipo infografia: el modelo base esta especializado en la sintesis de infografias, segun indica su nombre.
- Generacion de texto y comprension multimodal: no confirmado en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think), vision o audio: no disponible.
- Inferencia nativa en Rust mediante Candle, con tiers cuantizados para Windows y Linux.

## Casos de uso

- Generacion automatizada de infografias en pipelines de contenido: el modelo puede producir visualizaciones informativas a partir de especificaciones textuales, integrado en un servicio Rust que use Candle como runtime de inferencia.
- Despliegue en entornos Windows y Linux sin dependencias de Python: al estar empaquetado para Candle, encaja en aplicaciones de escritorio o servidores donde no se quiere introducir un stack de PyTorch.
- Prototipado de herramientas de visualizacion de datos: util para equipos que generan informes o dashboards y necesitan una capa de generacion de infografias dentro de una aplicacion nativa.
- Investigacion en cuantizacion: los tiers Q4_1 y Q8_0 permiten comparar la calidad de salida entre precisiones y validar el impacto de la cuantizacion por bloques en un modelo de ~8B.
- Inferencia local con requisitos moderados de memoria: la variante q4 reduce el peso del modelo respecto a bf16, lo que facilita su ejecucion en estaciones de trabajo con GPU de gama alta para consumidor.
- Integracion en herramientas de autoría de contenido: editores o plataformas de publicacion que generen infografias bajo demanda dentro de una aplicacion de escritorio multiplataforma (Windows/Linux con Candle, macOS con los tiers MLX del mismo autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de ~8B en Q4_1 ocupa del orden de 5-6 GB de pesos y en Q8_0 del orden de 8-9 GB, a los que hay que sumar el coste de activaciones y del codificador o decodificador visual si el modelo es multimodal (no confirmado).
- GPU recomendadas: no disponible. Por tamano, una RTX 4090 (24 GB) o una A100/H100 cubririan con holgura cualquiera de los dos tiers; una GPU consumer de 8-12 GB podria alojar el tier q4.
- Cabe en GPU de consumidor: probablemente si en el tier q4 con GPUs de 8 GB o mas, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: Candle (libreria `candle`), con soporte de pesos GGML por bloques; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SceneWorks/sensenova-u1-8b-infographic-v3-fast-candle | ~8B (segun nombre) | no disponible | Apache 2.0 | safetensors + GGML | Conversion Candle para Windows/Linux |
| SceneWorks/sensenova-u1-8b-infographic-v3-fast-mlx | ~8B (segun nombre) | no disponible | no disponible | MLX | Version para macOS del mismo autor |
| sensenova/SenseNova-U1-8B-MoT-Infographic-V3 | ~8B (segun nombre) | no disponible | no disponible | no disponible | Modelo base original |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros nominales y formato de distribucion.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni limitaciones de idioma; se desconoce el comportamiento real del modelo en produccion.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar casos de uso con entradas largas.
- La licencia Apache 2.0 del repositorio cubre los artefactos de conversion, pero conviene verificar la licencia del modelo base SenseNova-U1-8B-MoT-Infographic-V3 antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 interacciones, y fue creado y actualizado en la misma fecha; no hay evidencia de validacion por parte de la comunidad.
- El tier q4 se describe como conversion sin perdida desde MLX q4, pero no se aportan metricas de degradacion de calidad respecto a bf16.
- El soporte se limita a Candle en Windows y Linux; en macOS el autor remite a los tiers MLX, por lo que no es un artefacto universal.
- No se documentan requisitos de hardware ni latencias, lo que complica la estimacion de costes de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/sensenova-u1-8b-infographic-v3-fast-candle
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1-8B-MoT-Infographic-V3
- Repositorio MLX de referencia: https://huggingface.co/SceneWorks/sensenova-u1-8b-infographic-v3-fast-mlx (commit 660506e94bf0b0898476949f9e661dc58611d70f)
- Proyecto de inferencia del autor: SceneWorks/inference (sin URL publica en la informacion disponible)
- Framework Candle: no disponible en la informacion proporcionada

# rnewquist/OmniCompress-Qwen4-35B-A3B-Duo

## Resumen

OmniCompress-Qwen4-35B-A3B-Duo es una distribucion comprimida para inferencia en dispositivo (on-device) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4. La publica el usuario rnewquist en Hugging Face y emplea la libreria MLX de Apple junto con la tecnica de compresion LittleBit-MLX (pipeline OmniCompress-T4-4G-Loop5) para reducir el peso a unos 4,14 GiB en disco.

El objetivo declarado es ejecutar un modelo MoE de gran tamano en hardware movil: concretamente en el iPhone Duo (Apple A20 Pro con 12 GB de RAM) dentro de la aplicacion Omni Chat Mini, asi como en Macs con Apple Silicon. El repositorio ocupa 4,5 GB y los metadatos del Hub indican 3.302.943.360 parametros en los pesos completos.

La relevancia de esta ficha reside en que demuestra una via practica de compresion extrema (1,5–2,0 bits por peso, trellis QTIP de 1024 estados, cuantizacion Hadamard de 3/4 bits y SVD espectral) para llevar modelos MoE al movil sin depender de la nube. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta y no incluye informacion detallada sobre entrenamiento, benchmarks ni idiomas, por lo que debe tratarse como una publicacion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`), comprimida con QTIP trellis + Hadamard + SVD espectral |
| Parametros totales | 3.302.943.360 en los metadatos del Hub (el nombre del modelo hace referencia a 35B-A3B; discrepancia no aclarada en la model card) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, dato no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en 1,5–2,0 bpw con QTIP trellis de 1024 estados; capas Hadamard de 3/4 bits; embeddings en 4 bits afines intercalados (`W|S|B`, 1.152 B/fila); tag `8-bit` sin detalle |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) + `embed_tokens_q4.bin` + `tiktoken.model` (BPE nativo con `special_tokens.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4-35B-A3B de arquitectura MoE, segun los tags `qwen4_moe` y `moe`. Sobre ese modelo, el autor aplica una compresion agresiva con LittleBit-MLX (pipeline OmniCompress-T4-4G-Loop5) que combina varias tecnicas en el fichero `model.safetensors` de 3,87 GiB: cuantizacion trellis QTIP de 1024 estados entre 1,5 y 2,0 bits por peso para los expertos, transformadas de Hadamard de 3/4 bits y una descomposicion SVD espectral.

Un detalle destacable es el sustituto PLE (probablemente embeddings posicionales o de token, segun la nomenclatura del autor) de rango 256 y 8,0 MiB que reemplaza tablas n-gram de 38,15 GiB en SSD. Ademas, los embeddings se almacenan en un fichero separado `mmap_embed_q4/embed_tokens_q4.bin` de 272,8 MiB con cuantizacion afine de 4 bits intercalada. El tokenizador es un `tiktoken.model` de 4,60 MiB con vocabulario BPE y `special_tokens.json`. El repositorio incluye `mobile_manifest.json` con checksums SHA-256 para descargas reanudables en segundo plano dentro de Omni Chat Mini.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el proceso de ajuste (RLHF, DPO) ni innovaciones del modelo original Qwen4-35B-A3B; la model card se centra exclusivamente en los detalles de compresion y empaquetado para iOS.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo de la familia Qwen4 (capacidades concretas del modelo base no documentadas en la model card).
- Ejecucion local en dispositivo con MLX/Metal sobre Apple Silicon y Apple A20 Pro.
- Carga perezosa de embeddings mediante mmap en un fichero cuantizado a 4 bits.
- Descarga reanudable en segundo plano verificada con SHA-256 via `mobile_manifest.json`.
- Tokenizacion BPE nativa con `tiktoken.model` y tokens especiales definidos en `special_tokens.json`.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en iPhone Duo: la compresion a 4,14 GiB permite cargar un MoE de gran tamano en 12 GB de RAM sin conexion, gestionando conversaciones locales con privacidad total al no requerir servidor.
- Prototipado en Mac con Apple Silicon: el formato MLX y safetensors se integra directamente en scripts Python con `mlx_lm`, util para evaluar calidad tras cuantizacion extrema antes de desplegar en movil.
- Investigacion en compresion de modelos: el pipeline LittleBit-MLX (QTIP trellis, Hadamard, SVD espectral, sustituto PLE) sirve como caso de estudio reproducible para tecnicas sub-2 bit por peso en MoE.
- Aplicaciones iOS con requisitos de privacidad estricta: al ejecutarse integramente en el dispositivo dentro de Omni Chat Mini, encaja en escenarios sanitarios o empresariales donde los datos no pueden salir del telefono.
- Distribucion controlada de pesos en redes lentas: el manifiesto SHA-256 y la descarga reanudable permiten entregar el paquete de 4,5 GB en entornos con conectividad intermitente.
- Banco de pruebas de tokenizacion BPE en movil: el `tiktoken.model` ligero (4,60 MiB) es util para validar pipelines de tokenizacion en iOS antes de integrar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 4,5 GB de repositorio, con `model.safetensors` de 3,87 GiB y `embed_tokens_q4.bin` de 272,8 MiB.
- Memoria: disenado para 12 GB de RAM del iPhone Duo (Apple A20 Pro); en Mac con Apple Silicon el requisito de memoria unificada estimada ronda los 6–8 GB contando overhead de runtime MLX.
- GPU recomendadas: Apple A20 Pro (objetivo movil), cualquier chip de la serie M de Apple para Mac; no se menciona soporte en CUDA.
- Cabe en GPU de consumo: si, en Apple Silicon con al menos 8 GB de memoria unificada; no aplica a GPUs NVIDIA por estar el formato en MLX.
- Opciones de despliegue: libreria MLX (tag `mlx`), con `mlx_lm` para pruebas en Mac; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato esta orientado a MLX/Metal.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniCompress-Qwen4-35B-A3B-Duo | 3,30B en metadatos (nominal 35B-A3B MoE) | No disponible | Sin benchmarks publicados | Apache-2.0 | HF, 0 descargas, formato MLX |
| Qwen4-35B-A3B original | ~35B totales, ~3B activos (segun nombre) | No disponible | No disponible en esta ficha | No disponible | Referencia base del modelo comprimido |
| Otros modelos MLX cuantizados 4-bit | Depende del modelo base | Depende del modelo base | No comparable (sin datos) | Variable | Comunidad MLX |

Los datos sobre alternativas concretas y sus metricas no estan disponibles en la informacion proporcionada; la comparativa solo puede hacerse por categoria (MoE comprimido para Apple Silicon y dispositivos iOS).

## Limitaciones y advertencias

- La compresion a 1,5–2,0 bits por peso con QTIP y Hadamard puede degradar la calidad respecto al modelo Qwen4-35B-A3B original; no hay evaluaciones publicadas que cuantifiquen la perdida.
- Existe una discrepancia entre el nombre "35B-A3B" y los metadatos del Hub (3.302.943.360 parametros), sin aclaracion en la model card; conviene verificar el modelo base de referencia.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo dia de su actualizacion; es una publicacion reciente y sin validacion comunitaria.
- No se documentan idiomas soportados; el multilingue se hereda presumiblemente del Qwen4 base, pero no esta verificado.
- Dependencia exclusiva de MLX/Metal: no hay pesos GGUF ni safetensors estandar para CUDA, lo que excluye su uso en GPUs NVIDIA sin reconversion.
- El sustituto PLE y el empaquetado propio (formatos `.bin` intercalados, manifiesto SHA-256) implican que la carga requiere el runtime de Omni Chat Mini o scripts MLX especificos; no es un modelo plug-and-play.
- Licencia Apache-2.0: permite uso comercial, pero el modelo subyacente Qwen4 podria tener condiciones adicionales no reflejadas en la model card.
- Riesgo de alucinacion similar al de cualquier modelo de lenguaje; al no haber benchmarks, no puede estimarse su fiabilidad.
- La ejecucion en iPhone depende de hardware muy especifico (Apple A20 Pro, 12 GB); el rendimiento en dispositivos con menos memoria no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Duo
- Manifiesto movil: https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Duo/resolve/main/mobile_manifest.json
- Peso principal: https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Duo/blob/main/model.safetensors
- Embeddings cuantizados: https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Duo/blob/main/mmap_embed_q4/embed_tokens_q4.bin
- Tokenizador: https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Duo/blob/main/tiktoken.model
- Repositorio MLX: https://github.com/ml-explore/mlx

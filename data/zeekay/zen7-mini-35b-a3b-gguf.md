# zeekay/zen7-mini-35b-a3b-GGUF

## Resumen

Zen 7 Mini 35B-A3B es un modelo de lenguaje de arquitectura MoE híbrida desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation, distribuido en formato GGUF con cuantización ternaria `PTQ1_0`. La ficha corresponde a la edición de investigación personal de Zach Kelling (`zeekay`), un fork derivado del repositorio canónico `zenlm/zen7-mini-35b-a3b-GGUF`. El modelo declara 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que permite ejecutar un MoE de gran tamaño en hardware de consumo mediante ejecución en streaming.

Su relevancia radica en la combinación de cuantización ternaria (`{-1, 0, +1}`, 1,75 bits por peso) con descarga de la tabla de embeddings por capa (PLE) a RAM del host: el autor indica perfiles de ejecución con menos de 8 GB y menos de 4 GB de VRAM en modo streaming, o unos 9,64 GiB en modo residente completo en GPU. El contexto máximo declarado en `config.json` es de 1.048.576 posiciones. La licencia es Apache 2.0 y el modelo soporta inglés, chino y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida, 40 capas, 256 expertos enrutados con 8 activos por token, `ple_layer_ids = [2]` |
| Parametros totales | 35B declarados por el autor (20.480.458.752 parametros en metadatos del Hub) |
| Parametros activos | 3B declarados por el autor |
| Longitud de contexto | 1.048.576 posiciones (segun `config.json`) |
| Tipos de cuantizacion | `PTQ1_0` ternaria (`{-1, 0, +1} * d`, 1,75 bits/peso) en 114 de 123 tensores de expertos enrutados (bloques 1-38); `Q4_K` (up/projection) y `Q6_K` (down projection) en bloques 0, 39 y 40; tabla PLE en `Q4_0` |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo `PTQ1_0` de 10.346.116.768 bytes y tabla PLE `Q4_0` de 11.520.260.992 bytes) mas `safetensors` con pesos de recurrencia (24.549.787 bytes) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE híbrida de 40 capas con 256 expertos enrutados y 8 activos por token. La distribucion GGUF separa el modelo de lenguaje de la tabla de embeddings por capa (PLE): el fichero principal `Zen7-Mini-35B-A3B-PTQ1_0.gguf` contiene el modelo con cuantizacion ternaria `PTQ1_0` en 114 de los 123 tensores de expertos enrutados de los bloques 1 a 38, mientras que los bloques 0, 39 y 40 conservan precision mixta `Q4_K` (up/projection) y `Q6_K` (down projection). La tabla PLE se entrega por separado en `Zen7-Mini-35B-A3B-PLE-Q4_0.gguf` (`ple.layers = [1]` en numeracion GGUF base cero) y se carga en RAM del host mediante `hanzo-engine`, lo que evita reservar VRAM para ella. Los tags del repositorio mencionan `qat` (quantization-aware training) y `ternary`, aunque la model card no detalla el procedimiento de entrenamiento.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. Tampoco se describen innovaciones de decodificacion o atencion mas alla de la ejecucion en streaming de MoE y la descarga de PLE. Los tags incluyen `mcp` y `local-ai`, sin documentacion adicional en la model card.

## Capacidades

- Generacion de texto y conversacion multi-turno (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y ejecucion en local sobre hardware de consumo gracias a los perfiles de streaming de menos de 8 GB y menos de 4 GB de VRAM.
- Capacidades multilingues con soporte declarado de ingles y chino, mas etiqueta `multilingual`.
- Contexto largo de hasta 1.048.576 posiciones segun la configuracion.
- Ejecucion de MoE en streaming mediante `hanzo-engine` con offloading de la tabla PLE a RAM del host.
- Los tags del repositorio mencionan `mcp`, lo que sugiere soporte o integracion con el protocolo Model Context Protocol, aunque la model card no detalla la implementacion.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: con un perfil de streaming de menos de 8 GB (o menos de 4 GB) de VRAM y la tabla PLE en RAM del host, el modelo puede servir inferencia local de un MoE de 35B sin requerir GPU de centro de datos.
- Asistentes conversacionales multi-turno en local: el contexto declarado de 1.048.576 posiciones permite mantener historiales extensos y conversaciones largas dentro de una ventana amplia en entornos con recursos limitados.
- Experimentacion en investigacion sobre cuantizacion ternaria: el formato `PTQ1_0` con precision mixta en los bloques extremos (0, 39 y 40) sirve como caso de estudio reproducible mediante los ficheros de verificacion `SHA256SUMS` y fijado por revision en el Hub.
- Procesamiento de documentos largos en ingles o chino: la ventana de 1M tokens es adecuada para tareas de resumen, extraccion o analisis sobre documentos extensos, con la advertencia de que no hay benchmarks publicados que validen el rendimiento a esa longitud.
- Integracion con agentes locales mediante MCP: el tag `mcp` apunta a escenarios de automatizacion en los que el modelo orquesta herramientas en local sin depender de APIs externas.
- Evaluacion comparativa de despliegue MoE en streaming: el par de ficheros (modelo ternario + PLE en `Q4_0`) permite medir el compromiso entre VRAM y calidad frente a cuantizaciones mas convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench) y a `zenlm.io/witness`, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada: menos de 8 GB y menos de 4 GB en perfiles de streaming con `hanzo-engine` y PLE en RAM del host; aproximadamente 9,64 GiB en modo residente completo en GPU (datos del autor).
- Ficheros: modelo `PTQ1_0` de 10.346.116.768 bytes; tabla PLE `Q4_0` de 11.520.260.992 bytes (destinada a RAM del host); pesos de recurrencia en `safetensors` de 24.549.787 bytes. Total del repositorio: 21.890.927.547 bytes en 3 ficheros.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el autor afirma que ejecuta en hardware de consumo con perfiles por debajo de 8 GB y 4 GB de VRAM; no especifica modelos concretos.
- Opciones de despliegue: `hanzo-engine serve` con `-m <modelo>.gguf --ple-table <PLE>.gguf --port 36904`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos que permitan una comparacion fiable.

## Limitaciones y advertencias

- Es un fork de investigacion personal de Zach Kelling con 0 descargas y 0 likes en el momento de la consulta; no es la distribucion canonica.
- No hay benchmarks publicados en el repositorio que respalden el rendimiento del modelo ni de la cuantizacion ternaria.
- La model card no documenta el entrenamiento (tokens, dataset, RLHF/DPO), por lo que no se puede evaluar el posible sesgo o el riesgo de alucinacion con datos.
- La ejecucion depende de `hanzo-engine` para el streaming de MoE y el offloading de la tabla PLE; no se describe compatibilidad con otros motores de inferencia GGUF.
- Los idiomas verificados son ingles y chino; el rendimiento en otros idiomas no esta respaldado por documentacion.
- La ventana de 1.048.576 posiciones esta declarada en `config.json` pero no hay evidencia publicada sobre la calidad a longitudes largas.
- La cuantizacion `PTQ1_0` a 1,75 bits por peso reduce precision respecto a cuantizaciones de 4 o 6 bits; los bloques 0, 39 y 40 se mantienen en `Q4_K`/`Q6_K` precisamente como salvaguarda.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones del fichero `NOTICE`.
- El repositorio tiene apenas 21 minutos entre creacion y actualizacion (2027-01-01T09:56:38Z a 10:17:04Z) y no se ha auditado su estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen7-mini-35b-a3b-GGUF
- Repositorio canonico: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- SHA256SUMS: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/SHA256SUMS
- LICENSE: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
- Sitio del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io

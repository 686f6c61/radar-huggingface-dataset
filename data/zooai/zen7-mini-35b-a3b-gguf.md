# zooai/zen7-mini-35b-a3b-GGUF

## Resumen

Zen 7 Mini 35B-A3B es una distribucion GGUF de cuantizacion ternaria (`PTQ1_0`, 1,75 bits por peso) de un modelo MoE hibrido de Zoo Labs Foundation y Hanzo AI. El modelo declara 35.000 millones de parametros totales con 3.000 millones activos por token, 40 capas y 256 expertos enrutados con 8 activos por token. Esta edicion "Zoo Edition" es un finetune de `zenlm/zen7-mini-35b-a3b-GGUF` orientado a investigacion abierta (DeAI y DeSci) y evolucion federada en zoo.network.

El punto diferencial es la eficiencia extrema en memoria: la cuantizacion ternaria reduce el fichero del modelo a 10,35 GB, y la tabla de embeddings por capa (PLE) se descarga a RAM del host como un fichero independiente en `Q4_0` de 11,52 GB, de modo que la PLE ocupa 0 GiB de VRAM. Con el motor `hanzo-engine`, el autor declara perfiles de ejecucion con menos de 8 GB y menos de 4 GB de VRAM en modo streaming, y unos 9,64 GiB en modo residente completo en GPU.

Es relevante para desarrolladores que quieran desplegar un MoE de gran tamano en hardware de consumo o en estaciones de trabajo con VRAM limitada, sacrificando precision numerica en los pesos de los expertos para ganar accesibilidad. La licencia Apache 2.0 y la disponibilidad de pesos GGUF verificados con SHA256 facilitan su integracion en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido con recurrencia (40 capas, 256 expertos enrutados, 8 activos por token, PLE en capa 2, 1.048.576 posiciones maximas en `config.json`) |
| Parametros totales | 35.000 millones declarados por el autor (20.480.458.752 contabilizados en metadatos del Hub) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.048.576 posiciones segun `config.json` |
| Tipos de cuantizacion | `PTQ1_0` ternario `{-1, 0, +1} * d` en 114 de 123 tensores de expertos enrutados (bloques 1-38); bloques 0, 39 y 40 en `Q4_K` (up/projection) y `Q6_K` (down projection); PLE en `Q4_0` |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres ficheros: modelo, tabla PLE y `extras/zen7_loop_weights.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un MoE hibrido con 40 capas y 256 expertos enrutados, de los cuales 8 se activan por token. La model card menciona `ple_layer_ids = [2]` para la capa de embedding por capa (Per-Layer Embedding), que se sirve como tabla separada en memoria del host. El contexto maximo declarado en `config.json` es de 1.048.576 posiciones. La cuantizacion `PTQ1_0` (ternaria, 1,75 bits por peso) se aplica a 114 de los 123 tensores de expertos enrutados en los bloques 1 a 38; las capas de proyeccion de los bloques 0, 39 y 40 conservan `Q4_K` y `Q6_K` para preservar calidad en los extremos de la red. El fichero de pesos del modelo ocupa 10.346.116.768 bytes.

Los tags del repositorio apuntan a QAT (quantization-aware training) y a un pipeline de cuantizacion post-entrenamiento `PTQ1_0`, aunque la model card no detalla volumen de tokens, composicion del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles. Existe un fichero adicional `extras/zen7_loop_weights.safetensors` de 24.549.787 bytes con "companion recurrence weights", lo que sugiere un componente recurrente o de bucle auxiliar cuyos detalles tecnicos no se describen en la informacion disponible. El autor refiere diagnosticos con algebra de Clifford y Cayley-Dickson ("Satori Witness Explorer") y pruebas formales en proofs.hanzo.ai, sin especificar si esas tecnicas participan en el entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`).
- Razonamiento y generacion de codigo: capacidades no verificadas con benchmarks publicados en la informacion disponible.
- Soporte de MCP (Model Context Protocol) segun los tags del repositorio; no se detalla el esquema de tool calling ni de function calling.
- Ejecucion de agentes: tags indican `local-ai` y `mcp`, pero la model card no documenta multi-step reasoning de forma explicita.
- Capacidad multilingue limitada a ingles y chino como idiomas declarados, mas tag generico `multilingual`.
- Modo ternario con PLE en RAM del host: permite ejecutar el modelo con muy poca VRAM, lo que habilita casos de uso en maquinas sin GPU dedicada de gran memoria.
- Contexto nominal de hasta 1.048.576 posiciones; la model card no detalla tecnicas de extension de contexto (RoPE scaling, YaRN, etc.).

## Casos de uso

- Despliegue local en portatiles o estaciones con 8 GB de VRAM: el perfil streaming con PLE en RAM del host permite servir el modelo en GPUs de consumo (por ejemplo, RTX 3060 8 GB) con una latencia superior al modo residente pero sin requerir hardware de datacenter.
- Asistentes de codigo offline en equipos de desarrollo: el formato GGUF y la cuantizacion `PTQ1_0` se integran en `hanzo-engine` o herramientas compatibles con GGUF, permitiendo autocompletado y generacion de codigo sin salida a internet.
- Investigacion academica y DeSci: la licencia Apache 2.0 y la distribucion Zoo Labs Foundation estan orientadas explicitamente a investigacion colectiva y federada, lo que la hace apta para experimentos reproducibles con pesos verificados por SHA256.
- Evaluacion comparativa de cuantizaciones ternarias: el par `PTQ1_0` + PLE `Q4_0` permite estudiar la degradacion de calidad frente a cuantizaciones de mayor bit-depth sobre el mismo modelo base (`zenlm/zen7-mini-35b-a3b-GGUF`).
- Servicios con contexto muy largo en entornos con memoria limitada: con 1.048.576 posiciones declaradas en `config.json`, es candidato para tareas de resumen o retrieval sobre documentos extensos, siempre que la ventana efectiva se valide experimentalmente.
- Prototipos de agentes basados en MCP: los tags `mcp` y `local-ai` sugieren el uso en orquestadores locales de herramientas; sirve para validar flujos de function calling en local antes de escalar a modelos mayores.
- Docencia y formacion: el bajo requisito de VRAM y la posibilidad de inspeccionar la cuantizacion ternaria permiten usarlo como ejemplo practico de MoE hibrido y QAT en cursos tecnicos.

## Benchmarks y rendimiento

La model card enlaza recursos de evaluacion (zenlm.io/benchmarks con "HIP-0311 SEI v1.0" y "RSI Bench") pero no incluye resultados numericos en la informacion disponible. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,64 GiB en modo residente completo en GPU segun el autor; perfiles de streaming con menos de 8 GB y menos de 4 GB de VRAM.
- RAM del host: el fichero PLE `Q4_0` ocupa 11,52 GB y, segun la model card, se descarga a la RAM del host (0 GiB de VRAM para PLE), por lo que se recomiendan al menos 16 GB de RAM del sistema.
- Almacenamiento: 21,9 GB para el repo completo (modelo 10,35 GB + PLE 11,52 GB + pesos de recurrencia 24,5 MB).
- GPU recomendadas: no disponibles; el autor declara compatibilidad con hardware de consumo de menos de 8 GB y menos de 4 GB de VRAM, pero no lista modelos concretos (A100, H100, RTX 4090, etc.).
- Si cabe en GPU de consumo: si, segun la model card, en perfiles streaming con menos de 8 GB y menos de 4 GB de VRAM; no se especifican GPUs concretas.
- Opciones de despliegue: `hanzo-engine serve` con flags `--ple-table` y `--port`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Mini 35B-A3B (esta ficha, Zoo Edition) | 35B totales / 3B activos (autor) | 1.048.576 declarado | PTQ1_0 ternario + PLE Q4_0 | Apache 2.0 | gguf en Hugging Face |
| zenlm/zen7-mini-35b-a3b-GGUF (modelo base) | no disponible en la informacion proporcionada | no disponible | GGUF | no disponible | Hugging Face |
| Otros MoE de ~30B-40B cuantizados en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye detalles de modelos comparables de la misma categoria (por ejemplo, MoE ternarios o cuantizados de ~35B) ni sus benchmarks, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- La cuantizacion ternaria `PTQ1_0` (1,75 bits por peso) implica una perdida de precision significativa frente a cuantizaciones de mayor bit-depth; el impacto real en calidad no esta cuantificado en la informacion disponible.
- No se han publicado resultados de benchmarks en la informacion disponible; no es posible contrastar el rendimiento con modelos comparables sin ejecutar evaluaciones propias.
- El contexto nominal de 1.048.576 posiciones esta declarado en `config.json`, pero no se documentan tecnicas de extension ni pruebas de degradacion con contextos muy largos.
- Solo se declaran ingles y chino como idiomas; el tag `multilingual` no viene acompanado de lista de idiomas adicionales, por lo que el rendimiento en castellano u otros idiomas es incierto.
- El fichero PLE debe cargarse como tabla separada en RAM del host con `--ple-table`; omitirlo o usar una combinacion incorrecta de ficheros podria degradar o impedir la ejecucion.
- La inferencia requiere `hanzo-engine` segun la model card; la compatibilidad con otros motores GGUF (llama.cpp, Ollama) no esta documentada.
- Riesgo de alucinacion: no cuantificado en la model card; los modelos MoE cuantizados a baja precision son propensos a fabricar hechos si se usan sin verificacion, especialmente en dominios tecnicos.
- Sesgos: no documentados por el autor; la distribucion solo en ingles y chino y el entrenamiento no descrito impiden evaluar sesgos demograficos o culturales.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el fichero NOTICE incluye atribuciones de terceros que deben conservarse.
- Los ficheros deben verificarse con SHA256 (`SHA256SUMS` en el repo base) y fijar la revision con `--revision <sha>` para produccion, dado que el repo puede actualizarse.

## Enlaces

- Repositorio Hugging Face (esta distribucion): https://huggingface.co/zooai/zen7-mini-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- SHA256SUMS del modelo base: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer (diagnosticos): https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigacion federada: https://zoo.network

# zooai/zen7-35b-a3b-nvfp4

## Resumen

Zen 7 Base 35B-A3B NVFP4 es una distribucion cuantizada en FP4 (NVFP4) del modelo MoE Zen 7, con 35.000 millones de parametros totales y 3.000 millones activos por token. La publica el usuario `zooai` como edicion Zoo Labs Foundation, derivada a su vez del checkpoint canonico `zenlm/zen7-35b-a3b-nvfp4`, que a su vez parte de `zenlm/zen7-35b-a3b`. La autoria original corresponde a Hanzo AI, Inc. (San Francisco) y a Zoo Labs Foundation (501(c)(3)).

El modelo emplea una arquitectura MoE hibrida de 40 capas con 256 expertos enrutados (8 activos por token) y una ventana maxima de 1.048.576 posiciones. Se distribuye en formato NVFP4 (NVIDIA FP4) para servir en GPU Blackwell y Hopper, con pesos en safetensors divididos en 7 shards de 46.877.917.132 bytes, mas un fichero auxiliar de pesos de recurrencia.

Su relevancia actual es doble: por un lado, ofrece una ruta de despliegue nativa en FP4 para hardware NVIDIA de ultima generacion, con soporte directo en vLLM y en el motor propietario Hanzo Engine; por otro, publica una evaluacion cientifica propia (SEI v1.0, track `weight_only`) con 179 items en 25 familias y una puntuacion global de 69,75 sobre 100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parametros totales | 35B (denominacion 35B-A3B; recuento no verificado) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 posiciones maximas en `config.json` |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA), con ModelOpt; repo etiquetado como 8-bit |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (124.267 tensores en 7 shards, 46.877.917.132 bytes) + `extras/zen7_loop_weights.safetensors` (24.549.824 bytes) |

## Arquitectura y entrenamiento

Zen 7 Base 35B-A3B es un transformer MoE hibrido: 40 capas con 256 expertos enrutados y 8 activos por token, lo que da una ratio de activacion de aproximadamente 3B parametros sobre 35B totales. El `config.json` declara 1.048.576 posiciones maximas de contexto y un `ple_layer_ids = [2]`, ademas de un bloque de pesos companeros de recurrencia (`extras/zen7_loop_weights.safetensors`) que sugiere mecanismos de repeticion de capas o estado recurrente. La model card tambien menciona modulos HMEM, PLE y TTT que se desactivan en la evaluacion `weight_only`.

La edicion distribuida por `zooai` es una cuantizacion NVFP4 del checkpoint NVFP4 canonico de `zenlm`, obtenida con NVIDIA ModelOpt (tag `modelopt`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o aprendizaje por refuerzo. Tampoco se especifican detalles de la decodificacion o de tecnicas de aceleracion mas alla de la cuantizacion FP4.

## Capacidades

- Generacion de texto y conversacion multi-turno (`text-generation`, `conversational`).
- Razonamiento cientifico y tecnico: evaluado en ingenieria, matematicas, ciencia numerica, ciencia fisica y sistemas software (SEI v1.0).
- Programacion agente (`agentic-coding`) y soporte declarado de MCP (Model Context Protocol), segun las etiquetas del repositorio.
- Capacidad multimodal por etiqueta de pipeline `image-text-to-text`, aunque no se aporta informacion sobre el codificador visual ni sobre resolucion de imagen.
- Multilingue, con enfasis declarado en ingles y chino.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue via transformers, vLLM y Hanzo Engine.

## Casos de uso

- **Analisis cientifico asistido**: el modelo obtiene 69,75/100 en SEI v1.0 (weight-only) con 17,50/20 en diseno de ingenieria y 13,56/20 en ciencias fisicas. Puede usarse como asistente de derivaciones y comprobaciones en notas tecnicas, con verificacion humana en los dominios mas debiles (matematicas: 11,56/20).
- **Programacion agente en entornos MCP**: las etiquetas `agentic-coding` y `mcp` indican soporte para flujos de agente con herramientas. Es adecuado para orquestar tareas de edicion de codigo en un bucle multi-paso donde el modelo llama a herramientas externas.
- **Servicio de chat de contexto largo**: con 1.048.576 posiciones maximas, permite resumir o consultar repositorios completos y bases documentales extensas sin trocear en exceso. En la practica el coste de atencion crece con la secuencia y conviene validar el rendimiento efectivo a longitudes extremas.
- **Generacion de codigo en pipelines de CI/CD**: integrable via `vllm serve` y API compatible con endpoints; util para revisiones automaticas, generacion de tests y explicacion de diffs en repositorios grandes.
- **Atencion al cliente bilingue en/es-en-chino**: la model card declara `en`, `zh` y `multilingual`. Adecuado para buzon de soporte en ingles y chino; conviene evaluar la calidad real en castellano antes de produccion, ya que no se declara soporte explicito.
- **Asistente de ingenieria y prototipado**: con 3B activos por token, el coste por peticion es bajo frente a un modelo denso de 35B, lo que permite desplegar variantes de consulta (Q&A de documentacion, generacion de especificaciones) con presupuesto de GPU ajustado.
- **Investigacion federada en zoo.network**: la edicion de Zoo Labs Foundation esta pensada para evolucion federada y estudios abiertos sobre el modelo, con verificacion criptografica de pesos via SHA256SUMS.

## Benchmarks y rendimiento

Datos publicados en la model card: evaluacion SEI v1.0, track `weight_only` (HMEM=OFF, PLE=OFF, TTT=OFF, sin herramientas externas, primera respuesta sin asistencia), 179 items en 25 familias, puntuacion global 69,75/100.

| Dominio | Items | Puntos |
| --- | ---: | ---: |
| Engineering Design | 40 | 17,50 / 20 |
| Mathematics | 35 | 11,56 / 20 |
| Numerical Science | 46 | 12,97 / 20 |
| Physical Science | 34 | 13,56 / 20 |
| Software Systems | 24 | 14,17 / 20 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible. El autor enlaza a `zenlm.io/benchmarks` para HIP-0311 SEI v1.0 y RSI Bench, pero esos datos no figuran en el repositorio analizado.

## Requisitos de hardware

- **Peso en disco**: el repositorio ocupa 46,9 GB (46.877.917.132 bytes de tensores en 7 shards mas 24.549.824 bytes de pesos de recurrencia). La cuantizacion NVFP4 reduce el peso respecto a BF16 (~70 GB), pero el repositorio es grande y requiere espacio en disco y en VRAM equivalente o superior al checkpoint en FP4.
- **VRAM estimada**: no disponible de forma verificada. Por el tamano del checkpoint, un despliegue completo en NVFP4 necesita del orden de 47 GB de VRAM solo para pesos, mas cache KV. La cuantizacion puede requerir calibracion adicional en ModelOpt en tiempo de carga, lo que aumenta el consumo transitorio.
- **GPU recomendadas**: tarjetas Blackwell con soporte nativo FP4 (serie B100/B200 y RTX 50) y Hopper (H100/H200), segun las etiquetas `blackwell` y `hopper`. Ampere o Ada no tienen aceleracion FP4 nativa y caeran a rutas de emulacion.
- **Cabe en consumer GPU**: no de forma verifiable con los datos disponibles. Un unico consumo de ~47 GB de pesos excede cualquier GPU consumer actual; en RTX 5090 (32 GB) no cabe sin descarga a CPU o sin versiones adicionales (la familia publica una variante `zen7-35b-a3b-mlx-4bit` orientada a Apple Silicon).
- **Opciones de despliegue**: `vllm serve zooai/zen7-35b-a3b-nvfp4 --trust-remote-code`, `hanzo-engine serve -m zooai/zen7-35b-a3b-nvfp4 --port 36900`, y carga directa con `transformers`. No se menciona soporte GGUF para esta edicion NVFP4 (existe una rama `zen7-mini-35b-a3b-GGUF` en ZenLM). No hay datos de latencia ni throughput publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zooai/zen7-35b-a3b-nvfp4 | 35B totales / 3B activos | 1.048.576 maximas | Apache-2.0 | Hugging Face, vLLM, Hanzo Engine | Foco FP4; benchmark SEI v1.0 69,75/100 |
| zenlm/zen7-35b-a3b-nvfp4 | 35B / 3B activos | 1.048.576 maximas | Apache-2.0 | Hugging Face | Checkpoint canonico del que deriva esta edicion |
| zenlm/zen7-coder-35b-a3b-nvfp4 | 35B / 3B activos (no verificado) | no disponible | no disponible en la informacion disponible | Hugging Face | Especializacion para programacion |
| zenlm/zen7-35b-a3b-mlx-4bit | 35B / 3B activos (no verificado) | no disponible | no disponible en la informacion disponible | Hugging Face | Variante para Apple Silicon |

No se han facilitado resultados comparativos frente a modelos equivalentes de otros laboratorios (por ejemplo, MoEs de ~30B con FP4), de modo que la comparativa se limita a la familia Zen 7.

## Limitaciones y advertencias

- **Sesgos**: no se documentan en la model card. Al soportar solo en y zh en la configuracion declarada, esperar sesgos linguisticos y culturales hacia esos idiomas.
- **Alucinacion**: el modelo no tiene herramientas externas activas en `weight_only` y las puntuaciones de matematicas (11,56/20) y ciencia numerica (12,97/20) sugieren riesgo apreciable de errores en calculos y derivaciones sin verificacion. Conviene usar verificacion humana o herramientas de calculo en produccion.
- **Contexto e idioma**: la ventana de 1.048.576 posiciones es el maximo declarado en `config.json`, pero no hay medicion publica del rendimiento efectivo a longitudes extremas. El castellano no aparece en las etiquetas de idioma; la calidad real en espanol no esta verificada.
- **Licencia**: Apache-2.0 permite uso comercial con atribucion y NOTICE. Revisar `NOTICE` para atribuciones de terceros.
- **Formato NVFP4**: no es portable a GPU sin soporte FP4 nativo; en hardware Ampere/Ada habra caida a emulacion y rendimiento degradado. No existe version GGUF de esta edicion concreta.
- **`trust_remote_code`**: el quickstart de vLLM exige `--trust-remote-code`, por lo que hay que auditar el contenido del repositorio antes de cargarlo en entornos con acceso a red o tokens.
- **Verificacion de integridad**: los pesos suman 46.902.466.956 bytes en 8 ficheros; el autor publica `SHA256SUMS`. En produccion conviene fijar `--revision <full-commit-sha>` y validar digests.
- **Modelo muy reciente y sin adopcion**: el repo registra 0 descargas y 0 likes en el momento de la consulta, y su publicacion es del 2027-01-01. La evidencia de calidad externa es practicamente nula.
- **Denominaciones ambiguas**: el repo se etiqueta como `8-bit` a la vez que `nvfp4`/`fp4`, y se declara `image-text-to-text` sin documentar el codificador visual; conviene validar la modalidad realmente soportada antes de integrarla.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen7-35b-a3b-nvfp4
- Modelo base canonico: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Zen 7 Base: https://huggingface.co/zenlm/zen7-35b-a3b
- Edicion coder: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Edicion cyber: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Edicion MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Edicion GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/NOTICE
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/LICENSE
- Benchmarks: https://zenlm.io/benchmarks
- Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network

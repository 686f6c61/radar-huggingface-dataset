# nh567/Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4

## Resumen

Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4 es un checkpoint de cuantizacion publicado por el usuario nh567 que actua como delta overlay sobre el modelo base Intel/Qwen3.8-Flash-Next-W4A16-AutoRound. El modelo subyacente pertenece a la familia Qwen3.8-Flash-Next, orientada a tareas multimodales de imagen-texto a texto, y este checkpoint aplica cuantizacion hibrida para reducir el consumo de VRAM sin degradar la precision de razonamiento.

La propuesta tecnica es un empaquetado de cuantizacion en dos niveles: los expertos de draft MTP-3 pasan a 4 bits W4A16 con group_size 128, mientras que las matrices de atencion hibrida (GatedDeltaNet y QSA) se cuantizan a 8 bits W8A16 mediante GPTQ con escalas calibradas. El resultado son unos 67,80 GiB de VRAM cargada en una unica GPU de 80 GB, con capacidad para 135.971 tokens de KV en GPU y sin offload de expertos por PCIe.

Su relevancia actual reside en que permite servir un modelo multimodal con ventana de 128K en hardware de gama alta pero de una sola tarjeta, combinando decodificacion especulativa MTP-3 con cuantizacion calibrada. La evaluacion emparejada publicada muestra una precision global practicamente identica al checkpoint base (86,94 % frente a 86,90 % en 8 benchmarks oficiales), lo que convierte esta variante en una alternativa de despliegue mas que en un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con GatedDeltaNet (SSM) y QSA (sparse attention), mas expertos MTP-3 para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (ventana de servicio documentada con 0 truncamientos) |
| Tipos de cuantizacion | W4A16 (grupo 128, simetrico, 25 puntos [-8, +7]) en expertos MTP-3; W8A16 GPTQ simetrico con escalas calibradas (grupo 128) en atencion hibrida; modulos restantes en 16/32 bits |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo base combina capas de GatedDeltaNet, un mecanismo de tipo SSM con compuertas de recurrencia, con bloques QSA de atencion dispersa. Sobre esa columna vertebral se anaden 512 expertos enrutados MTP-3 destinados a decodificacion especulativa, lo que permite generar varios tokens por paso de verificacion. Los modulos de vision (`visual.*`) y el `embed_tokens`/`lm_head` permanecen en 16/32 bits, igual que los parametros de compuerta de recurrencia (`in_proj_a/b`, `A_log`, `dt_bias`, `conv1d`), el indexador disperso de QSA, el `shared_expert` y las conexiones `hyper_connection*`.

El proceso de cuantizacion es un delta overlay: no se redistribuyen los shards sin cambios del upstream (00016 con la tabla de embeddings N-gram y 00017 con `embed_tokens`, `lm_head` y `visual.*`), sino que se sustituyen unicamente los tensores cuantizados. Los expertos MTP-3 se comprimen de 4,86 a 1,39 GiB (ahorro de 3,47 GiB) con una SNR de pesos de 19,23 dB y una tasa de aceptacion de codigo del 54,0 %. Las 108 matrices de GatedDeltaNet y las 48 de QSA se reducen de 4,98 a 2,55 GiB (ahorro de 2,43 GiB) con una SNR media de salida de capa de 50,42 dB, calibradas sobre 256 muestras multimodales publicas deduplicadas del split `train`.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento de nivel alto con `reasoning_effort="xhigh"` y nivel medio con `medium`.
- Generacion y comprension de codigo, con resultados competitivos en LiveCodeBench v6.
- Matematicas de competicion: AIME 2025 y AIME 2026 con precision cercana al 100 % en el checkpoint.
- Tool calling y function calling, evaluado con BFCL v4 Live.
- Seguimiento de instrucciones estricto y laxo, evaluado con IFBench e IFEval.
- Razonamiento de contexto largo hasta 128K, evaluado con RULER en 32K, 64K y 112K y con LongBench-v2.
- Capacidad de video: evaluacion de temporalidad sobre clips MP4.
- Decodificacion especulativa nativa mediante cabezas MTP-3 cuantizadas a 4 bits.
- Soporte de etiquetas think para modos de razonamiento extendido.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto en conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite adjuntar capturas, facturas o documentacion extensa sin truncar el historial.
- Analisis de documentos tecnicos con imagenes: para revisiones de planos, diagramas o tablas escaneadas, el modelo combina comprension visual con razonamiento de contexto largo, evaluado en RealWorldQA con un 86,67 %.
- Generacion de codigo asistida en produccion: con tool calling y un 89,71 % en LiveCodeBench v6, puede integrarse en pipelines de revision o generacion de parches donde el modelo invoque herramientas externas.
- Agentes con razonamiento multi-paso: la combinacion de BFCL v4 Live, modo `xhigh` y decodificacion especulativa MTP-3 permite orquestar cadenas de llamadas a herramientas con menor latencia por token generado.
- Resolucion de problemas matematicos y cientificos: con un 91,92 % en GPQA Diamond y resultados casi perfectos en AIME, es adecuado para tutoria o generacion de soluciones verificables en entornos educativos y de investigacion.
- Analisis de video corto: la evaluacion de temporalidad MP4 muestra que puede responder preguntas sobre secuencias de video, util en moderacion de contenido o resumen de clips.
- Servicio en una unica GPU de 80 GB: al caber en 67,80 GiB con 135.971 tokens de KV en GPU y sin offload de expertos por PCIe, es viable para despliegues on-premise con una A100 80GB.

## Benchmarks y rendimiento

Evaluacion emparejada a 128K de contexto, 0 truncamientos, `reasoning_effort="xhigh"` salvo indicacion. La columna "Este checkpoint" corresponde a la variante cuantizada con MTP-3.

| Benchmark (N) | Esfuerzo | Qwen3.8-Flash-Next BF16 oficial | Intel W4A16 (128K) | Este checkpoint (128K + MTP-3) | McNemar p |
|---|---|---:|---:|---:|---:|
| IFBench (300, strict / loose) | xhigh | 81,3 % | 74,33 % / 81,33 % | 74,00 % / 81,33 % | 1,0000 |
| GPQA Diamond (198) | xhigh | 91,7 % | 91,41 % | 91,92 % | 1,0000 |
| LiveCodeBench v6 (175) | xhigh | 91,9 % | 88,57 % | 89,71 % | 0,7266 |
| RealWorldQA (765) | xhigh | 88,5 % | 86,41 % | 86,67 % | 0,8877 |
| MathVision testmini (304, sin interprete de codigo) | xhigh | 90,6 % | 86,84 % | 85,86 % | 0,7011 |
| AIME 2025 / AIME 2026 (30 cada uno) | xhigh | no disponible | 100,00 % / 100,00 % | 100,00 % / 96,67 % | 1,0000 |
| IFEval (541, strict / loose) | xhigh | no disponible | 90,94 % / 94,09 % | 91,13 % / 93,35 % | 1,0000 |
| BFCL v4 Live (76) | xhigh | no disponible | 76,32 % | 72,37 % | 0,6291 |
| LongBench-v2 (30, subset short) | xhigh | no disponible | 53,33 % | 66,67 % | 0,2188 |
| RULER (32K / 64K / 112K, 36) | xhigh | no disponible | 88,89 % | 91,67 % | 1,0000 |
| Video MP4 Temporal (4) | xhigh | no disponible | 75,00 % | 75,00 % | 1,0000 |
| Suite de 5 benchmarks en `medium` (236) | medium | no disponible | 86,44 % | 86,86 % | 1,0000 |

Agregados publicados: 8 benchmarks oficiales completos (2.343 items) con 2.037/2.343 (86,94 %) frente a 2.036/2.343 (86,90 %) del base, diferencia de +0,04 pp con IC 95 % emparejado de Wald [-1,03, +1,12] pp. Todas las evaluaciones emparejadas (2.725 items) dan 2.353/2.725 (86,35 %) frente a 2.349/2.725 (86,20 %), +0,15 pp con IC 95 % [-0,91, +1,20] pp.

Evaluacion teacher-forced de log-probabilidades a 80K (191.902 tokens): perplejidad 3,51496 en el base frente a 3,51009 en este checkpoint (-0,14 %); en el rango 48K-80K+ la perplejidad pasa de 4,16050 a 4,16159. La coincidencia top-1 de token es del 96,31 % (184.826/191.902).

## Requisitos de hardware

- VRAM cargada: 67,80 GiB, de los cuales 7,10 GiB corresponden a 135.971 tokens de KV en GPU y 0 GiB a offload de expertos por PCIe.
- Memoria host: al menos 262 GiB de RAM activa con 95,37 GiB de offload de la tabla N-gram en CPU y `--kv-offloading-size 128`; se recomiendan 320-384 GiB, o reducir `--kv-offloading-size` proporcionalmente.
- GPU objetivo documentada: una unica NVIDIA A100 80GB PCIe, con binding local de memoria NUMA.
- No cabe en GPUs de consumo: el requisito de 67,80 GiB de VRAM y mas de 262 GiB de RAM descarta tarjetas como RTX 4090 (24 GB) o RTX 5090.
- Opciones de despliegue: vLLM v0.35.0 con Marlin para los pesos cuantizados y `--mamba-ssm-cache-dtype float32`. El checkpoint esta publicado con `library_name: vllm`, por lo que el soporte se centra en ese motor.
- Throughput: el benchmark `vllm bench serve` con `len8k`, concurrencia 8 y `reasoning_effort="xhigh"` alcanza 150,8 en el checkpoint base; el dato de esta variante queda truncado en la informacion disponible.
- Requiere el modelo base Intel/Qwen3.8-Flash-Next-W4A16-AutoRound en la revision 4c67bf686b7f7fd386bae6b07ab59e8ff1d5b897; no es un checkpoint autonomo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (BF16 oficial) | no disponible | 128K | GPQA Diamond 91,7 %; LiveCodeBench v6 91,9 %; RealWorldQA 88,5 % | qwen-community-1.0 | Hugging Face (Qwen/Qwen3.8-Flash-Next) |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | no disponible | 128K | 86,90 % en 8 benchmarks oficiales (2.036/2.343) | qwen-community-1.0 | Hugging Face (modelo base) |
| Este checkpoint (nh567) | no disponible | 128K | 86,94 % en 8 benchmarks oficiales (2.037/2.343) | qwen-community-1.0 | Hugging Face y ModelScope |

Frente al BF16 oficial, ambas variantes cuantizadas a 4 bits pierden entre 4 y 5 puntos en GPQA Diamond y LiveCodeBench v6, pero conservan el comportamiento global. Frente al checkpoint de Intel, la diferencia es estadisticamente indistinguible (p = 1,0000 en el agregado de 8 benchmarks), con mejoras puntuales en LongBench-v2 (66,67 % frente a 53,33 %) y RULER (91,67 % frente a 88,89 %). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar el checkpoint base Intel/Qwen3.8-Flash-Next-W4A16-AutoRound en una revision concreta y reutiliza sus shards 00016 y 00017, ademas del tokenizer. El shard 00002 no existe en el upstream.
- Requisitos de memoria muy altos en host (262 GiB minimo, 320-384 GiB recomendados), lo que restringe su despliegue a servidores de gama alta.
- Dependencia estricta de vLLM v0.35.0 y de Marlin; no hay soporte documentado para llama.cpp, Ollama o TGI.
- La cuantizacion introduce perdidas medibles: MathVision cae de 86,84 % a 85,86 %, BFCL v4 Live de 76,32 % a 72,37 % y AIME 2026 de 100 % a 96,67 % respecto al checkpoint de Intel. Aunque las diferencias no son significativas con McNemar, la direccion de la degradacion es consistente en tareas de tool calling.
- La perplejidad en el rango 48K-80K+ empeora ligeramente (4,16050 a 4,16159), lo que sugiere un efecto leve en contextos muy largos.
- Licencia `qwen-community-1.0` con etiqueta `license: other`: es necesario revisar los terminos del enlace de licencia antes de cualquier uso comercial.
- Los idiomas soportados no estan documentados en la informacion disponible.
- El checkpoint tiene 0 descargas y 0 likes, sin validacion independiente por parte de la comunidad.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos para esta variante cuantizada; los riesgos son los heredados del modelo base.
- El repositorio ocupa 71,2 GB, lo que implica un coste de almacenamiento y transferencia considerable.

## Enlaces

- Hugging Face: https://huggingface.co/nh567/Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4
- Modelo base en Hugging Face: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio de codigo y benchmarks: https://github.com/walle2077/qwen38-flash-quant
- Mirror en ModelScope: https://modelscope.cn/models/QoHpKY/Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4
- README en chino: README_zh.md dentro del repositorio del modelo

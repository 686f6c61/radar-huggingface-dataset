# ridloabelian/nusavoice-whisper-small-onnx

## Resumen

NusaVoice v1.0 es un modelo de reconocimiento automático del habla (ASR) para indonesio y para habla con cambio de código indonesio-inglés (el registro informal conocido como *Jaksel tech*), publicado por Ridlo Abelian bajo el identificador `ridloabelian/nusavoice-whisper-small-onnx`. Deriva de `openai/whisper-small` mediante ajuste fino y se distribuye como grafos ONNX con cuantización MatMul-QUInt8 de tipo autónomo, pensados para inferencia íntegra en navegador vía WebAssembly y en CPU con NumPy puro, sin depender de PyTorch, torchaudio, librosa ni scipy.

El modelo no se limita a transcribir: incorpora normalización inversa de texto (ITN) para entidades financieras y fiscales, de modo que las cifras, importes e identificadores dictados en voz se emiten ya en formato escrito. Sobre un conjunto de evaluación de 560 clips no vistos (360 de dominio propio y 200 de FLEURS `id_id`), el autor declara un WER normalizado global del 17,41 % frente al 53,98 % del modelo base, y una recuperación de entidades ITN del 91,65 % frente al 7,54 %.

Su relevancia radica en el empaquetado: el repositorio ocupa 0,4 GB y contiene un encoder cuantizado de 93,5 MB y un decoder cuantizado de 300,23 MB sin ficheros `.data` externos, lo que lo hace desplegable en entornos sin GPU y sin stack de Python científico, un caso poco frecuente en modelos Whisper ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small); grafos ONNX con cuantizacion MatMul-QUInt8 |
| Parametros totales | No disponible de forma explicita (modelo base: Whisper small, 244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper; no confirmada en la informacion) |
| Tipos de cuantizacion | QUInt8 (cuantizacion de pesos MatMul en ONNX), con paridad verificada frente a FP32 |
| Idiomas soportados | Indonesio (`id`) e ingles (`en`), con enfasis en cambio de codigo EN-ID |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_quantized.onnx`), sin ficheros `.data` externos |

Otros datos del repositorio: libreria `onnxruntime`, pipeline `automatic-speech-recognition`, tamano del repo 0,4 GB, 57 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con front-end de caracteristicas log-Mel. El autor exporta el encoder y el decoder como grafos ONNX cuantizados (MatMul-QUInt8) y sustituye el extractor de caracteristicas de referencia por una implementacion de STFT log-Mel en NumPy puro, con una discrepancia maxima absoluta de 2,068e-05 frente a `WhisperFeatureExtractor`. La paridad de logits FP32 ONNX frente a PyTorch es de 8,278e-04 en el encoder y 2,670e-05 en el decoder.

El ajuste fino se realizo sobre `ridloabelian/nusavoice-bench`, un corpus de 1.810 clips multi-hablante de sala limpia (7,634 horas) sin solapamiento de entidades ni de hablantes entre particiones, complementado con 300 clips reales de `google/fleurs` (`id_id`) en entrenamiento. El autor indica 2 epocas, 200 pasos de optimizador, `lr=3e-5` y 414,4 s de entrenamiento en una Tesla T4, con `val_loss` de 0,3168 en la epoca 1 y 0,2973 en la epoca 2. No se documenta en la informacion disponible si hubo RLHF, DPO ni otra fase de alineacion. La model card menciona listas de supresion para decodificacion greedy incluidas en `voice_config.json`, junto con un banco de filtros Mel Slaney de 201x80.

## Capacidades

- Transcripcion de voz a texto en indonesio y en ingles, con soporte especifico de habla con cambio de codigo EN-ID de registro tecnico urbano (*Jaksel tech*).
- Normalizacion inversa de texto (ITN) para entidades financieras y fiscales: importes, cifras e identificadores dictados se devuelven en formato escrito.
- Robustez declarada en audio telefonico ruidoso de pequenos negocios (suite `test_noisy_telephony_umkm`, con 99,24 % de recuperacion de entidades ITN).
- Inferencia en navegador mediante ONNX Runtime WebAssembly.
- Inferencia en CPU con NumPy puro y `onnxruntime`, sin PyTorch, torchaudio, librosa ni scipy.
- Integridad verificable de pesos, tokenizer y configuracion mediante `checksums.sha256`.
- No disponible: soporte de tool calling, function calling, agentes, vision, audio multimodal, modo de razonamiento o traduccion.

## Casos de uso

- Atencion al cliente en indonesio por canal telefonico: el modelo procesa audio de baja calidad de centralita y devuelve texto con cifras normalizadas, lo que evita un post-procesado de ITN especifico.
- Dictado de datos financieros y fiscales: transcripcion de importes, numeros de factura o identificadores con recuperacion de entidades del 91,65 % en las suites de dominio, reduciendo correcciones manuales en formularios.
- Asistentes de voz en navegador: al ejecutarse en WebAssembly con grafos de 93,5 MB y 300,23 MB, permite transcripcion local en el cliente sin enviar audio a servidores.
- Herramientas de actas y notas para equipos bilingues indonesio-ingles: cubre el cambio de codigo frecuente en reuniones tecnicas, donde el modelo base obtiene un WER normalizado del 77,28 % frente al 15,76 % de NusaVoice en la suite correspondiente.
- Servicios de microempresas (UMKM) con grabaciones telefonicas ruidosas: la suite de telefono ruidoso registra 21,00 % de WER normalizado, adecuado para triaje de pedidos y reclamaciones.
- Pipelines en entornos sin GPU ni stack cientifico: al requerir solo `numpy` y `onnxruntime`, es desplegable en contenedores minimos, dispositivos de borde o funciones serverless con CPU.
- Evaluacion comparativa de ASR indonesio: el modelo y su banco `nusavoice-bench` sirven como referencia reproducible para medir WER normalizado y recuperacion de entidades ITN.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), evaluacion PyTorch sobre 560 clips no vistos:

| Suite | Clips | WER norm. base | WER norm. NusaVoice | WER form. base | WER form. NusaVoice | ITN recall base | ITN recall NusaVoice |
|---|---:|---:|---:|---:|---:|---:|---:|
| `test_clean_financial_gov` | 120 | 65,56 % | 14,29 % | 77,97 % | 16,74 % | 9,38 % | 85,42 % |
| `test_codeswitch_jaksel_tech` | 120 | 77,28 % | 15,76 % | 88,33 % | 17,10 % | 8,64 % | 91,64 % |
| `test_noisy_telephony_umkm` | 120 | 70,34 % | 21,00 % | 83,97 % | 23,96 % | 4,31 % | 99,24 % |
| `test_real_human_fleurs` (`id_id`) | 200 | 17,23 % | 18,68 % | 26,48 % | 24,93 % | no disponible | no disponible |
| Suites de dominio (agregado) | 360 | 70,91 % | 16,83 % | 83,27 % | 19,07 % | 7,54 % | 91,65 % |
| Global | 560 | 53,98 % | 17,41 % | 64,71 % | 20,99 % | 7,54 % | 91,65 % |

Metricas globales declaradas en el model-index: WER normalizado 0,1741, WER formateado 0,2099, recuperacion de entidades ITN 0,9165, WER formateado en FLEURS `id_id` 0,2493 y, en sonda CPU de 60 clips, WER normalizado 0,1597 y recuperacion de entidades 0,9338.

Paridad de cuantizacion (sonda de 60 clips): PyTorch FP32 obtiene 16,34 % de WER normalizado y 93,38 % de recuperacion de entidades ITN, frente a 15,97 % de WER normalizado, 19,54 % de WER formateado y 93,38 % de recuperacion con QUInt8 ONNX en CPU. El autor tambien reporta `max_abs_diff = 2,068e-05` entre el STFT log-Mel en NumPy puro y `WhisperFeatureExtractor`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,4 GB y los dos grafos cuantizados suman aproximadamente 393,7 MB (encoder 93,5 MB, decoder 300,23 MB), por lo que la huella en memoria es inferior a 1 GB en CPU cuantizada.
- GPU: no se especifican requisitos; el autor entrenó en una Tesla T4 y la evaluacion QUInt8 documentada es en CPU.
- GPU de consumo: el modelo cabe con holgura en cualquier GPU consumer reciente (RTX 4090, RTX 3080, etc.) incluso en FP32, segun el tamano del modelo base; no hay datos de rendimiento especificos para esas tarjetas.
- Despliegue: ONNX Runtime (CPU y WebAssembly), NumPy puro; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de ASR.
- Latencia y throughput: no disponibles; el unico dato temporal publicado es el tiempo de entrenamiento (414,4 s en Tesla T4).
- Integraciones citadas: codigo de ejemplo `inference_example.py` en el repositorio y una demo en Hugging Face Spaces con WebAssembly (`ridloabelian/nusavoice-playground`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER declarado | Licencia | Formato y despliegue |
|---|---|---|---|---|---|
| NusaVoice v1.0 (`ridloabelian/nusavoice-whisper-small-onnx`) | No disponible (base Whisper small, 244 M) | No disponible | 17,41 % WER normalizado global en 560 clips; 24,93 % WER formateado en FLEURS `id_id` | MIT | ONNX QUInt8, CPU y WASM, sin PyTorch |
| `openai/whisper-small` (modelo base) | 244 M | No disponible (ventana 30 s) | 53,98 % WER normalizado global y 17,23 % en FLEURS `id_id`, segun la evaluacion del autor | MIT | PyTorch, `safetensors` |
| Alternativas especificas de ASR para indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion disponible se limita al modelo base `openai/whisper-small`, del que se derivan todas las cifras de la model card. No hay datos en la informacion proporcionada sobre otros modelos de ASR indonesio o de cambio de codigo EN-ID para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- Las metricas las declara el propio autor y figuran como no verificadas (`verified: false`) en el model-index; no se ha realizado una evaluacion independiente.
- En habla real humana de FLEURS `id_id`, el WER normalizado empeora ligeramente frente al modelo base (18,68 % frente a 17,23 %): la ganancia se concentra en los dominios de ajuste y en el cambio de codigo, no en indonesio general.
- El corpus de entrenamiento es pequeno (7,634 horas propias mas 300 clips de FLEURS) y de dominio acotado (financiero, fiscal, telefonico y *Jaksel tech*), lo que limita la generalizacion a otros registros, acentos regionales o idiomas distintos de `id` y `en`.
- Riesgo de alucinacion propio de Whisper en audio ruidoso o silencioso; la model card menciona listas de supresion para decodificacion greedy, pero no se documenta en la informacion disponible un mecanismo adicional de mitigacion.
- Sesgos: no se documenta analisis de sesgo por genero, acento, edad o nivel socioeconomico; el corpus es de sala limpia y multi-hablante sin detalles adicionales.
- Licencia MIT, permisiva para uso comercial; no obstante, alegaciones sobre terceros (datos de `google/fleurs` u otras fuentes) no se detallan en la informacion disponible.
- La licencia del modelo base y la del propio modelo son MIT, pero el cumplimiento de la licencia de los datasets de entrenamiento debe verificarse antes de un uso en produccion.
- Los grafos ONNX no incluyen ficheros `.data`; hay que respetar `checksums.sha256` para garantizar la integridad de pesos, tokenizer y configuracion.
- No se documenta la longitud de contexto de audio efectiva ni el comportamiento con audios superiores a los 30 s estandar de Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusavoice-whisper-small-onnx
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusavoice-bench
- Demo en navegador (WebAssembly): https://huggingface.co/spaces/ridloabelian/nusavoice-playground
- Codigo fuente: https://github.com/ridloabelian/nusavoice
- SDK del ecosistema: https://github.com/ridloabelian/nusastack
- Informe tecnico: https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/openai/whisper-small

# PranikAI/sravaani-0.5-live-sherpa-onnx

## Resumen

SraVaani-0.5-live (build sherpa-onnx) es una conversión a ONNX con cuantización int8 del modelo de reconocimiento automático del habla `ARTPARK-IISc/SraVaani-0.5-live`, desarrollado por el IISc SPIRE Lab y ARTPARK. El modelo original es un híbrido EncDec con arquitectura FastConformer y decodificador CTC, entrenado para transcripción en streaming de 63 idiomas de la India, de los cuales la model card expone 21. Esta build concreta, publicada por PranikAI, está pensada para ejecutarse con la librería sherpa-onnx en dispositivos, sin necesidad de GPU ni de framework de deep learning completo.

La relevancia de esta versión radica en que permite despliegue on-device de ASR multilingüe índico con un único fichero ONNX de aproximadamente 658 MB (0,7 GB de repositorio) y un vocabulario SentencePiece de 5.001 piezas. El modelo mantiene los pesos originales sin fine-tuning ni destilación: solo se convierte el encoder TorchScript fp16 y el decodificador CTC a ONNX opset 17, se pliega la normalización por ventana y por característica dentro del grafo y se aplica cuantización dinámica int8 únicamente en las operaciones MatMul.

La ventana de streaming es de 121 frames con desplazamiento de 112 frames, factor de submuestreo 8 y lookahead de 13 frames, lo que lo hace adecuado para reconocimiento en tiempo real con latencia baja. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido EncDec (RNNT/CTC/BPE), decodificador CTC para streaming |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 121 frames, desplazamiento de 112 frames, lookahead de 13 frames, factor de submuestreo 8 |
| Tipos de cuantizacion | int8 dinámico (solo MatMul, pesos QUInt8); pesos originales en fp16 convertidos a ONNX opset 17 |
| Idiomas soportados | 21 expuestos: as, bn, brx, doi, gu, hi, kn, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, en (entrenado en 63 idiomas índicos) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), fichero `model-la13.onnx` de 658.613.047 bytes; vocabulario en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo subyacente es un FastConformer híbrido EncDec con decodificador CTC, identificado en los metadatos como `EncDecHybridRNNTCTCBPEmodel`. La entrada es audio log-mel de 128 dimensiones con configuración NeMo (low_freq 0, high_freq 0, ventana Hann, normalización estilo librosa, sin eliminación de offset DC y con guarda log de NeMo). El encoder mantiene estados de caché para streaming: `cache_last_channel` de forma (B, 17, 70, 1024) y `cache_last_time` de forma (B, 17, 1024, 8), con `cache_last_channel_len` para controlar la longitud activa.

La conversión realizada por PranikAI no modifica los pesos: no hay fine-tuning, destilación ni enmascaramiento, y se conserva el vocabulario completo de 5.001 tokens SentencePiece (más el token `<blk>` con índice 5000). Los cambios respecto al checkpoint oficial son la conversión de TorchScript fp16 a ONNX opset 17, el plegado de la normalización por característica (media y desviación estándar insesgada con epsilon 1e-5) dentro del grafo por cada ventana entrante, la cuantización dinámica int8 solo en MatMul y el sellado de metadatos de sherpa-onnx. El script de exportación está incluido en el repositorio como `export-sravaani-sherpa.py`.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO, ya que se trata de un modelo ASR y la model card no lo especifica.

## Capacidades

- Reconocimiento automático del habla en streaming con ventana deslizante de 121 frames y desplazamiento de 112 frames.
- Transcripción multilingüe en 21 idiomas índicos más inglés: asamés, bengalí, bodo, dogri, guyaratí, hindi, canarés, konkani, maithili, malabar, meitei, maratí, nepalí, odia, panyabí, sánscrito, santalí, sindhi, tamil, telugu y inglés.
- Salida con log-probabilidades por frame (`log_probs` de forma (B, T, 5001)) y longitudes codificadas, compatible con decodificación CTC.
- Soporte de caché de estado para inferencia incremental sin reprocesar el audio completo.
- Integración nativa con sherpa-onnx mediante `OnlineRecognizer.from_nemo_ctc`, con `feature_dim=128`.
- Capacidad de cambiar de script dentro de una misma emisión; la app resuelve el idioma del turno por script dominante o idioma fijado.
- No incluye tool calling, capacidades de agente, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción en tiempo real en aplicaciones móviles: el modelo está pensado para la app Bolo, que lo descarga para ASR on-device. Su tamaño de 0,7 GB y su formato ONNX int8 permiten ejecutarlo en teléfonos sin conexión, con la ventana de 121 frames y el desplazamiento de 112 frames para mantener latencia baja.
- Subtitulado y dictado multilingüe en la India: al cubrir 21 idiomas con un único fichero, se puede usar para dictado de voz o subtítulos en aplicaciones que atienden a usuarios de asamés, bengalí, hindi, tamil, telugu, etc., sin desplegar un modelo por idioma.
- Atención al cliente por voz en centros de contacto: con decodificación CTC en streaming y caché de estado, el modelo puede alimentar un pipeline de ASR que transcribe llamadas en tiempo real y pasa el texto a un sistema de intenciones o a un LLM posterior.
- Sistemas de accesibilidad para personas con discapacidad auditiva: transcripción en directo de conversaciones presenciales en dispositivos de bajo consumo, aprovechando que la inferencia es ONNX y no requiere GPU.
- Procesamiento de audio en el borde (edge computing): integración en dispositivos IoT o Raspberry Pi con sherpa-onnx, donde no hay acceso a la nube y se necesita reconocimiento local en varios idiomas índicos.
- Pipelines de transcripción de archivos largos: aunque el modelo es de streaming, puede procesarse audio grabado por ventanas sucesivas de 121 frames con desplazamiento de 112, manteniendo el estado de caché entre ventanas para obtener una transcripción continua.
- Evaluación y comparación de ASR índico: al ser una build reproducible con script de exportación y checksums SHA256 incluidos, sirve como referencia para validar otras conversiones o para comparar el rendimiento de CTC en streaming frente a modelos no streaming.

## Benchmarks y rendimiento

La model card incluye una validación cualitativa frente al modelo TorchScript oficial, no métricas numéricas como WER. Los resultados mostrados son:

| Clip | TorchScript oficial | Esta build ONNX |
|---|---|---|
| Inglés | `i have had a fever for three days should i take parac` | `have had a fever for three days should i take paracetamal` |
| Hindi | `مجھے تین دن سے بخار ہے क्या मुझे पैरासिटामोल لےین` | `مجھے تین دن سے بخار ہے क्या मुझे पैरासिटामोल لین چاہ` |
| Telugu / Tamil / Marathi / Kannada | script correcto | script correcto |

La model card indica además que las salidas coinciden palabra por palabra con la exportación independiente `mobilebytesensei/betterflow-sravaani-streaming-onnx` en esos clips. No se han publicado resultados de benchmarks numéricos (WER, CER) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero ONNX ocupa 658.613.047 bytes (aproximadamente 0,66 GB) en int8, por lo que el consumo de memoria en CPU ronda ese orden de magnitud más el estado de caché.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en CPU mediante sherpa-onnx y a despliegue on-device.
- Cabe en GPU consumer: sí, por tamaño, aunque no es el escenario objetivo; cualquier GPU con al menos 1-2 GB de memoria libre podría alojarlo.
- Opciones de despliegue: sherpa-onnx (vía `OnlineRecognizer.from_nemo_ctc(tokens, model, feature_dim=128)`), que es la librería declarada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR ONNX.
- Latencia y throughput estimados: no disponibles; la model card solo indica que se añade una cola de silencio de 1,3 s en la validación, igual que en la app.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PranikAI/sravaani-0.5-live-sherpa-onnx (esta build) | no disponible (ONNX int8 de 0,66 GB) | ventana 121 frames, shift 112, lookahead 13 | validación cualitativa frente a TorchScript; sin WER publicado | MIT | Hugging Face, sherpa-onnx |
| ARTPARK-IISc/SraVaani-0.5-live (upstream) | no disponible | mismo modelo base | referencia oficial | MIT | Hugging Face (gated) |
| mobilebytesensei/betterflow-sravaani-streaming-onnx | no disponible | exportación independiente del mismo modelo | coincidencia palabra por palabra en los clips de validación | no disponible | Hugging Face |

No se dispone de datos de benchmarks numéricos ni de parámetros totales para establecer una comparación cuantitativa con alternativas de la misma categoría (ASR índico en streaming); la única comparación documentada es cualitativa frente al checkpoint TorchScript oficial y frente a otra exportación ONNX del mismo modelo.

## Limitaciones y advertencias

- El modelo no está enmascarado y puede mezclar scripts dentro de una misma emisión (por ejemplo, palabras en escritura árabe en una transcripción en hindi); la app resuelve el idioma del turno por script dominante o idioma fijado, pero un uso directo sin esa lógica puede producir transcripciones con scripts mezclados.
- Urdu y cachemir no están soportados por el modelo upstream, aunque el entrenamiento cubra 63 idiomas índicos.
- Al ser una conversión sin fine-tuning, hereda los sesgos y errores del modelo original ARTPARK-IISc/SraVaani-0.5-live; no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación en ASR: no se documenta explícitamente, pero la decodificación CTC sobre audio ruidoso o silencioso puede producir inserciones; la validación usa una cola de silencio de 1,3 s para mitigar cortes.
- La cuantización int8 dinámica solo afecta a MatMul; no se reporta la degradación exacta en WER respecto a fp16, solo comparaciones cualitativas en cuatro clips.
- Restricciones de licencia: MIT, permite uso comercial, pero se solicita citar a ARTPARK-IISc por el modelo subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-15; no hay evidencia de adopción ni de mantenimiento continuado.
- El modelo es exclusivamente ASR: no soporta tool calling, agentes ni otras modalidades.

## Enlaces

- Hugging Face: https://huggingface.co/PranikAI/sravaani-0.5-live-sherpa-onnx
- Modelo upstream: https://huggingface.co/ARTPARK-IISc/SraVaani-0.5-live
- Exportación independiente mencionada: https://huggingface.co/mobilebytesensei/betterflow-sravaani-streaming-onnx
- Script de exportación incluido en el repo: `export-sravaani-sherpa.py` (copia de `scripts/export-sravaani-sherpa.py` del repositorio de la app)
- Resultado de búsqueda web sin relación con el modelo: https://archive.org/download/tomodachi-life-europe-3-ds (no relevante)

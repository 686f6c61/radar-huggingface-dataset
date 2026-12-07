# Yassharth/indicconformer-te-ctc-edge

## Resumen

IndicConformer Telugu CTC-only edge es una adaptacion del modelo IndicConformer de AI4Bharat para reconocimiento automatico del habla (ASR) en telugu, reducido a su encoder Conformer y a la cabeza CTC especifica de telugu, y cuantizado a int8 para su despliegue en dispositivos de borde. Lo publica el usuario Yassharth como parte del proyecto Telugu-ASR, y deriva del checkpoint hibrido `ai4bharat/indicconformer_stt_te_hybrid_ctc_rnnt_large`, que originalmente combina un decodificador RNNT y una cabeza CTC sobre un vocabulario de 22 idiomas.

El modelo elimina el decodificador autorregresivo RNNT y conserva unicamente la rama CTC, lo que permite una unica pasada forward seguida de un argmax por frame, sin dependencias de NeMo en tiempo de inferencia. El resultado es un artefacto ONNX de 186 MB (int8) frente a los 482 MB de la version fp32, con un factor de tiempo real de aproximadamente 0,02 en CPU de escritorio con 8 hilos, es decir, un minuto de audio transcrito en torno a 1,2 segundos.

Su relevancia practica radica en que demuestra que es posible recortar un modelo multilingue grande a un solo idioma y una sola cabeza, cuantizarlo y mantener una precision competitiva: 25,91 % de WER en el conjunto de test de RESPIN telugu, mejor que el modelo original sin ajustar (27,34 %) y a 1,79 puntos del mejor modelo ajustado con decodificador RNNT. Esta pensado para entornos con recursos limitados donde no se puede asumir el coste de un decoder autorregresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + cabeza CTC, exportado a ONNX |
| Parametros totales | 115.243.265 (14.007.702 descartados respecto al hibrido original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada por frames de audio; entrada log-mel `(B, 80, T)`) |
| Tipos de cuantizacion | int8 (pesos MatMul con cuantizacion dinamica) y fp32 |
| Idiomas soportados | telugu (te) |
| Licencia | other |
| Formato de pesos | ONNX (`model.onnx` fp32, `model.int8.onnx` int8), NeMo (`model_ctc.nemo`) |

## Arquitectura y entrenamiento

El modelo parte de IndicConformer, un hibrido Conformer con cabezas RNNT y CTC entrenado por AI4Bharat sobre 22 idiomas indios. En esta version se conserva el encoder y se recorta la cabeza CTC de 512 a 5.633 dimensiones (22 idiomas x 256 tokens + blank) para dejar solo el bloque de telugu (filas 5120..5375) mas el token blank (5632), junto con el tokenizador SentencePiece propio del idioma. Las log-probabilidades resultantes coinciden con la rama CTC del hibrido original (diferencia maxima 0 en 16 clips de dev) y las transcripciones son identicas.

El ajuste fino se realizo sobre 16 horas de RESPIN telugu durante 2.500 pasos con tasa de aprendizaje 1e-5 (brazo `r16_lr1e-5`). La seleccion del modelo publicado se fijo antes de decodificar sobre el conjunto de test: entre todos los candidatos del estudio, incluido el modelo original, se eligio el de menor WER CTC en el slice de dev. La cuantizacion a int8 se aplica solo a los pesos de las MatMul, de forma dinamica, y el estudio reporta que este paso cuesta 0,26 puntos de WER en test y 0,50 en dev. La exportacion de NeMo a ONNX no introduce perdida medible (0,00 en test, -0,06 en dev).

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en telugu a partir de audio de 16 kHz mono.
- Decodificacion CTC no autorregresiva: una pasada forward y argmax por frame, sin decoder RNNT.
- Inferencia via ONNX Runtime y sherpa-onnx, con soporte de cuantizacion int8.
- Extraccion de caracteristicas log-mel compatible con NeMo mediante `features.npz` (ventana y banco de filtros mel), sin necesidad de instalar NeMo.
- Tokenizacion SentencePiece especifica del telugu incluida en `tokens.txt`.
- No soporta tool calling, agentes, vision, audio multimodal ni modo thinking.
- Capacidad multilingue limitada al telugu; el resto de idiomas del modelo original se ha descartado.

## Casos de uso

- Transcripcion de audio en dispositivos de borde: el modelo int8 de 186 MB puede ejecutarse en entornos con poca memoria y sin GPU, con un factor de tiempo real de 0,02 en CPU de escritorio, lo que lo hace adecuado para grabadoras, dispositivos IoT o estaciones de trabajo modestas.
- Subtitulado y transcripcion de reuniones en telugu: la decodificacion CTC sin decoder autorregresivo reduce la latencia y simplifica el pipeline, permitiendo procesar flujos de audio de forma casi continua.
- Procesamiento por lotes de archivos de audio: al no requerir NeMo en tiempo de inferencia, se puede integrar en pipelines de Python con solo onnxruntime y numpy, facilitando el despliegue en servidores sin dependencias pesadas.
- Aplicaciones moviles o embebidas: el formato ONNX y el tamano reducido permiten empaquetar el modelo en apps Android o iOS mediante runtimes ONNX, sin necesidad de conexion a la nube.
- Investigacion en ASR de bajos recursos: sirve como punto de partida para experimentos de ajuste fino o cuantizacion en telugu, con un checkpoint NeMo (`model_ctc.nemo`) que carga sin el fork de NeMo de AI4Bharat.
- Sistemas de dictado o asistentes de voz en telugu: la salida de log-probabilidades por frame permite integrar el modelo en decodificadores externos o en sistemas de correccion posterior.
- Evaluacion comparativa de tecnicas de compresion: el repositorio incluye scripts y resultados de ablacion (`eval/`) que permiten reproducir el impacto de la cuantizacion y del recorte de cabezas.

## Benchmarks y rendimiento

WER (%) en RESPIN telugu, menor es mejor, con intervalos del 95 % obtenidos por bootstrap pareado por hablante (2.000 remuestreos, estratificado por dialecto). Test = slice congelado de 478 clips del split de test de RESPIN (160 hablantes); dev = los 1.438 clips de dev.

| Modelo | Test WER | Dev WER |
|---|---|---|
| Original: `indicconformer_stt_te_hybrid_ctc_rnnt_large`, decoder RNNT | 27,34 (25,3–29,3) | 26,29 (25,2–27,3) |
| Mejor ajustado: 156 h de RESPIN, 2.500 pasos, lr 1e-4 (brazo `full`), decoder RNNT | 24,12 (22,2–26,0) | 23,04 (21,9–24,2) |
| Este modelo (int8, sherpa-onnx) | 25,91 (24,0–27,8) | 24,89 (23,8–26,0) |

Diferencias entre modelos (puntos; negativo = el primero es mejor):

| Diferencia | Test | Dev |
|---|---|---|
| Edge vs original | -1,43 (-2,61 … -0,24) | -1,40 (-1,95 … -0,78) |
| Edge vs mejor ajustado | +1,79 (+0,54 … +3,02) | +1,85 (+1,23 … +2,50) |
| Mejor ajustado vs original | -3,22 (-4,37 … -1,96) | -3,24 (-3,96 … -2,57) |
| Edge vs cabeza CTC del original | -2,10 (-3,15 … -0,99) | -1,99 (-2,54 … -1,41) |

Desglose del coste de precision desde el modelo original hasta esta version (positivo = perdida):

| Paso | Test | Dev |
|---|---|---|
| Ajuste fino (brazo publicado) | -3,06 (-4,02 … -2,15) | -2,78 (-3,42 … -2,15) |
| Decoder RNNT → cabeza CTC | +1,17 (+0,33 … +2,00) | +1,03 (+0,50 … +1,57) |
| Exportacion NeMo → ONNX | +0,00 (-0,15 … +0,13) | -0,06 (-0,11 … -0,01) |
| fp32 → cuantizacion int8 | +0,26 (-0,24 … +0,75) | +0,50 (+0,22 … +0,80) |
| onnxruntime → sherpa-onnx | +0,21 (-0,31 … +0,75) | -0,09 (-0,29 … +0,13) |

Tamano y velocidad:

| Version | Tamano | Factor de tiempo real (CPU escritorio, 8 hilos, 1.438 clips de dev) |
|---|---|---|
| Checkpoint hibrido (`.nemo`, RNNT + CTC, cabeza de 22 idiomas) | ~500 MB | no disponible |
| `model.onnx` (fp32), onnxruntime | 482 MB | 0,0211 |
| `model.int8.onnx`, onnxruntime | 186 MB | 0,0147 |
| `model.int8.onnx`, sherpa-onnx | 186 MB | 0,0200 |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para CPU y no se han medido requisitos de GPU.
- GPU recomendadas: no disponible; no se reportan pruebas en GPU.
- Cabe en GPU consumer: no se ha medido, aunque por tamano (186 MB int8, 482 MB fp32) cabria en cualquier GPU consumer moderna.
- Despliegue: ONNX Runtime (fp32 e int8) y sherpa-onnx (int8); tambien se puede cargar el checkpoint NeMo `model_ctc.nemo` con NeMo.
- Latencia y throughput: factor de tiempo real de 0,0147 con onnxruntime int8 y 0,0200 con sherpa-onnx int8 en CPU de escritorio con 8 hilos; una repeticion de las ejecuciones en telugu fue entre un 8 % y un 35 % mas lenta con transcripciones identicas.
- Moviles y Raspberry Pi: no medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test (RESPIN te) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (int8, CTC) | 115,2 M | no disponible | 25,91 | other | ONNX, sherpa-onnx |
| `ai4bharat/indicconformer_stt_te_hybrid_ctc_rnnt_large` (RNNT) | no disponible | no disponible | 27,34 | other | NeMo |
| Mejor ajustado del estudio (RNNT, 156 h) | no disponible | no disponible | 24,12 | other | no disponible como release publico |

La comparativa se limita a los modelos evaluados en el propio estudio; no se dispone de datos de otros sistemas ASR en telugu en la informacion proporcionada.

## Limitaciones y advertencias

- Solo transcribe telugu; el resto de idiomas del modelo original han sido descartados.
- La cabeza CTC es mas debil que el decoder RNNT del modelo original: el paso de RNNT a CTC cuesta 1,17 puntos de WER en test y 1,03 en dev.
- La cuantizacion int8 anade 0,26 puntos en test y 0,50 en dev respecto a fp32.
- El ajuste fino se realizo sobre solo 16 horas de RESPIN, lo que puede limitar la generalizacion a otros dominios o acentos no representados.
- El modelo se selecciono por su WER CTC en dev antes de evaluar en test; el resto de clips de test de RESPIN permanecen sellados y no se decodificaron, lo que limita la comparacion completa.
- No se han medido latencias en moviles ni en Raspberry Pi; los datos de velocidad son ejecuciones unicas en un escritorio y varian entre un 8 % y un 35 % en repeticiones.
- La licencia es "other": no se especifican los terminos exactos de uso comercial, por lo que conviene revisar la licencia del modelo base de AI4Bharat antes de un despliegue en produccion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- No soporta tool calling, agentes, vision ni modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yassharth/indicconformer-te-ctc-edge
- Repositorio del proyecto Telugu-ASR: https://github.com/Yassharth/Telugu-ASR
- Documentacion de borde (`docs/EDGE.md`): https://github.com/Yassharth/Telugu-ASR/blob/main/docs/EDGE.md
- Resultados de ablacion (`docs/ABLATION_RESULTS.md`): https://github.com/Yassharth/Telugu-ASR/blob/main/docs/ABLATION_RESULTS.md
- Modelo base: https://huggingface.co/ai4bharat/indicconformer_stt_te_hybrid_ctc_rnnt_large

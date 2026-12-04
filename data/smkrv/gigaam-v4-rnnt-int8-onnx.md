# smkrv/gigaam-v4-rnnt-int8-onnx

## Resumen

GigaAM-v4 RNN-T (INT8 ONNX) es una exportacion optimizada para CPU del modelo de reconocimiento automatico del habla `ai-sage/GigaAM-v4`, desarrollado originalmente por Giga (Salute Developers) y publicado en formato ONNX por el usuario smkrv. Se trata de un sistema ASR basado en RNN-T (Recurrent Neural Network Transducer) con doble cabecera de decodificacion, que ofrece dos salidas: una formateada (`e2e`, con puntuacion y mayusculas) y otra cruda (`raw`, texto sin normalizar). El modelo cubre los idiomas ruso e ingles.

La relevancia de esta publicacion radica en su enfoque de despliegue: el encoder se ha cuantizado dinamicamente a INT8 por canal en los pesos de las operaciones `MatMul` (138 nodos `MatMulInteger`), mientras que el bucle de decodificacion greedy RNN-T se mantiene en FP32. El resultado es un paquete de aproximadamente 0,3 GB que solo requiere `numpy`, `onnxruntime` y `sentencepiece`, sin dependencias de PyTorch ni de Transformers, lo que lo hace adecuado para inferencia en CPU en entornos con recursos limitados.

El modelo se distribuye bajo licencia MIT y esta pensado para escenarios donde no hay GPU disponible o donde el coste energetico y la simplicidad del despliegue priman sobre la latencia maxima. No se dispone de informacion publica sobre el tamano exacto en parametros ni sobre la longitud de contexto, por lo que estos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con encoder full-context y doble cabecera (`e2e` y `raw`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica por canal en pesos `MatMul` del encoder; decodificador en FP32 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder INT8 y bucle de decodificacion FP32), tokenizers SentencePiece, filtros mel en NPZ |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RNN-T, un transductor que combina un encoder acustico con un predictor y una red conjunta para alinear secuencias de audio con tokens de texto sin necesidad de segmentacion previa. La variante exportada emplea un encoder "full-context", es decir, procesa la ventana de audio completa en lugar de operar en streaming por bloques, y expone dos cabeceras de salida: `e2e` para transcripciones formateadas con puntuacion y mayusculas, y `raw` para texto sin normalizar. El paquete incluye dos tokenizers SentencePiece independientes, uno por cabecera, y un fichero NPZ con la ventana de Hann y el banco de filtros mel HTK de 64 bins extraidos del `FeatureExtractor` original.

La cuantizacion aplicada es dinamica y por canal sobre los pesos de las operaciones `MatMul` del encoder, generando 138 nodos `MatMulInteger`. El bucle de decodificacion greedy RNN-T se mantiene en FP32 para preservar la estabilidad del proceso autoregresivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO; estos datos corresponden al modelo base `ai-sage/GigaAM-v4` y no se detallan en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en ruso e ingles con una unica pasada de inferencia.
- Doble salida de transcripcion: `e2e` con formato (puntuacion, mayusculas) y `raw` sin normalizar.
- Decodificacion greedy RNN-T integrada en el grafo ONNX, sin necesidad de logica externa de alineamiento.
- Preprocesado de audio incluido: ventana de Hann y banco de filtros mel HTK de 64 bins listos para usar.
- Inferencia en CPU sin dependencias de PyTorch ni Transformers.
- Ejecucion via `onnxruntime` con soporte para cuantizacion INT8 en el encoder.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ruso o ingles: el modelo procesa audio completo en una sola pasada gracias al encoder full-context y devuelve texto formateado con la cabecera `e2e`, adecuado para actas y resumenes posteriores.
- Subtitulado offline de contenido audiovisual: la salida `raw` sin normalizar facilita el alineamiento temporal con pistas de subtitulos, mientras que la salida `e2e` sirve para versiones legibles.
- Asistentes de voz en dispositivos sin GPU: al requerir solo `onnxruntime` y unos 0,3 GB de disco, el modelo puede desplegarse en servidores modestos, mini-PC o entornos edge con CPU.
- Analisis de llamadas de atencion al cliente: la combinacion de ruso e ingles permite transcribir conversaciones bilingues y alimentar sistemas de analitica o control de calidad.
- Indexacion y busqueda de archivos de audio: la transcripcion automatica permite generar indices de texto para buscadores internos sobre grabaciones historicas.
- Pipelines de procesamiento por lotes en servidores sin acelerador: la cuantizacion INT8 reduce el coste computacional por hora de audio, lo que abarata el reprocesamiento masivo de archivos.
- Prototipado rapido de aplicaciones ASR: la ausencia de dependencias pesadas simplifica la integracion en contenedores ligeros y entornos de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de CPU; el paquete ocupa aproximadamente 0,3 GB en disco.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU mediante `onnxruntime`.
- Cabe en GPU consumer: si, siempre que se ejecute `onnxruntime` con el proveedor CUDA, aunque la cuantizacion INT8 esta orientada a CPU.
- Opciones de despliegue: `onnxruntime` (Python o C++), con dependencias `numpy` y `sentencepiece`; no requiere `vLLM`, `llama.cpp`, `Ollama` ni `TGI`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| smkrv/gigaam-v4-rnnt-int8-onnx | no disponible | no disponible | ru, en | MIT | ONNX INT8 + FP32 |
| ai-sage/GigaAM-v4 (base) | no disponible | no disponible | ru, en | MIT | no disponible |
| Whisper large-v3 (OpenAI) | 1550 M | 30 s por ventana | multilingue | MIT | PyTorch, safetensors, GGUF |
| Vosk (modelos rusos) | variable | streaming | ru y otros | Apache 2.0 | Kaldi/ONNX |

La comparacion con Whisper large-v3 es orientativa: Whisper es un modelo encoder-decoder multilingue de mayor tamano, mientras que GigaAM-v4 se centra en ruso e ingles con arquitectura RNN-T. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre ruso e ingles; no se documenta soporte para otras lenguas.
- El encoder es full-context, por lo que no esta disenado para streaming de baja latencia en tiempo real.
- La cuantizacion INT8 puede introducir una ligera perdida de precision frente al modelo base en FP32; no se han publicado metricas de dicha degradacion.
- Riesgo de alucinacion en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento.
- No se dispone de informacion sobre sesgos demograficos o dialectales del modelo base.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base `ai-sage/GigaAM-v4` y citar adecuadamente a Giga / Salute Developers.
- El modelo fue publicado en 2026 y cuenta con cero descargas y cero likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.
- No se especifican requisitos de memoria RAM ni latencias, lo que dificulta el dimensionamiento previo de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smkrv/gigaam-v4-rnnt-int8-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio del modelo base (referencia de commit): `9fe3ebf50c9e0cce5eed60d546938632238b6a96` en `ai-sage/GigaAM-v4`, revision `rnnt`

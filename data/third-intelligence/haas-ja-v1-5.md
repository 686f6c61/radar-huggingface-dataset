# third-intelligence/Haas-ja-v1.5

## Resumen

Haas-ja-v1.5 es un modelo de reconocimiento automático del habla (ASR) en japones desarrollado por Third Intelligence, sucesor de Haas-ja-v1.0. Se trata de un modelo especifico de un solo idioma, construido sobre una arquitectura FastConformer con decodificador TDT (Token-and-Duration Transducer) y una red de prediccion basada en Kimi Delta Attention (KDA), disenado para ser rapido y preciso en entornos de produccion. Su nombre es un acronimo de "Hear Anything At Speed".

El modelo destaca por combinar en los mismos pesos la transcripcion offline y el streaming en directo con latencia algoritmica configurable (0,56-1,12 s recomendados), ademas de incorporar un modo de enfoque por hablante mediante un embedder ReDimNet2-B6 y condicionamiento FiLM, y un estilo de salida seleccionable entre `verbatim` (literal) e `intended` (intencion sin muletillas). Con 629 millones de parametros, alcanza un CER estricto ponderado de 5,11 % en el benchmark asr-ja-bench v2.0, un 15 % mejor que su predecesor.

Es relevante ahora porque ofrece rendimiento competitivo con APIs comerciales en japones (cuarto de 36 modelos evaluados) bajo licencia Apache 2.0, con builds para Core ML, GGUF y ONNX Runtime que permiten inferencia en dispositivo sin PyTorch, y un RTFx de 23.217 en una H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + TDT (decoder) con prediccion Kimi Delta Attention (KDA) |
| Parametros totales | 629,0 M (encoder 608,9 M, red de hablante 12,7 M, red de prediccion 3,9 M, red conjunta 3,0 M, modulacion de hablante 0,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 5,6 s (70 frames) de contexto izquierdo en streaming; contexto completo en modo offline |
| Tipos de cuantizacion | no disponible (se mencionan builds Core ML, GGUF y ONNX Runtime) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | NeMo (repo de 1,3 GB); builds adicionales Core ML, GGUF y ONNX Runtime |

## Arquitectura y entrenamiento

El encoder es un FastConformer de 24 capas con tamano oculto de 1.024, 8 cabezas de atencion y subsampling 8x (80 ms por frame). La red de prediccion usa Kimi Delta Attention con 2 capas, tamano oculto 640 y 5 cabezas de 64 dimensiones; la red conjunta tiene tamano oculto 640 con salidas de token y duracion (duraciones 0-4 frames). El tokenizador es SentencePiece BPE entrenado sobre datos en japones con 3.072 tokens y byte fallback. La decodificacion es greedy y por lotes.

Sobre la base de v1.0 (que conserva encoder, red de prediccion y tokenizador), v1.5 anade dos componentes: una red de hablante ReDimNet2-B6 que convierte una grabacion de enrolamiento en un embedding de 192 dimensiones (longitud unitaria) que modula la entrada del primer bloque del encoder mediante FiLM, activando el modo de enfoque; y una etiqueta de modo aprendida que se suma a la entrada de la red de prediccion en cada paso (el vector `verbatim` es cero), permitiendo decodificar la misma salida del encoder en estilo literal o intencion. El encoder se entreno ademas para streaming con buffer, de modo que cada fragmento de frames se emite cuando llegan unos frames de contexto derecho, con 5,6 s de audio pasado como contexto izquierdo. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en japones, tanto offline como en streaming en directo con los mismos pesos.
- Latencia algoritmica configurable (0,56-1,12 s recomendados; 0,8 s por defecto).
- Estilo de salida seleccionable por llamada: `verbatim` (con muletillas y reinicios, por defecto) o `intended` (sin ellos).
- Puntuacion mejorada: F1 de puntuacion de 44,8 a 81,2.
- Modo de enfoque por hablante (speaker conditioning): sigue a un hablante enrolado cuando hay voces superpuestas.
- Robustez al ruido: CER estricto medio de 5,07 % en SNR 0-30 dB y 6,35 % a SNR 0 dB.
- Entrada de audio mono a 16 kHz con espectrograma log-mel de 128 bins (ventana de 25 ms, hop de 10 ms).
- Decodificacion greedy por lotes.
- No dispone de tool calling, capacidades de agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y llamadas en japones en tiempo real: el modelo puede decodificar el flujo de audio con 0,8 s de latencia algoritmica y 5,6 s de contexto izquierdo, manteniendo coherencia en conversaciones multi-hablante.
- Subtitulado y transcripcion de video bajo demanda: el modo offline con contexto completo ofrece el CER estricto mas bajo (5,11 %), adecuado para generar subtitulos en japones de contenido grabado.
- Atencion al cliente por voz: el modo `intended` elimina muletillas y reinicios, produciendo transcripciones limpias para sistemas de analitica o de respuesta automatica.
- Transcripcion en entornos ruidosos: el modelo mantiene un CER de 6,35 % a SNR 0 dB, lo que permite su uso en call centers, vehiculos o espacios publicos.
- Reuniones con multiples participantes y enfoque en un hablante: con una grabacion corta de enrolamiento, el modo de enfoque sigue a un orador concreto cuando otras voces se solapan.
- Despliegue en dispositivo sin conexion: los builds Core ML, GGUF y ONNX Runtime permiten ejecutar la transcripcion en portatiles, moviles o dispositivos embebidos sin PyTorch ni GPU dedicada.
- Procesamiento masivo de archivos de audio: con un RTFx de 23.217 en una H200 (una hora de audio en unos 0,16 s), es viable transcribir grandes volumenes de grabaciones en pipelines de datos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Haas-ja-v1.5 | Haas-ja-v1.0 |
|---|---|---|---|
| asr-ja-bench v2.0 (8 conjuntos de test) | CER estricto ponderado | 5,11 % | 6,00 % |
| Streaming a 0,8 s de latencia | CER estricto | 5,55 % | 6,00 % (offline) |
| asr-ja-noise-bench, SNR 0-30 dB | CER estricto medio | 5,07 % | 6,07 % |
| asr-ja-noise-bench, SNR 0 dB | CER estricto | 6,35 % | 8,61 % |
| Puntuacion | F1 | 81,2 | 44,8 |

Segun la model card, es el modelo abierto mas preciso de los evaluados y el cuarto de los 36 modelos comparados, incluidas APIs comerciales. No se proporcionan resultados detallados del resto de modelos de la comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 629 M de parametros, en precision completa (FP32) rondaria los 2,5 GB de pesos, y en FP16/BF16 alrededor de 1,3 GB, sin contar activaciones.
- GPU recomendadas: NVIDIA H200 (RTFx de 23.217 medido); cualquier GPU NVIDIA con CUDA es compatible.
- Compatibilidad con hardware de consumo: si, el modelo cabe en GPUs de consumo; tambien soporta Apple Silicon (MPS) y CPU.
- Opciones de despliegue: libreria `haas-asr` (Python 3.11+ y NeMo 2.7), builds Core ML, GGUF y ONNX Runtime para inferencia en dispositivo sin PyTorch.
- Latencia y throughput: RTFx de 23.217 en una H200 (una hora de audio en aproximadamente 0,16 s) con el motor de inferencia rapido de Haas-ASR; latencia algoritmica de streaming configurable entre 0,56 y 1,12 s.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa detallada con modelos similares. La model card indica que Haas-ja-v1.5 es el modelo abierto mas preciso de los evaluados y el cuarto de 36 modelos en la comparativa de asr-ja-bench v2.0, incluidas APIs comerciales, pero no se detallan los nombres ni las cifras de esos modelos. Como referencia interna, la comparativa con su predecesor Haas-ja-v1.0 se recoge en la seccion de benchmarks.

## Limitaciones y advertencias

- Modelo especifico de japones: no soporta otros idiomas.
- El modo de enfoque requiere una grabacion de enrolamiento del hablante; sin ella, el modelo funciona sin condicionamiento.
- El estilo `intended` puede alterar el contenido literal de lo dicho al eliminar muletillas y reinicios; en contextos legales o de transcripcion literal conviene usar `verbatim`.
- El streaming introduce una latencia algoritmica minima de 0,56 s y un contexto izquierdo limitado a 5,6 s, lo que puede degradar la precision en comparacion con el modo offline.
- Riesgo de alucinacion en audio de baja calidad o silencios largos, comun en modelos ASR; no se documentan tasas especificas.
- Sesgos conocidos: no se documentan sesgos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, siempre que se cumplan las condiciones de la licencia.
- Requiere Python 3.11+ y NeMo 2.7 para el uso con la libreria de referencia; los builds alternativos (Core ML, GGUF, ONNX Runtime) evitan esta dependencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Modelo predecesor: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Repositorio de codigo: https://github.com/third-intelligence/Haas-ASR
- Demo en Hugging Face Space: https://third-intelligence-haas-ja-v1-5.hf.space/longform
- Nota de lanzamiento: https://third-intelligence.com/ja/posts/haas-ja-v1-5-release
- Benchmark asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Benchmark asr-ja-noise-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-noise-bench
- Metricas jacer: https://github.com/third-intelligence/jacer
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio ReDimNet2: https://github.com/PalabraAI/redimnet2
- Articulos referenciados en los tags: arxiv:2305.05084, arxiv:2304.06795, arxiv:2510.26692, arxiv:2603.11841, arxiv:1709.07871, arxiv:1907.01160

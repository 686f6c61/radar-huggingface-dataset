# PyRin/kanis-asr-ja-145m-35000h-exp

## Resumen

Kanis-ASR-JA-145M es un modelo de reconocimiento automático del habla (ASR) para japones, desarrollado por el usuario PyRin y publicado como checkpoint experimental con el identificador `kanis-asr-ja-145m-35000h-exp`. Se trata de un modelo entrenado al 100% desde cero, sin reutilizar pesos de ningun ASR preentrenado como Whisper, Parakeet o Haas, lo que lo convierte en un ejercicio de investigacion sobre diseno de arquitecturas y entrenamiento a escala desde inicializacion aleatoria. Es el sucesor del checkpoint `kanis-asr-ja-145m-800h-exp`.

La arquitectura es un encoder `UNetRoPEConformerEncoder` de tipo U-Net multi-resolucion con atencion RoPE, GQA 2:1, convoluciones dinamicas por chunk y recurrencia RG-LRU de tipo Griffin, acoplado a cabezas hibridas RNN-T y CTC auxiliar. El modelo cuenta con 140,72 millones de parametros entrenables (132,38 M en el encoder) y fue entrenado sobre 30.619,30 horas unicas de audio japones, en una unica GPU RTX 5080 de 16 GB.

Su relevancia actual radica en que demuestra que es viable entrenar un ASR japones competitivo desde cero con recursos de consumo y sin dependencia de NeMo, empaquetado en un unico `model.safetensors` de 289,60 MB con scripts de inferencia PyTorch standalone para fichero y streaming en tiempo real. No obstante, el propio autor lo etiqueta como experimental y reconoce limitaciones abiertas en precision, variacion ortografica y comportamiento en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNetRoPEConformerEncoder (U-Net multi-resolucion simetrica) + cabezas hibridas RNN-T / CTC auxiliar |
| Parametros totales | 140.741.860 (140,72 M); 132,38 M en el encoder |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; soporta chunks de 160 ms, 320 ms y 640 ms y ejecucion offline de contexto completo |
| Tipos de cuantizacion | no disponible (pesos distribuidos en BF16 para matrices 2D+ y FP32 para normas, sesgos, `a_param` de RG-LRU, logits de bypass, cabeza RNN-T y preprocesador) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 289,60 MB) |

## Arquitectura y entrenamiento

El encoder es una U-Net simetrica de 5 etapas con compresion temporal `8x -> 16x -> 16x -> 16x -> 8x`, numero de capas `[3, 4, 6, 4, 3]` (20 en total) y dimensiones `[384, 512, 640, 512, 384]`. La compresion temporal por etapa es `[1, 2, 2, 2, 1]`, con un cuello de botella de hasta 16x que permite operar con chunks de 160, 320 y 640 ms. La atencion usa RoPE (sin longitud maxima posicional fija), PyTorch SDPA y GQA con ratio 2:1 (cabezas `[6, 8, 10, 8, 6]`, cabezas KV `[3, 4, 5, 4, 3]`), junto con una cache KV proyectada (PKV) que evita reproyectar K/V de frames pasados. Incorpora Dynamic Chunk Convolution (`DCConv`, kernel 9) con convolucion depthwise simetrica dentro del chunk y bloqueo estricto de chunks futuros (0 ms de lookahead adicional), y una recurrencia RG-LRU de tipo Griffin (no KDA) con estado `O(1)` independiente de la longitud, colocada alrededor de las etapas intermedias comprimidas. El modulo `BypassModule` con puerta sigmoide (`s_min=0.25`) y la configuracion Pre-LN completan el diseno.

El entrenamiento se realizo desde inicializacion aleatoria sobre 30.619,30 horas unicas (31.631,72 h contando repeticiones) de japones, combinando ReazonSpeech, Mozilla Common Voice 27.0 ja, Kokoro Speech XLarge y el split de entrenamiento de FLEURS ja_jp. El identificador del repositorio menciona `35000h`, pero el autor aclara que la cifra real de horas unicas es 30.619,30. No se detalla en la informacion disponible el uso de RLHF, DPO ni el numero exacto de tokens o pasos de entrenamiento. La innovacion principal es la combinacion de un unico juego de pesos que soporta cuatro modos de ejecucion multi-chunk (160 ms `[64, 1]`, 320 ms `[64, 3]`, 640 ms `[64, 7]` y offline `[-1, -1]`), con decodificacion hibrida conjunta CTC/RNN-T en dos pasadas.

## Capacidades

- Reconocimiento de voz en japones a partir de audio, con salida de texto.
- Decodificacion hibrida RNN-T + CTC auxiliar con busqueda por haz (beam search) configurable (beam=8 o beam=16 en los resultados publicados).
- Modo streaming en tiempo real con chunks de 160, 320 y 640 ms, con cache de estado y bloqueo estricto de contexto futuro.
- Modo offline de contexto completo usando los mismos pesos.
- Inferencia standalone en PyTorch sin necesidad de instalar NeMo, con dependencias limitadas a `torch`, `numpy`, `scipy`, `safetensors`, `sentencepiece` y `soundfile`.
- Ejecucion en CPU y GPU, con autocast BF16 en GPUs CUDA compatibles.
- Script `infer_streaming.py` para microfono en vivo o cable de audio virtual.
- No dispone de tool calling, capacidades de agente ni procesamiento de vision o audio mas alla del propio ASR.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Subtitulado y transcripcion de contenido audiovisual en japones: el modo offline con contexto completo permite transcribir ficheros de audio o video de larga duracion con una sola pasada, y el modelo cabe en 289,60 MB de pesos, lo que simplifica su despliegue en servidores modestos.
- Streaming en vivo para reuniones o retransmisiones: con chunks de 160 ms y 0 ms de lookahead adicional, el modelo puede alimentar subtitulos en tiempo casi real desde microfono o cable de audio virtual, usando `infer_streaming.py`.
- Asistentes de voz embebidos en japones: el tamano reducido (140,72 M de parametros) y la inferencia en CPU permiten integrarlo en dispositivos sin GPU dedicada para comandos de voz y dictado.
- Transcripcion de llamadas de atencion al cliente: el modo offline y la decodificacion por haz con beam=16 ofrecen la mejor precision publicada (CER estricto ponderado por duracion de 12,10%) para generar actas o analitica de conversaciones.
- Generacion de corpus y etiquetado de datos: util para preanotar audio japones en pipelines de datos que luego se revisan manualmente, aprovechando la licencia Apache 2.0 y la ausencia de dependencias propietarias.
- Investigacion en arquitecturas ASR: al ser un modelo desde cero con U-Net, RoPE, GQA y RG-LRU, sirve como base reproducible para experimentos academicos sobre eficiencia y streaming, con scripts de inferencia incluidos.
- Prototipado rapido en entornos sin NeMo: equipos que ya usan PyTorch puro pueden integrar el modelo sin anadir la pila de NVIDIA, reduciendo friccion en despliegues.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `third-intelligence/asr-ja-bench` v1.1 (jacer v1.2, 7.025 enunciados, sin LM externo), en Pass-2 Self Hybrid, modo beam=16 y beam=8. Los valores son CER (menor es mejor).

| Dataset | Metrica (beam=16) | Valor | Metrica (beam=8) | Valor |
|---|---|---|---|---|
| JSUT | CER Strict | 11,86 | CER Strict | 12,14 |
| JSUT | CER Flex | 8,24 | CER Flex | no disponible |
| JSUT | CER Kana | 4,40 | CER Kana | 4,65 |
| JVNV | CER Strict | 13,32 | CER Strict | 13,66 |
| JVNV | CER Flex | 8,53 | CER Flex | no disponible |
| JVNV | CER Kana | 5,19 | CER Kana | 5,54 |
| FLEURS ja_jp | CER Strict | 11,07 | CER Strict | 11,19 |
| FLEURS ja_jp | CER Flex | 10,17 | CER Flex | no disponible |
| FLEURS ja_jp | CER Kana | 6,91 | CER Kana | 6,81 |

Agregado ponderado por duracion sobre el conjunto completo: CER estricto 12,10%, flex 8,68% y kana 5,08% con beam=16; 12,36%, 8,98% y 5,30% con beam=8. Segun el autor, beam=16 redujo el CER estricto agregado en 14,91 puntos porcentuales y el CER estricto de JSUT en 21,61 puntos respecto al checkpoint anterior `800h-exp` (en comparacion beam=8 contra beam=8: 14,65 y 21,33 puntos). Estos resultados no estan verificados de forma independiente (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan 289,60 MB en disco y el modelo completo en FP32 con activaciones cabe holgadamente en GPUs de 4-8 GB. No se publican cifras exactas de VRAM pico.
- GPU recomendadas: cualquier GPU CUDA con soporte BF16 (RTX 30xx/40xx/50xx, A100, H100) para aprovechar el autocast BF16 en el encoder; el entrenamiento se realizo en una unica RTX 5080 de 16 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en GPUs de gama baja; tambien funciona en CPU.
- Opciones de despliegue: scripts PyTorch standalone incluidos (`infer.py` para fichero/API e `infer_streaming.py` para microfono). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El diseno con chunks de 160 ms y 0 ms de lookahead adicional apunta a latencias de streaming bajas, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kanis-ASR-JA-145M (este) | 140,72 M | chunks de 160/320/640 ms y offline | ja | Apache 2.0 | Desde cero, sin NeMo, experimental |
| Whisper (variante pequena) | no disponible en la informacion | ventana fija de 30 s | multilingue | MIT (variantes abiertas) | Preentrenado a gran escala; referencia habitual en ASR |
| Parakeet / NeMo Conformer | no disponible en la informacion | streaming y offline | multilingue | no disponible | Requiere pila NeMo; el autor lo cita como referencia de la que se distancia |
| Checkpoint previo `kanis-asr-ja-145m-800h-exp` | 140,72 M (misma familia) | misma arquitectura | ja | Apache 2.0 | Entrenado con 800 h; CER estricto agregado ~14,91 puntos peor con beam=16 segun el autor |

No se dispone de datos verificados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa directa no esta disponible.

## Limitaciones y advertencias

- Modelo marcado explicitamente como experimental (`-exp`); el autor reconoce que quedan muchos retos abiertos en precision, variacion ortografica y comportamiento en streaming.
- Solo soporta japones; no hay capacidades multilingues.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- El CER estricto agregado del 12,10% sigue siendo alto para produccion en dominios exigentes; conviene evaluar por dominio antes de desplegar.
- Riesgo de errores en nombres propios, terminologia tecnica y audio con ruido o acentos no representados en el corpus de entrenamiento (ReazonSpeech, Common Voice, Kokoro, FLEURS).
- No se documentan sesgos especificos ni composicion demografica detallada del dataset; el rendimiento puede variar entre hablantes y registros.
- No se detalla el proceso de alineacion ni el filtrado del corpus, lo que limita la auditabilidad.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint experimental conviene validar estabilidad y calidad antes de integrarlo en productos.
- El identificador del repositorio (`35000h`, `145m`) no coincide con las cifras reales (30.619,30 h unicas y 140,72 M de parametros), lo que puede inducir a confusion.
- No hay soporte documentado para frameworks de serving estandar de ASR; la integracion requiere adaptar los scripts PyTorch incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PyRin/kanis-asr-ja-145m-35000h-exp
- Dataset de evaluacion: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Dataset de entrenamiento ReazonSpeech: https://huggingface.co/datasets/reazon-research/reazonspeech
- Dataset de entrenamiento FLEURS: https://huggingface.co/datasets/google/fleurs
- Checkpoint previo de la familia: https://huggingface.co/PyRin/kanis-asr-ja-145m-800h-exp
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.

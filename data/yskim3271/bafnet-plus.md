# yskim3271/BAFNet-plus

## Resumen

BAFNet+ es un modelo de mejora de voz (speech enhancement) orientado a la fusion de senal conductiva osea (bone-conducted) y senal aerea (air-conducted) con baja latencia. Lo desarrollan Yunsik Kim, Youngseok Kim y Yoonyoung Chung (POSTECH) y se publica como parte de un articulo en IEEE/ACM Transactions on Audio, Speech, and Language Processing (TASLP). El modelo resuelve un problema concreto: reconstruir voz inteligible y de calidad cuando la captura por microfono aereo esta contaminada por ruido, combinando la informacion del sensor de conduccion osea, mas robusto frente al ruido ambiente pero de menor ancho de banda.

El repositorio distribuye seis checkpoints de PyTorch correspondientes a cinco niveles de latencia algoritmica (12.5, 25, 50, 75 y 100 ms) entrenados sobre el corpus coreano TAPS, mas un punto de operacion de 50 ms entrenado sobre el corpus frances Vibravox. Ademas incluye un grafo ONNX FP32 con estado para despliegue en streaming. Con 2.782 millones de parametros y 44.73 GMACs/s a 16 kHz, es un modelo pequeno, disenable en CPU y GPU consumer, pensado para escenarios de inferencia en tiempo real.

Su relevancia actual radica en la combinacion de latencia algoritmica configurable (desde 12.5 ms), un diseno de balanceo automatico de nivel y fusion guiada por fiabilidad, y la publicacion de artefactos de despliegue reproducibles (ONNX, manifiestos SHA-256 y configuraciones autocontenidas). La licencia MIT facilita su adopcion tanto en investigacion como en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de mejora de voz multimodal con ramas de mapeo y enmascaramiento y fusion guiada por fiabilidad (detalle del backbone: no disponible) |
| Parametros totales | 2,782 M (2.782 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento en streaming por chunks; 8 frames, equivalente a 50 ms, en el punto de operacion por defecto) |
| Tipos de cuantizacion | FP32 (grafo ONNX publicado en FP32); otras cuantizaciones no disponibles |
| Idiomas soportados | Coreano (ko) y frances (fr) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.th`) y ONNX (`bafnetplus_50ms_fp32.onnx` con sidecar JSON) |

## Arquitectura y entrenamiento

BAFNet+ es un modelo multimodal de audio a audio que procesa dos senales simultaneas: la captura aerea y la captura por conduccion osea. La arquitectura se organiza en dos ramas explicitas, una rama de mapeo (`args_mapping`) y una rama de enmascaramiento (`args_masking`), que se combinan mediante un mecanismo de fusion guiada por fiabilidad junto con un modulo de balanceo automatico de nivel. El coste computacional es constante de 44.73 GMACs/s a 16 kHz para los cinco niveles de latencia de TAPS, si bien cada nivel ajusta la latencia algoritmica, el factor de compresion temporal `rho` (0.975, 0.95, 0.90, 0.84 y 0.78) y el tamano de chunk (de 2 a 16 frames).

El entrenamiento se realizo sobre dos corpus de 16 kHz: el dataset coreano TAPS (`yskim3271/Throat_and_Acoustic_Pairing_Speech_Dataset`) para los cinco niveles de latencia, y el dataset frances Vibravox (`yskim3271/vibravox_16k`) para el checkpoint `vbx_bafnetplus_50ms`. No se dispone en la informacion proporcionada de datos sobre el numero de tokens, la composicion exacta del dataset, ni si se aplico RLHF o DPO; tampoco se detalla la innovacion arquitectonica interna mas alla de las ramas y la fusion descritas. Si se documenta que el grafo ONNX de 50 ms es "stateful", es decir, mantiene estado entre llamadas, lo que habilita el procesamiento en streaming con latencia acotada. Los ficheros `config.yaml` distribuidos son autocontenidos, con las ramas embebidas y las rutas de ruido/RIR sustituidas por marcadores genericos.

## Capacidades

- Mejora de voz en streaming con fusion de senal aerea y conductiva osea, mediante balanceo automatico de nivel y fusion guiada por fiabilidad.
- Latencia algoritmica configurable en cinco niveles: 12.5, 25, 50, 75 y 100 ms, permitiendo ajustar el compromiso entre calidad y latencia.
- Procesamiento de audio a 16 kHz con chunk sizes de 2, 4, 8, 12 y 16 frames segun el nivel.
- Inferencia en tiempo real con grafo ONNX con estado, apto para despliegue fuera de PyTorch.
- Soporte multilingue limitado a coreano y frances, con checkpoints especificos por corpus.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, dado que el modelo es exclusivamente de dominio audio.

## Casos de uso

- Auriculares con microfono de conduccion osea: el modelo fusiona la senal de conduccion osea con la senal aerea para entregar voz limpia al usuario en entornos ruidosos, aprovechando el nivel de 12.5 ms si se precisa la menor latencia posible.
- Comunicaciones en entornos industriales o de trafico: el checkpoint de 50 ms, con RTF de GPU de 0.12, permite procesar en tiempo real la voz del operador mientras se atenua el ruido de maquinaria capturado por el microfono aereo.
- Telefonia y VoIP en dispositivos moviles: el grafo ONNX FP32 con estado se integra en pipelines de audio nativos, con RTF de CPU p99 de 1.11 en el nivel de 50 ms, adecuado para dispositivos sin GPU dedicada.
- Audifonos para sordera o audioprotesis: la fusion de senales permite reconstruir inteligibilidad en condiciones de relacion senal-ruido baja, con PESQ de 3.111 a -10 dB en TAPS.
- Asistentes de voz en entornos domesticos ruidosos: el modelo reduce el ruido de fondo antes de la etapa de reconocimiento de voz, mejorando la precision del ASR aguas abajo.
- Investigacion en fusion multimodal de audio: los cinco niveles de latencia permiten estudiar el compromiso latencia-calidad (PESQ de 3.369 a 12.5 ms frente a 3.501 a 100 ms) sobre el mismo backbone.
- Sistemas de grabacion para transcripcion posterior: el checkpoint de 100 ms ofrece la mayor calidad PESQ (3.501 a 0 dB) cuando no se exige tiempo real estricto.

## Benchmarks y rendimiento

Resultados en TAPS (16 kHz) por nivel de latencia:

| Modelo | Latencia alg. | rho | Chunk | PESQ 0 dB | STOI 0 dB | PESQ -10 dB | RTF GPU | RTF DSP (p99) | RTF CPU (p99) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `bafnetplus_12ms` | 12.5 ms | 0.975 | 2 frames | 3.369 | 0.953 | 3.026 | 0.46 | 1.60 (1.85) | 2.44 (2.56) |
| `bafnetplus_25ms` | 25 ms | 0.95 | 4 frames | 3.451 | 0.957 | 3.100 | 0.22 | 1.33 (1.57) | 1.84 (1.94) |
| `bafnetplus_50ms` (por defecto) | 50 ms | 0.90 | 8 frames | 3.485 | 0.959 | 3.111 | 0.12 | 0.80 (0.94) | 1.11 (1.16) |
| `bafnetplus_75ms` | 75 ms | 0.84 | 12 frames | 3.484 | 0.959 | 3.119 | 0.08 | 0.61 (0.72) | 0.93 (0.97) |
| `bafnetplus_100ms` | 100 ms | 0.78 | 16 frames | 3.501 | 0.959 | 3.161 | 0.07 | 0.52 (0.58) | 0.87 (0.90) |

Validacion cruzada en Vibravox (16 kHz), checkpoint `vbx_bafnetplus_50ms`:

| Modelo | Latencia alg. | PESQ -20 dB | PESQ -10 dB | PESQ 0 dB | PESQ +10 dB | PESQ +15 dB |
|---|---:|---:|---:|---:|---:|---:|
| `vbx_bafnetplus_50ms` | 50 ms | 2.938 | 3.168 | 3.441 | 3.770 | 3.933 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos de mejora de voz (por ejemplo, MMLU, HumanEval o GSM8K no aplican por ser un modelo de audio).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.782 M de parametros en FP32, el peso del modelo ocupa aproximadamente 11.09 MiB por checkpoint, lo que permite inferencia en memoria muy reducida.
- GPU recomendadas: no se especifican modelos concretos en la informacion; el RTF de GPU de 0.12 en el punto de 50 ms indica capacidad de tiempo real en GPU consumer, si bien no se detalla cual.
- Cabe en GPU consumer: si, dado el tamano del modelo (11.09 MiB de pesos) y el RTF de GPU inferior a 1 en todos los niveles.
- Opciones de despliegue: PyTorch (checkpoints `best.th` con `config.yaml` autocontenido) y ONNX Runtime (grafo FP32 con estado de 12.20 MiB y sidecar JSON). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que son opciones orientadas a modelos de lenguaje.
- Latencia y throughput estimados: RTF de GPU entre 0.07 y 0.46 segun nivel; RTF de CPU p99 entre 0.87 y 2.44; RTF de DSP p99 entre 0.52 y 1.60. El nivel de 50 ms es el unico con grafo ONNX publicado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas frente a otros modelos de mejora de voz con fusion de conduccion osea, como puedan ser los basados en Vibravox o Framewise. La siguiente tabla recoge unicamente las variantes internas de BAFNet+:

| Modelo | Parametros | Latencia alg. | Contexto/chunk | PESQ 0 dB | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| `bafnetplus_12ms` | 2.782 M | 12.5 ms | 2 frames | 3.369 | MIT | Hugging Face |
| `bafnetplus_50ms` | 2.782 M | 50 ms | 8 frames | 3.485 | MIT | Hugging Face + ONNX |
| `bafnetplus_100ms` | 2.782 M | 100 ms | 16 frames | 3.501 | MIT | Hugging Face |
| `vbx_bafnetplus_50ms` | 2.782 M | 50 ms | 8 frames | 3.441 (Vibravox) | MIT | Hugging Face |

Comparativa con modelos externos de la misma categoria: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al entrenarse sobre corpus de coreano y frances, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: en modelos de mejora de voz no aplica en el sentido de generacion de texto, pero existe riesgo de artefactos o distorsion en la reconstruccion de voz cuando la senal de entrada esta fuera de dominio (niveles de ruido extremos, idiomas no vistos).
- Limitaciones de contexto e idioma: solo coreano y frances; procesamiento en chunks de 2 a 16 frames, sin modelado de contexto largo mas alla del estado interno del grafo ONNX.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la condicion habitual de incluir el aviso de copyright y la licencia.
- Caveats para produccion: los checkpoints de TAPS y Vibravox son especificos por corpus, por lo que debe validarse el mapeo entre idioma de despliegue y checkpoint. El grafo ONNX publicado es solo FP32 y solo para el nivel de 50 ms; otros niveles requieren exportacion desde PyTorch. Las configuraciones incluidas usan rutas genericas (`/path/to/...`) para ruido y RIR, por lo que cualquier reevaluacion requiere reconfigurar esas rutas. La verificacion de integridad se realiza con `sha256sum -c SHA256SUMS.txt`.
- El modelo no incluye capacidades de texto, codigo ni vision; cualquier uso que las requiera debe combinarlo con componentes adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yskim3271/BAFNet-plus
- Repositorio de codigo: https://github.com/yskim3271/BAFNet-plus
- Demos de audio y espectrogramas: https://yskim3271.github.io/BAFNet-plus/
- Dataset TAPS: https://huggingface.co/datasets/yskim3271/Throat_and_Acoustic_Pairing_Speech_Dataset
- Dataset Vibravox 16k: https://huggingface.co/datasets/yskim3271/vibravox_16k
- Articulo (IEEE/ACM TASLP): referencia citada en la model card, URL no disponible
- Ficheros del repositorio: `checkpoints/*/best.th`, `checkpoints/*/config.yaml`, `onnx/bafnetplus_50ms_fp32.onnx`, `onnx/bafnetplus_50ms_fp32.onnx.json`, `SHA256SUMS.txt`, `manifest.json`

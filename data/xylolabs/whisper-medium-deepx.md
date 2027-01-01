# Xylolabs/whisper-medium-DEEPX

## Resumen

`Xylolabs/whisper-medium-DEEPX` es una version cuantizada a INT8 de `openai/whisper-medium` empaquetada como grafos DXNN para la NPU DEEPX DX-M1 y ejecutable con el runtime `dx-open-runtime`. La publica Xylolabs, un proyecto comunitario independiente (explicitamente no afiliado a DEEPX Co., Ltd.), y usa la libreria `dxrt` para el despliegue en hardware de borde. El modelo base tiene 769 millones de parametros y es un transformer encoder-decoder con 1500 millones de posiciones relativas en su arquitectura original, pero la ficha disponible no detalla la configuracion exacta de contexto.

El problema que resuelve es la ejecucion de reconocimiento automatico del habla (ASR) en tiempo real sobre una NPU de bajo consumo: el reparto es hibrido, con la NPU ejecutando el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras el host ejecuta el log-mel, las capas LayerNorm, la atencion del decoder y la decodificacion greedy. Segun las mediciones del autor, un clip de 11,065 s de LibriSpeech test-clean se transcribe en 2,687 s (RTF 0,2428) con un WER de 3,56 % sobre 500 clips, practicamente identico al FP32 de PyTorch (3,53 %).

Es relevante ahora porque demuestra que un modelo ASR de tamano medio (casi 0,8 B parametros) puede cuantizarse a INT8 para una NPU dedicada sin degradacion apreciable de precision, reduciendo el consumo de memoria del dispositivo a 1155,1 MB repartidos en 226 grafos. Comparece en un ecosistema incipiente de runtimes de borde abiertos (`dx-open-suite`, `dx-open-runtime`, `dxm1-open`) y sirve como referencia para quien necesite ASR offline en hardware no NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium, base `openai/whisper-medium`), empaquetado como grafos DXNN INT8 con ejecucion hibrida NPU/host |
| Parametros totales | No disponible en la informacion proporcionada (el base Whisper medium se situa en torno a 769 M, cifra no confirmada en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el pipeline admite audio de hasta 30 s a 16 kHz mono) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de `openai/whisper-medium`) |
| Formato de pesos | Grafos DXNN INT8 (226 grafos) para `dx-open-runtime`; repo de 1,2 GB. Incluye codigo C++20 (`src/whisper_dx.cpp`) y runtime (`src/rt/dx_open_rt.cpp`) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper medium en su forma canonica: un transformer encoder-decoder con atencion multiplicativa, pensado para transcripcion de audio de hasta 30 segundos. Esta version no reentrena el modelo; aplica cuantizacion INT8 y convierte las operaciones en 226 grafos DXNN que se ejecutan en la NPU DX-M1. El reparto de trabajo es hibrido y documentado en la card: la NPU gestiona el encoder, las proyecciones del decoder y la cabeza de vocabulario, y el host (CPU Linux) ejecuta el calculo de log-mel, las capas LayerNorm, la atencion self-attention del decoder y la decodificacion greedy. El codigo de host esta en C++20 compilado con `-O3 -std=c++20 -march=native -fopenmp`, lo que sugiere que el cuello de botella de inferencia se concentra en el host y no solo en la NPU.

En cuanto a datos de entrenamiento, la ficha no aporta informacion nueva: los pesos derivan de `openai/whisper-medium` (commit `abdf7c39ab9d`), por lo que las caracteristicas del corpus y el procedimiento de entrenamiento (ultra-large 680.000 h de audio heterogeneo, 117.000 h de transcripcion etiquetada y 125.000 h de traduccion, con fine-tuning supervisado, sin RLHF/DPO conocido) corresponden al modelo original de OpenAI, no a Xylolabs. La innovacion tecnica destacable de esta redistribucion es la fidelidad a FP32 tras cuantizar: el token output del clip de benchmark coincide con PyTorch FP32 y el WER solo empeora 0,03 puntos porcentuales.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles con transcripcion de audio de hasta 30 s a 16 kHz mono.
- Inferencia en tiempo real o casi real sobre NPU de borde (RTF 0,2428 en el benchmark: 4,1x mas rapido que tiempo real).
- Ejecucion hibrida NPU+host con el runtime `dx-open-runtime` y formato DXNN.
- Decodificacion greedy sin timestamps (la card indica explicitamente "English without timestamps").
- Modo de ejecución `WHISPER_MODE=fast` que fija unos 24 MiB de DMA fija (`ulimit -l`).
- Orquestacion automatizada del flujo completo mediante un prompt para agentes de codigo ("Run ... Follow 'Slowstart for humans' on its card").
- Salidas: `out/ids.txt` (tokens) y `out/timing.json` (tiempos por etapa).
- No dispone de capacidades de traduccion, deteccion de idioma, timestamps, tool calling, vision ni audio multilingue en esta distribucion.

## Casos de uso

- Transcripcion offline en dispositivos de borde: el modelo se ejecuta en NPU DX-M1 (1155,1 MB de memoria de dispositivo) y evita el envio de audio a la nube; adecuado para cumplimiento de privacidad en entornos sanitarios, industriales o gubernamentales con audio en ingles.
- Subtitulado asistido para video en ingles sin timestamps: dado el RTF 0,2428 (11,065 s transcritos en 2,687 s), un minuto de audio se procesa en unos 15 s en un Ryzen 5 9600X con NPU; sirve para generacion de subtitulos de borrador.
- Transcripcion en produccion con requisitos de coste: el despliegue INT8 en DX-M1 reduce la huella de memoria a 1155 MB frente a un stack FP32, permitiendo levantar varios procesos de transcripcion en un mismo equipo de borde.
- QA de audio y extraccion de palabras clave: como el WER es de 3,56 % sobre LibriSpeech test-clean (casi identico a FP32), es viable la extraccion de entidades y palabras clave sobre grabaciones de calidad moderada.
- Investigacion reproducible en hardware no NVIDIA: el proyecto sirve como banco de pruebas para cuantizacion INT8 en NPU y comparativas DXNN/FP32; la card publica el script y los parametros de medicion (2 medianas de 10 ejecuciones, dispositivo <= 70 °C).
- Prototipado con agentes de codigo: el flujo "Slowstart for humans" permite a un agente de IA descargar el repo, compilar `src/whisper_dx.cpp` y ejecutar una transcripcion en un entorno Linux con `dxm1-open`, adecuado para demos automaticas y evaluaciones de ingenieria.
- Pipeline de ASR en kioscos o terminales de atencion: con entradas de hasta 30 s mono, se integra en aplicaciones de voz por turnos donde se necesita latencia baja y no hay acceso a GPU.

## Benchmarks y rendimiento

Los datos de la card se obtuvieron en un DX-M1 M.2 (PCIe 3.0 x4, fw 2.7.6) con Ryzen 5 9600X y `dxm1-open 3.2.2`, sobre el clip de LibriSpeech test-clean `6930-75918-0004` (11,065 s) y sobre 500 clips adicionales (10.027 palabras).

| Metrica | Valor |
|---|---:|
| Tiempo del clip (11,065 s) | 2,687 s (RTF 0,2428) |
| Tiempo del encoder | 1,502 s |
| Memoria de dispositivo | 1155,1 MB (226 grafos) |
| Tokens del clip de benchmark | Igual que PyTorch FP32 |
| WER (500 clips) | 3,56 % (PyTorch FP32: 3,53 %) |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; al ser un modelo de ASR, no proceden esas metricas. El autor remite a `BENCHMARKS.md` del repo para el metodo y comparativas.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (probado en formato M.2 con PCIe 3.0 x4 y firmware 2.7.6), con 1155,1 MB de memoria de dispositivo ocupados por los 226 grafos.
- CPU host: Linux con el driver `dxm1-open` (version probada 3.2.2); el benchmark usa un Ryzen 5 9600X y el build sugiere `OMP_NUM_THREADS=6`.
- GPU dedicada: no se requiere; el modelo no esta pensado para CUDA. No hay datos de VRAM en GPU en la informacion disponible.
- GPU consumer: no aplica como requisito; la ejecucion depende de la NPU DX-M1 y del host x86. No hay cifras de compatibilidad con GPUs de consumo.
- Despliegue: `dx-open-runtime` con `dxm1-open`; compilacion directa de `src/whisper_dx.cpp` y `src/rt/dx_open_rt.cpp`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta distribucion.
- Latencia y throughput: RTF 0,2428 en el benchmark; encoder 1,502 s para el clip de 11,065 s. Con `WHISPER_MODE=fast` y `WHISPER_SPIN_US=2000` se obtienen esos tiempos.
- Memoria DMA: el modo `fast` fija unos 24 MiB de DMA fija (`ulimit -l`).
- Almacenamiento: repo de 1,2 GB para pesos y codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| `Xylolabs/whisper-medium-DEEPX` | No disponible (base Whisper medium) | Audio hasta 30 s a 16 kHz mono | Apache 2.0 | NPU DX-M1 + host Linux (`dx-open-runtime`) | INT8 DXNN; WER 3,56 % en 500 clips test-clean; RTF 0,2428 |
| `openai/whisper-medium` (FP32) | 769 M aprox. (no confirmado en la ficha) | Audio hasta 30 s | Apache 2.0 (MIT en versiones originales, no confirmado) | GPU/CPU con PyTorch/Transformers | Referencia de precision: WER 3,53 % en los mismos 500 clips |
| `openai/whisper-small` | No disponible | Audio hasta 30 s | No disponible | GPU/CPU | Alternativa mas ligera de la misma familia, sin datos en esta ficha |
| Alternativas de ASR en NPU (p. ej. distribuciones para Ascend, RKNN o Hailo) | No disponible | No disponible | No disponible | NPUs especificas | No se dispone de datos comparativos especificos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo admite ingles (`language: en`); no hay capacidad multilingue ni traduccion en esta distribucion.
- No genera timestamps: la salida es texto sin marcas temporales ("English without timestamps").
- Audio limitado a 30 s a 16 kHz mono por el pipeline ASR de Whisper medium; para audios mas largos hace falta trocear y gestionar los cortes manualmente.
- Dependencia fuerte del hardware y del driver: requiere NPU DEEPX DX-M1 y `dxm1-open` en Linux; no es portable a otros aceleradores sin reempaquetar los grafos.
- La ejecucion es hibrida: las capas LayerNorm, la atencion del decoder y la decodificacion greedy corren en CPU, por lo que los tiempos dependen del host (el benchmark emplea Ryzen 5 9600X y 6 threads OpenMP).
- La cuantizacion INT8 puede afectar a dominios acusticos fuera de LibriSpeech (ruido, acentos, jerga); la evaluacion publicada es solo sobre test-clean.
- La model card no documenta sesgos, pero al derivar de Whisper medium hereda sus sesgos conocidos de reconocimiento del habla en ingles (variacion entre acentos y vocabulario coloquial), no evaluados en esta version.
- Riesgo de alucinacion del ASR base en segmentos silenciosos o con ruido; la decodificacion greedy sin timestamps es susceptible a repeticiones en Whisper.
- La licencia Apache 2.0 (heredada de `openai/whisper-medium`) permite uso comercial; conviene revisar `NOTICE` por atribuciones y marcas registradas.
- Proyecto comunitario independiente: no esta respaldado por DEEPX Co., Ltd., por lo que el soporte depende de `XylolabsInc`.
- Luo, licencia y condiciones del runtime `dx-open-runtime`/`dxm1-open` no estan detallados en la informacion proporcionada y deben revisarse en sus repositorios antes de produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la redaccion, lo que no aporta validacion comunitaria; el proyecto es de creacion reciente (diciembre de 2026).
- No hay informacion sobre compatibilidad de firmware distinta de la probada (2.7.6) ni sobre drivers alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-medium/tree/abdf7c39ab9d0397620ccaea8974cc764cd0953e
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/whisper-medium-deepx/
- Repositorio `dx-open-suite`: https://github.com/XylolabsInc/dx-open-suite
- Repositorio `dx-open-runtime`: https://github.com/XylolabsInc/dx-open-runtime
- Driver `dxm1-open`: https://github.com/XylolabsInc/dx-open-driver
- Repositorio `tensix-bfp-gptq` (mencionado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark y metodo: `BENCHMARKS.md` dentro del repositorio de Hugging Face (enlace directo no disponible)

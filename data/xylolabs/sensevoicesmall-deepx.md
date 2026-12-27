# Xylolabs/SenseVoiceSmall-DEEPX

## Resumen

SenseVoiceSmall-DEEPX es una portación cuantizada a INT8 del modelo de reconocimiento automático de voz FunAudioLLM/SenseVoiceSmall, publicada por Xylolabs. El paquete contiene grafos DXNN compilados para el acelerador de borde DEEPX DX-M1, ejecutables mediante el runtime dx-open-runtime. En la NPU se ejecutan las 70 capas del encoder y la cabeza CTC; en el host quedan el cálculo de fbank, las LayerNorm, los taps FSMN y la decodificación CTC.

El modelo resuelve transcripción de voz en inglés sobre hardware de bajo consumo (M.2 con PCIe 3.0 x4), con un footprint de 286,3 MB en dispositivo y un RTF de 0,0144 (0,159 s para un clip de 11,065 s). Es relevante para despliegues de ASR en el borde donde no se quiere depender de GPU de servidor.

El repositorio tiene 0,3 GB, usa la librería `dxrt`, se distribuye bajo la licencia funasr-model-license-1.1 y está pensado para correr en Linux con el driver dxm1-open y el SDK dx-open-suite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con 70 capas mas FSMN y cabeza CTC (SenseVoiceSmall) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Audio de entrada de hasta 177.040 muestras a 16 kHz (11,065 s) |
| Tipos de cuantizacion | INT8 (grafos DXNN compilados para NPU) |
| Idiomas soportados | Ingles (tag `en` en el repo; el tokenizador base es multilingue chn/jpn/yue/eng/ko) |
| Licencia | funasr-model-license-1.1 (FunASR Model Open Source License Agreement v1.1) |
| Formato de pesos | Grafos DXNN (INT8) para DEEPX DX-M1; repo de 0,3 GB |
| Libreria / runtime | dxrt, dx-open-runtime, driver dxm1-open |
| Modelo base | FunAudioLLM/SenseVoiceSmall (commit 3847d57b6bdf) |

## Arquitectura y entrenamiento

La red sigue la arquitectura SenseVoiceSmall: un encoder con 70 capas y mecanismos FSMN (Feedforward Sequential Memory Networks) seguido de una cabeza CTC para la salida de tokens. En esta portación, la NPU DX-M1 ejecuta íntegramente el encoder y la cabeza CTC en INT8, mientras que el host se encarga del front-end (fbank), las LayerNorm, los taps FSMN y la decodificación CTC. El pipeline de inferencia se compila como un binario C++20 (`whisper_dx`) que enlaza con `dx_open_rt.cpp` y requiere OpenMP y el driver dxm1-open.

No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base se entrenó con RLHF o DPO. La única información técnica de entrenamiento derivada es que la cuantización INT8 mantiene la calidad del FP32 del modelo original (WER 5,30 % frente a 5,39 %).

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés mediante tokens CTC y tokenizador SentencePiece (chn_jpn_yue_eng_ko_spectok.bpe.model).
- Decodificación CTC con limpieza de etiquetas especiales tipo `<|...|>` en la salida.
- Ejecución de la inferencia del encoder y la cabeza CTC en NPU DX-M1 con cuantización INT8.
- Procesado offline de clips de audio en formato 16 kHz mono.
- Compatibilidad con modos de ejecución `WHISPER_MODE=fast` y ajuste de `WHISPER_SPIN_US`/`OMP_NUM_THREADS` para latencia y uso de DMA.
- ITN (inverse text normalization) desactivado en el flujo de quickstart.
- Habilidades de diarización, traducción, tool calling o agentes: no disponibles en esta portación (el perfil es estrictamente ASR).

## Casos de uso

- Transcripción embebida en dispositivos de borde: integrar el binario `whisper_dx` en equipos con DX-M1 para transcribir clips cortos (<= 11 s) con RTF 0,0144 y sin GPU de servidor.
- Dictado por voz offline en aplicaciones de escritorio o industriales con Windows/Linux embebido: el flujo de quickstart acepta audio 16 kHz mono y produce tokens decodificables con el tokenizador SentencePiece.
- Pipelines de voz a texto en kioscos o puntos de atención: el bajo consumo de memoria (286,3 MB en dispositivo) permite ejecutar ASR junto a otros servicios en el mismo sistema.
- Evaluación de calidad de cuantización INT8: usar los grafos DXNN como referencia para comparar WER frente al modelo FP32 en despliegues reales.
- Investigación en ASR de borde: servir como ejemplo reproducible (benchmarks sobre 76 clips y clip de referencia 6930-75918-0004) para medir latencia y throughput de una NPU M.2.
- Sistemas de accesibilidad con requisitos de privacidad: procesar audio localmente en el dispositivo sin enviar grabaciones a la nube.
- Prototipado de asistentes de voz con SentencePiece: generar `out/ids.txt` y decodificar en Python para integrarse en aplicaciones mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), CPU Ryzen 5 9600X y `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip `6930-75918-0004` (11,065 s), y WER sobre 76 clips (<= 11,065 s, 1.150 palabras):

| Metrica | Valor |
|---|---|
| Tiempo del clip (11,065 s) | 0,159 s (RTF 0,0144) |
| Tiempo del encoder | 0,143 s |
| Memoria en dispositivo | 286,3 MB (211 grafos) |
| Tokens del clip de benchmark | igual que PyTorch FP32 |
| WER (76 clips) | 5,30 % (PyTorch FP32: 5,39 %) |

## Requisitos de hardware

- Acelerador: NPU DEEPX DX-M1 en módulo M.2 (PCIe 3.0 x4), firmware 2.7.6.
- Memoria en dispositivo: aproximadamente 286,3 MB para 211 grafos DXNN.
- Memoria DMA: con `WHISPER_MODE=fast` se reserva un pin de unos 19 MiB de DMA (revisar `ulimit -l`).
- Driver y SDK: `dxm1-open` 3.2.2 y `XylolabsInc/dx-open-suite` / `dx-open-runtime` sobre Linux.
- CPU o GPU: no están soportadas por esta portación; el host ejecuta fbank, LayerNorm, taps FSMN y decodificación CTC.
- Compilación: `g++ -O3 -std=c++20 -march=native -fopenmp` y OpenMP con `OMP_NUM_THREADS=6`.
- Opciones de despliegue: binario `whisper_dx` con el runtime dx-open-runtime o el Model Zoo de Xylolabs.
- Latencia y throughput: 0,159 s por clip de 11,065 s (RTF 0,0144); no se publican más cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall-DEEPX | Encoder INT8 + cabeza CTC, NPU DX-M1 | no disponible | 11,065 s (177.040 muestras a 16 kHz) | funasr-model-license-1.1 | Hugging Face (Xylolabs) |
| FunAudioLLM/SenseVoiceSmall | Encoder transformer + FSMN + CTC en FP32, modelo base | no disponible | no disponible | funasr-model-license-1.1 | Hugging Face (FunAudioLLM) |
| whisper.cpp / modelos Whisper cuantizados | ASR en CPU/GPU | no disponible | no disponible | no disponible en la informacion proporcionada | GitHub/Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la principal diferencia documentada frente al base es el soporte INT8 en NPU DX-M1, 286,3 MB en dispositivo y el WER 5,30 % frente a 5,39 % del FP32.

## Limitaciones y advertencias

- Idioma: el paquete etiqueta solo inglés (`language: en`); aunque el tokenizador base es multilingüe, no hay evidencia de que el INT8 DXNN conserve las demás lenguas.
- Longitud de audio: el flujo requiere padding a exactamente 177.040 muestras (11,065 s); clips más largos no están contemplados tal cual.
- Front-end en host: fbank, LayerNorm, taps FSMN y decodificación CTC se ejecutan en CPU, por lo que parte de la latencia depende del host.
- Licencia: FunASR Model Open Source License Agreement v1.1, con condiciones propias (`license_name: funasr-model-license-1.1`); conviene revisar el texto antes de uso comercial.
- Dependencia de hardware: solo funciona con NPU DEEPX DX-M1, firmware compatible (2.7.6) y driver `dxm1-open`; no es portable a GPU o CPU sin recompilación.
- Riesgo de alucinación y sesgos: no hay datos publicados sobre sesgos ni comportamiento fuera de dominio en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el mantenimiento y el soporte de terceros no están garantizados.
- Marcas: proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-DEEPX
- Modelo base (FunAudioLLM/SenseVoiceSmall): https://huggingface.co/FunAudioLLM/SenseVoiceSmall/tree/3847d57b6bdf2dd8875cb1508d2af43d80a16bf7
- Model Zoo (run guide): https://modelzoo.xylolabs.com/m/sensevoicesmall-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia y BENCHMARKS.md en el repositorio del modelo (rutas relativas al repo de Hugging Face).

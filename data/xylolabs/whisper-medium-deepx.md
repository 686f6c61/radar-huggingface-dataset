# Xylolabs/whisper-medium-DEEPX

## Resumen

whisper-medium-DEEPX es una version cuantizada a INT8 de openai/whisper-medium, publicada por Xylolabs como grafos DXNN empaquetados para la NPU DEEPX DX-M1. El modelo resuelve el reconocimiento automatico de voz (ASR) en entornos de borde, ejecutando el encoder, las proyecciones del decoder y la cabeza de vocabulario en la NPU y dejando en el host el log-mel, LayerNorm, la atencion del decoder y la decodificacion greedy.

El repositorio ocupa 1,2 GB y contiene 226 grafos que consumen 1155,1 MB de memoria en dispositivo. La licencia Apache 2.0 hereda de openai/whisper-medium, y el pipeline es automatic-speech-recognition con soporte declarado unicamente para ingles.

Su relevancia actual radica en que demuestra que un Whisper medium de ~769 M de parametros puede ejecutarse con calidad practicamente identica a FP32 (WER de 3,56% frente a 3,53% en 500 clips de LibriSpeech test-clean) sobre una NPU de bajo consumo conectada por PCIe 3.0 x4, con un RTF de 0,2428 en el clip de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) cuantizado a INT8 como grafos DXNN |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base openai/whisper-medium tiene ~769 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la ventana de audio de Whisper es de 30 s por segmento) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN para DEEPX DX-M1 (repositorio de 1,2 GB, 226 grafos) |
| Libreria / runtime | dxrt con dx-open-runtime (C++20, Linux, driver dxm1-open) |
| Tamano del repositorio | 1,2 GB |
| Modelo base | openai/whisper-medium (revision abdf7c39ab9d) |

## Arquitectura y entrenamiento

Se trata de un artefacto de cuantizacion, no de un modelo entrenado desde cero. La arquitectura subyacente es la de Whisper medium, un transformer encoder-decoder con entrada de espectrograma log-mel, disenado por OpenAI para transcripcion de voz. Xylolabs ha convertido los pesos originales a INT8 y los ha compilado en 226 grafos DXNN ejecutables sobre la NPU DEEPX DX-M1.

La particion de trabajo es hibrida: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras que el host (CPU) ejecuta el preprocesado log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de RLHF/DPO, ya que el autor no entrena el modelo y la model card no documenta el procedimiento de calibracion de la cuantizacion. Se conoce la revision exacta del modelo base (abdf7c39ab9d), lo que permite trazabilidad completa.

## Capacidades

- Reconocimiento automatico de voz en ingles sobre audio mono de 16 kHz, con clip recomendado de hasta 30 s.
- Transcripcion sin marcas de tiempo (la documentacion indica explicitamente "English without timestamps").
- Ejecucion acelerada del encoder y del head del decoder en NPU DX-M1, con decodificacion greedy en host.
- Decodificacion de tokens con WhisperTokenizer de openai/whisper-medium para recuperar el texto desde `ids.txt`.
- Modo de ejecucion `WHISPER_MODE=fast` que fija aproximadamente 24 MiB de DMA (requiere ajustar `ulimit -l`).

## Casos de uso

- Transcripcion en dispositivos de borde: el modelo ejecuta el encoder en la NPU DX-M1 con un RTF de 0,2428, adecuado para procesar voz en tiempo real en sistemas embebidos sin GPU.
- Cumplimiento de requisitos de privacidad: al no delegar el audio a la nube, permite procesar dictados y llamadas localmente en equipos con NPU, reduciendo la exposicion de datos.
- Procesado por lotes de audios cortos en ingles: con 226 grafos y 1155,1 MB de memoria de dispositivo, se pueden encadenar clips de hasta 30 s en pipelines locales.
- Integracion en aplicaciones de C++/Linux: el quickstart compila `whisper_dx.cpp` con g++ y genera `out/timing.json` e `ids.txt`, facil de envolver en servicios industriales.
- Prototipado de ASR en hardware DEEPX: sirve como referencia para validar el driver dxm1-open y el runtime dx-open-runtime antes de desplegar modelos propios.
- Evaluacion comparativa de cuantizacion INT8: el reparto NPU/host y el WER de 3,56% frente al 3,53% en FP32 permiten evaluar el impacto de INT8 en la precision de transcripcion.

## Benchmarks y rendimiento

Los resultados publicados en la model card fueron medidos en una DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6) con un Ryzen 5 9600X y dxm1-open 3.2.2, con media de 2 medianas de 10 ejecuciones a temperatura de dispositivo igual o inferior a 70 °C.

| Metrica | Valor |
|---|---|
| Tiempo del clip de 11,065 s | 2,687 s (RTF 0,2428) |
| Tiempo del encoder | 1,502 s |
| Memoria de dispositivo | 1155,1 MB (226 grafos) |
| Tokens del clip de benchmark | Igual que PyTorch FP32 |
| WER (500 clips de LibriSpeech test-clean) | 3,56% |
| WER de referencia PyTorch FP32 | 3,53% |

El clip de referencia es `6930-75918-0004` de LibriSpeech test-clean, y la evaluacion de WER se hizo sobre 500 clips adicionales (10.027 palabras). No hay resultados publicados para otros benchmarks (MMLU, HumanEval, GSM8K, etc.), ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- NPU requerida: DEEPX DX-M1 en formato M.2 con enlace PCIe 3.0 x4 (firmware 2.7.6 en las pruebas publicadas).
- Memoria de dispositivo: 1155,1 MB para los 226 grafos DXNN.
- Driver y runtime: dxm1-open 3.2.2 y dx-open-runtime, ambos con soporte Linux.
- CPU host: cualquier CPU Linux con compilador C++20 y soporte de OpenMP; las pruebas se hicieron con un Ryzen 5 9600X y `OMP_NUM_THREADS=6`.
- No cabe en GPU de consumo: el artefacto esta compilado para NPU DEEPX, no para CUDA ni ROCm.
- Opciones de despliegue: la unica via documentada es `whisper_dx` (C++20) del repositorio dx-open-suite; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 2,687 s para un clip de 11,065 s (RTF 0,2428), con 1,502 s dedicados al encoder.
- DMA: con `WHISPER_MODE=fast` se reservan aproximadamente 24 MiB de DMA, lo que exige ajustar `ulimit -l`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Hardware objetivo | WER (LibriSpeech test-clean) | Licencia |
|---|---|---|---|---|---|
| whisper-medium-DEEPX | Base ~769 M (no disponible en la ficha del autor) | INT8 DXNN | DEEPX DX-M1 | 3,56% (500 clips) | Apache 2.0 |
| openai/whisper-medium | ~769 M | FP32 | GPU/CPU | 3,53% (mismos 500 clips, referencia PyTorch FP32) | Apache 2.0 |
| Otras cuantizaciones INT8 de Whisper medium | No disponible | INT8 | No disponible | No disponible | No disponible |

No se dispone de comparativas publicadas frente a otras verificaciones de Whisper medium cuantizado ni frente a alternativas ASR de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo esta soportado el ingles; no se declara ni valida capacidad multilingue.
- No se genera salida con marcas de tiempo ("English without timestamps").
- El reparto NPU/host deja la atencion del decoder y la decodificacion greedy en CPU, por lo que la latencia depende tambien del host.
- La decodificacion es greedy, sin busqueda por haz ni opciones de rescoring.
- Exige hardware DEEPX DX-M1 y driver propietario dxm1-open; no es portable a GPU ni a otros aceleradores.
- El proyecto es comunitario e independiente: la model card aclara que no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd., y que DEEPX y DX-M1 son marcas de dicha compania.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente ni comunidad que reporte incidencias.
- Riesgo de alucinacion heredado del modelo base Whisper sobre audio con ruido, musica o silencios largos; no se documenta ninguna mitigacion especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el fichero NOTICE y las atribuciones del modelo base openai/whisper-medium.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-medium-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-medium/tree/abdf7c39ab9d0397620ccaea8974cc764cd0953e
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-medium-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/whisper-large-v3-turbo-DEEPX

## Resumen

whisper-large-v3-turbo-DEEPX es una conversión a grafos INT8 DXNN del modelo openai/whisper-large-v3-turbo (commit 41f01f3fe87f) preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El objetivo no es mejorar la precisión del modelo original, sino hacer viable la inferencia de reconocimiento automático de voz (ASR) Whisper en hardware de borde con aceleración NPU, reduciendo el coste computacional y la memoria respecto a PyTorch FP32.

La partición del cómputo es híbrida: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza de vocabulario (vocab head), mientras que la CPU host se encarga del log-mel, LayerNorm, la atención del decoder y la decodificación greedy. El paquete ocupa 1,3 GB en el repositorio e incluye 94 grafos DXNN que consumen 1113,7 MB de memoria de dispositivo.

Es relevante ahora porque demuestra un flujo completo de despliegue de Whisper en NPU de borde con un ejemplo de compilación en C++20 (src/whisper_dx.cpp) y resultados medidos: RTF de 0,2641 sobre un clip de 11,065 s y WER del 3,16 % en 100 clips de LibriSpeech test-clean, ligeramente mejor que el 3,52 % de la referencia PyTorch FP32 en el mismo conjunto. El modelo está limitado a inglés y a audio de hasta 30 s a 16 kHz mono, sin timestamps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) convertido a grafos DXNN INT8 para NPU DEEPX DX-M1 |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de entrada de hasta 30 s a 16 kHz mono |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | grafos DXNN (94 grafos) para dx-open-runtime; artefactos auxiliares del paquete en repo de 1,3 GB |

## Arquitectura y entrenamiento

El modelo base openai/whisper-large-v3-turbo es un transformer encoder-decoder para ASR con atención estándar y decodificación autoregresiva. Xylolabs no reentrena los pesos: cuantiza a INT8 y convierte el modelo en 94 grafos DXNN ejecutables en DX-M1. La ejecución se reparte entre dispositivos: el encoder completo, las proyecciones del decoder y la cabeza de vocabulario corren en NPU; el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy corren en el host. El paquete incluye el código fuente whisper_dx.cpp que orquesta las llamadas al runtime (src/rt/dx_open_rt.cpp) y el vector de tokens de salida.

No se proporcionan datos de entrenamiento, composición del dataset ni detalles de RLHF o DPO: el modelo hereda el entrenamiento de openai/whisper-large-v3-turbo. La innovación técnica destacable de esta conversión es el reparto CPU/NPU y el uso de un modo "fast" (WHISPER_MODE=fast) que fija aproximadamente 24 MiB de DMA mediante ulimit -l, además de una estrategia de spin (WHISPER_SPIN_US=2000) y número de hilos OpenMP configurable (OMP_NUM_THREADS=6).

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés sobre audio de hasta 30 segundos a 16 kHz mono.
- Transcripción a texto sin timestamps.
- Ejecución acelerada en NPU DEEPX DX-M1 mediante dx-open-runtime y grafos DXNN.
- Integración con flujos de agentes mediante el prompt de "quickstart" o el run guide del model zoo.
- Inferencia offline en borde con bajo consumo de memoria de dispositivo (1113,7 MB).
- No se documentan capacidades de traducción, identificación de idioma, timestamps, tool calling, agentes multi-paso ni visión.

## Casos de uso

- Transcripción en dispositivos de borde con NPU DEEPX DX-M1: el modelo permite procesar clips cortos (hasta 30 s) de audio inglés en local, con una RTF medida de 0,2641, sin depender de servicios en la nube.
- Subtitulado o dictado de voz en tiempo real aproximado: en un clip de 11,065 s la inferencia tarda 2,922 s (encoder 2,640 s), por lo que es adecuado para dictado por lotes o turnos cortos en aplicaciones de asistencia por voz.
- Verificación de calidad ASR en pipelines de test: el paquete incluye out/timing.json y la evaluación WER sobre 100 clips de LibriSpeech test-clean (2.186 palabras), útil como referencia de regresión en integraciones de borde.
- Prototipado en C++20 sobre Linux: el quickstart compila src/whisper_dx.cpp en menos de 30 s con g++ -O3 -std=c++20 y OpenMP, lo que facilita integrar el modelo en servicios nativos o sistemas embebidos.
- Investigación en cuantización y despliegue NPU: al provenir de un modelo base concreto (commit 41f01f3fe87f) y documentar la partición NPU/host, sirve como caso de estudio reproducible para evaluar el impacto de INT8 en Whisper.
- Integración en flujos automatizados con agentes: el prompt de "quickstart with agents" y el model zoo permiten que herramientas de codificación ejecuten el pipeline completo de descarga, compilación y decodificación de forma automatizada.

## Benchmarks y rendimiento

Datos publicados en la model card para DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, dxm1-open 3.2.2: mediana de 10 ejecuciones sobre el clip LibriSpeech test-clean 6930-75918-0004 de 11,065 s y WER de corpus sobre otros 100 clips test-clean (2.186 palabras).

| Metrica | Valor |
|---|---|
| Tiempo de clip de 11,065 s | 2,922 s (RTF 0,2641) |
| Tiempo de encoder | 2,640 s |
| Memoria de dispositivo | 1113,7 MB (94 grafos) |
| Tokens del clip de benchmark | iguales que PyTorch FP32 |
| WER en 100 clips test-clean | 3,16 % (PyTorch FP32: 3,52 %) |

Los estándares de benchmarks generales de ASR/LLM (MMLU, HumanEval, GSM8K, WER global multilingüe) no están disponibles en la información proporcionada.

## Requisitos de hardware

- NPU: DEEPX DX-M1 en formato M.2 con interfaz PCIe 3.0 x4, firmware 2.7.6 y driver dxm1-open (probado con dxm1-open 3.2.2).
- Memoria de dispositivo: 1113,7 MB para los 94 grafos DXNN.
- DMA: el modo WHISPER_MODE=fast fija aproximadamente 24 MiB de DMA (requiere ulimit -l adecuado).
- CPU host: no se especifica un mínimo, pero el benchmark utilizó un Ryzen 5 9600X; el host ejecuta log-mel, LayerNorm, atención del decoder y decodificación greedy, por lo que el rendimiento de CPU afecta al total.
- No aplica a GPU convencionales (A100, H100, RTX 4090): la ejecución depende de la NPU DX-M1.
- Opciones de despliegue: compilación nativa de src/whisper_dx.cpp con g++ (C++20) y OpenMP; runtime dx-open-runtime; guía del model zoo de Xylolabs. No se documentan despliegues vía vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF 0,2641 sobre un clip de 11,065 s; no disponible para otros tamaños de audio ni para lotes.

## Comparativa con modelos similares

| Modelo | Hardware objetivo | Cuantizacion | Idiomas | Licencia | Datos |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-DEEPX | NPU DEEPX DX-M1 + host CPU | INT8 (DXNN) | en | MIT | RTF 0,2641; WER 3,16 % (100 clips) |
| openai/whisper-large-v3-turbo (FP32) | GPU/CPU | FP32 | multi | MIT | WER 3,52 % en el mismo conjunto según la model card |
| openai/whisper-large-v3-turbo (cuantizado INT8 estándar) | GPU/CPU | INT8 | multi | MIT | no disponible en la informacion proporcionada |
| Otros modelos ASR para NPU de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otras alternativas específicas para NPU DX-M1 en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no se documenta soporte multilingüe aunque el modelo base lo soporte.
- Solo transcripción sin timestamps y con audio de hasta 30 s a 16 kHz mono; clips más largos requieren segmentación externa.
- La decodificación greedy del host no realiza búsqueda en haz ni ajuste de prompts especiales.
- La cuantización INT8 introduce un error numérico pequeño: en la evaluación publicada el WER fue inferior al FP32 (3,16 % frente a 3,52 %) sobre 100 clips, pero se trata de un único conjunto de inglés leído (LibriSpeech test-clean) y puede no generalizar a otros dominios, acentos o ruido.
- La dependencia de la NPU DX-M1, del driver dxm1-open y del firmware 2.7.6 limita la portabilidad a ese hardware.
- Licencia MIT, incluye NOTICE; verificar el cumplimiento de las obligaciones de atribución.
- El proyecto es independiente de DEEPX Co., Ltd. y no cuenta con su respaldo oficial; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Repositorio recién publicado (creado el 2026-12-15, 0 descargas y 0 likes en el momento de la consulta): validación en producción limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia y avisos: LICENSE y NOTICE (en el repositorio de Hugging Face)

# tevkan/GigaAM-v4-CTC-XDNA2

## Resumen

GigaAM-v4-CTC-XDNA2 es una compilación experimental del modelo de reconocimiento automático del habla (ASR) GigaAM v4 en su variante CTC, adaptada para ejecutarse en las NPU XDNA 2 integradas en los procesadores AMD Ryzen AI. El modelo original lo desarrolla ai-sage, mientras que esta portabilidad a NPU la publica el usuario tevkan bajo licencia MIT. Su propósito es ofrecer dictado y transcripción local de audio en ruso e inglés sin depender de GPU dedicada ni de servicios en la nube.

Técnicamente se trata de un modelo basado en arquitectura Zapformer: un frontend convolucional, 19 capas Zapformer y una cabeza CTC ejecutadas conjuntamente como un único grafo XRT Full ELF sobre la NPU. El preprocesado log-mel y la decodificación CTC se realizan en el host. Se distribuye en cuatro grafos de capacidad fija que cubren grabaciones de hasta 5, 10, 20 y 30 segundos, con un tamaño total de repositorio de 2,8 GB y pesos en BF16.

Su relevancia radica en que demuestra inferencia ASR local sobre NPU de PC en Windows 11 (probado en un Ryzen AI 9 465), con resultados de WER comparables a la ejecución en CPU pero con menor consumo energético y de CPU, lo que abre la puerta a asistencia de dictado continua y de bajo consumo en portátiles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer: frontend convolucional + 19 capas Zapformer + cabeza CTC, compilado como grafo único XRT Full ELF |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (capacidades de audio fijas de 5, 10, 20 y 30 s) |
| Tipos de cuantización | BF16 en NPU; INT8 en CPU (comparativo en benchmarks) |
| Idiomas soportados | Ruso y inglés |
| Licencia | MIT |
| Formato de pesos | XRT Full ELF + `scratch.bin` (buffer de pesos/workspace); modelo base también disponible en ONNX; repo de 2,8 GB |

## Arquitectura y entrenamiento

El modelo se apoya en GigaAM v4, un sistema ASR con arquitectura Zapformer. Esta compilación concreta empaqueta el frontend convolucional, 19 capas Zapformer y la cabeza CTC en un único grafo XRT Full ELF que se ejecuta en la NPU XDNA 2 de AMD. El preprocesado log-mel y la decodificación CTC se mantienen en el host. La construcción del grafo usa AMD IRON mediante el SDK FastFlow, con ejecución XRT.

La compilación se deriva del modelo `ai-babai/gigaam-v4-onnx` (rama `ctc-e2e`, MIT), a su vez derivado de `ai-sage/GigaAM-v4`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de alineamiento como RLHF o DPO; estos datos corresponden al modelo original y no se reproducen en esta ficha. Esta variante implementa únicamente CTC offline: RNN-T y la inferencia streaming con estado quedan fuera de su alcance. Los grafos tienen tamaños fijos con enmascaramiento en tiempo de ejecución para entradas más cortas, y la API predictiva permite preparar un grafo mayor mientras se graba audio.

## Capacidades

- Reconocimiento automático del habla offline en ruso e inglés.
- Transcripción de audio mono 16 kHz PCM16 WAV de hasta 30 segundos por inferencia en los grafos fijos; audios más largos requieren segmentación.
- Decodificación CTC ejecutada en el host.
- Ejecución en NPU XDNA 2 (Ryzen AI) mediante runtime XRT, con pesos en BF16.
- Interfaz Python (`GigaAM`, método `transcribe_wav`) y script de ejemplo `examples/transcribe.py`.
- Preparación predictiva de grafos de mayor capacidad durante la grabación.
- No dispone de soporte de tool calling, agentes, visión, audio generativo ni streaming con estado.

## Casos de uso

- Dictado en tiempo real en portátiles Ryzen AI: la API predictiva permite preparar el grafo de 30 s mientras se graba, de modo que la transcripción se obtiene al terminar el fragmento sin depender de la nube y con menor consumo que en CPU.
- Transcripción local de notas de voz en ruso o inglés: los grafos de 5 s y 10 s cubren mensajes cortos con WER de referencia de ~4 % en ruso y ~6,7 % en inglés (FLEURS).
- Asistentes de voz en escritorio: la ejecución en NPU libera CPU y GPU para otras tareas, con aproximadamente 52× menos tiempo de CPU por segundo de audio que la ejecución en CPU según las pruebas del autor.
- Procesado por lotes de audios cortos sin GPU: pueden ejecutarse en máquinas con Ryzen AI sin tarjeta gráfica dedicada, usando el runtime XRT.
- Aplicaciones de accesibilidad y subtitulado de clips cortos: la combinación de bajo consumo y WER competitivo permite subtitular fragmentos de hasta 30 s en equipos de consumo.
- Investigación y experimentación con compilación de modelos ASR para NPU: el repositorio documenta el uso de AMD IRON y FastFlow, sirviendo como referencia para portar otros modelos a XDNA 2.
- Integración como módulo de transcripción en herramientas de productividad en Windows 11, como el proyecto de dictado Sotto/Typee donde fue compilado y probado.

## Benchmarks y rendimiento

Resultados pareados en 300 grabaciones rusas y 300 inglesas del conjunto de test FLEURS:

| Idioma | WER INT8 CPU | WER BF16 NPU | CER NPU |
|---|---:|---:|---:|
| Ruso | 4,20 % | 4,03 % | 1,31 % |
| Inglés | 6,53 % | 6,72 % | 2,69 % |

Métricas de latencia y consumo reportadas por el autor:

| Escenario | CPU | NPU |
|---|---:|---:|
| Audio de 30 s, modo Best performance | 521 ms | 740 ms |
| Audio de 30 s, ASUS Balanced (grafo preparado) | 965 ms | 751 ms |
| Prueba continua de 5 min en Balanced | Referencia | +11,1 % de audio procesado; ~52× menos tiempo de CPU por segundo de audio |
| Energía estimada por minuto de audio (ASUS Performance) | 35,1 J | 19,7 J (Balanced) / 22,1 J (Turbo) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- NPU integrada AMD Ryzen AI XDNA 2, con controlador AMD NPU y runtime XRT instalado.
- Sistema probado: Windows 11 con Ryzen AI 9 465 (los grafos de los cuatro tamaños ocupan aproximadamente 2,62 GiB).
- VRAM estimada: no disponible (la inferencia principal ocurre en NPU; requiere memoria compartida del sistema para el grafo y el buffer `scratch.bin`).
- No requiere GPU dedicada; la comparativa de CPU usa cuantización INT8.
- Despliegue mediante el runtime XRT y el paquete Python del repositorio; no se indican soportes para vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo de lenguaje generativo.
- Latencia de 740–751 ms para audio de 30 s en NPU y 521 ms en CPU en modo Best performance; el throughput depende del tamaño de grafo preparado.
- Es necesario mantener juntos el ELF y `scratch.bin` de cada par de grafo.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Ejecución | Rendimiento FLEURS (WER ruso / inglés) |
|---|---|---|---|---|---|
| GigaAM-v4-CTC-XDNA2 (esta ficha) | Zapformer + CTC, compilado para XDNA 2 | ru, en | MIT | NPU XDNA 2 (XRT), CPU INT8 | 4,03 % / 6,72 % (NPU BF16); 4,20 % / 6,53 % (CPU INT8) |
| GigaAM-v4 (ai-sage) | Zapformer ASR | ru (y otros no detallados) | MIT (según el repo base) | GPU/CPU | No disponible en la información proporcionada |
| gigaam-v4-onnx (ai-babai) | ONNX CTC, modelo base de esta compilación | ru, en | MIT | CPU/ONNX Runtime | No disponible |

No se dispone de datos comparativos de otros modelos ASR (por ejemplo Whisper) en la información proporcionada.

## Limitaciones y advertencias

- Es una compilación experimental: probada en Windows 11 con un Ryzen AI 9 465, sin garantía de compatibilidad con otros modelos de NPU ni sistemas operativos.
- Solo cubre reconocimiento CTC offline; no implementa RNN-T ni inferencia streaming con estado.
- Los grafos tienen tamaños fijos (5, 10, 20 y 30 s) con enmascaramiento para entradas más cortas; audios más largos requieren segmentación manual o preparación previa de un grafo mayor.
- Comparativa de rendimiento limitada: el WER en inglés es ligeramente peor en NPU (6,72 %) que en CPU (6,53 %).
- Las mediciones de energía son aproximadas, basadas en telemetría de batería con una entrada de audio fija repetida; el propio autor detalla limitaciones metodológicas.
- Cobertura lingüística restringida a ruso e inglés; no hay datos sobre sesgos, alucinación de transcripciones ni comportamiento con acentos o ruido.
- Al ser un derivado de GigaAM v4, las limitaciones del modelo original (datos de entrenamiento, sesgos) no se detallan en la información disponible.
- Licencia MIT, permisiva para uso comercial, pero debe verificarse el cumplimiento de la atribución a ai-sage y ai-babai indicada en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tevkan/GigaAM-v4-CTC-XDNA2
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Compilación ONNX de origen: https://huggingface.co/ai-babai/gigaam-v4-onnx/tree/d39e2a200f596315acef7003d246b65a73e9a327/ctc-e2e
- AMD IRON: https://github.com/amd/IRON
- Documentación de instalación del repositorio: `docs/setup.md`
- Metodología y resultados de benchmarks: `docs/benchmarks.md`
- Fuentes y licencias: `docs/source.md`
- Script de ejemplo: `examples/transcribe.py`

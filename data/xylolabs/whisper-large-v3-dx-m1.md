# Xylolabs/whisper-large-v3-DX-M1

## Resumen

`whisper-large-v3-DX-M1` es una compilación en grafos DXNN con cuantización INT8 de `openai/whisper-large-v3`, publicada por Xylolabs para su ejecución sobre la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. No es un modelo entrenado desde cero: es una conversión del checkpoint oficial de Whisper large-v3 (identificado como `06f233fe06e7`) a un formato propietario de compilación (`dxrt`) orientado a inferencia en hardware de borde.

La conversión reparte el cómputo entre NPU y CPU: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras que el host ejecuta el cálculo log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El resultado es un paquete de 2,1 GB con 237 grafos y un consumo de memoria de dispositivo de 1920,2 MB.

Su relevancia es acotada pero concreta: permite ejecutar reconocimiento automático de voz de calidad Whisper large-v3 en una NPU de bajo consumo (M.2 PCIe 3.0 x4) con una tasa de tiempo real de 0,407 (4,504 s para un clip de 11,065 s) y un WER de 2,84 % en 100 clips de LibriSpeech test-clean, ligeramente mejor que los 3,06 % del modelo en PyTorch FP32. La contrapartida es que la model card documenta únicamente inglés y decodificación sin timestamps.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder) compilado como grafos DXNN INT8 |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el quickstart indica audio de 16 kHz mono de hasta 30 s) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de openai/whisper-large-v3) |
| Formato de pesos | Grafos DXNN (`dxrt`), 237 grafos, 1920,2 MB en dispositivo; repo de 2,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es `openai/whisper-large-v3`, un transformer encoder-decoder para reconocimiento automático de voz. La versión publicada por Xylolabs no aplica entrenamiento adicional: es una cuantización a INT8 y compilación a grafos DXNN. La partición de ejecución es explícita en la documentación: encoder, proyecciones del decoder y cabeza de vocabulario se ejecutan en la NPU DX-M1 con `dx-open-runtime`; el cálculo log-mel, las LayerNorm, la atención del decoder y la decodificación greedy se ejecutan en el host.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la model card original de `openai/whisper-large-v3` y no se reproporcionan aquí. Tampoco se documenta la receta de calibración empleada para la cuantización INT8, más allá de que el benchmark reporta tokens de salida idénticos a PyTorch FP32 en el clip de referencia.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés sobre audio de 16 kHz mono de hasta 30 segundos en el flujo de ejemplo.
- Decodificación greedy sin timestamps en el flujo proporcionado (`out/ids.txt`).
- Uso directo del tokenizer de `openai/whisper-large-v3` (versión de `transformers` con `tokenizers<1`) para decodificar los IDs generados.
- Ejecución asistida por NPU con partición híbrida NPU/host vía `dx-open-runtime` y driver `dxm1-open`.
- Modo de operación `WHISPER_MODE=fast` que fija aproximadamente 24 MiB de DMA (`ulimit -l`).
- No se documentan en la información disponible soporte de tool calling, capacidades de agente, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Reconocimiento de voz en tiempo real en dispositivos de borde: el modelo procesa un clip de 11,065 s en 4,504 s (RTF 0,4070) sobre DX-M1 M.2 PCIe 3.0 x4, lo que permite transcripción por debajo de tiempo real en equipos embebidos con NPU.
- Transcripción por lotes en kioscos o terminales industriales: el paquete de 2,1 GB y los 1920,2 MB de memoria de dispositivo encajan en una NPU de bajo consumo, útil para digitalizar notas de voz o comunicaciones de campo.
- Integración en pipelines C++ existentes: el quickstart compila `src/whisper_dx.cpp` con g++ (C++20, OpenMP) y enlaza `dx_open_rt.cpp`, lo que permite incrustar el ASR en binarios nativos sin dependencias de Python en tiempo de ejecución.
- Transcripción de audio de contact center en inglés: con 2,84 % de WER en LibriSpeech test-clean, es adecuado para pretranscripción y posterior revisión humana, no para transcripción de cumplimiento sin verificación.
- Evaluación comparativa de cuantización INT8 frente a FP32: el repo reporta tokens idénticos al modelo FP32 en el clip de referencia, lo que lo hace útil como caso de estudio para medir el impacto de la cuantización en ASR.
- Filtrado o indexación de archivos de voz en inglés: la cabida en un dispositivo de 2 MB de memoria de dispositivo y la ejecución en NPU permiten indexar un corpus local sin subir audio a servicios en la nube.

## Benchmarks y rendimiento

Los datos publicados corresponden a DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip LibriSpeech test-clean `6930-75918-0004` de 11,065 s, y WER de corpus sobre 100 clips adicionales de test-clean (2.186 palabras).

| Metrica | Valor |
|---|---:|
| Tiempo del clip de 11,065 s | 4,504 s (RTF 0,4070) |
| Tiempo del encoder | 2,682 s |
| Memoria de dispositivo | 1920,2 MB (237 grafos) |
| Tokens de salida del clip de benchmark | Identicos a PyTorch FP32 |
| WER, 100 clips test-clean | 2,84 % (PyTorch FP32: 3,06 %) |

No se publican resultados de MMLU, HumanEval, GSM8K ni de otras suites; el modelo es exclusivamente de reconocimiento de voz.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1, en formato M.2 PCIe 3.0 x4, con firmware 2.7.6 y driver `dxm1-open` (Linux).
- Memoria de dispositivo: 1920,2 MB para 237 grafos DXNN.
- CPU host: el benchmark se realizó con Ryzen 5 9600X; el quickstart sugiere `OMP_NUM_THREADS=6`.
- DMA: `WHISPER_MODE=fast` fija aproximadamente 24 MiB, con límite de memoria bloqueada gestionado mediante `ulimit -l`.
- GPU: no se documenta uso de GPU; la ruta de ejecución es NPU DX-M1 más host. No consta soporte en A100, H100 ni RTX 4090 en la información disponible.
- Opciones de despliegue: `dxrt` / `dx-open-runtime` con el binario C++ `whisper_dx`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,4070 en DX-M1 M.2 PCIe 3.0 x4 (mediana de 10 ejecuciones, clip de 11,065 s); encoder en 2,682 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-DX-M1 | No disponible | No disponible (audio de hasta 30 s en el flujo documentado) | RTF 0,4070 y WER 2,84 % en test-clean (100 clips); FP32 de referencia 3,06 % | Apache 2.0 | Hugging Face, ejecución sobre DX-M1 |
| openai/whisper-large-v3 (FP32, PyTorch) | No disponible en la información proporcionada | No disponible en la información proporcionada | WER 3,06 % en los mismos 100 clips; tokens de salida idénticos en el clip de benchmark | Apache 2.0 | Hugging Face, ejecución en GPU/CPU |
| whisper-large-v3-DEEPX | Misma base que whisper-large-v3 | No disponible | No disponible | Apache 2.0 | Referenciado en la model card mediante el enlace de Model Zoo |

La comparación directa disponible es únicamente frente a PyTorch FP32 del mismo checkpoint; no se han publicado comparativas con otras variantes cuantizadas o con modelos ASR de tamaño equivalente.

## Limitaciones y advertencias

- Idiomas: la documentación declara solo inglés (`en`); no se garantiza el comportamiento multilingüe del whisper-large-v3 original.
- Sin timestamps: el flujo documentado produce transcripción en texto plano sin marcas temporales.
- Duración: el quickstart está definido para audio de 16 kHz mono de hasta 30 s; no se documenta el comportamiento para entradas más largas.
- Riesgo de alucinación: como cualquier modelo Whisper, puede generar texto plausible en segmentos con ruido o silencio; no se documenta ningún mecanismo de mitigación adicional en esta versión.
- Dependencia de hardware: el paquete solo es ejecutable sobre DEEPX DX-M1 con `dx-open-runtime` y driver `dxm1-open` en Linux; no es portable a GPU genérica ni a entornos sin NPU.
- Cuantización INT8: no se documenta la receta de calibración; el rendimiento fuera de la distribución del benchmark (LibriSpeech test-clean) no está medido.
- Licencia: Apache 2.0 heredada de `openai/whisper-large-v3`, con aviso NOTICE; el uso comercial está permitido por la licencia, pero el proyecto es independiente y no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd., cuyas marcas se citan en la model card.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; la fecha de creación es el 15 de diciembre de 2026, lo que indica un proyecto reciente sin adopción pública documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-DX-M1
- Repo de origen (whisper-large-v3): https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/whisper-large-v3-deepx/
- Suite de código abierto: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodología de benchmarks (BENCHMARKS.md): citado en la model card del repo, sin URL directa en la información proporcionada

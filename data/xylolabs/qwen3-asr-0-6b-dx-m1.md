# Xylolabs/Qwen3-ASR-0.6B-DX-M1

## Resumen

Qwen3-ASR-0.6B-DX-M1 es una compilación cuantizada a INT8 del modelo de reconocimiento automático de voz Qwen/Qwen3-ASR-0.6B, empaquetada por Xylolabs en formato DXNN v9 para ejecutarse sobre aceleradores NPU DEEPX DX-M1. No es un modelo nuevo: es una adaptación de despliegue que convierte los 0,6 mil millones de parámetros del ASR original en 319 grafos compilados (76 de audio y 243 de texto) que se ejecutan íntegramente en la NPU, con 1,156 GiB de memoria residente en LPDDR5.

El paquete incluye los grafos compilados, los pesos cuantizados con SmoothQuant y GPTQ, el runtime de host en C++20 y los ficheros de configuración y tokenizador del modelo base. Su relevancia radica en que demuestra la viabilidad de ejecutar un ASR de calidad producción en hardware de borde con NPU dedicada, con una latencia extremo a extremo de 1,89 s para una locución de 11,065 s (factor de tiempo real 0,171, unas 5,85 veces más rápido que el tiempo real) y una tasa de error de palabras del 0,00 % frente al modelo FP32 y frente a la transcripción de referencia en la prueba publicada.

Está pensado para desarrolladores que integran ASR en dispositivos con DX-M1 (tarjetas M.2 con PCIe Gen3 x4 y 3,92 GiB de LPDDR5) y que necesitan inferencia local sin depender de GPU ni de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR: frontend Conv2d+GELU de 3 capas, encoder de audio de 18 capas, proyector multimodal GELU de 2 capas y decoder de texto Qwen3-0.6B de 28 capas con LM-head atada en 19 fragmentos |
| Parámetros totales | 0,6 mil millones (modelo base Qwen3-ASR-0.6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de ejecución usa `--ctx 512` y `--max-new 96` |
| Tipos de cuantización | INT8 (pesos DXNN v9 con SmoothQuant y GPTQ); embeddings en BF16; normas, posiciones sinusoidales, frecuencias RoPE, sesgos y caché KV en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (grafos compilados para NPU DX-M1) más packs de host; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3-ASR-0.6B, un sistema de reconocimiento de voz con encoder de audio y decoder de texto. En esta compilación, el frontend de audio (Conv2d+GELU de 3 capas, con entrada de 4 canales con relleno de ceros e I/O FP32) se fusiona en un único grafo INT8. El encoder de audio consta de 18 capas Transformer y el proyector multimodal de 2 capas GELU; ambos se compilan en 75 grafos con tamaño de lote `S=16`. El decoder de texto corresponde a Qwen3-0.6B con 28 capas y LM-head atada dividida en 19 fragmentos de hasta 8.192 filas, compilada en 131 grafos de decodificación `S=1` y 112 grafos de prefill `S=16`.

La cuantización emplea escalado de entrada SmoothQuant y calibración de pesos GPTQ, manteniendo en BF16 los embeddings de tokens (`text_pack/embed.bf16`) y en FP32 las normas, posiciones sinusoidales de audio, frecuencias RoPE, sesgos y la caché KV en host. Los 319 grafos se ejecutan como una única partición NPU (`NPU 1 / CPU 0`) mediante `dx-com 2.5.1`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático de voz (ASR) a partir de espectrogramas mel de 128 bins con máscara de fragmentos.
- Transcripción de audio a texto con empalme de embeddings en el token de audio ID `151676`.
- Decodificación de texto autorregresiva con prefill por lotes (`S=16`) y decodificación token a token (`S=1`).
- Ejecución íntegra en NPU DX-M1 con runtime de host en C++20 enlazado contra `dx-open-runtime` (licencia MIT).
- Precisión numérica verificada: paridad coseno FP32 de 0,993 en el encoder de audio y coincidencia exacta de 36/36 tokens en la transcripción de prueba.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Transcripción local en dispositivos de borde: el modelo procesa una locución de 11,065 s en 1,89 s sobre una tarjeta DX-M1 M.2, lo que permite subtitulado o dictado en tiempo casi real sin conexión a la nube.
- Asistentes de voz embebidos: la latencia de decodificación de 28,195 ms por token (35,47 tokens/s) y un TTFT de 522,61 ms hacen viable la respuesta conversacional en dispositivos con NPU dedicada.
- Procesamiento por lotes de archivos de audio: los grafos de encoder y prefill con lote `S=16` permiten agrupar fragmentos y amortizar el coste de arranque en pipelines de transcripción masiva.
- Cumplimiento de privacidad en sectores regulados: al ejecutarse íntegramente en hardware local con 1,156 GiB de memoria residente, el audio no sale del dispositivo, lo que encaja en entornos sanitarios, legales o industriales.
- Integración en sistemas empotrados con restricciones térmicas y de consumo: el uso de NPU INT8 evita GPU y reduce el consumo frente a inferencia en CPU o GPU de escritorio.
- Evaluación y benchmarking de hardware de borde: el paquete incluye `silicon-eval.json`, `manifest.json` y `BENCHMARKS.md`, lo que facilita reproducir medidas de latencia, paridad numérica y WER en placas DX-M1.
- Sustitución de modelos ASR en producción con requisitos de licencia permisiva: al heredar Apache 2.0 del modelo base, puede integrarse en productos comerciales sin restricciones copyleft.

## Benchmarks y rendimiento

Medidas publicadas por el autor sobre una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5), con `dx-open-runtime` sobre el driver `dxm1-open 3.0.0` (`exec_abi=3`), 10 ejecuciones cronometradas tras 1 de calentamiento, sobre una locución de LibriSpeech `test-clean` de 11,065 s (144 tokens de audio a 36 tokens transcritos):

| Métrica | Valor |
|---|---|
| Grafos compilados | 319 DXNN v9 (76 audio + 243 texto), 319/319 en NPU 1 / CPU 0 |
| Memoria residente en DX-M1 | 1.241.378.816 bytes (1,156 GiB: 0,181 GiB audio + 0,975 GiB texto) |
| Latencia mediana del encoder de audio (11,065 s) | 351,851 ms de pared (29,167 ms frontend Conv2d en NPU, 64,573 ms firmware NPU total, factor de tiempo real 0,0318) |
| Latencia mediana del decoder de texto (`--prefill`) | TTFT 522,61 ms, decodificación 28,195 ms/token (35,47 tokens/s), total 1.539,77 ms |
| Latencia extremo a extremo (11,065 s) | 1.891,62 ms de pared (factor de tiempo real 0,1710, 5,85 veces más rápido que el tiempo real) |
| Paridad coseno del encoder de audio frente a FP32 (144 tokens) | 0,993000 de coseno medio |
| Precisión extremo a extremo frente a FP32 y verdad de referencia | 36/36 coincidencia exacta de tokens (0,00 % WER frente a FP32, 0,00 % WER frente a la referencia) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; los datos anteriores son medidas de latencia, memoria y paridad numérica específicas de esta compilación.

## Requisitos de hardware

- VRAM/NPU: 1,156 GiB de memoria residente en LPDDR5 del DX-M1 (0,181 GiB para audio y 0,975 GiB para texto).
- Hardware objetivo: tarjeta DEEPX DX-M1 M.2 con PCIe Gen3 x4, firmware 2.7.6 y 3,92 GiB de LPDDR5; driver `dxm1-open 3.0.0` con `exec_abi=3`.
- No cabe en GPU de consumo: los pesos están en formato DXNN v9 propietario para NPU DX-M1, no en safetensors ni GGUF, por lo que no se puede ejecutar en RTX 4090, A100, H100 ni similares sin reconvertir al modelo base.
- Despliegue: runtime `dx-open-runtime` (MIT) con los ejecutables C++20 `qwen3_asr_enc` y `dxm1_new_rt`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,89 s extremo a extremo para 11,065 s de audio (factor de tiempo real 0,171); 35,47 tokens/s en decodificación; TTFT de 522,61 ms.
- Compilación del runtime: `g++ -O3 -std=c++20 -march=native -fopenmp` enlazando contra `dx_open_rt.cpp`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-DX-M1 (esta ficha) | 0,6 B | No disponible | 1,89 s E2E para 11,065 s de audio en DX-M1; 0,00 % WER frente a FP32 en la prueba publicada | Apache 2.0 | Hugging Face, formato DXNN v9 para NPU DX-M1 |
| Qwen/Qwen3-ASR-0.6B (modelo base) | 0,6 B | No disponible | Referencia FP32 de la compilación; sin métricas propias en la información disponible | Apache 2.0 | Hugging Face, pesos estándar |
| Otras compilaciones de ASR para NPU de borde | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea) en parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- La compilación está acoplada al hardware DEEPX DX-M1 y al driver `dxm1-open 3.0.0` (`exec_abi=3`); no es portable a GPU ni a CPU sin volver al modelo base.
- Los grafos están compilados para lotes fijos `S=1` (decodificación) y `S=16` (encoder y prefill), lo que limita la flexibilidad de tamaños de lote en producción.
- El contexto de ejemplo es de 512 tokens con `--max-new 96`; no se documenta la longitud máxima de contexto soportada, por lo que debe validarse antes de usarlo con locuciones largas.
- Los datos de rendimiento provienen de una única locución de LibriSpeech `test-clean`; el propio autor remite a `BENCHMARKS.md` para un WER de emulación de 5 clips, por lo que la generalización a otros dominios, acentos o ruido no está verificada en la información disponible.
- Riesgo de alucinación y sesgos del modelo base Qwen3-ASR-0.6B no documentados en la información proporcionada.
- Idiomas soportados no disponibles; no debe asumirse multilingüismo sin verificar el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el runtime `dx-open-runtime` es MIT y el uso del hardware DX-M1 puede estar sujeto a las condiciones del fabricante.
- La cuantización INT8 con SmoothQuant y GPTQ introduce una desviación numérica frente a FP32 (coseno medio de 0,993 en el encoder); en dominios distintos al de la prueba podría degradar el WER.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Runtime y herramientas de compilación: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks de esta compilación: BENCHMARKS.md (incluido en el repositorio)
- Manifiesto de ficheros: MANIFEST (incluido en el repositorio)
- Datos comparativos entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq

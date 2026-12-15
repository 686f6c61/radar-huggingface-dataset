# NikitHamal/sakhiya-gguf-v1

## Resumen

Sakhiya GGUF v1 es un paquete de pesos en formato GGUF y runtimes precompilados (C++17 nativo y WebAssembly SIMD128) para la familia de modelos de síntesis de voz en nepalí Sakhiya, desarrollada por NikitHamal. Incluye cuatro niveles de tamaño (`v2b`, `micro-am2`, `nano` y `femto`) que van desde 9,71 M hasta 38 K parámetros, todos ejecutables con el mismo binario porque las dimensiones arquitectónicas, el vocoder y las tablas de símbolos se almacenan en los metadatos del GGUF.

El problema que resuelve es el despliegue de TTS nepalí en entornos con recursos muy limitados: navegador (WASM de ~120 KB frente a los 11 MB de `onnxruntime-web`) o CLI nativa Linux x86_64 con AVX2+FMA. El modelo más grande, `v2b`, sintetiza una frase de 4,4 s a 24 kHz en 745 ms en un solo hilo de WASM (5,9x tiempo real), con una carga en frío de 14,3 ms. Es relevante ahora por su propuesta de runtime mínimo y por cubrir una lengua de bajos recursos (nepalí, código `ne`) con pesos de entre 57 KB y 18,62 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (TTS) con vocoder; dimensiones y capas almacenadas en metadatos GGUF (detalle interno no disponible) |
| Parametros totales | 9,71 M (v2b) / 998 K (micro-am2) / 152 K (nano) / 38 K (femto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de texto TTS) |
| Tipos de cuantizacion | Q8_0, FP16, FP32 (según fichero) |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | Código MIT; pesos bajo Sakhiya Preview Model License (etiqueta `other`) |
| Formato de pesos | GGUF (un único fichero por modelo) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de indicar que es un sistema TTS con vocoder y que todas las dimensiones arquitectónicas, el número de capas, los ajustes del vocoder y las tablas de símbolos residen en los metadatos del GGUF, lo que permite que un mismo runtime ejecute las cuatro variantes. No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste por RLHF/DPO; estos datos no están disponibles.

La innovación técnica destacable es el empaquetado: pesos GGUF de fichero único más un runtime C++17/WebAssembly SIMD128 sin dependencias, con un WASM de ~120 KB que sustituye a un runtime ONNX de 11 MB. El runtime WASM es monohilo y no requiere cabeceras COOP/COEP. Se ofrece también un CLI nativo `sakhiya-voca-cli` compilado con AVX2+FMA y una cabecera única `sakhiya_voca.hpp`.

## Capacidades

- Síntesis de voz (text-to-speech) en nepalí a 24 kHz.
- Cuatro niveles de calidad/tamaño intercambiables con el mismo binario: `v2b`, `micro-am2`, `nano` y `femto`.
- Ejecución en navegador mediante WebAssembly SIMD128 monohilo, sin cabeceras COOP/COEP.
- Ejecución nativa en Linux x86_64 mediante CLI y cabecera C++ de un solo fichero.
- Carga en frío muy reducida (0,3 ms a 14,3 ms según modelo) gracias a los metadatos GGUF.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Síntesis de voz en el navegador sin backend: el runtime WASM de ~120 KB y la carga en frío de 14,3 ms (v2b) permiten integrar TTS nepalí en una página web sin servidor ni cabeceras COOP/COEP, usando `sakhiya_voca_wasm.wasm` y `gguf_session.js`.
- Aplicaciones offline en dispositivos de bajos recursos: `femto` (57 KB en Q8_0) sintetiza una frase de 4,4 s en 117 ms (34,8x tiempo real) en un solo hilo, adecuado para dispositivos embebidos o móviles sin GPU.
- Lectura de contenidos en nepalí para accesibilidad: convertir noticias, artículos o avisos a audio a 24 kHz con `v2b` o `nano` (199 ms por frase de 4,4 s, 21,2x tiempo real) en aplicaciones de lectura asistida.
- Integración en pipelines C++ nativos: el CLI `sakhiya-voca-cli` (AVX2+FMA) y la cabecera `sakhiya_voca.hpp` permiten incrustar TTS en servicios Linux x86_64 sin dependencias externas.
- Evaluación y prototipado de TTS en lenguas de bajos recursos: la disponibilidad de cuatro tamaños con la misma interfaz facilita comparar calidad y coste computacional en investigación sobre nepalí.
- Sistemas de megafonía o kioscos con restricciones de memoria: `micro-am2` (1,06 MB en Q8_0) ofrece 12,6x tiempo real con una huella mínima, útil en kioscos o terminales con poca RAM.
- Demostraciones web ligeras: el demo en vivo y el runtime de 120 KB permiten publicar un TTS nepalí funcional en GitHub Pages sin infraestructura de servidor.

## Benchmarks y rendimiento

Datos medidos en WASM de navegador, 1 hilo, frase nepalí de 4,4 s a 24 kHz, sobre Intel Xeon a 2,30 GHz (Node.js v22, WASM SIMD128 monohilo), comparando `onnxruntime-web@1.20.1` (runtime WASM de 11 MB) con Sakhiya GGUF v1 (runtime WASM de ~120 KB):

| Modelo | Runtime WASM | Tamano modelo (ONNX -> GGUF) | Carga en frio (ONNX -> GGUF) | Sintesis (ONNX -> GGUF) | Carga + sintesis | Cosine log-spec vs ONNX |
|---|---|---|---|---|---|---|
| v2b | 11 MB -> 120 KB | 10,02 MB -> 10,02 MB | 3.356 ms -> 14,3 ms (235x) | 859 ms -> 745 ms (5,9x RT, 1,15x) | 4.215 ms -> 759 ms (5,6x) | 0,984 |
| micro-am2 | 11 MB -> 120 KB | 1,51 MB -> 1,06 MB (-29%) | 842 ms -> 0,9 ms (935x) | 419 ms -> 344 ms (12,6x RT, 1,22x) | 1.261 ms -> 345 ms (3,7x) | 0,975 |
| nano | 11 MB -> 120 KB | 237 KB -> 315 KB | 806 ms -> 1,1 ms (732x) | 279 ms -> 199 ms (21,2x RT, 1,40x) | 1.085 ms -> 200 ms (5,4x) | 0,996 |
| femto | 11 MB -> 120 KB | 91 KB -> 57 KB (-37%) | 471 ms -> 0,3 ms (1.568x) | 205 ms -> 117 ms (34,8x RT, 1,75x) | 675 ms -> 117 ms (5,8x) | 0,989 |

No se han publicado resultados de benchmarks de calidad de voz (MOS, WER, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo más grande ocupa 10,02 MB en Q8_0 y 18,62 MB en FP16, y puede ejecutarse en CPU.
- GPU recomendadas: no disponible; los benchmarks publicados son en CPU (Intel Xeon a 2,30 GHz) con WASM SIMD128 monohilo.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU: la huella de memoria es de kilobytes a decenas de megabytes según nivel.
- Opciones de despliegue: runtime WASM (`sakhiya_voca_wasm.wasm` + `sakhiya_voca_wasm.js` + `gguf_session.js`), CLI nativo Linux x86_64 (`sakhiya-voca-cli`, AVX2+FMA) y cabecera C++17 `sakhiya_voca.hpp`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frío de 0,3 ms a 14,3 ms; síntesis de 117 ms a 745 ms para una frase de 4,4 s (5,9x a 34,8x tiempo real) en WASM monohilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya v2b (GGUF) | 9,71 M | no aplica | 5,9x RT en WASM 1 hilo (745 ms / 4,4 s) | Código MIT, pesos Sakhiya Preview Model License | Hugging Face + demo web |
| Sakhiya micro-am2 (GGUF) | 998 K | no aplica | 12,6x RT en WASM 1 hilo (344 ms / 4,4 s) | Código MIT, pesos Sakhiya Preview Model License | Hugging Face + demo web |
| Sakhiya nano (GGUF) | 152 K | no aplica | 21,2x RT en WASM 1 hilo (199 ms / 4,4 s) | Código MIT, pesos Sakhiya Preview Model License | Hugging Face + demo web |
| Sakhiya femto (GGUF) | 38 K | no aplica | 34,8x RT en WASM 1 hilo (117 ms / 4,4 s) | Código MIT, pesos Sakhiya Preview Model License | Hugging Face + demo web |

No se dispone de datos de modelos TTS nepalí alternativos comparables en la información proporcionada; no disponible.

## Limitaciones y advertencias

- Cobertura de un solo idioma: nepalí (`ne`); no se documentan otros idiomas.
- La licencia de los pesos es la Sakhiya Preview Model License, distinta de la licencia MIT del código; hay que revisar sus términos antes de uso comercial.
- No se publican métricas de calidad de voz (MOS, inteligibilidad, naturalidad) ni comparativas con otros sistemas TTS.
- No se documenta la arquitectura interna ni el proceso de entrenamiento, lo que dificulta evaluar sesgos o robustez ante textos fuera de dominio.
- El cosine log-spec frente a ONNX es de 0,975 a 0,996 según modelo, lo que indica pequeñas diferencias espectrales respecto a la implementación ONNX de referencia.
- El modelo `nano` ocupa más en GGUF (315 KB) que en ONNX (237 KB), a diferencia del resto de niveles.
- Los benchmarks son en CPU con WASM monohilo; no hay datos de rendimiento en GPU ni con paralelismo.
- El recuento de parámetros figura como no verificado según la información de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-gguf-v1
- Demo web: https://nikithamal.github.io/Sakhiya/
- Licencia de modelos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya

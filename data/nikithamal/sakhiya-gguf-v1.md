# NikitHamal/sakhiya-gguf-v1

## Resumen

Sakhiya GGUF v1 es un paquete de pesos en formato GGUF y un runtime en C++17/WebAssembly (SIMD128) para la familia de modelos de síntesis de voz (text-to-speech) en nepalí Sakhiya, publicados por NikitHamal. El repositorio reúne cuatro niveles de tamaño —`v2b` (9,71 M parámetros), `micro-am2` (998 K), `nano` (152 K) y `femto` (38 K)— junto con dos variantes de cuantización (Q8_0 y FP16), de modo que un mismo binario puede ejecutar cualquier tier.

La relevancia del proyecto está en el objetivo de despliegue: sustituir un runtime de inferencia de ~11 MB (`onnxruntime-web`) por un motor WebAssembly de ~120 KB y un único fichero de pesos, sin cabeceras COOP/COEP y con ejecución monohilo. En las mediciones del autor sobre una frase de nepalí de 4,4 s a 24 kHz en un Intel Xeon a 2,30 GHz (Node.js v22), esto reduce la carga en frío de 3.356 ms a 14,3 ms en `v2b` y la síntesis de 859 ms a 745 ms, con una similitud de coseno log-spec de 0,984 frente a la referencia ONNX.

El modelo está orientado exclusivamente a nepalí (`ne`) y su licencia de pesos restringe el uso a fines no comerciales, por lo que es adecuado para prototipos, investigación y demostraciones en navegador, no para producto comercial sin acuerdo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (TTS) con vocoder; dimensiones de capas, ajustes de vocoder y tablas de símbolos almacenados en metadatos GGUF. Arquitectura interna detallada no disponible |
| Parametros totales | 9,71 M (`v2b`); 998 K (`micro-am2`); 152 K (`nano`); 38 K (`femto`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | Q8_0 (con FP16/FP32 en capas no cuantizadas) y FP16 (con FP32) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License 2.0, solo uso no comercial (código bajo MIT) |
| Formato de pesos | GGUF (un único fichero por modelo); runtime C++17/WebAssembly SIMD128 y CLI Linux x86_64 (AVX2+FMA) |

Tamaños de fichero por variante:

| Fichero | Modelo | Parametros | Formato | Tamano |
|---|---|---|---|---|
| `sakhiya_v2b_q8_0.gguf` | Sakhiya v2b | 9,71 M | Q8_0 + FP16/FP32 | 10,02 MB |
| `sakhiya_v2b_f16.gguf` | Sakhiya v2b | 9,71 M | FP16 + FP32 | 18,62 MB |
| `sakhiya_micro_am2_q8_0.gguf` | Sakhiya Micro AM2 | 998 K | Q8_0 + FP16/FP32 | 1,06 MB |
| `sakhiya_micro_am2_f16.gguf` | Sakhiya Micro AM2 | 998 K | FP16 + FP32 | 1,93 MB |
| `sakhiya_nano_q8_0.gguf` | Sakhiya Nano | 152 K | FP16 + FP32 | 315 KB |
| `sakhiya_femto_q8_0.gguf` | Sakhiya Femto | 38 K | Q8_0 + FP16/FP32 | 57 KB |
| `sakhiya_femto_f16.gguf` | Sakhiya Femto | 38 K | FP16 + FP32 | 86 KB |

## Arquitectura y entrenamiento

El paquete no documenta en detalle la topología de red (tipo de encoder/decoder, número de capas, tamaño de las representaciones) ni el vocoder empleado; esos datos se guardan en los metadatos GGUF para permitir que el mismo binario ejecute todos los tiers, pero no se reproducen en la model card. Lo que sí se explicita es la salida: audio muestreado a 24 kHz.

Tampoco se proporcionan datos sobre el conjunto de entrenamiento (número de horas de audio, hablantes, composición del corpus), la estrategia de cuantización entrenada, ni si hubo ajuste fino supervisado, destilación entre tiers o preferencias (RLHF/DPO). La existencia de cuatro tamaños (de 9,71 M a 38 K parámetros) sugiere una familia escalonada, probablemente con destilación o entrenamiento independiente por tamaño, pero no se detalla el procedimiento.

## Capacidades

- Síntesis de voz (texto a audio) en nepalí, con salida a 24 kHz.
- Ejecución nativa en navegador mediante WebAssembly SIMD128 monohilo, sin necesidad de cabeceras COOP/COEP.
- Ejecución nativa en Linux x86_64 mediante CLI (`sakhiya-voca-cli`) con AVX2+FMA y cabecera única C++17 (`sakhiya_voca.hpp`).
- Selección de tier según presupuesto de recursos: el mismo runtime carga cualquiera de los cuatro modelos y sus dos cuantizaciones.
- Carga en frío muy reducida (0,3 ms a 14,3 ms medidos), apta para aplicaciones web interactivas.
- No contempla generación de texto, tool calling, razonamiento multi-paso, visión, audio de entrada (reconocimiento del habla) ni capacidades agénticas.

## Casos de uso

- Accesibilidad web en nepalí: integrar la síntesis de voz en el navegador con un bundle de ~120 KB de WASM y 57 KB–10 MB de pesos, para lectores de pantalla o lectura de contenido en personas con baja alfabetización.
- Aplicaciones educativas offline: usar `micro-am2` (1,06 MB) o `nano` (315 KB) dentro de apps PWA para leer lecciones y ejercicios en nepalí sin conexión.
- Interfaces de voz para servicios públicos: en puntos de información y formularios guiados, donde el límite de 24 kHz y la latencia de 117–745 ms permiten respuestas habladas pregrabadas por patrón.
- Prototipado rápido de TTS en dispositivos de bajo presupuesto: el tier `femto` (38 K parámetros, 57 KB) permite ejecutar síntesis en CPU sin GPU, útil para altavoces inteligentes embebidos o microcontroladores con recursos limitados.
- Evaluación comparativa de cuantización: el par Q8_0 vs FP16 por tier permite medir el impacto de la cuantización en calidad perceptual (referencia de coseno log-spec ≥ 0,975) antes de elegir una variante en producción.
- Investigación en TTS de bajos recursos: la familia de cuatro tamaños con la misma interfaz de metadatos simplifica experimentos de escalado y destilación en un idioma con datos limitados como el nepalí.
- Soporte a aplicaciones de lectura de noticias o documentos: la carga en frío de 0,9–14,3 ms permite sintetizar bajo demanda en sesiones cortas, evitando el coste de arranque de un runtime ONNX de 11 MB.

## Benchmarks y rendimiento

Mediciones del autor en WASM monohilo (Node.js v22, SIMD128), procesador Intel Xeon a 2,30 GHz, frase de nepalí de 4,4 s y 24 kHz. Se compara `onnxruntime-web@1.20.1` (runtime de 11 MB) con Sakhiya GGUF v1 (runtime de ~120 KB).

| Modelo | Runtime WASM | Tamano modelo (ONNX -> GGUF) | Carga en frio (ONNX -> GGUF) | Sintesis (ONNX -> GGUF) | Carga + sintesis | Coseno log-spec vs ONNX |
|---|---|---|---|---|---|---|
| v2b | 11 MB -> 120 KB | 10,02 MB -> 10,02 MB | 3.356 ms -> 14,3 ms (235x) | 859 ms -> 745 ms (5,9x tiempo real, 1,15x) | 4.215 ms -> 759 ms (5,6x) | 0,984 |
| micro-am2 | 11 MB -> 120 KB | 1,51 MB -> 1,06 MB (-29 %) | 842 ms -> 0,9 ms (935x) | 419 ms -> 344 ms (12,6x tiempo real, 1,22x) | 1.261 ms -> 345 ms (3,7x) | 0,975 |
| nano | 11 MB -> 120 KB | 237 KB -> 315 KB | 806 ms -> 1,1 ms (732x) | 279 ms -> 199 ms (21,2x tiempo real, 1,40x) | 1.085 ms -> 200 ms (5,4x) | 0,996 |
| femto | 11 MB -> 120 KB | 91 KB -> 57 KB (-37 %) | 471 ms -> 0,3 ms (1.568x) | 205 ms -> 117 ms (34,8x tiempo real, 1,75x) | 675 ms -> 117 ms (5,8x) | 0,989 |

No se han publicado resultados de benchmarks de calidad subjetiva (MOS, CMOS, WER de transcripción inversa) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en la práctica; los modelos son de 38 K a 9,71 M parámetros con pesos de 57 KB a 18,62 MB, y el autor mide inferencia en CPU sin GPU.
- GPU recomendadas: no disponibles; el diseño apunta a CPU monohilo (WASM SIMD128) y CPU x86_64 con AVX2+FMA.
- Compatibilidad con GPU de consumo: innecesaria, cabe en cualquier CPU moderna; los benchmarks se obtuvieron en un Intel Xeon a 2,30 GHz sin acelerador gráfico.
- Opciones de despliegue: runtime WebAssembly propio (`sakhiya_voca_wasm.wasm` de ~120 KB + `sakhiya_voca_wasm.js` de 17 KB + `gguf_session.js`) y CLI Linux x86_64 (`sakhiya-voca-cli`); no se indica soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput medidos (1 hilo, frase de 4,4 s): `v2b` 745 ms (5,9x tiempo real), `micro-am2` 344 ms (12,6x), `nano` 199 ms (21,2x), `femto` 117 ms (34,8x). La carga en frío es de 0,3 ms a 14,3 ms.
- Memoria en ejecución no documentada; acotada por el tamaño del fichero GGUF más los buffers de audio.

## Comparativa con modelos similares

No hay comparativas con otros modelos TTS de nepalí en la información disponible. La única referencia directa es el propio pipeline ONNX del autor, con la que se comparan los números de la tabla de benchmarks:

| Criterio | Sakhiya GGUF v1 | Referencia ONNX del autor |
|---|---|---|
| Runtime | ~120 KB WASM SIMD128 | 11 MB `onnxruntime-web` |
| Carga en frío (v2b, 4,4 s) | 14,3 ms | 3.356 ms |
| Síntesis (v2b, 4,4 s) | 745 ms | 859 ms |
| Similitud log-spec (v2b) | 0,984 | referencia |
| Requisito COOP/COEP | No | No especificado |
| Idiomas | nepalí | nepalí |
| Licencia | Sakhiya Preview 2.0 (no comercial) | no disponible |

## Limitaciones y advertencias

- Licencia de pesos no comercial: la Sakhiya Preview Model License 2.0 restringe el uso comercial de los pesos; cualquier producto que genere ingresos requiere permiso o negociación aparte (el código sí es MIT).
- Un solo idioma: no se documenta soporte para otros idiomas ni para código-mescla nepalí-inglés, frecuencia habitual en el discurso real.
- Calidad no evaluada subjetivamente: no hay MOS, CMOS ni pruebas con hablantes nativos; la fidelidad frente a ONNX se mide con coseno log-spec (0,975–0,996), que no garantiza naturalidad prosódica.
- Ausencia de datos de entrenamiento: sin información sobre horas de audio, número de hablantes, licencia del corpus ni sesgos asociados (género, acento, dialecto), es difícil evaluar cobertura y sesgos.
- Riesgo de artefactos en texto fuera de dominio: al ser modelos de 38 K a 9,71 M parámetros, se espera degradación con frases largas, nombres propios o números poco representados, aunque no se aportan métricas.
- Repositorio con 0,0 GB declarados y 0 likes: los ficheros reales no estaban cargados o el recuento no se había actualizado en el momento de la consulta; conviene verificar la disponibilidad de los `.gguf` antes de integrarlos.
- Recomendación de verificación: comparar audios de la demo en navegador con grabaciones de referencia en nepalí antes de adoptar cualquier tier en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-gguf-v1
- Demo web: https://nikithamal.github.io/Sakhiya/
- Repositorio de código y licencia de modelos: https://github.com/NikitHamal/Sakhiya
- Licencia de pesos (LICENSE-MODELS.md): https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md

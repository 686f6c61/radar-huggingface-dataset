# yours-research/Verba-1

## Resumen

Verba-1 es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por yours-research, diseñado para ejecutarse íntegramente dentro de una pestaña de navegador mediante WebAssembly y ONNX Runtime Web. Se presenta como un paquete de pesos cuantizados a int8 (`VPACK1`) de 89,65 MiB, derivado por fine-tuning de `moonshine-ai/moonshine-streaming-small`, y orientado a transcripción en streaming de baja latencia sobre CPU, sin GPU ni servicios en la nube.

La propuesta diferencial no es tanto el modelo acústico como el runtime que lo acompaña: `DualVoiceRuntime v6` implementa VAD adaptativo con seguimiento de ruido de fondo por EMA, commit de segmentos anclado en pausas para monólogos largos (15-25 s) y gestión de memoria con un suelo WASM de 312 MiB sin crecimiento. El modelo se distribuye bajo licencia MIT y convive en el mismo Web Worker con `Sona-1 v3` (un modelo TTS de otro autor) para habilitar diálogo full-duplex local.

Es relevante para quienes necesitan STT privado, sin coste por token y con latencia de primer parcial en torno a 45 ms en 4 hilos, en aplicaciones web. Su alcance es deliberadamente acotado: solo inglés y solo reconocimiento de voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR en streaming (derivado de moonshine-streaming-small), sin máscara de atención en el encoder |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en tokens; soporta continuidad de segmentos de 15-25 s mediante commit anclado en pausas |
| Tipos de cuantización | int8 (encoder y decoder empaquetados en formato `VPACK1`) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX empaquetado propietario `VPACK1` (`.vpack`), consumido vía onnxruntime-web; no se publican safetensors ni GGUF |

Otras especificaciones: tamaño del bundle de pesos 89,65 MiB (43,23 MiB encoder + 46,42 MiB decoder); tamaño del repositorio 0,6 GB; entrada de audio 16 kHz mono Float32Array; runtime `onnxruntime-web` con backend WASM.

## Arquitectura y entrenamiento

El modelo parte de `moonshine-ai/moonshine-streaming-small`, una arquitectura encoder-decoder orientada a ASR en streaming, y se ha ajustado de forma fina para el pipeline de Verba. La modificación estructural más concreta documentada es la eliminación de la entrada `attention_mask` de tipo int64 en el encoder (de 2 entradas a 1), con una diferencia numérica declarada de 0,0, lo que reduce el coste por paso en el navegador. El decoder emplea una pool de decodificación sin asignaciones por paso (de 343 asignaciones por paso a 0) y libera buffers transitorios mediante `ArrayBuffer.prototype.transfer(0)`, lo que descomprime memoria a nivel de sistema operativo sin esperar al recolector de V8.

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Las innovaciones destacadas son de runtime más que de entrenamiento: VAD adaptativo con `AdaptiveNoiseFloorTracker` (umbral de salida `max(0.008, 1.85 * floor)` con protección ZCR para fricativas), cadencia proporcional O(1) con backoff de estabilidad de prefijo, y partición de monólogos largos en valles de energía (`findBestSegmentSplitSample`) con deduplicación por solapamiento (`joinTranscriptSegments`).

## Capacidades

- Transcripción de voz a texto en inglés en streaming, con parciales incrementales y resultado final.
- Detección de actividad de voz adaptativa al ruido ambiente (ventiladores, salas ruidosas a 10-15 dB SNR).
- Continuidad en monólogos largos de 15-25 s mediante segmentación por pausas y cosido con deduplicación.
- Puntuación en la salida (se reporta `1.000` de precisión de puntuación en el conjunto de estrés).
- Reconocimiento de vocabulario técnico (21/21 de recall técnico en el conjunto `YVI-STT-v1`).
- Ejecución co-residente con un modelo TTS (`Sona-1 v3`) en el mismo Web Worker para diálogo full-duplex, con barge-in a mitad de frase en 0,60-1,46 ms.
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada más allá de la propia señal de voz. Capacidad multilingüe: solo inglés.

## Casos de uso

- Dictado por voz en aplicaciones web: el modelo se carga como bundle ONNX en el navegador y transcribe micrófono a texto sin enviar audio a servidores, lo que simplifica el cumplimiento de privacidad y elimina coste por minuto.
- Subtitulado en vivo de reuniones o clases: los parciales cada 45 ms (4 hilos) permiten mostrar texto mientras se habla, y el commit anclado en pausas evita el truncamiento típico en intervenciones largas.
- Asistentes conversacionales full-duplex locales: al convivir con `Sona-1 v3` en `DualVoiceRuntime v6`, permite interrumpir al asistente a mitad de frase y pasar inmediatamente a transcripción, con un suelo de memoria WASM de 312 MiB.
- Atención al cliente en kioscos o terminales sin conectividad: la inferencia en CPU con 89,65 MiB de pesos encaja en equipos modestos y mantiene la transcripción operativa con red intermitente.
- Accesibilidad y entrada por voz en formularios: la VAD adaptativa con umbral preservado en salas silenciosas (0,008) y protección ante ruido de fondo permite usar el micrófono abierto sin pulsar botones.
- Herramientas de notas y productividad en el navegador: transcripción de notas de voz o grabaciones de hasta 25 s por segmento con WER de 1,97% en el conjunto de monólogos, integrable en extensiones o PWA.
- Evaluación y prototipado de pipelines ASR: al ser MIT y ejecutable en WASM, sirve como referencia reproducible para comparar latencia y precisión frente a alternativas en la nube sin depender de infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card:

| Benchmark | Resultado | Condiciones |
|---|---|---|
| LibriSpeech, 400 utterances | 6,87% WER conjunto (4,54% test-clean, 9,21% test-other) | `VERBA-EXP-017`, 11,67x RTFx en CPU 4 hilos |
| `YVI-STT-v1` + suite de estrés, 182 clips | 6,00% WER conjunto (2,80% clean, 9,19% estrés) | 182/182 paridad exacta en CPU |
| Monólogos largos 15-25 s, 12 clips | 1,97% WER (frente a 64,60% con truncamiento heredado) | `VERBA-EXP-019` |
| Ruido ambiente de micrófono abierto, 10-15 dB SNR | 100% de paridad exacta; -46% a -48% de latencia de finalización | `AdaptiveNoiseFloorTracker` |
| Duty cycle en utterances de 5-15 s | 15,0% en 4 hilos (6,65x), 36,0% en 1 hilo (2,77x) | `stream_v4`, primer parcial a 45 ms (4 hilos) / 117 ms (1 hilo) |
| Soak multi-turno 20 turnos, 1 hilo | 0,87% WER, 38,4% duty, 312 MiB con 0 crecimientos | 28 llamadas, 191,6 s |
| Soak multi-turno 20 turnos, 4 hilos | 0,87% WER, 18,0% duty, 19/28 reutilizaciones de 0,0 ms | Deriva de memoria +0,00 MiB |

Comparaciones citadas por el autor: supera a `whisper-base.en` (9,44% WER) y a la versión v2 del propio modelo (7,05% WER) en LibriSpeech. No se han publicado resultados independientes en la información disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU mediante WebAssembly; no requiere GPU.
- Pesos: 89,65 MiB en int8, con un suelo de memoria WASM de 312 MiB sin crecimiento al ejecutarse junto a `Sona-1 v3` en `DualVoiceRuntime v6`.
- Pico de memoria privada del renderer reportado: 613,77 MiB en 1 hilo y 628,19 MiB en 4 hilos.
- Cabe en cualquier equipo de consumo con navegador moderno que soporte WebAssembly y `onnxruntime-web`; el número de hilos se configura con `numThreads` (4 recomendado para menor latencia).
- Despliegue: `onnxruntime-web` con el SDK `browser_sdk/dualVoiceRuntime.mjs`; no se documentan rutas para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: primer parcial a 45 ms en 4 hilos y 117 ms en 1 hilo; barge-in a mitad de frase en 0,60-1,46 ms; throughput de 11,67x RTFx en 4 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER LibriSpeech | Licencia | Ejecución |
|---|---|---|---|---|---|
| Verba-1 v3 | no disponible (89,65 MiB int8) | segmentos de 15-25 s | 6,87% conjunto | MIT | Navegador, WASM CPU |
| whisper-base.en | 74M | 30 s | 9,44% (citado por el autor) | MIT | Local o servidor, múltiples backends |
| moonshine-streaming-small | no disponible | no disponible | no disponible | no disponible | Local, base del fine-tuning |
| Verba-1 v2 | no disponible | no disponible | 7,05% | MIT | Navegador, WASM CPU |

Las cifras de WER de los competidores proceden de la propia model card y no se han verificado de forma independiente. La comparación con whisper-base.en es la más directa por licencia y tamaño, aunque whisper no está optimizado para streaming en navegador.

## Limitaciones y advertencias

- Solo reconoce inglés; no hay soporte multilingüe ni cambio de idioma.
- Formato de pesos propietario `VPACK1`: no es interoperable con ecosistemas estándar como GGUF o safetensors, lo que limita su uso fuera del SDK del autor.
- El rendimiento declarado procede de experimentos internos del autor (`VERBA-EXP-017`, `VERBA-EXP-018`, `VERBA-EXP-019`, `SONA-EXP-022`); no hay evaluación independiente ni réplica pública.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por la comunidad.
- Riesgo de alucinación textual en audio con ruido extremo o habla solapada; la suite de estrés reporta 9,19% WER, muy superior al 2,80% en condiciones limpias.
- La segmentación de monólogos largos depende de pausas de energía; discursos sin pausas naturales pueden degradar la continuidad.
- La licencia MIT permite uso comercial, pero el modelo base `moonshine-ai/moonshine-streaming-small` debe verificarse por separado, ya que la información disponible no detalla su licencia.
- El consumo de memoria del renderer (más de 600 MiB en el soak) puede ser problemático en dispositivos móviles o pestañas con restricciones.
- No se documentan sesgos demográficos, acentos o variedades dialectales evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yours-research/Verba-1
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-small
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.

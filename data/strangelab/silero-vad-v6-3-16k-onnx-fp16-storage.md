# strangelab/silero-vad-v6.3-16k-onnx-fp16-storage

## Resumen

`strangelab/silero-vad-v6.3-16k-onnx-fp16-storage` es una exportacion compacta a ONNX Runtime del detector de actividad de voz (VAD) Silero v6.3 para audio mono a 16 kHz. Lo publica el usuario `strangelab` (Strange Lab) y se apoya en los pesos oficiales de Silero, proyecto mantenido por Snakers4. La pieza resuelve un problema muy concreto de despliegue: reducir el peso del grafo ONNX que se descarga en cada instalacion (por ejemplo, al usar `onnx-asr` como VAD previo a un reconocedor de voz), sin alterar practicamente el comportamiento del detector.

La modificacion consiste en convertir a FP16 ocho tensores de pesos del grafo oficial, manteniendo en FP32 los sesgos, las entradas, el estado recurrente, las salidas y la computacion. El fichero resultante ocupa 635.493 bytes frente a 1.250.932 bytes del grafo compacto de referencia (-49,2 %) y frente a 2.204.103 bytes del grafo v6.3 de `istupakov/silero-vad-onnx` que descargaba `onnx-asr` el 24 de diciembre de 2026 (-71,2 %).

Es relevante porque el VAD suele ejecutarse en CPU, en el navegador o en el borde, y a menudo se distribuye junto a otros modelos; ahorrar la mitad del binario tiene impacto directo en el tamaño del paquete, en el tiempo de arranque en frio y en el ancho de banda de descarga. En la prueba publicada por el autor, los timestamps y las transcripciones coinciden con v6.3 oficial en 69 de 70 clips de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (RNN) de deteccion de actividad de voz, exportada como grafo ONNX; el autor no detalla la topologia interna |
| Parametros totales | No disponible (solo se publica el tamano del grafo: 635.493 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el soporte del README se refiere a audio mono a 16 kHz y al ejemplo con una grabacion publica de 60 s dividida en 21 intervalos de voz |
| Tipos de cuantizacion | FP16 en ocho tensores de pesos; sesgos, entradas, estado recurrente, salidas y computo en FP32 |
| Idiomas soportados | No disponible (la tarea es deteccion de voz, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo de 635.493 bytes) |

Datos adicionales del repositorio: libreria `onnxruntime`, pipeline `voice-activity-detection`, etiquetas `onnx`, `silero`, `audio`, `16-khz`, `onnx-asr`, `fp16`; 108 descargas y 0 likes en el momento de la consulta; creado el 26 de noviembre de 2026 y actualizado el 25 de diciembre de 2026; tamano del repositorio informado como 0.0 GB.

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una conversion del grafo oficial `silero_vad_16k_op15.onnx` incluido en el repositorio de Silero v6.3 (commit `63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01`, ruta `src/silero_vad/data/silero_vad_16k_op15.onnx`). Silero VAD es un detector pensado para audio a 16 kHz que procesa la senal en ventanas y mantiene estado recurrente entre ventanas, de modo que el detector conserva contexto temporal. La conversion, disponible en `convert.py` dentro del repositorio, transforma a FP16 ocho tensores de pesos mientras el resto del grafo (sesgos, entradas, estado recurrente, salidas y operaciones) permanece en FP32; segun el autor, el runtime de CPU de ONNX Runtime pliega las conversiones de tipo al cargar el grafo.

No se publican datos sobre el conjunto de entrenamiento original de Silero, el numero de tokens o horas de audio, ni sobre fases de ajuste como RLHF o DPO, que no aplican a un VAD. Tampoco se informa de ahorro de memoria en tiempo de ejecucion: el autor indica explicitamente que la reduccion afecta al tamano de descarga y que el ahorro de memoria en ejecucion no se ha medido.

## Capacidades

- Deteccion de intervalos de voz (inicio y fin) en audio mono a 16 kHz, en streaming por ventanas con estado recurrente.
- Devuelve 21 intervalos de voz en la grabacion publica de 60 s de Silero, identicos a los del grafo estandar actual; el grafo v6.2 anterior devolvia 19.
- Integracion como VAD previo a un reconocedor: el autor evalua una cadena VAD + Parakeet TDT 0.6B v3 INT8 en CPU.
- Uso con `onnx-asr` 0.12.0 y 0.13.0; en la version 0.13.0 la API es iterar sobre `vad.segment("recording.wav")` para obtener tiempos en segundos.
- Uso en navegador con `@ricky0123/vad-web` 0.0.31 seleccionando `model: "v6"` y sirviendo el fichero como `silero_vad_v6.onnx` junto al worklet; el autor verifico en Chrome eventos de inicio y fin de voz.
- Compatibilidad con el ejemplo de fichero nativo de CPU de `sherpa-onnx` 2.0.3 (la model card menciona este caso, aunque el fragmento disponible se corta).
- No es un modelo de generacion de texto, codigo, vision ni razonamiento: la unica tarea es VAD, por lo que no hay tool calling, agentes ni capacidades multilingues propiamente dichas.

## Casos de uso

- Prefiltrado de audio antes de ASR: en una cadena con Parakeet u otro reconocedor, el VAD recorta silencios y solo pasa a transcripcion los segmentos con voz, reduciendo el consumo de CPU. El autor demuestra esta cadena con los mismos ficheros INT8 de Parakeet.
- Paquetes de aplicaciones con descargas pequenas: al sustituir el grafo estandar de 1.250.932 bytes por 635.493 bytes (-49,2 %) o el de `istupakov/silero-vad-onnx` de 2.204.103 bytes (-71,2 %), el instalador y el tiempo de arranque en frio se reducen, relevante para extensiones, escritorios y contenedores con cuotas de imagen.
- VAD en el navegador: con `@ricky0123/vad-web` 0.0.31 y el fichero servido como `silero_vad_v6.onnx`, es viable detectar inicio y fin de habla en tiempo real sin salir del cliente, util para pulsar-a-hablar, dictado web o grabacion que se activa con la voz.
- Transcripcion por lotes en CPU: usando `python demo.py recording.wav --parakeet-dir parakeet` sobre audio mono a 16 kHz, se segmenta y transcribe en CPU; con ficheros INT8 y un VAD ligero es una opcion para servidores sin GPU.
- Integracion en `sherpa-onnx`: el fichero sirve como ejemplo de modelo nativo de CPU en la documentacion de `sherpa-onnx` 2.0.3, util para pipelines de reconocimiento offline en dispositivos.
- Trabajo con audio consultado desde el Hub: al instalar `onnx-asr[cpu,hub]==0.12.0` y llamar a `load_vad("strangelab/silero-vad-v6.3-16k-onnx-fp16-storage")` se obtiene directamente el grafo compacto; el autor advierte que fijar la version del paquete Python no fija el archivo del Hub.
- Reproductibilidad de evaluaciones: como el comportamiento es casi identico al de v6.3 oficial (69 de 70 clips sin cambios), se puede usar para comparar pipelines ASR sobre conjuntos pequenos sin cambiar los resultados de segmentacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (Strange Lab), marcados como `verified: false` en el model-index. Conjunto de evaluacion: 70 clips reservados de LibriSpeech y AMI, con el mismo reconocedor Parakeet INT8 en CPU.

| Metrica | Oficial v6.3 | v6.3 compacto (este modelo) |
|---|---:|---:|
| Tamano del grafo ONNX | 1.250.932 bytes | 635.493 bytes |
| Reduccion de descarga | — | 49,2 % |
| WER de la cadena ASR | 20,03 % | 20,07 % |
| Clips con timestamps y transcripciones identicos a v6.3 | — | 69 de 70 |
| Puntos medios de palabra AMI fuera de voz detectada | 76 de 1.519 | 76 de 1.519 |

Frente a otros grafos consultados por el autor: el fichero compacto es un 71,2 % mas pequeno que el grafo v6.3 de 2.204.103 bytes de `istupakov/silero-vad-onnx`, y queda muy cerca del export de ONNX Community de 8 bits de diciembre de 2024 (639.383 bytes). No se han publicado latencias ni throughput en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: es el caso principal; el README usa `providers=["CPUExecutionProvider"]` con `onnxruntime` 1.32.0 y la API de `onnx-asr`.
- VRAM estimada para inferencia: no disponible; el autor indica que el ahorro de memoria en ejecucion respecto a FP32 no se ha medido.
- GPU recomendadas: no aplica ni se indican; no hay pruebas publicadas en GPU.
- Cabe en cualquier equipo de consumo por el tamano del grafo (635.493 bytes), incluido el navegador con WebAssembly mediante `@ricky0123/vad-web`.
- Opciones de despliegue: `onnxruntime` (CPU), `onnx-asr` 0.12.0 y 0.13.0, `@ricky0123/vad-web` 0.0.31 (navegador) y `sherpa-onnx` 2.0.3. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Solo se informa de que la grabacion publica de 60 s produjo 21 intervalos de voz, sin medidas de tiempo.

## Comparativa con modelos similares

| Modelo | Formato / tamano | Contexto / tipo de audio | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `strangelab/silero-vad-v6.3-16k-onnx-fp16-storage` | ONNX, 635.493 bytes, pesos en FP16 | VAD, audio mono 16 kHz | WER de cadena 20,07 %; 69/70 clips identicos a v6.3; 76/1.519 fallos AMI | MIT | Hub de Hugging Face |
| `istupakov/silero-vad-onnx` (v6.3) | ONNX, 2.204.103 bytes | VAD, mismo modelo base | No detallado en la informacion disponible; el compacto es un 71,2 % menor | No disponible en la informacion | Hub de Hugging Face |
| Converision de ONNX Community (diciembre de 2024, 8 bits) | ONNX, 639.383 bytes | VAD Silero (version anterior a v6.3) | No disponible; el autor lo cita solo por tamano | No disponible en la informacion | Hub de Hugging Face |
| Grafo v6.2 de `istupakov/silero-vad-onnx` | ONNX | VAD, misma base | 19 intervalos en la grabacion publica frente a 21 en v6.3 | No disponible en la informacion | Hub de Hugging Face |

## Limitaciones y advertencias

- Solo audio mono a 16 kHz: el README indica explicitamente ese formato para la entrada; no se documenta soporte para otras frecuencias de muestreo ni para canales multiples.
- Los resultados son mediciones del autor y estan marcados como no verificados (`verified: false`), y el conjunto de evaluacion es pequeno (70 clips).
- El ahorro es solo de descarga: la memoria en tiempo de ejecucion no se ha medido, por lo que no debe asumirse una reduccion equivalente de RAM.
- La ganancia en WER es marginal pero negativa (20,07 % frente a 20,03 %), y 1 de 70 clips no coincide con v6.3 oficial en timestamps y transcripciones.
- Fijar la version de `onnx-asr` no fija el archivo descargado del Hub: el autor senala que los ficheros actuales se comprobaron con 0.12.0 y 0.13.0, y la version 0.13.0 requiere nombre o ruta de modelo y no tiene el metodo `segment_batch` que usa `demo.py`.
- El uso en navegador depende de una configuracion concreta (`model: "v6"`, fichero servido como `silero_vad_v6.onnx`, worklet y assets WASM); solo se verifico en Chrome con una grabacion publica.
- La model card disponible sobre `sherpa-onnx` 2.0.3 esta truncada, por lo que no se pueden confirmar los detalles de esa integracion.
- Licencia MIT: permite uso comercial con atribucion y sin garantia, pero el modelo base de Silero y los pesos originales deben revisarse en su repositorio oficial.
- No se especifican sesgos, comportamiento con audio ruidoso ni deteccion de voz sobre musica o ruido; al ser un VAD no hay riesgo de alucinacion textual, pero si posible perdida de intervalos de habla (76 de 1.519 puntos medios de palabra AMI fuera de voz detectada).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/strangelab/silero-vad-v6.3-16k-onnx-fp16-storage
- Ficha de mediciones y limitaciones citada por el autor: https://huggingface.co/strangelab/silero-vad-v6.3-16k-onnx-fp16-storage/blob/0adb4e13113c5ae5970b5e42af291679509e7026/README.md
- Release oficial de Silero v6.3: https://github.com/snakers4/silero-vad/releases/tag/v6.3
- Pesos oficiales de origen: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/src/silero_vad/data/silero_vad_16k_op15.onnx
- Grabacion publica de 60 s de prueba: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/tests/data/test.wav
- Script de conversion: `convert.py` en el repositorio del modelo
- Demo: `demo.py` en el repositorio del modelo
- `onnx-asr` 0.12.0: https://github.com/istupakov/onnx-asr/releases/tag/v0.12.0
- Grafo v6.3 de referencia: https://huggingface.co/istupakov/silero-vad-onnx/tree/4eb445749f1adca3812a6a971e870c7d344d733d
- Grafo v6.2 anterior: https://huggingface.co/istupakov/silero-vad-onnx/tree/b3e3ee3cce4c11ceb63b1a0b229d916069c1ddf6
- Exports de ONNX Community (diciembre de 2024): https://huggingface.co/onnx-community/silero-vad/tree/e71cae966052b992a7eca6b17738916ce0eca4ec/onnx
- Parakeet TDT 0.6B v3 ONNX INT8: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Configuracion en navegador de `@ricky0123/vad-web`: https://docs.vad.ricky0123.com/user-guide/browser/
- Seleccion de modelos de `@ricky0123/vad-web`: https://docs.vad.ricky0123.com/user-guide/models/

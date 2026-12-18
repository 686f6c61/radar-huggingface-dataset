# Xylolabs/whisper-large-v3-turbo-QCS6490

## Resumen

`Xylolabs/whisper-large-v3-turbo-QCS6490` es una distribucion cuantizada en formato QNN (Qualcomm AI Engine Direct) del modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo`, publicada por Xylolabs para ejecutarse sobre la NPU Hexagon de la plataforma Qualcomm QCS6490 (DragonWing). El paquete incluye tanto el encoder de 32 capas como el decoder de 4 capas en precision W8A16 (pesos de 8 bits, activaciones de 16 bits), empaquetados como context binaries de QNN y consumidos a traves de `onnxruntime-qnn`.

El modelo resuelve el problema de ejecutar Whisper large-v3-turbo en hardware embebido de Qualcomm sin depender de GPU ni de servidores en la nube, con un footprint de aproximadamente 1,19 GB de binario y un consumo de memoria RSS de 204 MB en inferencia. Segun los datos del autor, procesa una ventana log-mel de 30 segundos con un RTF de 0,246 y una velocidad de decodificacion de 18,22 tokens/s en modo `burst`.

Es relevante porque demuestra una ruta practica de despliegue de ASR de alta calidad en dispositivos edge con NPU dedicada, un escenario cada vez mas comun en IoT industrial, automocion y dispositivos portatiles. El repo ocupa 1,3 GB y esta etiquetado como multilingue, con enfasis declarado en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo: 32 capas encoder, 4 capas decoder) |
| Parametros totales | no disponible (modelo base: whisper-large-v3-turbo, ~809 M en el original; no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (log-mel); longitud de contexto textual no disponible |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en encoder y decoder |
| Idiomas soportados | Multilingue; etiquetas explicitas: en, ko |
| Licencia | MIT (heredada de openai/whisper-large-v3-turbo) |
| Formato de pesos | QNN context binaries (consumidos via onnxruntime-qnn); repo de 1,3 GB |
| Modelo base | openai/whisper-large-v3-turbo (commit `41f01f3fe87f`) |
| Runtime | onnxruntime + onnxruntime-qnn |
| Acelerador objetivo | Qualcomm Hexagon NPU (HTP v68, QCS6490 DragonWing) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo: un transformer encoder-decoder con encoder de 32 capas y decoder reducido a 4 capas (frente a las 32 del large-v3 original), lo que acelera la decodificacion a costa de una ligera perdida de calidad frente al large-v3 completo. La entrada es un espectrograma log-mel de 30 segundos y la salida son tokens de texto con soporte multilingue y de traduccion.

El proceso de entrenamiento del modelo base no se detalla en la informacion disponible; se hereda de `openai/whisper-large-v3-turbo`. La innovacion de esta publicacion es la cuantizacion y el empaquetado para QNN: el autor convierte encoder y decoder a W8A16 y genera context binaries especificos para la NPU Hexagon HTP v68 de la plataforma QCS6490. No se documentan tecnicas de calibracion concretas, datos de calibracion ni si se aplico destilacion o fine-tuning adicional. Tampoco se mencionan innovaciones como decodificacion especulativa o attention lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue sobre ventanas de audio de 30 segundos.
- Transcripcion en ingles y coreano con etiquetas explicitas; el modelo base soporta mas idiomas, aunque la distribucion cuantizada solo declara `multilingual`, `en` y `ko`.
- Traduccion de audio a texto (capacidad heredada de Whisper, no verificada en esta distribucion).
- Ejecucion en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`, sin GPU.
- Inferencia en modo `burst` con bajo consumo de memoria (RSS de 204 MB medido).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion en dispositivos edge con NPU Qualcomm: el modelo se ejecuta sobre la Hexagon HTP v68 del QCS6490 con un RTF de 0,246, lo que permite transcribir audio en tiempo casi real en equipos embebidos sin conexion a la nube.
- Subtitulado local en dispositivos portatiles o industriales: con 204 MB de RSS y 1,19 GB de binario, cabe en plataformas con memoria limitada y permite generar subtitulos en ingles o coreano sin enviar audio a servidores externos.
- Asistentes de voz en automocion o IoT: la ejecucion en NPU libera CPU y GPU para otras tareas del sistema, y el bajo consumo de memoria facilita la integracion en firmware de dispositivos con recursos restringidos.
- Procesamiento de audio en entornos sin conectividad: al ser un paquete local con runtime onnxruntime-qnn, es adecuado para despliegues offline en campo, como mantenimiento industrial o equipos medicos.
- Pipelines de transcripcion por lotes en hardware Qualcomm: el script `run_whisper_qc.py` permite automatizar la transcripcion de ficheros WAV en un flujo reproducible sobre el QCS6490.
- Evaluacion y prototipado de ASR cuantizado: util para investigadores que quieran medir el impacto de W8A16 en calidad y latencia frente al modelo base en FP16 antes de llevarlo a produccion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana log-mel de 30 s):

| Hardware | Precision | Binario | Encoder (30 s) | Decoder (AR=1, tokens/s) | RTF 30 s | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 1.188,1 MB | 5.421 ms | 18,22 | 0,246 | 204 MB / 48,1 °C |

No se han publicado resultados de benchmarks de calidad (WER, MMLU u otros) en la informacion disponible. El autor remite a un fichero `BENCHMARKS.md` para el desglose completo de precisiones, que no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM de GPU; el modelo se ejecuta en NPU Hexagon. RSS medido de 204 MB en inferencia y binario de 1.188,1 MB.
- GPU recomendadas: no aplica; el objetivo es la NPU Hexagon HTP v68 de Qualcomm QCS6490 (DragonWing). No se documenta soporte para A100, H100, RTX 4090 ni otras GPU.
- Cabe en consumer GPU: no aplica; el paquete esta empaquetado para QNN y no es un formato generico de GPU.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_whisper_qc.py` incluido en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: encoder de 5.421 ms para 30 s de audio, decoder a 18,22 tokens/s con `AR=1`, RTF de 0,246 y temperatura de 48,1 °C en el QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-turbo-QCS6490 | no disponible (base ~809 M) | 30 s | W8A16 (QNN) | MIT | Hugging Face, 67 descargas |
| openai/whisper-large-v3-turbo | ~809 M | 30 s | FP16/BF16 | MIT | Hugging Face, modelo base |
| openai/whisper-large-v3 | ~1.550 M | 30 s | FP16/BF16 | MIT | Hugging Face |
| openai/whisper-large-v2 | ~1.550 M | 30 s | FP16/BF16 | MIT | Hugging Face |

La comparativa se limita al ecosistema Whisper porque no se dispone de datos de otros modelos ASR cuantizados para NPU Qualcomm en la informacion proporcionada. La ventaja diferencial de esta distribucion es la ejecucion en Hexagon NPU con W8A16 y un RTF de 0,246; la contrapartida es que solo es portable a hardware Qualcomm compatible con QNN.

## Limitaciones y advertencias

- Dependencia total del hardware Qualcomm: los context binaries QNN solo se ejecutan en NPU Hexagon compatibles (HTP v68 en QCS6490); no son portables a GPU ni CPU genericas.
- Idiomas declarados limitados a `multilingual`, `en` y `ko` en las etiquetas; no se garantiza el rendimiento en otros idiomas del modelo base.
- No se publican metricas de calidad (WER) tras la cuantizacion W8A16, por lo que el impacto en precision frente al modelo base no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion y errores de transcripcion inherente a Whisper, especialmente en audio con ruido, acentos o dominios tecnicos; no hay datos especificos de esta distribucion.
- Ventana de audio fija de 30 s; audios mas largos requieren segmentacion externa.
- Licencia MIT heredada del modelo base; se recomienda revisar el fichero `NOTICE` del repo para condiciones adicionales.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Repo con 67 descargas y 0 likes en el momento de la consulta; ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Commit del modelo base referenciado: `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`
- Repositorio del autor (assets y referencia de proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repo de Hugging Face (no incluido en la informacion proporcionada)
- Licencia: `LICENSE` y `NOTICE` en el repo de Hugging Face

# rawanai966/FCPE-pitch-TFLite

## Resumen

FCPE (Fast Context-based Pitch Estimation) es un estimador neuronal de tono fundamental (f0) para audio monofónico, desarrollado por Yuxin Luo, Ruoyi Zhang, Lu-Chuan Liu, Tianyu Li y Hangyu Liu, con repositorio upstream en CNChTu/FCPE. Este repositorio concreto (rawanai966/FCPE-pitch-TFLite) no es un modelo nuevo: es la conversión a TFLite del checkpoint original `fcpe_c_v001.pt` (10,8 M de parámetros), partiendo de una exportación ONNX previa del mismo autor de la conversión. Los pesos no se han reentrenado, ajustado ni cuantizado.

El interés de la publicación es de despliegue: permite ejecutar el estimador de pitch en runtimes TFLite/LiteRT de CPU sin operadores personalizados, lo que facilita su integración en aplicaciones móviles, embebidas o de escritorio. El precio de esa portabilidad es una ventana de entrada fija de 256 fotogramas (2,56 s a 10 ms de salto), lo que obliga a trocear el audio y coser las trayectorias de f0.

La relevancia es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la propia model card documenta que los artefactos int8 y float16 no se publican porque fallan en runtime CPU, por lo que la única variante operativa es la float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimacion de pitch basada en contexto (FCPE); detalles internos de capas no disponibles |
| Parametros totales | 10,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 256 fotogramas = 2,56 s a 10 ms de salto |
| Tipos de cuantizacion | solo float32 publicado; int8 dinamico y float16 intentados pero no publicados por fallos en runtime CPU |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT, Copyright (c) 2023 CN_ChiTu |
| Formato de pesos | TFLite (`fcpe_mel2f0_float32_256frames.tflite`, 43.801.724 bytes); ONNX upstream disponible en rawanai966/FCPE-pitch-ONNX |

Entrada y salida del grafo TFLite:

| Elemento | Valor |
|---|---|
| Entrada `mel` | forma `[1, 256, 128]` |
| Salida `f0` | forma `[1, 256, 1]` |
| Frecuencia de muestreo del ejemplo | 16 kHz mono |
| Salto entre fotogramas | 10 ms |
| SHA-256 del fichero TFLite | `73471daeecde14e38f59d4698ba39aa59af09f9759d0a77bf59d04bf3c096de0` |
| Operadores personalizados | ninguno |
| Operadores Flex | ninguno |

## Arquitectura y entrenamiento

El modelo original es FCPE, descrito en el paper arXiv:2509.15140 como un estimador de pitch basado en contexto y rapido para audio monofonico. La model card de esta conversion no detalla la arquitectura interna (tipo de bloques, atencion, capas convolucionales o numero de capas), por lo que ese extremo queda como no disponible. Lo que si consta es el tamano del checkpoint de origen, `fcpe_c_v001.pt`, con 10,8 M de parametros y SHA-256 `b9aeaeb673436eeda50ceafd632aa681aa63417e52eae4207503d180c9b10015`, tomado del commit `6a149c1afb1c7e7821b71869dfb31ad50c95b516` de CNChTu/FCPE y presente tambien en el paquete PyPI `torchfcpe` 0.0.4. No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO; al ser un modelo de regresion de f0, no aplica el paradigma de alineacion de modelos de lenguaje.

La innovacion de esta publicacion es exclusivamente de conversion. El pipeline (recogido en `convert.py`) usa onnx2tf 2.6.9 con backend `flatbuffer_direct`, TensorFlow 2.21.0, onnx 1.20.1, onnxsim y ai-edge-litert 2.1.2 sobre Python 3.12, en una maquina Linux de un nucleo y 2 GB. Se aplicaron dos cambios exactos en el grafo: eliminar `IsInf`, porque TFLite no tiene kernels float64 y el build fallaba en `allocate_tensors` con `Type FLOAT64 is unsupported by op Abs`, reescribiendo `IsInf(Cast(x, float64))` como `Abs(x) > FLT_MAX` en float32 (equivalente para toda entrada float32, NaN incluido); y fijar las formas, porque con eje dinamico el grafo convertido fallaba con `num_input_elements != num_output_elements (32768 != 512)` al plegarse un reshape a `[1, 512, 1]`. Las 256 entradas (fotogramas) se fijan en el grafo y todas las computaciones de forma se pliegan con onnxsim. No se sustituyo ni aproximo nada mas.

## Capacidades

- Estimacion de frecuencia fundamental (f0) en audio monofonico, tanto voz cantada como habla.
- Salida de f0 por fotograma a 10 ms de salto, con deteccion de tramos con y sin voz (la comparativa de la model card mide error en cents solo en fotogramas donde ambas salidas son voiced).
- Entrada en forma de mel-espectrograma `[1, 256, 128]` a 16 kHz; el repositorio incluye `example.py` que ejecuta el fichero TFLite sobre un wav mono de 16 kHz.
- Ejecucion en kernels TFLite estandar sin operadores custom ni Flex, lo que habilita despliegue en runtimes LiteRT de CPU.
- Procesamiento por trozos con cosido posterior de las trayectorias de f0 (la ventana es fija de 256 fotogramas).
- No soporta tool calling, agentes, razonamiento multietapa, vision, audio generativo ni capacidades multilingues de texto: es un modulo de analisis de audio, no un modelo conversacional.
- La model card menciona una comparativa frente al grafo ONNX float32 con error de 0,0006 cents de mediana (0,0007 Hz para la misma ventana), lo que se atribuye a redondeo float32 y no a perdida de conversion.

## Casos de uso

- Afinacion y correccion vocal en aplicaciones moviles: el modelo cabe en un runtime TFLite de CPU y ofrece f0 cada 10 ms, suficiente para retroalimentacion de afinacion en tiempo casi real troceando el audio en ventanas de 2,56 s.
- Transcripcion melodica de voz cantada: sobre grabaciones de voz solista, la trayectoria de f0 por fotograma permite extraer contornos melodicos y compararlos con una transcripcion de referencia.
- Analisis de entonacion en aprendizaje de idiomas: la salida de f0 en habla continua permite comparar curvas de tono entre alumno y referencia, aunque la ventana fija obliga a un cosido cuidadoso en fronteras.
- Deteccion de voz y actividad tonal en pipelines de audio: la distincion entre fotogramas voiced y unvoiced que se desprende de la salida sirve como etapa previa a un sistema de segmentacion o diarizacion.
- Prototipado en dispositivos embebidos: al no usar operadores custom, el fichero puede integrarse en aplicaciones Android o Raspberry Pi mediante LiteRT sin recompilar kernels.
- Control de sintetizadores o efectos controlados por pitch: con 100 fotogramas por segundo, la salida puede alimentar vocoders, armonizadores o efectos de correccion tonal en tiempo real.
- Investigacion en estimacion de pitch: como referencia portatil del checkpoint `fcpe_c_v001.pt` para validar implementaciones propias frente al grafo ONNX original.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) porque no aplican a un estimador de f0. Publica en cambio mediciones de fidelidad numerica de la conversion sobre 75,0 s de voz cantada seca en solitario de VocalSet (10 clips) y 51,78 s de habla de LibriSpeech test-clean (10 hablantes, 6,35 s cada uno, truncado donde el clip era mas corto), comparando el TFLite con `fcpe_mel2f0_fp32.onnx` bajo onnxruntime 1.26.0, en un hilo de CPU y con fotogramas de 10 ms:

| Comparacion | Metrica | Resultado |
|---|---|---|
| Misma ventana de 256 fotogramas (aisla la conversion) | Error en cents (mediana) | 0,0006-0,0007 cents |
| Misma ventana, equivalencia en frecuencia | Error | 0,0007 Hz |
| Int8 dinamico | Tamano | 11.597.328 bytes (no publicado; falla en `allocate_tensors` con `input1->type != input2->type (FLOAT32 != INT8)` en `GREATER`) |
| Float16 | Tamano | 21.966.140 bytes (no publicado; `CONV_2D` no acepta float16 en CPU sin delegado GPU o XNNPACK fp16) |

Los errores se miden solo en fotogramas donde ambas salidas estan marcadas como voiced. No hay datos publicados de error de pitch frente a una referencia ground truth (por ejemplo, respecto al f0 anotado de VocalSet o LibriSpeech), ni de coste de cosido de ventanas, ni de latencia o throughput.

## Requisitos de hardware

- Tamaño del artefacto: 43.801.724 bytes en float32, aproximadamente 41,8 MiB en disco; el checkpoint original tiene 10,8 M de parametros, lo que situa la huella en memoria en el orden de decenas de MB en float32, ampliable con los tensores intermedios.
- GPU: no se documenta uso de GPU; el fichero publicado esta pensado para kernels de CPU. El build float16 no funciona sin delegado GPU o XNNPACK fp16.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) por tamano, pero no se ha medido ni validado ejecucion en GPU en la informacion disponible.
- Opciones de despliegue: LiteRT / TFLite (`ai-edge-litert` 2.1.2 es la version usada en las mediciones), TensorFlow 2.21.0 para la conversion; para el grafo ONNX de origen, onnxruntime 1.26.0; el ecosistema PyTorch de FCPE (`torchfcpe`) queda como alternativa sobre el checkpoint original.
- Latencia y throughput: no disponibles. Las mediciones publicadas son de exactitud numerica en un hilo de CPU, no de tiempo de ejecucion.
- CPU de referencia en la conversion: maquina Linux de un nucleo y 2 GB, lo que indica que la conversion no exige hardware especial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Estado en la informacion disponible |
|---|---|---|---|---|---|
| FCPE TFLite (rawanai966) | 10,8 M | Ventana fija 256 fotogramas (2,56 s) | TFLite float32 | MIT | Publicado, 0 descargas, 0 likes |
| FCPE ONNX (rawanai966/FCPE-pitch-ONNX) | 10,8 M | Exportacion ONNX del mismo checkpoint (opset 17) | ONNX | MIT | Publicado; referencia de comparacion numerica |
| FCPE PyTorch (`fcpe_c_v001.pt`, CNChTu/FCPE) | 10,8 M | Checkpoint original, paquete `torchfcpe` 0.0.4 | PyTorch (.pt) | MIT | Upstream |
| FCPE int8 dinamico / float16 (mismo repo) | 10,8 M | Igual | TFLite | MIT | Convertidos pero NO publicados (fallan en CPU) |

Alternativas de terceros (CREPE, RMVPE, pYIN, entre otros) no aparecen en la informacion proporcionada; no se dispone de datos comparativos con ellas.

## Limitaciones y advertencias

- Ventana de entrada fija de 256 fotogramas (2,56 s a 10 ms): el audio debe trocearse y las trayectorias de f0 coserse; la model card advierte explicitamente de que el cosido tiene un coste que llega a cuantificar, pero el dato de ese coste no aparece en el texto disponible.
- Solo hay un artefacto operativo: float32. El int8 dinamico falla en `allocate_tensors` por mezclar FLOAT32 e INT8 en una comparacion `GREATER`, y el float16 falla en `CONV_2D` en CPU sin delegado GPU o XNNPACK fp16.
- El modelo trabaja sobre mel-espectrogramas de 16 kHz; se desconoce el comportamiento con otras frecuencias de muestreo distintas del ejemplo incluido.
- No hay resultados de error frente a ground truth anotado: las unicas cifras publicadas comparan la salida TFLite con la ONNX, no la calidad del estimador de pitch.
- Al ser un modelo monofonico de f0, no hay garantias documentadas sobre polifonia, musica con varios instrumentos o audio con ruido de fondo.
- Sesgos conocidos: no disponibles; la model card no reporta analisis de sesgo ni de dominio (por ejemplo, canto frente a habla en otros idiomas).
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos; si aplica el riesgo de detectar voz o pitch erroneo en fotogramas voiced/unvoiced, sin tasas publicadas en la informacion disponible.
- Licencia MIT con Copyright (c) 2023 CN_ChiTu: permite uso comercial con atribucion y conservacion del aviso de licencia; se debe mantener el texto `LICENSE` (1.065 bytes) sin cambios.
- Advertencia de procedencia: los pesos son de los autores de FCPE; la conversion TFLite la publica la cuenta rawanai966 el 27 de diciembre de 2026 y ni el modelo ni los pesos son de esa cuenta, segun la propia model card.
- Repositorio sin validacion de comunidad: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en produccion.
- El modelo ha sido validado solo sobre 75,0 s de voz cantada de VocalSet y 51,78 s de habla de LibriSpeech test-clean, con 20 clips en total.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rawanai966/FCPE-pitch-TFLite
- Exportacion ONNX del mismo checkpoint: https://huggingface.co/rawanai966/FCPE-pitch-ONNX
- Paper: https://arxiv.org/abs/2509.15140
- Repositorio upstream de FCPE: https://github.com/CNChTu/FCPE
- Checkpoint original en upstream: https://github.com/CNChTu/FCPE/blob/6a149c1afb1c7e7821b71869dfb31ad50c95b516/torchfcpe/assets/fcpe_c_v001.pt
- Licencia MIT upstream: https://github.com/CNChTu/FCPE/blob/main/LICENSE

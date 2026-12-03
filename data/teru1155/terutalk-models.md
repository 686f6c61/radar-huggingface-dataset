# Teru1155/terutalk-models

## Resumen

Terutalk models es una coleccion de ficheros ONNX publicada por el usuario Teru1155 en Hugging Face, pensada para su uso dentro de la aplicacion movil Terutalk (iOS y Android). No es un modelo de lenguaje ni un modelo entrenado por el autor: son conversiones a ONNX de dos modelos de procesamiento de voz publicados por terceros, con los pesos originales intactos. El objetivo concreto es la extraccion de la voz de un hablante objetivo a partir de audio con voces solapadas, ejecutandose en el propio dispositivo mediante ONNX Runtime.

El repositorio contiene dos componentes independientes. El primero, `realtse_causal`, implementa extraccion de hablante objetivo (target-speaker extraction) en modo causal, con unos 16 ms de look-ahead, y se compone de dos grafos: uno de enrolamiento que procesa unos 3 s de la voz del hablante objetivo y otro que procesa cada fragmento de la mezcla. El segundo, `mossformer2_ss_16k`, realiza separacion de dos hablantes a 16 kHz y devuelve dos senales separadas, entre las que la aplicacion selecciona la mas proxima al voiceprint del hablante objetivo.

La relevancia de esta ficha es acotada: no se trata de un modelo fundacional ni de un LLM, sino de un paquete de artefactos de inferencia para una app concreta, con licencia Apache-2.0 y un tamano de repositorio de 0,4 GB. Resulta util como referencia para quien quiera integrar separacion y extraccion de voz en movil con ONNX Runtime, pero no debe evaluarse con los criterios habituales de un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | REAL-TSE causal (extraccion de hablante objetivo) y MossFormer2 (separacion de hablantes); ambas exportadas a ONNX |
| Parametros totales | no disponible (el autor no publica recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio: ~3 s de enrolamiento y fragmentos de hasta 10 s en el separador |
| Tipos de cuantizacion | pesos MatMul cuantizados a int8 (dinamica) en `chunk_int8.onnx` y `mossformer2_int8.onnx`; `enroll.onnx` sin cuantizar declarada |
| Idiomas soportados | no disponible (procesamiento acustico independiente del idioma) |
| Licencia | Apache-2.0; el encoder ECAPA-TDNN interno es CC BY 4.0 |
| Formato de pesos | ONNX (opset 17, IR 8 en el separador) |

## Arquitectura y entrenamiento

El componente `realtse_causal` deriva del baseline REAL-TSE de Ke Zhang (`tfmap_context_causal_100`), un sistema de extraccion de hablante objetivo que opera de forma causal con aproximadamente 16 ms de look-ahead. Se divide en dos grafos con el diseno de VoxLock 1.1.1: `enroll.onnx` (12.476.165 bytes) se ejecuta una vez sobre unos 3 s de la voz del hablante objetivo, y `chunk_int8.onnx` (66.609.156 bytes) procesa cada fragmento de la mezcla. El encoder de hablante embebido es un ECAPA-TDNN de WeSpeaker entrenado sobre VoxCeleb. La conversion se hizo de PyTorch a ONNX con opset 17 y cuantizacion dinamica int8 de los pesos MatMul del grafo de fragmentos. El metadato `output_gain` vale -1,0, de modo que la salida devuelve la voz objetivo multiplicada aproximadamente por -1.

El componente `mossformer2_ss_16k` es una conversion de MossFormer2_SS_16K de Alibaba Speech Lab, un separador de dos hablantes a 16 kHz. La entrada es `mix` con forma (1, T) en float32 y la salida son `s1` y `s2` con forma (1, T). Se exporto con el tracer de TorchScript (opset 17, IR 8, longitud arbitraria) y se cuantizaron a int8 dinamico los pesos MatMul. El autor indica que se verifico contra PyTorch en clips de 3,2 a 60 s. El consumo de memoria crece con la duracion del clip (unos 1,4 GB en CPU con ONNX Runtime para 10 s), por lo que la app lo ejecuta en piezas de 10 s o menos. No se publican datos sobre el dataset de entrenamiento original, numero de horas, ni sobre si hubo ajuste fino adicional en estas conversiones.

## Capacidades

- Extraccion de la voz de un hablante objetivo a partir de audio con voces solapadas, en modo causal con ~16 ms de look-ahead.
- Enrolamiento del hablante objetivo a partir de una muestra de unos 3 s mediante `enroll.onnx`.
- Separacion de dos hablantes simultaneos a 16 kHz, con salida de dos pistas (`s1`, `s2`).
- Seleccion de la pista del hablante objetivo comparando el voiceprint con la muestra de enrolamiento (logica implementada en la app, no en los grafos).
- Inferencia en dispositivo con ONNX Runtime en iOS y Android.
- Procesamiento por fragmentos para acotar el consumo de memoria (piezas de 10 s o menos en el separador).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni vision; no es un modelo de lenguaje.
- No se documentan capacidades multilingues ni especificas de idioma.

## Casos de uso

- Extraccion de voz en llamadas o reuniones con solapamiento: `realtse_causal` permite aislar la voz de un participante concreto tras un enrolamiento de 3 s, util para transcripcion posterior o para mejorar la inteligibilidad de una pista.
- Transcripcion selectiva de un hablante: se aisla la voz objetivo y se envia a un ASR, reduciendo confusiones cuando dos personas hablan a la vez.
- Separacion de dos hablantes en grabaciones de entrevistas: `mossformer2_ss_16k` genera dos pistas independientes que luego se asignan a cada interlocutor comparando voiceprints.
- Preprocesado en apps moviles de accesibilidad: el procesamiento en dispositivo con ONNX Runtime evita enviar audio a servidores y permite subtitulado o amplificacion de la voz relevante en tiempo real.
- Limpieza de audio para podcasts o notas de voz: separacion en clips de hasta 10 s para eliminar la voz de fondo o de un segundo hablante no deseado.
- Filtrado de voz en grabaciones de vigilancia o analisis forense: extraccion de un hablante concreto a partir de una muestra de referencia, con la salvedad de las limitaciones de calidad y de las restricciones legales aplicables.
- Integracion en pipelines de evaluacion de modelos de voz: los ficheros ONNX sirven como referencia reproducible para comparar separadores y extractores en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona una verificacion de equivalencia entre la exportacion ONNX y PyTorch en clips de 3,2 a 60 s para MossFormer2, sin metricas de calidad (SI-SDR, SDR, etc.).

## Requisitos de hardware

- VRAM: no aplica en el caso movil; en CPU, el separador MossFormer2 consume aproximadamente 1,4 GB de memoria con ONNX Runtime para clips de 10 s.
- GPU recomendadas: no disponibles; el diseno apunta a CPU y aceleradores moviles mediante ONNX Runtime, no a GPU de datacenter.
- Cabe en GPU de consumo: si, en la medida en que los grafos son pequenos (12 MB y 66 MB en REAL-TSE; 95 MB en MossFormer2), aunque no se documentan requisitos de VRAM concretos.
- Opciones de despliegue: ONNX Runtime (CPU y ejecution providers moviles); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se indica el look-ahead de ~16 ms en el extractor causal.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Contexto de audio | Disponibilidad |
|---|---|---|---|---|---|
| Terutalk models (este repo) | Extraccion de hablante objetivo + separacion de 2 hablantes | Apache-2.0 (encoder CC BY 4.0) | ONNX int8 dinamico | ~3 s enrolamiento; clips de hasta 10 s | Hugging Face, 0 descargas |
| REAL-TSE (Ke Zhang) | Extraccion de hablante objetivo | Apache-2.0 | PyTorch | Causal, ~16 ms look-ahead | GitHub |
| MossFormer2_SS_16K (Alibaba) | Separacion de 2 hablantes | Apache-2.0 | PyTorch | Longitud arbitraria (memoria creciente) | Hugging Face / ClearerVoice-Studio |
| VoxLock 1.1.1 (Arbaz Siddiqui) | Exportacion ONNX de REAL-TSE | Apache-2.0 | ONNX | Causal | GitHub |

La comparativa se limita a los modelos de origen y a la herramienta de exportacion citados por el autor; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling ni soporta agentes; cualquier expectativa en ese sentido es erronea.
- Los pesos no son del autor: son conversiones de modelos de terceros, por lo que la calidad depende enteramente de los originales.
- El encoder ECAPA-TDNN interno esta bajo CC BY 4.0, no Apache-2.0; es necesario atribuir a WeSpeaker y respetar esa licencia al redistribuir.
- El autor declara no tener afiliacion con los autores originales; no hay garantias de soporte ni mantenimiento.
- El separador consume memoria proporcional a la duracion del clip (~1,4 GB en CPU a 10 s), lo que obliga a trocear el audio.
- El metadato `output_gain` de -1,0 en REAL-TSE implica que la salida viene invertida en fase; hay que tenerlo en cuenta al integrarlo.
- No se documentan sesgos, tasas de alucinacion (no aplica) ni comportamiento por idioma; el rendimiento puede degradarse con acentos, ruido o mas de dos hablantes.
- El repositorio registra 0 descargas y 1 like, sin pipeline declarado ni idiomas; la validacion externa es practicamente inexistente.
- Uso comercial: Apache-2.0 lo permite, pero la licencia CC BY 4.0 del encoder impone condiciones de atribucion adicionales.
- El uso de extraccion de voz sobre grabaciones de terceros puede estar sujeto a normativa de proteccion de datos y consentimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Teru1155/terutalk-models
- REAL-TSE (Ke Zhang): https://github.com/REAL-TSE/wesep-real-tse
- WeSpeaker (encoder ECAPA-TDNN): https://github.com/wenet-e2e/wespeaker
- VoxLock (codigo de exportacion ONNX): https://github.com/arbazsiddiqui/voxlock
- MossFormer2_SS_16K (Alibaba Speech Lab): https://huggingface.co/alibabasglab/MossFormer2_SS_16K
- ClearerVoice-Studio: https://github.com/modelscope/ClearerVoice-Studio
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

# Teru1155/terutalk-models

## Resumen

Terutalk models es un repositorio de artefactos ONNX y datos auxiliares que alimentan la aplicacion movil Terutalk (iOS y Android) para procesamiento de voz en el dispositivo. No es un modelo de lenguaje generativo, sino una coleccion de tres bloques funcionales: extraccion de voz objetivo sobre habla solapada (REAL-TSE causal), separacion de dos hablantes (MossFormer2_SS_16K) y ayudas de lectura para ruso y arabe (tabla de acentos y modelo CATT de diacritizacion).

El autor, Teru1155, no entrena modelos propios: convierte a ONNX y empaqueta pesos y datos publicados por terceros (REAL-TSE de Ke Zhang, WeSpeaker, VoxLock, MossFormer2 de Alibaba Speech Lab, RUAccent y CATT de Abjad AI). El repositorio ocupa 0,5 GB y se distribuye bajo Apache 2.0, con componentes individuales bajo CC BY 4.0 y MIT.

Su relevancia es practica: ofrece un conjunto coherente de modelos pequenos (entre 37 KB y 96 MB por grafo) optimizados para inferencia local en movil, con cuantizacion int8 dinamica y latencia de unos 16 ms de look-ahead en la extraccion causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: REAL-TSE (target-speaker extraction causal con encoder ECAPA-TDNN), MossFormer2 (separacion de habla), CATT (transformer encoder-only para diacritizacion) y tabla de busqueda ordenada |
| Parametros totales | No disponible (pesos en bytes: enroll 12,5 MB; chunk_int8 66,6 MB; mossformer2_int8 95,6 MB; ar_vowels_encoder 77,9 MB; ar_vowels_decoder 37,3 KB) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica; ventana de audio: REAL-TSE causal con ~16 ms de look-ahead; MossFormer2 procesa clips de hasta 10 s en la app |
| Tipos de cuantizacion | int8 dinamica en pesos MatMul de los grafos chunk y MossFormer2; resto en float32 |
| Idiomas soportados | Ruso (tabla de acentos) y arabe (marcas vocalicas); audio independiente del idioma |
| Licencia | Apache 2.0 (repo); ECAPA-TDNN interno CC BY 4.0; ru_stress.bin MIT; ar_vowels Apache 2.0 |
| Formato de pesos | ONNX (opset 17, IR 8) y binario propio ordenado (ru_stress.bin) |

## Arquitectura y entrenamiento

El bloque `realtse_causal` implementa REAL-TSE en modo causal (`tfmap_context_causal_100`), con dos grafos: `enroll.onnx` se ejecuta una vez sobre unos 3 s de voz del hablante objetivo y `chunk_int8.onnx` procesa cada fragmento de la mezcla. El encoder de hablante es ECAPA-TDNN de WeSpeaker entrenado en VoxCeleb. La exportacion sigue el codigo de VoxLock v1.1.1 y el metadato `output_gain` vale -1,0, de modo que la salida devuelve la voz objetivo con ganancia invertida.

`mossformer2_ss_16k` es MossFormer2_SS_16K de Alibaba Speech Lab, separador de dos hablantes a 16 kHz que recibe `mix` (1, T) float32 y devuelve `s1` y `s2`. Se exporto con el trazador de TorchScript a opset 17 e IR 8 para cualquier longitud, con pesos MatMul cuantizados a int8 dinamico y verificado frente a PyTorch en clips de 3,2 a 60 s.

El bloque `ruby` no contiene redes generativas: `ru_stress.bin` es una tabla ordenada de 3.170.627 formas rusas con su vocal acentuada, reconstruida del diccionario de RUAccent excluyendo los homografos de `omographs.json.gz`. `ar_vowels_encoder.onnx` y `ar_vowels_decoder.onnx` son CATT (Character-based Arabic Tashkeel Transformer, encoder-only) de Abjad AI, sin modificaciones salvo el renombrado de ficheros. No se documentan datos de entrenamiento propios ni procesos de RLHF o DPO en este repositorio.

## Capacidades

- Extraccion de voz objetivo en tiempo real sobre habla solapada, con ~16 ms de look-ahead.
- Enrolamiento de hablante a partir de unos 3 s de audio de referencia.
- Separacion ciega de dos hablantes a 16 kHz, con seleccion posterior por similitud de huella vocal.
- Diacritizacion de texto arabe (marcas vocalicas) mediante encoder y decoder ONNX.
- Acentuacion de palabras rusas por consulta en tabla, excluyendo homografos ambiguos.
- Ejecucion 100 % en dispositivo (iOS y Android) con ONNX Runtime, sin dependencia de servidor.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento, no soporta tool calling ni agentes.

## Casos de uso

- Aplicaciones de accesibilidad auditiva en movil: aislar la voz del interlocutor elegido en una conversacion con ruido de fondo o varios hablantes, usando el grafo causal con 16 ms de look-ahead para mantener la sensacion de tiempo real.
- Transcripcion en reuniones con solapamiento: separar primero con MossFormer2 en fragmentos de 10 s o menos y elegir la pista cuya huella vocal se acerque a la muestra del hablante objetivo.
- Asistentes de pronunciacion para aprendices de ruso: consultar `ru_stress.bin` para mostrar la silaba acentuada sobre texto escrito, sin necesidad de conexion.
- Lectura asistida de arabe sin vocalizar: aplicar CATT para anadir marcas vocalicas antes de mostrar el texto o alimentar un sintetizador.
- Pipelines de grabacion en directo en iOS/Android: integrar `enroll.onnx` una vez al inicio de la sesion y `chunk_int8.onnx` por fragmento para filtrar la voz del usuario en notas de voz.
- Herramientas de subtitulado con identificacion de hablante: combinar la separacion de dos pistas con el encoder de hablante para etiquetar quien habla en cada segmento.
- Prototipado de investigacion en separacion de habla: usar los grafos ONNX cuantizados como linea base reproducible en CPU sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica verificacion de MossFormer2 frente a PyTorch en clips de 3,2 a 60 s y un consumo de memoria aproximado de 1,4 GB en ONNX Runtime CPU para un clip de 10 s.

## Requisitos de hardware

- VRAM: no aplica; los grafos estan pensados para CPU en movil. En CPU, MossFormer2 consume aproximadamente 1,4 GB de RAM con clips de 10 s, por lo que la app trocea entradas mayores.
- Tamano de cada grafo: enroll 12,5 MB, chunk_int8 66,6 MB, mossformer2_int8 95,6 MB, ar_vowels_encoder 77,9 MB, ar_vowels_decoder 37,3 KB; tabla ru_stress 15,8 MB.
- GPU: no se requieren ni se recomiendan; el diseno es de inferencia en dispositivo con ONNX Runtime.
- Consumer GPU: irrelevante para el caso de uso previsto; cualquier CPU moderna de movil o escritorio puede ejecutar los grafos.
- Despliegue: ONNX Runtime (CPU) en iOS y Android; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos.
- Latencia y throughput: ~16 ms de look-ahead en REAL-TSE causal; no se publican cifras de throughput para MossFormer2 ni para CATT.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terutalk models (este repo) | Paquete ONNX de TSE, separacion y diacritizacion | 0,5 GB total; grafos de 12 KB a 96 MB | ~16 ms look-ahead (TSE); clips <=10 s (MossFormer2) | Apache 2.0 (con ECAPA-TDNN CC BY 4.0 y ru MIT) | Hugging Face, 0 descargas, 1 like |
| REAL-TSE (Ke Zhang) | Target-speaker extraction en PyTorch | No disponible | Causal y no causal | Apache 2.0 | GitHub wesep-real-tse |
| MossFormer2_SS_16K (Alibaba) | Separacion de dos hablantes | No disponible en la ficha | Cualquier longitud en PyTorch | Apache 2.0 | Hugging Face alibabasglab |
| CATT (Abjad AI) | Diacritizacion arabe encoder-only | No disponible | Texto variable | Apache 2.0 | GitHub abjadai/catt |

La diferencia principal de Terutalk frente a los originales es el formato: versiones ONNX cuantizadas a int8 y empaquetadas para movil, no modelos nuevos ni reentrenados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no sirve para generacion de texto, razonamiento, codigo ni agentes.
- La extraccion causal depende de una muestra de enrolamiento de unos 3 s; la calidad cae si el hablante objetivo no esta bien representado o si hay mas de dos voces solapadas.
- MossFormer2 esta limitado a dos hablantes y la app lo ejecuta en fragmentos de 10 s o menos por consumo de memoria.
- La tabla `ru_stress.bin` excluye deliberadamente los homografos con dos acentos posibles, por lo que esas palabras no reciben acento.
- La diacritizacion arabe de CATT es encoder-only y no se documentan tasas de error en esta ficha.
- El componente ECAPA-TDNN interno esta bajo CC BY 4.0, no Apache 2.0: es obligatorio atribuir a WeSpeaker y VoxCeleb si se redistribuye.
- `ru_stress.bin` esta bajo MIT de RUAccent y los grafos CATT bajo Apache 2.0 de Abjad AI; hay que conservar los ficheros de licencia incluidos.
- El autor declara no tener afiliacion con los autores originales; los pesos y datos son de terceros.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia publica de uso en produccion ni soporte activo.
- No se publican benchmarks ni evaluaciones de calidad objetivas en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Teru1155/terutalk-models
- REAL-TSE (Ke Zhang): https://github.com/REAL-TSE/wesep-real-tse
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- VoxLock (exportacion ONNX): https://github.com/arbazsiddiqui/voxlock
- MossFormer2_SS_16K: https://huggingface.co/alibabasglab/MossFormer2_SS_16K
- ClearerVoice-Studio: https://github.com/modelscope/ClearerVoice-Studio
- RUAccent: https://huggingface.co/ruaccent/accentuator
- CATT (Abjad AI): https://github.com/abjadai/catt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

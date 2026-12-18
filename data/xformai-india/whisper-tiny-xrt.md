# XformAI-india/Whisper-tiny-xrt

## Resumen

Whisper-tiny-xrt es un paquete de cuantización (formato `.xrt`) del modelo de reconocimiento automático del habla openai/whisper-tiny, publicado por XformAI-india para su runtime XformAI. No es un modelo nuevo: los pesos son los del checkpoint original de OpenAI, reempaquetados en distintos anchos de bit (16, 8, 6, 5, 4 y 3 bits mixtos) para ejecutarse en el runtime `.xrt`, orientado a dispositivos móviles.

El paquete resuelve un problema de despliegue: llevar un modelo de voz a texto a un tamaño de entre 52 y 77 MB ejecutable en CPU de teléfono (probado en un Dimensity 1200) sin pérdida apreciable de precisión. La mitad del archivo corresponde a la tabla de 51.865 tokens, que se mantiene a 16 bits en todas las variantes, por lo que el tamaño apenas baja al reducir el ancho de los pesos.

Es relevante como referencia técnica de cuantización mixta: el autor documenta que un Whisper-tiny completamente a 3 bits entra en bucles de repetición (107 % de palabras erróneas, 6 de 60 grabaciones sin terminar), mientras que mantener el codificador ("la mitad que escucha") a 4 bits y el decodificador a 3 bits limita el error al 15,8 %. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, openai/whisper-tiny) |
| Parametros totales | ~39 millones (heredados de whisper-tiny; no desglosado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper; no detallada en la card) |
| Tipos de cuantizacion | f16 (16 bits), q8, q6, q5, q4 y q3 mixto (codificador a 4 bits, decodificador a 3 bits) |
| Idiomas soportados | No disponibles (la card menciona evaluacion en ingles y la app lo etiqueta como "English speech to text") |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (formato propietario del runtime XformAI); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper-tiny de OpenAI: un transformer encoder-decoder para transcripcion de voz, con el checkpoint original como base (`base_model: openai/whisper-tiny`). Este repositorio no realiza entrenamiento ni fine-tuning; solo reempaqueta los pesos en el formato `.xrt` del runtime XformAI.

La innovacion tecnica documentada es la estrategia de cuantizacion mixta. Los paquetes de 16 y 8 bits se derivan directamente del checkpoint, y los de menor ancho se generan a partir de los valores de 16 bits. Con todas las capas a 3 bits el modelo degenera en repeticiones (107 % de palabras erróneas, 6 de 60 grabaciones sin terminar); el codificador no soporta 3 bits pero el decodificador si, por lo que el paquete q3 usa `requantize_pack.py --wider` para mantener el codificador a 4 bits, con un coste de 0,9 MB. La tabla de vocabulario de 51.865 entradas (aproximadamente la mitad del archivo) se conserva siempre a 16 bits, lo que explica que el tamano apenas decrezca entre variantes.

Las mediciones de error se hicieron sobre 60 grabaciones en ingles de FLEURS (1261 palabras) en un portatil el 2026-12-07. Los paquetes de 16 a 4 bits transcribieron correctamente una grabacion cada uno en un Dimensity 1200 por linea de comandos (2026-12-05); el paquete q3 solo se ha probado en portatil.

## Capacidades

- Reconocimiento automatico del habla (voz a texto) en ingles, segun la evaluacion publicada.
- Transcripcion mediante variantes cuantizadas de 16 a 3 bits, con precision documentada por variante.
- Ejecucion en CPU de dispositivos moviles (probado en Dimensity 1200).
- Ejecucion en linea de comandos dentro del runtime XformAI.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio generativo (es un modelo ASR, no un LLM).
- No expone estimacion de confianza: la card indica que un paquete Whisper "no puede decir como de seguro estaba", por lo que en la app solo se usa cuando es el unico reconocedor activado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion de voz a texto en aplicaciones moviles sin conexion: el paquete q8 (59,9 MB) se integra en la app XformAI como "English speech to text" desde el build del 2026-12-08, con ejecucion en CPU del telefono (1,22 s por grabacion en Dimensity 1200). Es adecuado porque el tamano cabe en memoria de un movil de gama media y no requiere GPU.
- Dictado por voz en herramientas de escritorio o terminal: mediante linea de comandos del runtime XformAI, usando el paquete f16 (76,9 MB) cuando se prioriza precision (13,6 % de palabras erroneas) sobre tamano.
- Evaluacion de estrategias de cuantizacion mixta: el repositorio sirve como caso de estudio reproducible de como repartir bits entre codificador y decodificador en un modelo encoder-decoder pequeno, con metricas de palabras erroneas por variante.
- Prototipado de pipelines ASR en entornos con recursos limitados: el paquete q4 (53,4 MB) permite embarcar transcripcion en dispositivos con poca memoria a cambio de un 14,7 % de palabras erroneas, aceptable en tareas de indexacion o busqueda aproximada sobre audio.
- Transcripcion de notas de voz para archivado o busqueda: con el paquete q5 o q4, el texto resultante puede indexarse aunque contenga errores, dado que el modelo no ofrece puntuacion de confianza que permita filtrar.
- Pruebas de compatibilidad de runtime en moviles: los paquetes permiten validar el runtime `.xrt` en CPU de telefono (Dimensity 1200) y comparar con la ejecucion en GPU, donde el modelo no se beneficia de aceleracion (1,3 s en Mali-G77 frente a 1,22 s en CPU).

## Benchmarks y rendimiento

Resultados publicados en la model card: palabras erroneas sobre 60 grabaciones en ingles de FLEURS (1261 palabras), medido en portatil el 2026-12-07.

| Paquete | Bits | Tamano | Palabras erroneas | Palabras distintas respecto al texto del paquete f16 |
|---|---|---|---|---|
| whisper-tiny-f16.xrt | 16 | 76,9 MB | 13,6 % | - |
| whisper-tiny-q8.xrt | 8 | 59,9 MB | 13,7 % | 18 de 1284 |
| whisper-tiny-q6.xrt | 6 | 57,7 MB | 14,0 % | 37 de 1284 |
| whisper-tiny-q5.xrt | 5 | 55,5 MB | 15,1 % | 71 de 1284 |
| whisper-tiny-q4.xrt | 4 | 53,4 MB | 14,7 % | 90 de 1284 |
| whisper-tiny-q3.xrt | 3 en decodificador, 4 en codificador | 52,2 MB | 15,8 % | 128 de 1284 |
| Todas las capas a 3 bits (descartado) | 3 | No disponible | 107 % (6 de 60 grabaciones sin terminar) | No disponible |

No se han publicado resultados de benchmarks estandar (WER sobre LibriSpeech, Common Voice u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 52,2 MB (q3) y 76,9 MB (f16) de pesos; el consumo total de memoria del runtime no esta detallado.
- GPU recomendadas: no aplica; el modelo se ejecuta en CPU. En un Dimensity 1200 con Mali-G77 la GPU no aporta mejora (1,3 s frente a 1,22 s en CPU, medido el 2026-12-02), por lo que el runtime usa la CPU.
- Cabe en cualquier GPU de consumo y en telefonos moviles; probado en Dimensity 1200 (linea de comandos, 2026-12-05) y en portatil.
- Opciones de despliegue: exclusivamente el runtime XformAI con formato `.xrt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni pesos en safetensors o GGUF.
- Latencia: 1,22 s por grabacion en CPU de Dimensity 1200 y 1,3 s en su GPU Mali-G77. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-tiny-xrt (este) | ~39 M | No disponible | 13,6-15,8 % palabras erroneas en FLEURS ingles (60 grabaciones) | Apache 2.0 | Solo formato `.xrt` para runtime XformAI |
| openai/whisper-tiny | ~39 M | Ventana de audio de 30 s | No reportado en la informacion disponible | Apache 2.0 | Hugging Face, safetensors, multiples runtimes (transformers, whisper.cpp) |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al checkpoint base, ya que la informacion proporcionada no incluye datos de otros modelos ASR de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un derivado de whisper-tiny, hereda los sesgos del checkpoint original, no evaluados aqui.
- Riesgo de alucinacion: el autor advierte de que el modelo puede entrar en bucles de repeticion con cuantizaciones agresivas; con todas las capas a 3 bits, 6 de 60 grabaciones no terminaban.
- Limitaciones de idioma: la evaluacion es solo en ingles y la app lo etiqueta como "English speech to text"; no hay datos de otros idiomas.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion; los pesos son los del modelo base bajo su licencia.
- El paquete q3 solo se ha probado en portatil, no en telefono ni en la app.
- Ninguno de los anchos de bit se ha probado dentro de la app en el momento de la publicacion; la app solo lista el paquete de 8 bits desde el build del 2026-12-08 y no se ha hablado con el aun.
- El modelo no puede indicar su nivel de confianza, por lo que en la app solo se activa cuando es el unico reconocedor disponible.
- El tamano apenas se reduce al bajar de bits porque la tabla de 51.865 tokens ocupa la mitad del archivo a 16 bits.
- Dependencia total del runtime XformAI: sin el, los archivos `.xrt` no son utilizables en otros ecosistemas.
- Repositorio con 0 descargas y 0 likes; sin pipeline declarado ni idiomas listados en los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Whisper-tiny-xrt
- Modelo base: https://huggingface.co/openai/whisper-tiny
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.

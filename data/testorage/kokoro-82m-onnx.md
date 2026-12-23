# testorage/kokoro-82m-onnx

## Resumen

`testorage/kokoro-82m-onnx` es una redistribucion del modelo de sintesis de voz Kokoro-82M v1.0 en formato ONNX, en precision completa (fp32), junto con sus 55 ficheros de estilo de voz y el tokenizador. Lo publica el usuario `testorage` para uso interno de su aplicacion Testorage, que descarga los ficheros una sola vez y ejecuta la inferencia en el dispositivo del usuario sin enviar datos a ningun servidor. No es un modelo nuevo: es una copia sin modificar del build ONNX de `onnx-community/Kokoro-82M-v1.0-ONNX`, que a su vez deriva del original `hexgrad/Kokoro-82M`.

El modelo pertenece a la familia Kokoro, un sistema text-to-speech de 82 millones de parametros disenado para ser ligero y ejecutable en local. La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes, la licencia es Apache 2.0 y el unico idioma declarado es ingles. Su interes practico es que ofrece un artefacto ONNX de ~326 MB listo para `transformers.js`, lo que permite TTS en navegador o en Node sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS Kokoro-82M v1.0; detalles de arquitectura no figuran en la model card) |
| Parametros totales | 82 millones (segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (unica variante incluida en este repo: `onnx/model.onnx`, ~326 MB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`) + 55 ficheros de voz `voices/*.bin` + `config.json`, `tokenizer.json`, `tokenizer_config.json` |
| Tamano del repositorio | 0.6 GB |
| Libreria | transformers.js |
| Pipeline | text-to-speech |
| SHA-256 de `onnx/model.onnx` | `8fbea51ea711f2af382e88c833d9e288c6dc82ce5e98421ea61c058ce21a34cb` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens ni si hubo etapas de ajuste (RLHF, DPO u otras). Lo unico documentado es que se trata de Kokoro-82M v1.0 en su build ONNX de precision completa (fp32), con 55 ficheros de estilo de voz (`voices/*.bin`) que parametrizan la voz de salida.

El repositorio no introduce cambios respecto al origen: redistribuye sin modificar los ficheros de `onnx-community/Kokoro-82M-v1.0-ONNX` en la revision `1939ad2a8e416c0acfeecc08a694d14ef25f2231`. Cualquier innovacion tecnica atribuible al modelo (por ejemplo, el mecanismo de estilos de voz) corresponde al proyecto Kokoro original, no a esta copia, y no esta detallada en la informacion disponible.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles.
- Seleccion de voz mediante 55 ficheros de estilo (`voices/*.bin`).
- Ejecucion en local en el dispositivo del usuario a traves de `transformers.js`, sin llamadas a servidor.
- Inferencia en navegador o en Node.js gracias al formato ONNX.
- No se documenta soporte de clonacion de voz, control de emocion, SSML, tool calling, agentes, vision, audio de entrada ni modo de razonamiento.
- Multilingue: no; solo ingles.

## Casos de uso

- Lectura en voz alta de guiones de practica dentro de la app Testorage: el caso de uso declarado por el autor. Los ficheros se descargan una vez y la sintesis se ejecuta en el cliente, por lo que no hay coste de servidor ni exposicion de texto a terceros.
- Aplicaciones web de accesibilidad: integrar el modelo con `transformers.js` para leer contenido de la pagina en el navegador del usuario, sin backend de TTS y con la ventaja de que el texto no sale del dispositivo.
- Prototipado rapido de interfaces de voz: al ser un ONNX de ~326 MB en fp32 y con licencia Apache 2.0, permite validar flujos de TTS en local antes de decidir un despliegue en produccion.
- Extensiones de navegador o herramientas de escritorio: el formato ONNX y la ausencia de dependencia de servidor encajan en extensiones que necesitan sintetizar avisos o respuestas cortas en ingles.
- Generacion de locuciones para contenido en ingles: narracion de articulos, notas o avisos con una de las 55 voces disponibles, en entornos sin GPU.
- Educacion y aprendizaje de idiomas (solo ingles): lectura de ejercicios y transcripciones con voces consistentes, ejecutandose en equipos de estudiantes sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ONNX en fp32 ocupa ~326 MB; el repositorio completo (modelo + 55 voces + tokenizador) son 0.6 GB. No se proporcionan cifras de VRAM en inferencia.
- GPU recomendadas: no disponible. El modelo esta pensado para ejecucion en dispositivo via `transformers.js`, por lo que no se documenta una GPU objetivo.
- GPU de consumo: no hay datos especificos; el tamano del artefacto (326 MB) sugiere que puede ejecutarse en CPU sin problemas, pero esto no esta confirmado en la model card.
- Opciones de despliegue: `transformers.js` (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no son el runtime natural de un modelo TTS ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `testorage/kokoro-82m-onnx` | 82 M | no disponible | en | Apache 2.0 | ONNX fp32, transformers.js |
| `hexgrad/Kokoro-82M` | 82 M | no disponible | no disponible en esta ficha | Apache 2.0 | Modelo original |
| `onnx-community/Kokoro-82M-v1.0-ONNX` | 82 M | no disponible | no disponible en esta ficha | Apache 2.0 | ONNX, origen de esta copia |

Los tres comparten el mismo modelo base; la diferencia es el empaquetado. Esta ficha no dispone de datos de rendimiento ni de otros modelos TTS comparables, por lo que no se ofrece una comparativa de calidad.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- Es una redistribucion sin cambios de otro repositorio: no aporta mejoras tecnicas propias y su valor depende de que el repositorio de origen siga disponible.
- Repositorio con 0 descargas y 0 likes y creado recientemente; no hay evidencia de uso en produccion ni de mantenimiento.
- La model card no documenta sesgos, tasas de alucinacion ni calidad subjetiva de las voces; en TTS, los riesgos tipicos son pronunciacion incorrecta de nombres propios y artefactos en textos largos, pero no hay datos especificos para este modelo.
- No se documenta el comportamiento con entradas largas ni si existe truncado del texto de entrada.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; el repositorio incluye un fichero `LICENSE`.
- El SHA-256 del modelo esta publicado en la model card, lo que permite verificar la integridad del fichero descargado.
- Al ejecutarse en el cliente via `transformers.js`, el rendimiento dependera del dispositivo del usuario final y no de un servidor controlado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/testorage/kokoro-82m-onnx
- Modelo original: https://huggingface.co/hexgrad/Kokoro-82M
- Conversion ONNX de origen: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX

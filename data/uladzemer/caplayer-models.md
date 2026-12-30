# uladzemer/caplayer-models

## Resumen

Caplayer-models es un repositorio de espejo publicado por el usuario uladzemer que reúne modelos de traducción automática neuronal de pequeno tamano disenados para ejecutarse dentro de una pagina web, concretamente integrados en Caplayer, un reproductor de subtitulos. El repositorio no entrena ningun modelo propio: redistribuye pesos de terceros en formatos optimizados para inferencia en navegador (ONNX y Bergamot) junto con sus vocabularios SentencePiece comprimidos con gzip.

Incluye un modelo kazajo-ruso derivado de deepvk/kazRush-kk-ru (redondeado a 8 bits y convertido a grafos ONNX con datos externos) y ocho pares de traduccion hacia o desde el ingles procedentes de los modelos de traduccion de Firefox (Mozilla), basados en arquitectura Marian y ejecutados por el traductor Bergamot. Los idiomas cubiertos son kazajo (kk), ruso (ru), ingles (en), aleman (de), espanol (es), frances (fr), turco (tr) y ucraniano (uk).

El modelo es relevante para desarrolladores que necesiten traduccion de subtitulos de baja latencia y sin dependencia de servidores en una aplicacion web, aunque su alcance es funcional mas que de investigacion: no hay entrenamiento propio, ni benchmarks publicados en la informacion disponible, ni codigo de inferencia en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq tipo Marian (modelos Firefox/Bergamot); grafo ONNX derivado de kazRush-kk-ru para el par kk→ru |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los modelos Marian de Bergamot operan por segmento de frase) |
| Tipos de cuantizacion | Pesos redondeados a 8 bits en el modelo kazajo (formato propietario ONNX + datos externos); modelos Firefox sin cuantizar en el repo |
| Idiomas soportados | kk, ru, en, de, es, fr, tr, uk |
| Licencia | Apache-2.0 y MPL-2.0 (dual segun el componente) |
| Formato de pesos | ONNX con datos externos (`weights`) empaquetado con prefijo de longitud de 4 bytes little-endian y gzip para el modelo kazajo; ficheros Bergamot `model.*`, `lex.*`, `vocab.*` en gzip para Firefox |

## Arquitectura y entrenamiento

El repositorio combina dos lineas. Por un lado, los modelos de Firefox Translation (Mozilla) son transformers encoder-decoder de tipo Marian entrenados originalmente para el traductor del navegador y consumidos por Bergamot, que añade decodificacion eficiente y un shortlist lexico (`lex.*`) para reducir el coste de la proyeccion final. Por otro lado, el modelo kazajo procede de deepvk/kazRush-kk-ru (autores Anna Lebedeva y Andrey Sokolov, deepvk), que se ha redondeado a 8 bits y convertido a ONNX con pesos en datos externos; segun la model card, el redondeo puede producir traducciones ligeramente distintas respecto al original y el fichero no carga en `transformers`.

No se documenta en el repositorio el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni de atencion lineal. El unico procesado propio declarado es la cuantizacion a 8 bits y el empaquetado en ONNX/gzip.

## Capacidades

- Traduccion automatica kk→ru con el modelo ONNX derivado de kazRush-kk-ru.
- Traduccion ru→en, de→en, es→en, fr→en, tr→en, uk→en, en→ru y en→en mediante los modelos Bergamot de Firefox.
- Ejecucion en navegador: todos los pesos estan preparados para cargarse en una pagina web sin llamadas a una API externa.
- Soporte de vocabularios SentencePiece (`vocab.*.spm.gz`) para tokenizacion.
- Uso en pipelines de subtitulos: el repo esta pensado para traducir texto por segmentos en tiempo real.
- No tiene soporte de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni thinking mode.

## Casos de uso

- Traduccion de subtitulos en directo en una pagina web: Caplayer carga los ficheros `.bin.gz` y `model.*.gz` y traduce cada segmento con Bergamot en el cliente, con latencia baja porque los modelos son pequenos y evitan un round-trip al servidor.
- Reproductores de video autoalojados: un reproductor con subtitulos en kazajo o ruso puede mostrar la version en ingles o ruso sin depender de servicios en la nube, usando los modelos ru→en, kk→ru o en→ru incluidos.
- Extension de navegador con traduccion offline de contenidos en ruso, ucraniano, turco o lenguas europeas al ingles: los modelos Firefox/Bergamot son los mismos que usa Firefox, por lo que encajan en un flujo de extension con reglas de privacidad estrictas.
- Normalizacion de contenido multilingue en foros o chats: un cliente web puede traducir mensajes de ocho idiomas a ingles o ruso en local, sin enviar datos a terceros.
- Aplicaciones educativas o de accesibilidad: lectura de transcripciones o paginas en ruso, aleman, frances, espanol o turco con version en ingles generada en el dispositivo.
- Prototipos de investigacion en traduccion low-resource: el par kk→ru permite experimentar con el modelo kazajo cuantizado a 8 bits frente al original de deepvk para medir el efecto del redondeo en calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa; el repo completo ocupa 0,3 GB en disco, por lo que cada modelo cabe holgadamente en 1 GB de RAM/VRAM en cuantizacion a 8 bits o menos.
- GPU recomendadas: al tratarse de modelos de traduccion de pocos parametros y orientados a navegador, no se indican GPU concretas; son compatibles con CPU y con cualquier GPU consumer.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual (por ejemplo, RTX 3060 o superiores), aunque no es un requisito dado que la ejecucion prevista es en el navegador o en CPU.
- Opciones de despliegue: motor Bergamot (usado por Firefox y por Caplayer) para los ficheros `model.*`, `lex.*` y `vocab.*`; ONNX Runtime en el navegador (con soporte WASM o WebGPU) para el modelo kazajo en formato ONNX con datos externos; el README advierte que el ONNX kazajo no carga directamente en `transformers` y que para ese caso hay que usar el modelo original deepvk/kazRush-kk-ru.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uladzemer/caplayer-models | Marian (Firefox) + ONNX kazRush | kk, ru, en, de, es, fr, tr, uk | ONNX y Bergamot gzip | Apache-2.0 y MPL-2.0 | Hugging Face |
| deepvk/kazRush-kk-ru | Modelo kazajo-ruso de deepvk (arquitectura exacta no disponible en esta ficha) | kk, ru | Pesos para `transformers` | no disponible en la informacion proporcionada | Hugging Face |
| Mozilla translations (Firefox) | Marian + Bergamot | Multiples pares hacia/desde en | Bergamot (`model`, `lex`, `vocab`) | MPL-2.0 | GitHub / Hugging Face |
| Modelos NLLB de Meta | Transformer seq2seq | Mas de 200 idiomas | PyTorch/transformers | CC-BY-NC-4.0 | Hugging Face |

## Limitaciones y advertencias

- Repositorio espejo sin entrenamiento propio: la calidad, los sesgos y las limitaciones dependen de los autores originales (deepvk y Mozilla), que son quienes los documentan.
- El modelo kazajo se ha redondeado a 8 bits; la model card advierte de que las traducciones pueden diferir ligeramente respecto al original.
- El ONNX kazajo no es compatible con `transformers`; hay que usar el motor que espera el formato o el modelo original.
- No hay benchmarks ni evaluaciones publicadas en la informacion disponible, por lo que no se puede comparar su calidad de forma objetiva.
- Licencia mixta: Apache-2.0 para el componente kazajo y MPL-2.0 para los modelos Firefox. Cualquier uso comercial debe revisar `licenses/` y cumplir ambas.
- Al estar orientado a segmentos de subtitulo, la longitud de contexto es limitada y no se recomienda para documentos largos sin trocear.
- Cobertura limitada a ocho idiomas y a direcciones concretas (hacia ingles o ruso); no hay traduccion directa entre la mayoria de pares.
- Riesgo de alucinacion y de errores de traduccion en nombres propios, terminologia tecnica o texto informal, propio de modelos Marian de baja latencia; no existe un mecanismo de verificacion en el repo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uladzemer/caplayer-models
- Modelo base kazRush-kk-ru: https://huggingface.co/deepvk/kazRush-kk-ru
- Modelos de traduccion de Firefox (Mozilla): https://github.com/mozilla/translations

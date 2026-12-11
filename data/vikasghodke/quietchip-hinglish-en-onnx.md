# vikasghodke/quietchip-hinglish-en-onnx

## Resumen

QuietChip Hinglish-to-English ONNX es un pipeline de traduccion en dos etapas empaquetado en formato ONNX y pensado para ejecutarse integramente en el navegador mediante transformers.js y WebGPU. Lo desarrolla el usuario vikasghodke bajo el paraguas del proyecto QuietChip, y su proposito es convertir texto en hinglish romanizado (hindi escrito con alfabeto latino, mezclado con palabras inglesas) a ingles fluido sin enviar datos a un servidor. El repositorio ocupa aproximadamente 0,1 GB y se presenta como un paquete de menos de 100 MB.

La solucion no es un unico modelo generativo, sino una cadena de dos componentes: un transliterador INT8 que convierte las palabras hindi romanizadas a escritura devanagari preservando mediante un vocabulario auxiliar las palabras que ya son inglesas, y un traductor de traduccion automatica cuantizado a 4 bits derivado de Helsinki-NLP/opus-mt-hi-en, que traduce el texto mixto devanagari/ingles resultante a ingles. Se distribuye con licencia CC-BY-4.0 y soporta los idiomas hi y en.

Su relevancia actual radica en el despliegue cliente-side: al ejecutarse en el navegador con ONNX Runtime y WebGPU, elimina la dependencia de infraestructura de servidor y reduce la exposicion de datos personales, algo util para aplicaciones web de traduccion en tiempo real orientadas a comunidades que escriben en hinglish. El modelo se publico el 11 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: transliterador (INT8 ONNX) + modelo de traduccion seq2seq derivado de Helsinki-NLP/opus-mt-hi-en (4-bit ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (transliterador), 4-bit (traductor) |
| Idiomas soportados | hi, en (con entrada en hinglish romanizado) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (compatible con transformers.js y WebGPU) |

## Arquitectura y entrenamiento

El pipeline se compone de tres piezas segun la model card. La primera es un transliterador en ONNX INT8 que transforma las palabras hindi escritas en caracteres latinos a devanagari, apoyandose en un fichero english_vocab.json que identifica y preserva las palabras que ya son inglesas para no transliterarlas erroneamente. La segunda es un traductor cuantizado a 4 bits derivado de Helsinki-NLP/opus-mt-hi-en, un modelo de traduccion automatica neuronal de tipo transformer encoder-decoder, que recibe el texto mixto en devanagari e ingles y produce la salida en ingles. La tercera pieza es pipeline.js, un wrapper para @huggingface/transformers que permite integrar el flujo en el navegador.

En cuanto a los datos de entrenamiento, la model card indica que el transliterador se entreno con conjuntos de datos abiertos de hinglish-hindi, concretamente ai4bharat/Aksharantar y sk-community/romanized_hindi. No se especifica el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; el componente de traduccion hereda el entrenamiento del modelo original de Helsinki-NLP. La innovacion tecnica destacable es la separacion en dos etapas con preservacion de vocabulario ingles y la cuantizacion agresiva (INT8 y 4 bits) para mantener el paquete por debajo de 100 MB y hacer viable la inferencia en el navegador.

## Capacidades

- Traduccion de texto hinglish romanizado a ingles, incluyendo mezcla de palabras hindi e inglesas en la misma frase.
- Transliteracion de hindi romanizado a escritura devanagari como paso intermedio.
- Preservacion de palabras inglesas nativas mediante un vocabulario auxiliar, evitando transliteraciones incorrectas.
- Ejecucion completamente en el navegador (client-side) mediante transformers.js y WebGPU.
- Soporte de los idiomas hindi e ingles; el hinglish se trata como variante de entrada.
- Integracion directa como wrapper JavaScript (pipeline.js) en aplicaciones web.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se ha documentado un modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Traduccion en tiempo real en sitios web: el pipeline puede integrarse en una pagina web para que el usuario escriba en hinglish y reciba ingles al instante, sin latencia de red hacia un servidor y sin enviar el texto a terceros.
- Procesamiento de mensajes de chat y redes sociales: permite normalizar y traducir conversaciones informales donde los usuarios alternan hindi romanizado e ingles, gracias a la preservacion del vocabulario ingles en la primera etapa.
- Atencion al cliente en mercados indios: un widget de soporte puede traducir las consultas de usuarios que escriben en hinglish a ingles para que el agente las entienda, manteniendo los datos en el navegador del cliente.
- Aplicaciones de accesibilidad y aprendizaje de idiomas: ayuda a hablantes de hinglish a ver la version en ingles de sus frases, con la transliteracion a devanagari como paso intermedio visible si se desea.
- Extensiones de navegador y PWA sin backend: al pesar menos de 100 MB y ejecutarse con WebGPU, el modelo puede empaquetarse en una extension o aplicacion web progresiva que funcione offline tras la primera carga.
- Moderacion y analisis de contenido multilingue: permite convertir texto hinglish a ingles antes de pasarlo por clasificadores o filtros entrenados solo en ingles, simplificando la cadena de procesamiento.
- Prototipado rapido de demos de traduccion: el wrapper pipeline.js facilita montar una demo funcional en el navegador sin configurar servidores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete completo ocupa aproximadamente 0,1 GB en disco, por lo que la huella en memoria es reducida y compatible con entornos de navegador.
- GPU recomendadas: el modelo esta disenado para WebGPU en el navegador; no se especifican modelos de GPU de servidor.
- Cabe en GPU de consumo: si, al estar pensado para ejecucion cliente-side con cuantizacion INT8 y 4 bits; no se detallan modelos concretos de tarjeta grafica.
- Opciones de despliegue: transformers.js con ONNX Runtime y WebGPU en el navegador; tambien puede ejecutarse con ONNX Runtime en otros entornos, aunque la model card se centra en el navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| QuietChip Hinglish-to-English ONNX | no disponible | no disponible | CC-BY-4.0 | Navegador (transformers.js, ONNX, WebGPU) | Pipeline de dos etapas especifico para hinglish; menos de 100 MB |
| Helsinki-NLP/opus-mt-hi-en | no disponible | no disponible | CC-BY-4.0 | Servidor o local (PyTorch/ONNX) | Modelo base del traductor; no maneja hinglish romanizado directamente |
| Otros traductores ONNX para navegador | no disponible | no disponible | variable | Navegador | No se dispone de datos concretos para comparar en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo se publico recientemente y no registra descargas ni likes; no hay evidencia de uso en produccion ni validacion independiente.
- No se han publicado benchmarks, por lo que el rendimiento real en traduccion de hinglish es desconocido.
- La traduccion depende de un modelo base (opus-mt-hi-en) y de un transliterador entrenado con datasets abiertos; los errores de transliteracion pueden propagarse a la traduccion final.
- La preservacion de palabras inglesas depende de english_vocab.json, por lo que palabras inglesas fuera de ese vocabulario podrian transliterarse de forma incorrecta.
- Solo cubre hindi e ingles; no se documenta soporte para otros idiomas ni para variantes regionales.
- No se especifica la longitud maxima de contexto ni el comportamiento con entradas largas.
- Riesgo de alucinacion y de traducciones inexactas inherente a los modelos de traduccion automatica, especialmente con jerga o abreviaturas del hinglish.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario conservar la atribucion a Helsinki-NLP/opus-mt-hi-en y a los datasets de transliteracion indicados.
- No se documentan sesgos especificos, pero al derivarse de datasets abiertos puede heredar sesgos de los mismos.
- La ejecucion en navegador depende de la disponibilidad de WebGPU, que no esta soportado en todos los navegadores y dispositivos.

## Enlaces

- [Hugging Face: vikasghodke/quietchip-hinglish-en-onnx](https://huggingface.co/vikasghodke/quietchip-hinglish-en-onnx)
- [QuietChip Hinglish to English](https://quietchip.com/hinglish-to-english/)
- [Helsinki-NLP/opus-mt-hi-en](https://huggingface.co/Helsinki-NLP/opus-mt-hi-en)
- [ai4bharat/Aksharantar](https://huggingface.co/datasets/ai4bharat/Aksharantar)
- [sk-community/romanized_hindi](https://huggingface.co/datasets/sk-community/romanized_hindi)

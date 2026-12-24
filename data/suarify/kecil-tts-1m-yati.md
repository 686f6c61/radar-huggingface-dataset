# Suarify/kecil-tts-1m-yati

## Resumen

kecil-tts-1m-yati (v2) es un modelo de texto a voz (TTS) sintetico de voz femenina para malayo de Malasia, desarrollado por Suarify. El modelo resuelve la sintesis de voz en bahasa melayu en un presupuesto extremadamente reducido: el archivo ONNX cuantizado ocupa 991.945 bytes (menos de 1 MB) y el presupuesto del modelo excluye el frontend compartido y el runtime, lo que permite ejecucion offline en navegador y en dispositivos con recursos muy limitados.

La version v2 sustituye cuatro bloques acusticos por una red convolucional compacta en INT8, con la temporizacion, el tono y el enfasis consonante (ajuste C 1.6) embebidos directamente en el grafo. La inferencia solo requiere IDs de fonemas y un valor de velocidad, y produce una onda mono float32 a 24 kHz. Se distribuye como modelo ONNX listo para transformers.js, con paquete npm y demo en navegador, y se publica bajo licencia CC BY 4.0.

Su relevancia actual es practica: demuestra que un TTS en un idioma de menos recursos puede empaquetarse en menos de un megabyte manteniendo una calidad util para avisos, menus y respuestas cortas, con despliegue en cliente sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional compacta INT8 (sustituye cuatro bloques acusticos de la version anterior) |
| Parametros totales | no disponible (archivo ONNX cuantizado de 991.945 bytes; el presupuesto del modelo excluye frontend y runtime) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo TTS; la entrada es una secuencia de IDs de fonemas con un cero en cada extremo) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | malayo (bahasa melayu, `ms`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

kecil-tts-1m-yati v2 es un modelo de texto a voz que recibe `input_ids` (int64, forma [1, tokens]) y `speed` (float32, forma [1]), y devuelve una onda de 24 kHz mono en float32. El texto no entra directamente al modelo: requiere el frontend Kecil para malayo, configurado con estres desactivado, `r` preservada, diptongos con glide y `a` final, y la secuencia de IDs debe llevar un cero en cada extremo. La v2 reemplaza cuatro bloques acusticos por una red convolucional compacta cuantizada en INT8, con temporizacion, tono y enfasis consonante (C 1.6) integrados en el grafo.

No se especifican en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del corpus, voces fuente) ni si hubo etapas de RLHF o DPO, que no tendrian sentido en un modelo TTS de este tipo. El modelo base es Suarify/kecil-tts-yati-v0.5.0 y la revision anterior de esta ficha (commit f28300d) permanece disponible para reproducibilidad. El presupuesto de tamano anunciado excluye el frontend compartido y el runtime.

## Capacidades

- Sintesis de voz femenina sintetica en malayo de Malasia con salida a 24 kHz mono float32.
- Control de velocidad mediante el parametro escalar `speed`.
- Enfasis consonante fija (ajuste C 1.6) y prosodia de temporizacion y tono embebidas en el grafo.
- Ejecucion offline una vez descargado el modelo.
- Inferencia en navegador mediante transformers.js y el paquete npm `@suarify/kecil-tts-1m`.
- Inferencia en Python mediante el cargador `kecil_tts` con `KecilTTS.from_pretrained`.
- No soporta tool calling, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento.
- No es multilingue: solo malayo (`ms`).

## Casos de uso

- Avisos de atencion al cliente en malayo: frases cortas predecibles ("Selamat pagi, boleh saya bantu encik hari ini?") sintetizadas en el cliente sin enviar texto a un servidor, lo que reduce coste y latencia.
- Sistemas de megafonia y anuncios en comercios: generacion de locuciones para colas, ofertas y horarios a partir de plantillas, con la ventaja de un modelo de menos de 1 MB que cabe en el firmware o en un navegador.
- Integracion en aplicaciones web de accesibilidad: lectura de mensajes de estado y confirmaciones para usuarios hispanohablantes no aplica, pero para hablantes de malayo el modelo se carga desde npm y suena en el navegador sin backend.
- Aplicaciones moviles y embebidas con almacenamiento restringido: el archivo ONNX de 991.945 bytes permite incluir la voz en el paquete de la aplicacion y funcionar sin conexion.
- Prototipado rapido de interfaces conversacionales: uso del cargador Python `kecil_tts` para validar guiones y flujos de voz antes de invertir en un TTS de mayor calidad.
- Contenido educativo y museistico en malayo: locuciones para audioguias y material didactico con la advertencia de declarar que la voz es sintetica segun exige el autor en la model card.
- Pruebas de regresion de pipelines TTS: la revision anterior (commit f28300d) y la v2 permiten comparar salidas y detectar cambios acusticos en integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MOS ni otras metricas objetivas; se limita a enlazar muestras de audio generadas.

## Requisitos de hardware

- VRAM estimada: menos de 1 MB para los pesos ONNX; el consumo real dependera del frontend Kecil y del runtime, no cuantificados en la informacion disponible.
- GPU recomendadas: no se requiere GPU; el modelo esta pensado para ejecucion en CPU.
- GPU de consumo: cabe en cualquier GPU de consumo, aunque no es necesaria; tambien cabe en navegador via WebAssembly con transformers.js y en dispositivos embebidos.
- Opciones de despliegue: transformers.js, ONNX Runtime, paquete npm `@suarify/kecil-tts-1m` y cargador Python `kecil_tts`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| kecil-tts-1m-yati (v2) | archivo ONNX de 991.945 bytes, INT8 | no aplica | ms | CC BY 4.0 | disponible |
| Suarify/kecil-tts-yati-v0.5.0 (base) | no disponible | no aplica | ms | no disponible | disponible |
| suarify/kecil-tts-js (voces originales) | 8 MB | no aplica | ms | no disponible | disponible |
| Suarify/kecil-tts-1mb (demo cuatro voces) | no disponible | no aplica | ms | no disponible | disponible |

No se dispone de datos de otros TTS en malayo de la misma categoria en la informacion proporcionada; no se comparan resultados de calidad porque no hay benchmarks publicados.

## Limitaciones y advertencias

- Modelo mono-idioma: solo malayo (`ms`); no se debe usar para castellano ni otros idiomas.
- Voz sintetica: la model card exige declarar que la voz es sintetica al usarla.
- El autor recomienda verificar de oido nombres propios, palabras en ingles y cantidades; no se garantiza su pronunciacion correcta.
- La entrada debe pasar por el frontend Kecil con configuracion concreta (estres desactivado, `r` preservada, diptongos con glide, `a` final) y con un cero en cada extremo de la secuencia de IDs; un uso incorrecto del frontend degrada la salida.
- El presupuesto de tamano del modelo excluye el frontend y el runtime, por lo que el despliegue completo ocupa mas de lo que sugiere el archivo de 991.945 bytes.
- Licencia CC BY 4.0: permite uso comercial con atribucion; deben cumplirse los terminos de LICENSE y NOTICE del repositorio.
- No se documentan evaluaciones de sesgo, MOS ni pruebas de estres en produccion; la calidad acustica no esta cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-yati
- Revision anterior: https://huggingface.co/Suarify/kecil-tts-1m-yati/tree/f28300d81314bf5a9c0a8b31dc4e9d01612f99d3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Repositorio GitHub: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo en GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Voces originales de 8 MB: https://github.com/suarify/kecil-tts-js
- Modelo base: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0

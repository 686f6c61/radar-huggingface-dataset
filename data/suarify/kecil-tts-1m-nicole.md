# Suarify/kecil-tts-1m-nicole

## Resumen

kecil-tts-1m-nicole es un modelo de sintesis de voz (text-to-speech) creado por Suarify que genera una voz femenina sintetica en malayo de Malasia (bahasa Melayu). La version v2 sustituye cuatro bloques acusticos por una red convolucional compacta cuantizada en INT8, con un unico fichero ONNX de 993.584 bytes (aproximadamente 0,95 MB) que produce audio a 24 kHz mono en float32. El modelo se distribuye para ejecutarse en el navegador mediante transformers.js, y una vez descargado funciona sin conexion.

Su relevancia radica en el presupuesto de tamano: con alrededor de 1 millon de parametros (segun indica el nombre del modelo) y menos de 1 MB en disco cubre una tarea que habitualmente requiere redes de varios millones de parametros, lo que permite sintesis de voz en dispositivos con recursos muy limitados, como navegadores, moviles o sistemas embebidos. La arquitectura concreta que precede a la red convolucional (el frontend compartido de fonemas) no se detalla en la model card.

El modelo hereda de Suarify/kecil-tts-nicole-v0.2, tiene 82 descargas en Hugging Face, ninguna valoracion y se publica bajo licencia CC BY 4.0. El autor advierte explicitamente de que se trata de voz sintetica y de que determinados elementos (nombres, palabras en ingles y cantidades) deben comprobarse de oido antes de usarlos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional compacta (reemplaza cuatro bloques acusticos) sobre un frontend fonetico compartido; el modelo no detalla la arquitectura completa |
| Parametros totales | Aproximadamente 1 millon (segun el nombre del modelo; el autor indica que el presupuesto excluye el frontend y el runtime) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz basado en IDs de fonemas, sin ventana de contexto linguistica declarada) |
| Tipos de cuantizacion | INT8 (fichero onnx/model_quantized.onnx, 993.584 bytes) |
| Idiomas soportados | Malayo de Malasia (ms, bahasa Melayu) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (model_quantized.onnx); compatible con transformers.js |
| Entradas | input_ids int64 [1, tokens] con IDs de fonemas y speed float32 [1] |
| Salida | Onda de audio 24 kHz, mono, float32 |
| SHA-256 | 3c79a78976cbd0012b30e4935ff3d7e755039ea07d91ee6ca7c0d4db237da30b |

## Arquitectura y entrenamiento

La v2 reemplaza cuatro bloques acusticos de la version anterior por una red convolucional compacta cuantizada en INT8. El timing, el tono (pitch) y el enfasis consonante (ajuste C = 1.6) estan incrustados directamente en el grafo del modelo, de modo que la inferencia solo necesita una secuencia de IDs de fonemas y un valor de velocidad. El modelo consume IDs de fonemas del frontend Kecil, que el autor recomienda usar con el estres desactivado, la r preservada, diptongos con semivocal y vocal final a, y con un cero al principio y otro al final de la secuencia de fonemas.

No se publican datos sobre el corpus de entrenamiento, el numero de tokens o horas de audio, ni sobre el uso de tecnicas de ajuste como RLHF o DPO. El autor tampoco detalla si se empleo decodificacion especulativa, atencion lineal u otra innovacion, ni el tamano del presupuesto de parametros del frontend compartido. El repositorio indica un tamano de 0.0 GB, lo que sugiere un empaquetado muy comprimido o sin ficheros de pesos adicionales de gran tamano.

## Capacidades

- Sintesis de voz (voz a partir de texto) para malayo de Malasia con voz femenina sintetica denominada Nicole.
- Control de velocidad de habla mediante el parametro speed de entrada.
- Generacion de audio a 24 kHz mono en float32, directamente en forma de onda.
- Ejecucion en el navegador mediante transformers.js y ONNX Runtime, con funcionamiento sin conexion tras la descarga.
- Uso desde Python a traves del cargador KecilTTS (kecil_tts), con la API KecilTTS.from_pretrained.
- Uso desde JavaScript/Node con el paquete npm @suarify/kecil-tts-1m, que expone la funcion speak y el parametro voice: 'nicole'.
- Integracion en un demo web multvoces de cuatro voces (space Suarify/kecil-tts-1mb).

No se documentan capacidades de vision, audio de entrada, razonamiento multimodal, tool calling, agentes o modo de pensamiento; es un modelo estrictamente de texto a voz.

## Casos de uso

- Avisos y locuciones para aplicaciones web en malayo: el paquete npm permite generar la onda de audio en el propio navegador con una sola llamada a speak, sin servidor de inferencia y sin enviar texto fuera del dispositivo.
- Sistemas de atencion al cliente con respuestas habladas: el modelo puede leer respuestas predefinidas o generadas por un LLM en conversaciones de soporte en malayo; el peso de 1 MB permite desplegarlo junto a la aplicacion en terminales con pocos recursos. El autor recomienda verificar de oido nombres y cantidades.
- Guias de voz para transporte y logistica: frases como las muestras del repositorio (avisos a conductores, llamadas a domicilio) son un escenario directo, con la ventaja de que la velocidad se ajusta en cada frase.
- Anuncios en comercio electronico y mensajeria automatica: avisos de seguridad, confirmaciones de pedidos y mensajes de estado pueden sintetizarse con un coste de inferencia minimo en entornos de alto volumen.
- Accesibilidad y lectura asistida en aplicaciones moviles o de escritorio en malayo: el bajo requisito de memoria permite incrustar el modelo en una app y ofrecer lectura en voz alta offline.
- Educacion y aprendizaje de malayo: generacion de material de escucha para pronunciacion con voz sintetica controlada en velocidad, siempre que se divulgue que la voz es sintetica segun pide el autor.
- Prototipado de interfaces conversacionales: el demo en navegador y el paquete npm permiten integrar una voz de forma rapida en pruebas de producto sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de peso (993.584 bytes), formato de salida (24 kHz mono float32) y el hash SHA-256 del fichero, sin metricas objetivas de calidad como MOS, error de palabras, ni comparativas numericas con otros sistemas.

## Requisitos de hardware

- Inferencia en CPU, en navegador (transformers.js/WebAssembly o WebGPU segun runtime) o en Node; el fichero INT8 de menos de 1 MB ocupa una fraccion minima de RAM.
- VRAM estimada: practicamente despreciable por el modelo en si; el consumo real dependera del runtime (transformers.js u ONNX Runtime) y del frontend de fonemas compartido, no cuantificado en los datos del repositorio.
- GPU recomendadas: no aplica; el modelo esta pensado para ejecucion en CPU y en el navegador. Puede ejecutarse en equipos sin GPU dedicada.
- Cabe en cualquier GPU de consumo y en la mayoria de moviles modernos; no hay requisitos documentados de VRAM especificos.
- Opciones de despliegue: transformers.js y ONNX Runtime para navegador y Node, cargador Python KecilTTS del proyecto suarify/kecil-tts, y el demo web de Hugging Face Spaces. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican a este modelo TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Suarify/kecil-tts-1m-nicole (v2) | Aprox. 1 M (segun el nombre) | no disponible | CC BY 4.0 | ONNX INT8 de 993.584 bytes, transformers.js, npm, Python | Voz femenina sintetica en malayo |
| Suarify/kecil-tts-nicole-v0.2 (modelo base) | no disponible | no disponible | no disponible | Hugging Face (revision anterior en el repositorio) | Cuatro bloques acusticos; v2 los sustituye por una CNN compacta |
| suarify/kecil-tts-js (voces originales de 8 MB) | no disponible | no disponible | no disponible | Repositorio GitHub | Mencionado como voces originales de 8 MB |
| Otros sistemas TTS multilingues | no disponible | no disponible | no disponible | no disponible | Sin datos comparativos publicados en la informacion disponible |

## Limitaciones y advertencias

- Es un modelo de texto a voz de un unico idioma (malayo de Malasia) y una unica voz (Nicole, femenina); no se documenta soporte de code-switching ni de otros idiomas.
- La salida es voz sintetica: el autor exige divulgar explicitamente el uso de voz sintetica al emplearla, y la licencia CC BY 4.0 requiere atribucion segun NOTICE y LICENSE del repositorio.
- El propio autor advierte de que deben comprobarse de oido nombres propios, palabras en ingles y cantidades; se trata de una advertencia explicita sobre posibles errores de pronunciacion.
- La inferencia depende de un frontend de fonemas externo (Kecil) con reglas concretas (estres desactivado, r preservada, diptongos con semivocal, cero al principio y al final de la secuencia); un uso incorrecto del frontend degrada la calidad de la voz. El presupuesto de parametros del modelo excluye ese frontend y el runtime.
- Los ajustes de timing, tono y enfasis consonante (C = 1.6) estan fijados en el grafo y no son parametrizables en tiempo de inferencia.
- No se publican datos de entrenamiento, sesgos conocidos, metricas de calidad ni evaluaciones de robustez; el riesgo de alucinacion se limita a errores de pronunciacion o entonacion en texto no visto, sin cuantificar.
- El modelo tiene 82 descargas y ninguna valoracion, por lo que existe poca evidencia publica de su comportamiento en produccion.
- No hay documentacion sobre el usuario de la voz ni sobre su consentimiento; aunque se declara como voz sintetica, no se aporta informacion sobre el proceso de creacion.
- El repositorio marca un tamano de 0.0 GB y el autor no detalla dependencias completas del cargador Python, por lo que el despliegue real puede requerir componentes adicionales no incluidos en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-nicole
- Revision anterior (v0.x): https://huggingface.co/Suarify/kecil-tts-1m-nicole/tree/6b403311d1bfdf3f5b77c9f1a7cdf88b7692a17e
- Modelo base: https://huggingface.co/Suarify/kecil-tts-nicole-v0.2
- Demo en Hugging Face Spaces (cuatro voces): https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Repositorio GitHub JS: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo en GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Voces originales de 8 MB: https://github.com/suarify/kecil-tts-js

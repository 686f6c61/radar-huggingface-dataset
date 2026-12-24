# Suarify/kecil-tts-1m-michael

## Resumen

kecil-tts-1m-michael es un modelo de síntesis de voz (text-to-speech) en malayo de Malasia, con voz masculina sintética bautizada como Michael. Lo desarrolla Suarify y se publica en Hugging Face bajo el identificador `Suarify/kecil-tts-1m-michael`, con la etiqueta de versión v2 en la model card. Deriva del modelo base `Suarify/kecil-tts-michael-v0.3.1` y está orientado a entornos ligeros: el archivo ONNX cuantizado ocupa aproximadamente 1 MB (990.289 bytes), de modo que la inferencia puede ejecutarse offline, incluso en navegador mediante transformers.js.

El modelo no procesa texto directamente: requiere identificadores de fonemas como entrada (`input_ids` int64 de forma [1, tokens]) y un valor de velocidad (`speed` float32 de forma [1]); la salida es una onda mono a 24 kHz en float32. El frontend de conversión texto-a-fonemas (Kecil) y el runtime quedan fuera del presupuesto de tamaño del modelo. La versión v2 integra en el grafo la configuración de consonantes fuertes «C 1.6», la cadencia y el tono, y sustituye cuatro bloques acústicos por una red convolucional INT8 compacta.

Su relevancia actual reside en que demuestra que una voz TTS específica de un idioma de recursos medios puede empaquetarse en menos de un megabyte y desplegarse sin conexión en Node.js, navegador o Python. La licencia CC BY 4.0 permite uso comercial con atribución, y la precisión cuantizada INT8 reduce los requisitos de hardware a lo mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional compacta en INT8 (sustituye cuatro bloques acústicos de la versión anterior; no disponible el detalle de capas internas) |
| Parametros totales | No disponible de forma explícita; el modelo se denomina «1m» y el archivo ONNX cuantizado pesa 990.289 bytes, por lo que el orden de magnitud ronda el millón de parámetros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica como ventana de tokens de texto; la entrada es una secuencia de identificadores de fonemas (`input_ids` [1, tokens]) con un cero en cada extremo; no se publica límite máximo de tokens fonémicos |
| Tipos de cuantizacion | INT8 (archivo `onnx/model_quantized.onnx`) |
| Idiomas soportados | Malayo de Malasia (`ms`, bahasa-melayu) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX cuantizado (`onnx/model_quantized.onnx`), compatible con transformers.js |

Datos adicionales del artefacto publicados en la model card:

| Propiedad | Valor |
|---|---|
| Salida | Onda mono float32 a 24 kHz |
| Entradas | `input_ids` int64 [1, tokens] y `speed` float32 [1] |
| SHA-256 | `4fc686510ec277dd73d79fa3dc8f80d17f46d21c69237443a722d90ecbce42c1` |
| Modelo base | `Suarify/kecil-tts-michael-v0.3.1` |
| Version anterior reproducible | Revisión `fa137ea4a7054c0bc35e3bd18d259f54389f5d39` |

## Arquitectura y entrenamiento

La model card indica que la versión v2 reemplaza cuatro bloques acústicos por una red convolucional compacta en INT8. El énfasis en consonantes «C 1.6», junto con la cadencia y el tono, está integrado directamente en el grafo del modelo, por lo que en inferencia solo se proporcionan los identificadores de fonemas y la velocidad. Se trata de un sintetizador acústico (vocoder/acoustic model) acoplado a un frontend fonémico llamado Kecil, que convierte el texto malayo en identificadores de fonemas; ese frontend y el runtime no forman parte del tamaño del modelo.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni sobre si se aplicaron técnicas de refuerzo o alineamiento (RLHF, DPO u otras); la model card no documenta procesos de entrenamiento más allá de la evolución respecto a la versión v0.3.1 y a la revisión previa de v2. La voz Michael es descrita por el autor como una voz masculina sintética, sin indicación de clonación de una persona real.

## Capacidades

- Síntesis de voz en malayo de Malasia con voz masculina sintética (Michael), a 24 kHz mono.
- Control de velocidad mediante el parámetro `speed` de la entrada.
- Control de énfasis consonántico integrado en el grafo (configuración «C 1.6»), sin necesidad de parámetros adicionales en inferencia.
- Síntesis offline una vez descargado el archivo ONNX.
- Ejecución en navegador mediante transformers.js y en Node.js mediante el paquete npm `@suarify/kecil-tts-1m`.
- Ejecución en Python mediante el cargador Kecil (`KecilTTS.from_pretrained`).
- Frontend Kecil con estrés desactivado, «r» preservada, diptongos con glide y vocal final «a» (requisito del pipeline de fonemas).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un generador de voz.
- Capacidad multilingüe limitada al malayo de Malasia; palabras en inglés o nombres propios pueden requerir revisión auditiva.

## Casos de uso

- Sistemas de atención telefónica en malayo: el modelo puede sintetizar saludos y respuestas precocinadas («Selamat pagi, boleh saya bantu encik hari ini?») a partir de texto de un IVR; al ser un archivo ONNX de ~1 MB, puede incrustarse en pasarelas de voz sin depender de la nube.
- Anuncios y avisos en transporte y logística: mensajes como «Rider kami tak jumpa rumah puan.» se generan en tiempo real desde plantillas en aplicaciones móviles o paneles de reparto, con coste de cómputo mínimo y funcionamiento offline.
- Avisos legales y de grabación de llamadas: frases del tipo «Untuk keselamatan, panggilan ini mungkin dirakam.» pueden sintetizarse dinámicamente y reproducirse al inicio de llamadas para cumplimiento normativo en mercados malayoparlantes.
- Asistentes y aplicaciones web en navegador: mediante `@suarify/kecil-tts-1m` y transformers.js, una web puede leer en voz alta texto malayo sin enviar datos a servidores externos, útil en escenarios con requisitos de privacidad o de funcionamiento sin conexión.
- Educación y accesibilidad: lectura en voz alta de contenidos en malayo en aplicaciones de lectura o de apoyo a personas con discapacidad visual, aprovechando el reducido tamaño para integrarse en dispositivos con poca memoria.
- Prototipado y evaluación de pipelines TTS: la Web Demo de Hugging Face (Suarify/kecil-tts-1mb) y la demo en GitHub Pages permiten comparar la versión v2 con las cuatro voces originales (8 MB) de `suarify/kecil-tts-js` antes de decidir un despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo documenta propiedades del artefacto (tamaño de 990.289 bytes, salida a 24 kHz, SHA-256), no métricas objetivas como MOS, MCD ni comparativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el archivo ONNX cuantizado en INT8 ocupa 990.289 bytes, por lo que el modelo puede caber en cualquier GPU consumer e incluso ejecutarse en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de portátiles, dispositivos móviles y navegadores. Las GPUs como RTX 4090, A100 o H100 son innecesarias y no hay datos publicados de rendimiento en ellas.
- Ejecución en GPU consumer: sí, en todas las GPU consumer actuales y en numerosos SoC integrados, por la reducida huella de memoria.
- Opciones de despliegue:
  - transformers.js (navegador y Node.js)
  - Paquete npm `@suarify/kecil-tts-1m`
  - Cargador Python `kecil_tts` (`KecilTTS.from_pretrained`)
  - ONNX Runtime directamente (por ser un archivo ONNX estándar)
  - Demos hospedadas: Hugging Face Spaces (`Suarify/kecil-tts-1mb`) y GitHub Pages (`suarify.github.io/kecil-tts-1m-js`)
- Latencia y throughput estimados: no disponibles en la información proporcionada. La ejecución es local y offline, pero no se publican cifras de tiempo real ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

No hay información sobre modelos comparables en la búsqueda proporcionada. El ecosistema de referencia que sí menciona la model card son las otras voces del propio proyecto:

| Modelo | Tamaño | Voces / función | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kecil-tts-1m-michael (v2) | ~1 MB (ONNX INT8) | 1 voz masculina (Michael), malayo | transformers.js, npm, Python `kecil_tts` | CC BY 4.0 | Hugging Face, GitHub, npm |
| kecil-tts-js (voces originales) | 8 MB | 4 voces, malayo | JavaScript | no disponible | GitHub (`suarify/kecil-tts-js`) |
| Versión previa de michael (revisión `fa137ea4...`) | no disponible | 1 voz masculina, malayo | transformers.js | CC BY 4.0 | Hugging Face (revisión fija) |

No se dispone de comparativas con otros sistemas TTS en malayo como para ofrecer una tabla con parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Idioma y cobertura: solo malayo de Malasia (`ms`); no se documenta soporte para indonesio ni para otros idiomas, y palabras en inglés o nombres propios pueden pronunciarse de forma incorrecta (el propio autor recomienda revisar por oído nombres, palabras en inglés y cantidades).
- Requiere frontend: no acepta texto directamente; es necesario el frontend Kecil (estrés desactivado, «r» preservada, diptongos con glide, vocal final «a») y añadir un cero en cada extremo de la secuencia de identificadores de fonemas. El tamaño de ~1 MB no incluye el frontend ni el runtime.
- Voz sintética: es una voz sintética etiquetada como «synthetic male voice»; la model card exige declarar el uso de voz sintética al emplearla, lo cual es relevante en contextos legales o de atención al cliente.
- Alucinación en TTS: no aplica el concepto de alucinación textual, pero sí la posibilidad de prosodia anómala o errores de pronunciación en texto fuera de distribución (cifras, siglas, extranjerismos); no hay evaluación objetiva publicada de calidad (MOS u otras).
- Licencia: CC BY 4.0 permite uso comercial siempre que se aplique atribución; deben consultarse los archivos `LICENSE` y `NOTICE` del repositorio para los términos concretos.
- Reproducibilidad y versionado: la versión v2 cambió el grafo y la arquitectura respecto a la revisión previa (bloques acústicos sustituidos por una red convolucional INT8); quien dependa de resultados reproducibles debe fijar la revisión `fa137ea4a7054c0bc35e3bd18d259f54389f5d39` y refrescar la caché al actualizar a v2.
- Poca tracción comunitaria: 84 descargas y 0 «likes» en el momento de la consulta, lo que implica validación externa muy limitada y ausencia de benchmarks independientes.
- Latencia y límites de secuencia fonémica: no documentados; en producción conviene fijar límites de longitud de texto/fonemas y validar el comportamiento en frases largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-michael
- Demostración en Hugging Face Spaces: https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Repositorio GitHub de la integración JS: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo en GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Repositorio de las voces originales (8 MB): https://github.com/suarify/kecil-tts-js
- Revisión anterior reproducible: https://huggingface.co/Suarify/kecil-tts-1m-michael/tree/fa137ea4a7054c0bc35e3bd18d259f54389f5d39

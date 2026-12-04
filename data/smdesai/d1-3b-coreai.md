# smdesai/d1-3B-CoreAI

## Resumen

d1-3B-CoreAI es una conversión del modelo LiquidAI/d1-3B al formato Apple Core AI, optimizada para ejecución en dispositivo (on-device) en iPhone y Mac. El modelo original es un "modelo de decisión" de 3.000 millones de parámetros construido sobre LFM2.5-VL-3B: recibe un estado (texto, JSON, imágenes o imágenes con texto) junto con preguntas con nombre y devuelve respuestas tipadas (probabilidad sí/no, elección entre opciones nombradas o un nivel) en un único forward pass, sin generar tokens. Esta conversión, publicada por el usuario smdesai, cuantiza el decodificador a 8 bits con palettización k-means para que quepa en un iPhone.

La relevancia de esta ficha radica en que demuestra un patrón poco habitual: un modelo multimodal que no genera texto libre, sino que clasifica y decide mediante lectura de logits sobre formas de un solo token. El repositorio incluye los ficheros exactos que ejecuta la aplicación D1-3B para iPhone, incluida la demo "Keep It Clean" de System One Arcade, que pixela en tiempo real fotogramas de cámara cuando detecta un gesto concreto. La arquitectura del decodificador es híbrida (30 capas, combinación de atención y convolución), con una torre de visión SigLIP2 so400m de 815 MB.

El modelo cubre 16 idiomas y se distribuye bajo la licencia LFM Open License v1.0, con pesos en formato `.aimodel` propietario de Apple Core AI, más un fichero de embeddings en fp16 y el tokenizador original. No se trata de un modelo de propósito general para generación de texto, sino de una pieza de inferencia especializada para clasificación y decisión multimodal de baja latencia en hardware Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (LFM2): 30 capas con 8 capas de atención y 22 capas convolucionales; torre de visión SigLIP2 so400m + proyector |
| Parámetros totales | 3.000 millones (modelo base d1-3B); decodificador palettizado a 8 bits |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Dinámica hasta 8.192 tokens en iPhone (buckets de potencias de dos, 128–8.192); caché de atención de 8 capas |
| Tipos de cuantización | Palettización k-means de 8 bits en capas Linear del decodificador; matemáticas en fp16; torre de visión en fp16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | `.aimodel` (Core AI), `.aimodelc` compilado para GPU A19 Pro (h18p) y A20 Pro (h19p); `embed.f16` (500 MB, 128.000 × 2.048 fp16); `tokenizer.json` |

## Arquitectura y entrenamiento

El decodificador es un transformer híbrido LFM2 de 30 capas: 8 capas de atención con normalización q/k y RoPE, y 22 capas convolucionales que mantienen un estado `conv_tail` de las dos últimas posiciones de B·x. La torre de visión es SigLIP2 so400m con un proyector que emite tokens de 2.048 dimensiones, procesando cada recorte de imagen por separado. El modelo base d1-3B se construyó sobre LFM2.5-VL-3B, pero la información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación principal es el mecanismo de decisión sin generación: en lugar de producir tokens autoregresivamente, el modelo ejecuta un forward pass y lee el estado oculto final en la posición de respuesta (`answer`), que se compara mediante producto escalar con las filas de `embed.f16` correspondientes a las formas de un solo token de cada opción (por ejemplo `yes`/`Yes`/`YES`, un dígito o un código de opción). Solo se calculan esos pocos logits, de modo que el log-softmax sobre el vocabulario completo se cancela. Los grafos Core AI (`answer`, `prefill`, `branch` y variantes de tamaño fijo `branch_256x256x4`, `branch_128x128x16`, `branch_1024x512x16`) permiten prellenar la parte compartida del prompt una vez y ramificar cada pregunta por separado. El padding es exacto: la atención causal y las convoluciones impiden que un pad alcance un token real, y las claves de caché más allá de `prefix_len` se enmascaran. La conversión usa palettización k-means de 8 bits en las capas Linear y especializa los grafos para la GPU del dispositivo en la primera carga (unos 15 s), con caché posterior de 3–5 s.

## Capacidades

- Clasificación y decisión multimodal: responde preguntas tipadas sobre texto, JSON, imágenes o imágenes con texto, devolviendo probabilidad sí/no, elección entre opciones o nivel.
- Inferencia sin generación de tokens: una sola pasada hacia delante por pregunta, con lectura de logits restringida a las formas de un solo token de cada opción.
- Procesamiento de imágenes: hasta 1 millón de píxeles por imagen, con 2–10 teselas de 512 px más miniatura para imágenes grandes; 64–256 tokens por recorte.
- Preguntas múltiples sobre un mismo estado: `prefill` compartido y ramificación por pregunta mediante los grafos `branch`.
- Soporte multilingüe en 16 idiomas (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Ejecución on-device en iPhone y Mac con Core AI, con bundles compilados ahead-of-time para GPU A19 Pro (iPhone 17 Pro) y A20 Pro (iPhone 18 Pro).
- No dispone de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes generativos: su interfaz es de pregunta-respuesta tipada.

## Casos de uso

- Moderación visual en tiempo real: la demo Keep It Clean pixela fotogramas de cámara cuando detecta un gesto concreto, con 184/200 aciertos y 24/660 falsos positivos sobre 860 fotos HaGRIDv2 con umbral 0,35, a 0,42 s por fotograma en iPhone 17 Pro. Es adecuada por su latencia baja y su decisión binaria directa.
- Clasificación de documentos y formularios: dado un JSON o texto de estado y una pregunta con opciones, el modelo devuelve la categoría elegida sin generar texto, lo que simplifica la integración en pipelines deterministas.
- Verificación de condiciones sobre imágenes: comprobar si una foto cumple un criterio (presencia de un objeto, calidad, estado) mediante preguntas sí/no, aprovechando el preprocesado de hasta 1 M de píxeles.
- Enrutamiento de decisiones en aplicaciones móviles: seleccionar entre opciones nombradas (A, B, C) para dirigir flujos de UI o lógica de negocio en el propio dispositivo, sin llamadas a servidor.
- Asistencia de accesibilidad en iOS/macOS: evaluar estados visuales o textuales y responder niveles (0…n) para adaptar la interfaz, con la ventaja de que los datos no salen del dispositivo.
- Análisis de imágenes por lotes con múltiples preguntas: usar `prefill` una vez sobre la imagen y ramificar varias preguntas con los grafos `branch_*` de tamaño fijo, útil para anotación semiautomática en Mac con M3 Max (0,25 s por fotograma).
- Control de calidad en captura de cámara: decidir en el momento si una imagen es aceptable antes de almacenarla, gracias a la inferencia de una sola pasada y a la caché de especialización de Core AI.

## Benchmarks y rendimiento

| Métrica | iPhone 17 Pro | Mac (M3 Max) |
|---|---|---|
| Fidelidad frente al modelo original (conjunto dorado) | 738/740 misma respuesta (las 2 restantes son casi empates) | 740/742 |
| Keep It Clean (860 fotos HaGRIDv2, umbral 0,35) | 184/200 detectados, 24/660 falsos positivos (igual que el original) | Igual que el original |
| Latencia por fotograma de cámara (una pregunta) | 0,42 s | 0,25 s |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM/memoria: en iPhone, la aplicación necesita el entitlement `com.apple.developer.kernel.increased-memory-limit`; con él quedan unos 6,4 GB disponibles tras la carga. El decodificador ocupa 2,3 GB y la torre de visión 815 MB, más 500 MB de embeddings.
- GPU recomendadas: GPU Apple A19 Pro (iPhone 17 Pro/Pro Max) y A20 Pro (iPhone 18 Pro/Pro Max), con bundles `h18p` y `h19p` compilados ahead-of-time; en Mac, GPU M3 Max (y previsiblemente otras GPU Apple compatibles con Core AI, aunque no se detallan).
- Compatibilidad con GPU de consumo: no aplica a GPU NVIDIA/AMD; el formato `.aimodel` es específico de Apple Core AI.
- Opciones de despliegue: Core AI de Apple exclusivamente; no hay pesos GGUF, safetensors ni soporte para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia: 0,42 s por fotograma en iPhone 17 Pro y 0,25 s en Mac M3 Max; primera carga con especialización de grafos de unos 15 s, cargas posteriores de 3–5 s desde caché. No se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| d1-3B-CoreAI (esta ficha) | 3.000 M | Hasta 8.192 tokens (iPhone) | Imagen-texto, decisión tipada | LFM Open License v1.0 | Core AI (Apple) |
| LiquidAI/d1-3B | 3.000 M | No disponible | Imagen-texto, decisión tipada | LFM Open License v1.0 | Frameworks estándar (formato original) |
| LFM2.5-VL-3B | 3.000 M | No disponible | Imagen-texto generativo | No disponible | Frameworks estándar |

La comparación se limita al modelo base y a su predecesor arquitectónico, ya que no se dispone de datos de benchmarks de alternativas en la información proporcionada. La diferencia clave de esta conversión es el formato Core AI y la palettización de 8 bits, que habilitan ejecución on-device en hardware Apple con una fidelidad de 738/740 respuestas idénticas al original.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo responde a preguntas tipadas (sí/no, elección entre opciones, nivel); no es adecuado para tareas generativas.
- La rama dinámica `branch` es poco fiable en GPU: en macOS 27.3 devuelve estados ocultos incorrectos (aunque finitos); se recomienda usar las variantes de tamaño fijo `branch_*`.
- El tokenizador usa BPE con `ignore_merges`, que algunas librerías no implementan, lo que puede producir tokenizaciones incorrectas si no se usa `tokenizer.json` con un runtime compatible.
- El formato `.aimodel` es propietario de Apple Core AI y no es portable a otros entornos; no hay pesos en safetensors o GGUF en este repositorio.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial que deben revisarse en el fichero LICENSE antes de desplegar en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación en las respuestas tipadas ni sobre el proceso de entrenamiento (datos, RLHF/DPO), lo que limita la evaluación de robustez.
- La ejecución en iPhone requiere el entitlement de límite de memoria ampliado; sin él, la aplicación puede no cargar los 6,4 GB necesarios.
- La fidelidad frente al original es alta pero no perfecta (738/740 en iPhone), con dos casos de casi empate que podrían resolverse de forma distinta según el umbral.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smdesai/d1-3B-CoreAI
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia LFM Open License v1.0: incluida en el repositorio como fichero LICENSE

# RickC1999/neutts-zh-experiments

## Resumen
`RickC1999/neutts-zh-experiments` es un fine-tune experimental de audio para síntesis de voz (text-to-speech) derivado de `neuphonic/neutts-mini-1`, desarrollado por el usuario RickC1999 en el marco de su proyecto NeuTTS Mandarin-English lab (v1.0.0). El modelo está diseñado para leer en una sola pasada oraciones en mandarín que contienen palabras y frases en inglés (*code-switching*), un escenario que los sistemas TTS multilingües suelen resolver mal porque cambian de fonética a mitad de frase.

La arquitectura de base es la de NeuTTS Mini 1, un modelo acústico de aproximadamente 37 millones de parámetros que genera audio mono a 24 kHz a partir de un decodificador neuronal de código (encoder/decoder tipo VQ) empaquetado en formato GGUF. Sobre esa base, el proyecto añade un ajuste fino orientado a prosodia y cambio de código, y una segunda variante experimental para insertar pausas a partir de puntuación escrita.

Su relevancia es acotada pero concreta: demuestra que un modelo TTS pequeño (decenas de millones de parámetros, ejecutable en CPU o GPU de gama baja) puede mejorar de forma sustancial el reconocimiento de palabras inglesas dentro de texto mandarín (136/163 frente a 47/163 del Mini 1 original) sin degradar apenas el mandarín ordinario. Conviene tratarlo como un artefacto de laboratorio con 0 descargas y 0 likes en el Hub, no como una release de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal de dos etapas: backbone acústico (NeuTTS Mini 1) + decodificador neuronal Q8 en GGUF; no se especifica el detalle interno (transformer/VQ) en la informacion disponible |
| Parametros totales | 37.043.409 (≈37 M, segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el limite practico observado es de 30 segundos de generacion por llamada) |
| Tipos de cuantizacion | GGUF Q8 (backbone seleccionado, denominado "plain750"); decodificador original en Q8_0 (`neutts-decoder-q8_0.gguf`) |
| Idiomas soportados | Chino mandarín (zh) e ingles (en), con soporte de code-switching zh-en |
| Licencia | NeuTTS Open License 1.1 (`other`); el codigo y el modelo de puntuacion escrita son MIT |
| Formato de pesos | GGUF |
| Frecuencia de muestreo | 24 kHz, mono |
| Modelo base | `neuphonic/neutts-mini-1` (fine-tune) |
| Tamano del repositorio | 0.1 GB |
| Datasets de entrenamiento | CAiRE/ASCEND, AISHELL/AISHELL-3 (mas datos del base) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento
El modelo parte de `neuphonic/neutts-mini-1`, un TTS neuronal de ~37 M de parámetros que genera voz a 24 kHz y que se distribuye con un decodificador cuantizado en GGUF (Q8_0, revision `0d00c58515ae2063ef41a9781a64005a0bab6ed0`). El repositorio de `neutts-zh-lab` contiene un backbone acústico seleccionado (`plain750`) y un conjunto opcional de "puntuación escrita" (*written punctuation ensemble*). No se describen en la model card ni el tipo exacto de capas del backbone ni el número de tokens de entrenamiento.

El ajuste fino está orientado a resolver el cambio de idioma dentro de una misma oración: el `plain750` se eligió como ganador de un criterio de desarrollo sobre 24 prompts tras desempatar tres candidatos con el error de edición de caracteres en mandarín. El puntuador experimental de inserción de pausas usa un umbral de 0,72 sobre la media de seis predicciones neuronales, y solo estima la inserción de comas en tramos de entre 2 y 39 caracteres Han. El proceso de selección y los hashes están en `model.json` y el registro de atribución en `MODIFICATIONS.md`. No se detalla el uso de RLHF ni DPO; es un proyecto de ajuste y evaluación de laboratorio con datos ASCEND y AISHELL-3.

## Capacidades
- Síntesis de voz en mandarín con palabras y frases en inglés intercaladas, emitidas en una única llamada (*code-switching* zh-en).
- Generación de audio mono a 24 kHz.
- Variante de prosodia escrita: el flag `--written` introduce pausas (comas) en texto Han continuo sin puntuar.
- Uso con las voces estándar incluidas en el paquete `neutts` (referencia a voces Mei y Wei en la evaluación).
- Puntuación local vía TinyASR para evaluación automática (parte del laboratorio, no del modelo en sí).
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal, visión ni streaming.

## Casos de uso
- Lectura de product names españoles en documentación técnica en mandarín: el ajuste específico sobre recuperación de palabras inglesas (136/163 tokens recuperados) permite narrar manuales o guiones donde aparecen jerarquías y siglas (bundle, compression, release) sin que el TTS los pronuncie como hanzi.
- Locución de guiones técnicos bilingües para demo de producto: al generar en una sola pasada, evita concatenar dos modelos distintos y mantener coherencia de timbre y prosodia dentro de la misma frase.
- Generación de audio para prototipos de interfaz on-device: con ~37 M de parámetros y GGUF Q8, cabe en CPU o en una GPU de portátil, adecuado para pruebas de UX en aplicaciones de voz embebida.
- Locución de artículos o newsletters de analítica combinando terminología china y anglosajona (por ejemplo, nombres de frameworks) que se resuelven mal en TTS multilingües genéricos.
- Pre-procesado de pausas en textos extraídos sin puntuación (por ejemplo, transcripciones o formularios): el experimento `--written` alcanzó 22 inserciones correctas en 36 ubicaciones designadas sobre 48 prompts nuevos, útil como paso previo a TTS.
- Evaluación comparativa de código abierto en investigación: los errores de token mezclados (5,20 % vs 19,42 % del Mini 1) sirven como referencia reproducible (semilla 42, TinyASR) para medir avances en TTS code-switching.
- Generación de audiolibros bilingües o material didáctico con párrafos mezclados, siempre que se trocee en frases cortas por el límite de 30 segundos.

## Benchmarks y rendimiento

Evaluación local del autor (TinyASR readback, semilla 42, métricas locales; incluye errores de ASR, ortografía y locale):

| Evaluacion | Mini 1 original | plain750 |
|---|---:|---:|
| BlueMagpie cs_100, error de token mezclado (Mei) | 19,42 % | 5,20 % |
| BlueMagpie, palabras inglesas recuperadas | 47/163 | 136/163 |
| 52 prompts del laboratorio, error de token mezclado (Mei y Wei) | 24,76 % | 16,48 % |
| Seed-TTS Mandarin, 32 objetivos normales, error de caracter | 3,24 % | 3,40 % |
| Seed-TTS Mandarin, 32 objetivos difíciles, error de caracter | 19,16 % | 23,68 % |

En el experimento de puntuación escrita: 22 inserciones correctas de 36 ubicaciones designadas en 48 prompts nuevos, además de 6 inserciones no designadas.

## Requisitos de hardware
- VRAM estimada: no disponible. Con ~37 M de parámetros en GGUF Q8, el peso del backbone ronda los 35–40 MB; el decodificador Q8_0 añade algo más, pero el autor no publica cifras de VRAM ni de RAM.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU consumer (RTX 3090, RTX 4090, incluso iGPU) es más que suficiente; el cuello de botella real es la velocidad del decodificador neuronal.
- CPU: viable en inferencia on-device con llama.cpp/GGUF; no se publican latencias medidas.
- Despliegue: repositorio `CaiZongyuan/neutts-zh-lab` (Python 3.12, `requirements.txt`, script `speak.py`); el decodificador se obtiene de la página base `neuphonic/neutts-mini-1` y se verifica localmente. No hay integración publicada con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor señala que la latencia de reproducción en dispositivo y las pruebas de escucha humana "siguen abiertas". Se observó un caso difícil largo que alcanzó el límite de 30 segundos de generación.
- Almacenamiento del repo: 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Base de licencia | Mencion en code-switching |
|---|---|---|---|---|
| `RickC1999/neutts-zh-experiments` (este) | ~37 M | No disponible; 30 s por llamada | NeuTTS Open License 1.1 (uso comercial limitado, sección 5) | 5,20 % error mixto, 136/163 palabras EN (BlueMagpie cs_100) |
| `neuphonic/neutts-mini-1` | ~37 M | No disponible | NeuTTS Open License 1.1 | 19,42 % error mixto, 47/163 palabras EN |
| Otros TTS open source zh-en | No disponible | No disponible | No disponible | No disponible |

Nota: el autor no proporciona comparación frente a otros TTS open source (por ejemplo, CosyVoice, Fish Speech o XTTS); la única referencia numérica en la información disponible es la comparación con su propia base `neutts-mini-1`.

## Limitaciones y advertencias
- Licencia: los pesos acústicos usan NeuTTS Open License 1.1, que **limita el uso comercial** en su sección 5; solo el código y el modelo de puntuación escrita son MIT. Para uso comercial es obligatorio revisar el texto de la licencia.
- Estado de publicación experimental: 0 descargas, 0 likes, creado y actualizado en la misma ventana de minutos el 2026-12-31; no hay validación externa.
- Degradación en casos difíciles: en Seed-TTS Mandarin con 32 objetivos difíciles el error de caracter sube a 23,68 % frente a 19,16 % del Mini 1.
- Límite duro de generación: 30 segundos por llamada; un caso largo lo alcanzó. Hay que trocear el texto en frases.
- Puntos débiles declarados: entradas largas difíciles, acrónimos y unidades; la recuperación de palabras inglesas depende de la alineación temporal (crop timed target).
- La métrica se calcula con TinyASR y semilla 42, sensible a errores de ASR, ortografía, locale y marcas de tiempo; puede sobreestimar o subestimar la calidad percibida.
- Prosodia y naturalidad: el autor indica que la escucha humana y la latencia de reproducción en dispositivo siguen abiertas; no hay MOS ni evaluación perceptual humana publicada.
- Idiomas: solo zh y en; no se documenta cobertura de otros idiomas ni dialectos.
- Riesgo de alucinación de audio y de pronunciaciones incorrectas en nombres propios, siglas o cifras no cubiertas por la distribución de entrenamiento.
- Voces: solo se permite usar voces sobre las que se tenga permiso expreso.
- Sesgos y abuso: no se documentan análisis de sesgo, clonación de voz ni mitigaciones frente a *deepfakes*; el autor no publica guía de uso responsable.
- Dependencia del decodificador original: requiere descargar `neutts-decoder-q8_0.gguf` de una revisión concreta y verificar el fichero; un desajuste de revision puede producir salidas corruptas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/RickC1999/neutts-zh-experiments
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Repositorio de código del laboratorio: https://github.com/CaiZongyuan/neutts-zh-lab
- Registro de modificaciones y atribución: `MODIFICATIONS.md` (en el repositorio del modelo)
- Índices y hashes de la release: `model.json` (en el repositorio del modelo)
- Licencia NeuTTS Open License 1.1: `LICENSE` (en el repositorio del modelo)
- Licencia MIT del código: `licenses/MIT.txt` (en el repositorio del modelo)
- Datasets: https://huggingface.co/datasets/CAiRE/ASCEND y https://huggingface.co/datasets/AISHELL/AISHELL-3
- Paper o blog adicionales: no disponibles en la información proporcionada.

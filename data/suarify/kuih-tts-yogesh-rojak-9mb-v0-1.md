# Suarify/kuih-tts-yogesh-rojak-9mb-v0.1

## Resumen

Kuih TTS es una familia de modelos de síntesis de voz (text-to-speech) en formato ONNX cuantizado a int8, con un tamaño de peso de 9,27 MB. Esta versión concreta, `yogesh_v1` (voz femenina bautizada como Yogesh), forma parte del proyecto open source Kuih TTS de Suarify, orientado a voces de la región malasia. El modelo resuelve la síntesis de voz en entornos con recursos muy limitados: su reducido tamaño permite ejecutar inferencia en CPU o dispositivos embebidos sin GPU.

La relevancia de esta versión radica en que soporta el fenómeno del *code-switching* o "rojak" entre inglés, malayo (BM) y chino (ZH), además de combinaciones triples, un caso de uso habitual en el sudeste asiático que la mayoría de modelos TTS no cubren bien. Añade controles de prosodia explícitos (`speed`, `pitch`, `range`) y una etapa de ecualización posterior ajustada por voz.

El modelo se construyó mediante una ruta *skip-teacher*: una etapa de texto y una etapa de sonido (GAN) ajustadas a partir de Crystal v0.2 sobre aproximadamente 2.000 clips de clonación de VoxCPM2 de la voz Yogesh. La salida es audio mono a 24 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS de dos etapas: etapa de texto (layer local con vocabulario Kokoro v1.1) y etapa de sonido basada en GAN, derivada de Crystal v0.2; los detalles internos de capas no están disponibles |
| Parametros totales | no disponible (peso int8 ONNX de 9,27 MB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el modelo recibe `input_ids` de longitud T variable, sin límite declarado) |
| Tipos de cuantizacion | int8 (formato principal publicado); no se indican otras variantes |
| Idiomas soportados | Inglés local (EN), malayo (BM) y chino (ZH), incluidos mixes EN-BM, ZH-EN, ZH-BM y triple EN-BM-ZH |
| Licencia | Apache-2.0 (con posibles excepciones de licencias upstream en el repositorio, por ejemplo CC BY-SA 4.0 o CC BY 4.0 para fuentes léxicas) |
| Formato de pesos | ONNX (`yogesh_v1_int8.onnx`), salida de audio WAV mono 24 kHz |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de síntesis en dos etapas: una etapa de texto que consume `input_ids` (ids del vocabulario Kokoro v1.1 tras una capa local) y una etapa de sonido implementada con GAN. La variante `yogesh_v1` se construyó mediante una ruta *skip-teacher*, partiendo de Crystal v0.2 y ajustando directamente sobre aproximadamente 2.000 clips de clonación de la voz Yogesh generados con VoxCPM2 (cuenta de Kaggle `seanlon`). La etapa de sonido estuvo limitada a 110 minutos de entrenamiento (2.651 pasos), con una `held_spec_loss` que bajó de 4,36 a 2,27.

El modelo expone controles de entrada adicionales: `speed` (factor de velocidad, 1 = normal), `pitch` (semitonos, por defecto 0) y `range` (movimiento de tono, 1 = normal, 0,5 = más plano, 1,5 = más vivo). Los datos declarados incluyen el parámetro K=64 y una configuración por defecto con *pitch* 0 y ecualización «match». La ecualización es un post-filtro dentro de `synth.py`, no en el grafo ONNX: `match` aplica una curva por voz ajustada sobre 120 clips retenidos con desviaciones ≤ ~1 dB; `bright` añade ~3 dB alrededor de 3,2 kHz; `off` devuelve la salida cruda.

## Capacidades

- Síntesis de voz neuronal (*text-to-speech*) en audio mono a 24 kHz.
- Soporte multilingüe restringido a inglés, malayo y chino, incluido el *code-switching* (rojak) y combinaciones de los tres idiomas en un mismo enunciado.
- Controles de prosodia explícitos: velocidad (`speed`), tono en semitonos (`pitch`) y rango dinámico de tono (`range`).
- Post-procesado de ecualización por voz (`--eq match|bright|off`) ajustado a la voz clonada.
- Ejecución ligera en ONNX Runtime sin GPU dedicada, gracias a cuantización int8 y peso de 9,27 MB.
- No se declaran capacidades de tool calling, razonamiento, visión ni modo de pensamiento; el modelo es exclusivamente generativo de audio.

## Casos de uso

- **Atención al cliente automatizada en el sudeste asiático**: el modelo puede generar respuestas habladas en malayo, inglés local y sus mezclas con calidad CER mediana de 0,00 en la muestra `BUS`, lo que permite atender a usuarios que alternan idiomas en una misma frase.
- **Mensajes de voz para e-commerce y logística**: la muestra `EN_LOCAL` ("Eh boss, the parcel already reach or not ah?") sugiere un ajuste natural a registros coloquiales; el modelo sirve para generar notificaciones de entregas y avisos en formato oral.
- **Asistentes de voz en vehículos o dispositivos embebidos**: con 9,27 MB y ejecución por ONNX Runtime, cabe en hardware con CPU modesta, lo que lo hace apto para sistemas sin GPU y para inferencia local.
- **Locuciones para contenidos multilingües (rojak)**: la muestra `MIX_TRI` y las mezclas ZH-EN, ZH-BM y EN-BM permiten generar audio para vídeos, tutoriales o anuncios que cambian de idioma a media frase.
- **Prototipado rápido de voces femeninas en malasia**: la voz Yogesh es una voz femenina con inicialización Crystal y controles de pitch/rango que facilitan ajustar el estilo sin reentrenar.
- **Integración en pipelines de locución de texto con post-ecualización**: el flujo `pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin` y `synth.py` permite generar archivos WAV en scripts o en un servicio HTTP ligero.

## Benchmarks y rendimiento

El autor proporciona resultados de inteligibilidad medidos con Scicom Tiny-Malaysian-STT (CER) sobre 10 frases solo texto, con ecualización `off`, mediana 0,00:

| Idioma | CER | Frase |
|---|---|---|
| BM | 0,188 | Saya akan sampai dalam lima belas minit, tunggu sekejap ya. |
| EN_LOCAL | 0,118 | Eh boss, the parcel already reach or not ah? |
| ZH_MY | 0,0 | 这个周末我们一起去吃海南鸡饭吧。 |
| MIX_EN_BM | 0,0 | Tolong check email dulu, I need the report by petang ni. |
| MIX_ZH_EN | 0,0 | 你明天有空吗？我们可以meeting一下。 |
| MIX_ZH_BM | 0,0 | 这个地方很cantik，下次我们再来。 |
| MIX_TRI | 0,056 | 我已经send给你了, tolong semak, then reply me okay? |
| BUS | 0,0 | Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu? |
| EN_LOCAL | 0,0 | Can you call me back later? I'm driving now. |
| ZH_MY | 0,0 | 请问你们几点开门？ |

No hay benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no se requiere GPU; el peso int8 de 9,27 MB permite inferencia en CPU con ONNX Runtime.
- **GPU recomendadas**: no disponibles; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060/4060/4090) sería sobrada, pero no se han publicado mediciones.
- **Capacidad en consumer**: cabe en prácticamente cualquier equipo, incluso en microcontroladores de gama alta o Raspberry Pi, siempre que se cumplan las dependencias de Python y ONNX Runtime.
- **Opciones de despliegue**: ONNX Runtime (referencia del repositorio), con el script `synth.py`; no se documenta integración oficial con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- **Latencia y throughput**: no se han publicado datos; la etapa de sonido entrenada durante 110 minutos y 2.651 pasos sugiere un modelo pequeño, pero no hay cifras de tiempo real ni de RTF.

## Comparativa con modelos similares

No se dispone de datos numéricos comparativos en la información proporcionada. Los modelos TTS comparables conceptualmente serían Kokoro v1.1 (base del vocabulario), Crystal v0.2 (base del *teacher*) y VoxCPM2 (generador de los clips de clonación), pero el autor no publica comparativas cuantitativas frente a ellos.

| Modelo | Relación con Yogesh v1 | Detalles |
|---|---|---|
| Kokoro v1.1 | Base del vocabulario de entrada | No comparado en el README |
| Crystal v0.2 | Modelo de partida de las etapas de texto y sonido | No comparado en el README |
| VoxCPM2 | Generador de los ~2.000 clips de clonación | No comparado en el README |

## Limitaciones y advertencias

- **Sin validación auditiva del propietario**: la model card indica explícitamente "Not yet ear-checked by the owner", por lo que la calidad perceptual no está confirmada.
- **Tamaño de muestra reducido**: los CER se calcularon sobre 10 frases; dos de ellas (BM 0,188 y EN_LOCAL 0,118) tienen errores altos, lo que sugiere variabilidad en esos idiomas.
- **Alcance idiomático estrecho**: solo se cubren inglés local, malayo y chino; no se declaran otros idiomas.
- **Licencia y fuentes upstream**: aunque la licencia principal es Apache-2.0, la model card advierte de posibles excepciones (por ejemplo, CC BY-SA 4.0 o CC BY 4.0) por fuentes léxicas; es necesario revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- **Reproducibilidad del ONNX**: el archivo `yogesh_v1_int8.onnx` no está en Git (los `*.onnx` están ignorados) y debe copiarse manualmente junto a `synth.py`, lo que puede dificultar la reproducción.
- **Dependencias en versiones fijadas**: `misaki==0.9.4`, más `jieba` y `pypinyin`, lo que puede requerir entornos aislados para evitar conflictos.
- **Riesgo de alucinación auditiva y artefactos**: al ser un modelo GAN entrenado con 110 minutos y 2.651 pasos, puede producir artefactos o inestabilidad prosódica no cuantificada.
- **Datos de rendimiento incompletos**: no hay cifras de latencia, throughput ni comparativas formales con otros TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-9mb-v0.1/resolve/main/samples/01_BM.wav (y análogas hasta `10_ZH_MY.wav`)

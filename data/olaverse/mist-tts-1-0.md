# olaverse/MIST-TTS-1.0

## Resumen

MIST-TTS-1.0 es un modelo de síntesis de voz (text-to-speech) de 316 millones de parámetros desarrollado por olaverse, pensado como modelo profesor para el entrenamiento y la destilación de variantes más pequeñas (en concreto, MIST-TTS-Mini-1.0, de 89M). Su rasgo diferencial es la cobertura de diez lenguas africanas y de la diáspora: yoruba, hausa, igbo, pidgin nigeriano, ewe, akan (twi), suajili, luganda, kinyarwanda e inglés, todas con clonación de voz a partir de un clip corto del hablante.

Técnicamente deriva de Pocket TTS de Kyutai (checkpoint de referencia `english_2026-04_24l`) y produce audio mono a 24 kHz mediante un transformer de 24 capas que escribe latentes de audio en tramos de 80 ms, apoyado en el códec de audio Mimi de 20M. El modelo está almacenado únicamente en safetensors y se usa con la librería `pocket-tts` (versión 4.0.1).

Su relevancia actual es doble: por un lado, ofrece pesos abiertos bajo licencia Apache 2.0 para lenguas africanas que rara vez tienen modelos TTS de código abierto de calidad; por otro, su rol declarado es servir de punto de partida para fine-tuning y como profesor de destilación, no como modelo de producción. El autor recomienda explícitamente usar MIST-TTS-Mini-1.0 en aplicaciones reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 24 capas que genera latentes de audio en tramos de 80 ms; códec de audio Mimi de 20M |
| Parámetros totales | 316M (metadatos del Hub: 336.068.290 pesos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Yoruba (`yor`), hausa (`hau`), igbo (`ibo`), pidgin nigeriano (`pcm`), ewe (`ewe`), akan/twi (`aka`), suajili (`swa`), luganda (`lug`), kinyarwanda (`kin`), inglés (`eng`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de 24 capas que emite latentes de audio a intervalos de 80 ms, convertidos en audio mono de 24 kHz mediante el códec Mimi de Kyutai (20M de parámetros). Parte del checkpoint `english_2026-04_24l` de Pocket TTS (`kyutai/pocket-tts`) y se ha adaptado (modelo base marcado como `finetune` en el Hub) a diez lenguas. El repositorio ocupa 1,3 GB en safetensors.

No se detalla en la información disponible el volumen de tokens de audio ni la composición exacta del dataset, aunque la model card indica que se publica una lista completa de las grabaciones de entrenamiento. Tampoco se documenta el uso de RLHF o DPO. Sí se menciona que el modelo se entrenó primero y que después se destiló a partir de él la variante Mini de 89M y 6 capas, con 55 voces integradas. Un detalle operativo importante: el modelo requiere guidance de 2.0 y debe ejecutarse con el script `generate.py` incluido en el repositorio, no con el comando básico de `pocket-tts`.

## Capacidades

- Síntesis de voz a partir de texto con clonación de voz zero-shot: reproduce la voz de un clip corto del hablante que se le proporciona, incluso si ese hablante no estaba en entrenamiento.
- Generación de audio mono a 24 kHz mediante latentes de audio.
- Cobertura multilingüe de diez lenguas: yoruba, hausa, igbo, pidgin nigeriano, ewe, akan (twi), suajili, luganda, kinyarwanda e inglés.
- Control de idioma explícito mediante códigos (`yor`, `hau`, `ibo`, `pcm`, `ewe`, `aka`, `swa`, `lug`, `kin`, `eng`).
- Apta como modelo profesor para destilación y como base para fine-tuning de nuevas lenguas, acentos o hablantes.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada: es un modelo TTS puro.

## Casos de uso

- Fine-tuning para una lengua africana no cubierta: dado que parte de un modelo entrenado en diez lenguas africanas y se distribuye con pesos abiertos en safetensors, es un punto de partida razonable para añadir una lengua o un acento nuevo con menos datos que entrenando desde cero.
- Destilación de modelos pequeños: el autor lo concibió como profesor de MIST-TTS-Mini-1.0, por lo que se puede replicar el proceso para obtener un TTS desplegable en dispositivos sin GPU.
- Investigación en síntesis de voz multilingüe: los pesos abiertos y la lista publicada de grabaciones de entrenamiento permiten reproducir experimentos y auditar la procedencia de los datos en las diez lenguas.
- Generación de material de audio para lectores de noticias o avisos públicos en lenguas minorizadas, usando el hablante de referencia que se aporte al modelo.
- Creación de voces sintéticas personalizadas para un solo hablante: la clonación a partir de un clip permite generar locuciones consistentes con una identidad de voz concreta.
- Experimentación con clonación de voz zero-shot en hablantes no vistos: la evaluación publicada en Higgs-Multilingual-Eval mide precisamente la síntesis sobre textos nuevos a partir de un clip de un hablante no entrenado.

## Benchmarks y rendimiento

Evaluación con Higgs-Multilingual-Eval (100 muestras por lengua, script de puntuación propio del benchmark y una toma por muestra; texto nuevo a partir de un clip de un hablante no visto en entrenamiento):

| Lengua | Errores de palabra sobre grabaciones reales | Errores de palabra | Errores de carácter | Similitud de voz |
|---|---:|---:|---:|---:|
| Yoruba | 9,8% | 16,8% | 5,2% | 0,48 |
| Hausa | 11,0% | 22,0% | 4,1% | 0,42 |
| Igbo | 14,9% | 30,4% | 10,4% | 0,50 |
| Suajili | 1,6% | 5,6% | 1,1% | 0,51 |
| Luganda | 2,4% | 17,7% | 3,7% | 0,52 |
| Kinyarwanda | 2,7% | 19,5% | 7,0% | 0,50 |
| Inglés | 0,3% | 3,8% | 1,7% | 0,28 |
| **Media** | **6,1%** | **16,5%** | **4,8%** | **0,46** |

Comparación interna publicada con la variante destilada:

| | MIST-TTS-1.0 | MIST-TTS-Mini-1.0 |
|---|---:|---:|
| Finalidad | Entrenamiento e investigación | Aplicaciones y productos |
| Parámetros | 316M | 89M |
| Capas del transformer | 24 | 6 |
| Voces | A partir de un clip aportado | 55 integradas |
| Errores de palabra (siete lenguas, menor es mejor) | 16,5% | 10,4% |
| Similitud de voz (mayor es mejor) | 0,46 | 0,43 |

La model card menciona además una evaluación de errores de carácter sobre 20 frases no vistas por lengua, pero los valores no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 336 millones de pesos totales y un repositorio de 1,3 GB, la inferencia en fp32 ocuparía del orden de 1,3-1,4 GB solo en pesos, cifra estimada a partir del tamaño del repositorio y no publicada por el autor.
- La model card no recomienda GPU para el modelo Mini ("needs no GPU"), pero no especifica requisitos de hardware para este modelo de 316M.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no documentada; el tamaño del checkpoint es compatible con GPUs de consumo, pero el autor no lo confirma.
- Opciones de despliegue: únicamente la librería `pocket-tts` (versión 4.0.1) junto con `tokenizers==0.23.2` y `soundfile`, ejecutando `generate.py` con guidance de 2.0. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Idiomas | Voces | Errores de palabra (7 lenguas) | Similitud de voz | Licencia | ¿Uso recomendado? |
|---|---|---|---|---|---|---|---|---|
| MIST-TTS-1.0 | 316M | 24 | 10 | A partir de un clip | 16,5% | 0,46 | Apache 2.0 | Entrenamiento e investigación |
| MIST-TTS-Mini-1.0 | 89M | 6 | No disponible | 55 integradas | 10,4% | 0,43 | No disponible | Aplicaciones y productos |
| Pocket TTS (`kyutai/pocket-tts`) | No disponible | 24 (checkpoint base `english_2026-04_24l`) | Inglés (base del que deriva) | No disponible | No disponible | No disponible | No disponible | Base del que parte MIST-TTS-1.0 |

## Limitaciones y advertencias

- El autor indica explícitamente que este modelo no está pensado para aplicaciones en producción: recomienda MIST-TTS-Mini-1.0, que tiene 55 voces integradas, no necesita GPU y comete menos errores de palabra (10,4% frente a 16,5%).
- No tiene voces integradas: siempre se necesita un clip de referencia de un hablante.
- Errores de palabra elevados en varias lenguas del benchmark: igbo 30,4%, hausa 22,0%, kinyarwanda 19,5% y luganda 17,7%, medidos sobre texto nuevo.
- La similitud de voz con el hablante de referencia es modesta (media de 0,46) y especialmente baja en inglés (0,28), aunque el inglés es también la lengua con menos errores de palabra (3,8%).
- Requiere guidance de 2.0: usar el comando estándar de `pocket-tts` en lugar de `generate.py` produce resultados incorrectos.
- Riesgo de alucinación en el sentido de prosodia o pronunciación incorrecta en palabras poco frecuentes, dado el porcentaje de errores de palabra y de carácter documentado; no se ha evaluado el comportamiento con texto fuera de dominio.
- Sesgos: no se documentan sesgos conocidos ni composición demográfica de los hablantes de entrenamiento en la información disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones típicas de atribución; no obstante, el uso comercial en producción no es el propósito declarado del modelo.
- Longitud de contexto y límites de longitud del texto de entrada: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-TTS-1.0
- Modelo destilado MIST-TTS-Mini-1.0: https://huggingface.co/olaverse/MIST-TTS-Mini-1.0
- Modelo base Pocket TTS (Kyutai): https://huggingface.co/kyutai/pocket-tts
- Benchmark Higgs-Multilingual-Eval: https://github.com/boson-ai/Higgs-Multilingual-Eval
- Muestras de audio: https://huggingface.co/olaverse/MIST-TTS-1.0/resolve/main/samples/pcm.mp3 (y equivalentes `yor.mp3`, `hau.mp3`, `ibo.mp3`, `ewe.mp3`, `aka.mp3`, `swa.mp3`, `lug.mp3`, `kin.mp3`, `eng.mp3` en la misma ruta)

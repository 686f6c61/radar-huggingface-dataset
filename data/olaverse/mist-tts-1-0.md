# olaverse/MIST-TTS-1.0

## Resumen

MIST-TTS-1.0 es un modelo de síntesis de voz (text-to-speech) multilingüe desarrollado por olaverse, orientado a diez idiomas africanos y al inglés: yoruba, hausa, igbo, pidgin nigeriano, ewe, akan (twi), suajili, luganda, kinyarwanda e inglés. Se trata de un transformer de 24 capas y 316 millones de parámetros que genera latentes de audio en tramos de 80 ms, con una frecuencia de muestreo de 24 kHz en mono, y que además incorpora el códec de audio Mimi de 20 millones de parámetros. Está construido sobre Pocket TTS de Kyutai (variante `english_2026-04_24l`).

El modelo funciona como clonador de voz zero-shot: recibe un clip corto de un hablante y sintetiza texto nuevo con esa voz. Su relevancia actual radica en que cubre un hueco importante en TTS de código abierto para lenguas africanas de bajos recursos, con pesos abiertos bajo licencia Apache 2.0 y una lista completa de las grabaciones de entrenamiento publicada para investigación.

El propio autor lo posiciona como modelo profesor: MIST-TTS-Mini-1.0 (89 millones de parámetros, 6 capas) se destiló a partir de este. Para aplicaciones en producción recomienda usar el Mini, mientras que MIST-TTS-1.0 está pensado para fine-tuning, destilación e investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 24 capas que genera latentes de audio en tramos de 80 ms; códec de audio Mimi de 20M parámetros |
| Parámetros totales | 316M (336.068.290 según metadatos del Hub, incluyendo códec) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Yoruba (`yor`), hausa (`hau`), igbo (`ibo`), pidgin nigeriano (`pcm`), ewe (`ewe`), akan/twi (`aka`), suajili (`swa`), luganda (`lug`), kinyarwanda (`kin`), inglés (`eng`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repositorio: 1,3 GB) |
| Frecuencia de muestreo | 24 kHz, mono |
| Modelo base | kyutai/pocket-tts (`english_2026-04_24l`) |
| Librería | pocket-tts (versión 4.0.1 en el quickstart) |

## Arquitectura y entrenamiento

MIST-TTS-1.0 es un transformer autorregresivo de 24 capas y 316M de parámetros que predice latentes de audio en lugar de muestras de onda, delegando la decodificación al códec Mimi de Kyutai (20M de parámetros). El modelo genera 80 ms de audio por paso y trabaja a 24 kHz en mono. La arquitectura parte de Pocket TTS de Kyutai, en concreto de la variante `english_2026-04_24l`, sobre la que se ha adaptado el modelo a diez idiomas.

El modelo se entrenó primero y después se destiló a partir de él MIST-TTS-Mini-1.0 (89M de parámetros, 6 capas). El autor publica la lista completa de grabaciones de entrenamiento para trabajos de investigación, aunque la model card no detalla el número total de horas, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. Un detalle operativo relevante es que el modelo requiere guidance con valor 2.0, por lo que el autor indica usar el script `generate.py` en lugar del comando plano de `pocket-tts`.

## Capacidades

- Síntesis de voz multilingüe en diez idiomas: yoruba, hausa, igbo, pidgin nigeriano, ewe, akan (twi), suajili, luganda, kinyarwanda e inglés.
- Clonación de voz zero-shot: imita la voz de un clip corto de un hablante, incluso de hablantes no vistos durante el entrenamiento.
- Generación de audio a 24 kHz en mono, en tramos de 80 ms mediante latentes de audio.
- Selección explícita de idioma mediante códigos (`yor`, `hau`, `ibo`, `pcm`, `ewe`, `aka`, `swa`, `lug`, `kin`, `eng`).
- No dispone de 55 voces integradas como el Mini: la voz siempre se aporta mediante un clip de referencia.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio de entrada más allá del clip de referencia, ni modo de razonamiento.

## Casos de uso

- Fine-tuning para nuevas lenguas africanas: el modelo sirve como punto de partida para adaptar un TTS a un idioma, acento o hablante concreto partiendo de los pesos abiertos y de la lista de grabaciones de entrenamiento publicada.
- Destilación de modelos pequeños: es el profesor con el que se construyó MIST-TTS-Mini-1.0, por lo que permite repetir el proceso para obtener variantes compactas ajustadas a dominios o idiomas específicos.
- Investigación en síntesis de voz para lenguas de bajos recursos: los pesos abiertos y la documentación del dataset facilitan la reproducibilidad y la comparación con otros sistemas en un campo con escasez de recursos.
- Accesibilidad y lectura de textos en lenguas africanas: el modelo puede leer en voz alta documentos, noticias o interfaces en yoruba, hausa, igbo o suajili con la voz de un hablante de referencia, lo que resulta útil para servicios públicos y educativos en esas comunidades.
- Doblaje y locución con voz consistente: dado un clip de un locutor, se pueden generar múltiples tomas de un guion manteniendo la misma voz, útil para contenidos formativos o anuncios en varios idiomas.
- Evaluación comparativa de TTS multilingüe: el modelo está evaluado con Higgs-Multilingual-Eval (100 muestras por idioma), lo que permite usarlo como referencia en estudios comparativos de síntesis de voz en lenguas africanas.
- Prototipado de asistentes de voz en mercados africanos: aunque el autor recomienda el Mini para producción, este modelo permite experimentar con voces personalizadas antes de decidir la arquitectura final.

## Benchmarks y rendimiento

Los resultados publicados corresponden a Higgs-Multilingual-Eval, con 100 muestras por idioma, el script de puntuación del propio benchmark y una toma por muestra. El modelo lee texto nuevo tras escuchar un clip de un hablante no visto en entrenamiento.

| Idioma | Errores de palabra, grabaciones reales ↓ | Errores de palabra ↓ | Errores de carácter ↓ | Similitud de voz ↑ |
|---|---:|---:|---:|---:|
| Yoruba | 9,8 % | 16,8 % | 5,2 % | 0,48 |
| Hausa | 11,0 % | 22,0 % | 4,1 % | 0,42 |
| Igbo | 14,9 % | 30,4 % | 10,4 % | 0,50 |
| Suajili | 1,6 % | 5,6 % | 1,1 % | 0,51 |
| Luganda | 2,4 % | 17,7 % | 3,7 % | 0,52 |
| Kinyarwanda | 2,7 % | 19,5 % | 7,0 % | 0,50 |
| Inglés | 0,3 % | 3,8 % | 1,7 % | 0,28 |
| **Media** | 6,1 % | 16,5 % | 4,8 % | 0,46 |

Comparación con el modelo destilado, según la model card:

| Métrica | MIST-TTS-1.0 | MIST-TTS-Mini-1.0 |
|---|---:|---:|
| Parámetros | 316M | 89M |
| Capas transformer | 24 | 6 |
| Voces | Desde un clip aportado | 55 integradas |
| Errores de palabra, siete idiomas ↓ | 16,5 % | 10,4 % |
| Similitud de voz ↑ | 0,46 | 0,43 |

La model card menciona además una evaluación de frases no vistas (errores de carácter sobre 20 frases por idioma), pero los datos completos de esa tabla no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Con 316M de parámetros más el códec Mimi de 20M, el repositorio ocupa 1,3 GB en safetensors, por lo que la inferencia en precisión nativa debería caber holgadamente en GPU de consumo; no se publican cifras medidas.
- GPU recomendadas: no disponibles. El modelo base (Pocket TTS) está diseñado para funcionar sin GPU, y el autor recomienda el Mini para aplicaciones, pero no se documentan GPUs concretas para este modelo.
- Cabe en GPU de consumo: probablemente sí, por tamaño de pesos, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: librería `pocket-tts` (versión 4.0.1) con `tokenizers==0.23.2` y `soundfile`. El autor indica usar `generate.py` en lugar del comando plano de `pocket-tts` porque aplica guidance de 2.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Voces | Errores de palabra (7 idiomas) | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| MIST-TTS-1.0 | 316M | 10 (9 africanos + inglés) | Desde clip aportado | 16,5 % | Apache 2.0 | Hugging Face |
| MIST-TTS-Mini-1.0 | 89M | No disponible en la información | 55 integradas | 10,4 % | No disponible | Hugging Face |
| kyutai/pocket-tts | No disponible | Inglés (base `english_2026-04_24l`) | No disponible | No disponible | No disponible | Hugging Face |

La comparativa con otros sistemas TTS multilingües de código abierto no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor recomienda explícitamente no usar este modelo en aplicaciones: para producción sugiere MIST-TTS-Mini-1.0, que es más pequeño, no necesita GPU, tiene 55 voces integradas y comete menos errores de palabra (10,4 % frente a 16,5 %).
- Tasa de errores de palabra elevada en varios idiomas: igbo alcanza el 30,4 % y hausa el 22,0 % en la evaluación de Higgs-Multilingual-Eval, lo que implica un riesgo alto de pronunciación incorrecta en esos idiomas.
- La similitud de voz es moderada (media de 0,46) y especialmente baja en inglés (0,28), por lo que la clonación de voz puede no ser fiel en todos los casos.
- Requiere un clip de voz de referencia en cada generación; no incluye voces integradas.
- Necesita guidance de 2.0 aplicada mediante el script `generate.py`; usar el comando estándar de `pocket-tts` puede degradar la calidad.
- La información sobre sesgos conocidos, riesgo de alucinación (entendido aquí como errores de pronunciación o contenido no fiel al texto) y limitaciones de contexto no está documentada en la model card.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo deriva de Pocket TTS de Kyutai, cuyas condiciones conviene verificar antes de un despliegue comercial.
- El modelo se entrenó con grabaciones de hablantes reales; la clonación de voz plantea consideraciones éticas y legales sobre consentimiento y suplantación que el autor no aborda en la model card.
- El repositorio tiene pocas descargas (44) y ningún like en el momento de la consulta, lo que indica una adopción todavía muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-TTS-1.0
- Modelo destilado MIST-TTS-Mini-1.0: https://huggingface.co/olaverse/MIST-TTS-Mini-1.0
- Modelo base Pocket TTS de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Benchmark Higgs-Multilingual-Eval: https://github.com/boson-ai/Higgs-Multilingual-Eval
- Muestras de audio: https://huggingface.co/olaverse/MIST-TTS-1.0/resolve/main/samples/ (archivos `pcm.mp3`, `yor.mp3`, `hau.mp3`, `ibo.mp3`, `ewe.mp3`, `aka.mp3`, `swa.mp3`, `lug.mp3`, `kin.mp3`, `eng.mp3`)

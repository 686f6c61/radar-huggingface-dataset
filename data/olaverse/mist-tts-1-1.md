# olaverse/MIST-TTS-1.1

## Resumen

MIST-TTS-1.1 es un modelo de síntesis de voz (text-to-speech) publicado por el usuario olaverse en Hugging Face, distribuido con licencia Apache 2.0. Su rasgo más distintivo es la cobertura lingüística: la model card lista 29 códigos de idioma, con un peso notable en lenguas africanas (yoruba, hausa, igbo, suajili, piamnés, akan, bambara, luo, ewé, fula, kinyarwanda, lingala, luganda, nuer, oromo, shona, wolof, nyankole o bamileke), junto a otros idiomas europeos como español, francés, alemán, italiano, neerlandés, polaco y portugués. El modelo también declara capacidades de clonación de voz.

El repositorio tiene un tamaño aproximado de 4,1 GB y los metadatos del Hub indican 336.068.290 parámetros de pesos totales, un orden de magnitud propio de un modelo TTS de tamaño medio (comparable a un codificador acústico más un decodificador neuronal). La librería asociada es `pocket-tts`, un runtime de inferencia ligero orientado a este tipo de modelos.

Ahora mismo es relevante porque cubre una laguna habitual en voz sintetizada: la baja cobertura de idiomas africanos en los modelos TTS comerciales y open source. Con licencia Apache 2.0 y acceso mediante gate (aceptación de condiciones), es un candidato a evaluar para aplicaciones multilingües de voz. No obstante, la ausencia de documentaciónpublicada en la información disponible limita mucho la validación técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el tag indican `pocket-tts` como runtime; no se describe la arquitectura interna) |
| Parametros totales | 336.068.290 (según metadatos del Hub) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se especifican niveles) |
| Idiomas soportados | 29: yo, ha, ig, pcm, sw, en, ach, ak, bm, bci, ny, luo, nl, ee, fr, ff, de, it, ki, rw, ln, lg, nd, om, pl, pt, nyn, sn, es, wo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No disponible. La información proporcionada no incluye descripción de la arquitectura (tipo de codificador, decodificador, uso de diffusion, GAN o autoregresivo), ni datos de entrenamiento (número de tokens de audio, horas de grabación, composición del dataset, uso de RLHF o DPO). Los únicos indicios son los tags: `pocket-tts`, `text-to-speech`, `speech-synthesis`, `voice-cloning` y `multilingual`, además de la librería `pocket-tts` y `safetensors` como formato de pesos.

Tampoco se detalla cómo se implementa la clonación de voz (zero-shot, speaker embedding, voice prompt), ni si los datos para lenguas africanas provienen de corpus públicos, grabaciones propias o audio sintético. Cualquier afirmación sobre innovaciones técnicas sería especulativa por lo que, a día de hoy, no hay información fiable.

## Capacidades

- Síntesis de voz multilingüe: 29 códigos de idioma listados, con especial presencia de lenguas africanas.
- Clonación de voz: el tag `voice-cloning` indica soporte, aunque no se detallan las modalidades ni la longitud del audio de referencia.
- Síntesis de texto a audio: pipeline `text-to-speech` en Hugging Face.
- Salida de audio mediante el runtime `pocket-tts`.
- No consta soporte de tool calling, agentes, razonamiento multietapa, visión, ni capacidades multimodales más allá del texto-a-voz.
- No se describe control de prosodia, emoción, velocidad o SSML.

## Casos de uso

- Atención al cliente multilingüe en regiones africanas: MIST-TTS-1.1 permite responder en yoruba, hausa, igbo, suajili o piamnés con voces propias, algo que los modelos TTS comerciales rara vez cubren. Se integraría como motor de voz en un IVR o en un bot conversacional.
- Lectura de contenidos en lenguas locales: plataformas educativas o de noticias que necesitan locuciones en idiomas como luo, akan, bambara o wolof pueden generar audio bajo demanda sin depender de grabaciones humanas.
- Accesibilidad y lectura de textos en español, francés, portugués o italiano: para interfaces de voz en aplicaciones europeas con un único modelo.
- Pruebas de evaluación de TTS africano: investigador o laboratorio que necesite una línea base open source Apache 2.0 para comparar calidad en lenguas de bajos recursos.
- Doblaje y avatares virtuales con clonación de voz: el tag `voice-cloning` habilita crear voces personalizadas para vídeos formativos o asistentes, siempre que se disponga de un consentimiento explícito.
- Aplicaciones de voz offline o en el borde: con 336 M de parámetros y pesos en safetensors, es viable empaquetar el modelo en dispositivos con recursos limitados mediante el runtime `pocket-tts`, siempre que se compruebe el consumo real de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay valores de MOS, WER de transcripción, comparación en conjuntos multimlingües ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa, 336 M de parámetros en FP16 implicarían del orden de 0,7 GB solo en pesos, más memoria de activaciones y del runtime; esta cifra es una estimación genérica y no procede de la model card.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: plausible en principio por tamaño (336 M), pero no confirmada por el autor.
- Opciones de despliegue: el tag indica `pocket-tts`, una librería específica; no consta soporte de vLLM, llama.cpp, Ollama, TGI ni de servidores TTS habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MIST-TTS-1.1 | 336 M (metadatos) | No disponible | 29 | Apache 2.0 | Acceso gated en HF; foco en lenguas africanas |
| Alternativas TTS open source | No disponible | No disponible | No disponible | No disponible | Sin datos verificables en la información proporcionada para realizar la comparación |

No se dispone de información de modelos comparables en la misma categoría (TTS multilingüe con cobertura de lenguas africanas) verificable en la ficha, por lo que la comparativa queda incompleta.

## Limitaciones y advertencias

- Documentación escasa: la información disponible no describe la arquitectura, el dataset ni la calidad real, lo que impide validar afirmaciones de la model card.
- Riesgo de alucinación acústica y de pronunciación en lenguas de bajos recursos: plausible, aunque no hay evaluación publicada; conviene desconfiar de la fiabilidad en idiomas con menos datos como ki, nd, om, nyn o bci.
- Licencia Apache 2.0: permite uso comercial, pero el acceso en Hugging Face está restringido (gated) y requiere aceptar condiciones adicionales; conviene leer los términos exactos del gate antes de desplegar.
- Clonación de voz: puede implicar riesgos legales y éticos; no se detallan restricciones sobre clonación de terceros en la ficha.
- Idiomas europeos: no consta que el modelo haya sido entrenado específicamente para español peninsular, por lo que la calidad en `es` es incierta.
- Sin control de prosodia, velocidad ni emoción documentado; para usos productivos será necesario planificar mecanismos complementarios de normalización de texto.
- Estado del repositorio: 0 descargas y 0 likes, última actualización 27-12-2026; es un modelo recién publicado, sin comunidad que valide su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-TTS-1.1
- Runtime asociado: no se ha encontrado enlace directo a la librería `pocket-tts` en la información disponible.
- Paper: no disponible.
- Blog o demo: no disponible.
- Repositorio de código: no disponible.

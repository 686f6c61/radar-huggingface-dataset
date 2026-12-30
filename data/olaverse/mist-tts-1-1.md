# olaverse/MIST-TTS-1.1

## Resumen

MIST-TTS-1.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por olaverse, publicado en Hugging Face bajo el identificador `olaverse/MIST-TTS-1.1`. Su principal rasgo diferencial es la cobertura de 27 idiomas, con un peso destacado en lenguas africanas (yoruba, hausa, igbo, suajili, piamés nigeriano, akan, bambara, bamileke, luo, ewé, fula, kikuyu, ruandés, lingala, luganda, ndebele, oromo, nyankole, shona, wolof) junto con idiomas europeos como inglés, francés, español, neerlandés, alemán, italiano y polaco.

El modelo se distribuye en formato safetensors, con 336.068.290 parámetros de pesos según los metadatos del Hub y un tamaño de repositorio de 4,1 GB. La librería asociada es `pocket-tts` y el pipeline declarado es `text-to-speech`. La licencia es Apache 2.0, aunque el acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia actual radica en la escasez de sistemas TTS de calidad para lenguas africanas de bajos recursos, un nicho tradicionalmente desatendido por los grandes modelos comerciales. La inclusión de capacidades de clonación de voz (voice cloning) y el soporte multilingüe amplio lo convierten en una opción interesante para proyectos de accesibilidad, localización y preservación lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; pesos en safetensors) |
| Parametros totales | 336.068.290 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | 27: yo, ha, ig, pcm, sw, en, ach, ak, bm, bci, ny, luo, nl, ee, fr, ff, de, it, ki, rw, ln, lg, nd, om, pl, pt, nyn, sn, es, wo |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la información proporcionada. Los metadatos indican que se trata de un modelo de síntesis de voz (`text-to-speech`) con 336 millones de parámetros, empaquetado en safetensors y compatible con la librería `pocket-tts`. No se especifica si emplea un backbone de tipo transformer, un modelo acústico basado en difusión, un vocoder neuronal o una combinación de ellos.

Tampoco se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de alineamiento (RLHF/DPO) ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. La única señal relevante sobre el entrenamiento es la amplia cobertura lingüística declarada en los tags, con especial énfasis en lenguas africanas, lo que sugiere un corpus multilingüe orientado a idiomas de bajos recursos. Cualquier detalle adicional debe considerarse no disponible.

## Capacidades

- Síntesis de voz multilingüe en 27 idiomas, con especial cobertura de lenguas africanas (yoruba, hausa, igbo, suajili, piamés nigeriano, akan, bambara, bamileke, luo, ewé, fula, kikuyu, ruandés, lingala, luganda, ndebele, oromo, nyankole, shona, wolof).
- Clonación de voz (voice cloning) según los tags del repositorio.
- Soporte de idiomas europeos: inglés, francés, español, neerlandés, alemán, italiano y polaco.
- Integración con la librería `pocket-tts` para inferencia TTS.
- No se declara soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo general).
- No se declara soporte de visión, audio de entrada ni modo de razonamiento explícito.

## Casos de uso

- Accesibilidad para lenguas africanas: convertir texto en voz para usuarios de yoruba, hausa, igbo, suajili o wolof, colectivos para los que apenas existen sistemas TTS de calidad. El modelo cubre 27 idiomas en un único checkpoint, lo que simplifica el despliegue multi-idioma.
- Localización de contenidos audiovisuales: doblaje y locución sintética de materiales educativos, noticias o vídeos corporativos en idiomas europeos (español, francés, alemán, italiano, polaco, neerlandés) sin necesidad de contratar voces nativas para cada mercado.
- Preservación lingüística y documentación: generación de audiolibros y materiales de aprendizaje para lenguas con pocos recursos digitales, aprovechando la clonación de voz para reproducir acentos y variantes locales.
- Asistentes de voz en regiones con conectividad limitada: al ser un modelo de 336 millones de parámetros, puede desplegarse en infraestructura modesta (edge o servidores pequeños) para servicios de atención telefónica o lectura de textos en lenguas locales.
- Sistemas de lectura de pantalla para personas con discapacidad visual: integrar el modelo en lectores de pantalla que necesiten cubrir idiomas africanos poco soportados por los motores comerciales.
- Generación de contenido para e-learning y formación: producción de narraciones sintéticas en múltiples idiomas para cursos online, con la ventaja de una licencia Apache 2.0 permisiva para uso comercial.
- Prototipado de interfaces conversacionales: usar el modelo como componente TTS en pipelines de asistentes por voz, combinado con un LLM y un ASR, gracias a su integración con `pocket-tts`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 336 millones de parámetros en safetensors (precisión probablemente fp32 o fp16), la huella en memoria rondaría entre 1,3 GB (fp32) y 0,7 GB (fp16) solo para los pesos, más el overhead del vocoder y del pipeline TTS. Estas cifras son estimaciones basadas en el número de parámetros, no datos oficiales.
- GPU recomendadas: no disponibles. Por tamaño, el modelo debería caber en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, e incluso en GPUs de gama media con 4-8 GB de VRAM.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño de 336 M de parámetros, aunque no hay confirmación oficial.
- Opciones de despliegue: la librería declarada es `pocket-tts`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, los sistemas TTS comerciales (ElevenLabs, Google Cloud TTS, Azure TTS) cubren menos lenguas africanas y tienen licencias propietarias, mientras que alternativas open source como Coqui XTTS o Bark no incluyen cobertura de lenguas africanas de bajos recursos. No obstante, no se han aportado datos de benchmarks que permitan una comparación cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Cobertura africana |
|---|---|---|---|---|
| MIST-TTS-1.1 | 336 M | no disponible | Apache 2.0 | Amplia (20+ lenguas) |
| Alternativas open source | no disponible | no disponible | variable | limitada o nula |
| TTS comerciales | no disponible | no disponible | propietaria | limitada |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar la automatización de pipelines.
- Sesgos conocidos: no disponibles. Al entrenarse con corpus multilingües de lenguas de bajos recursos, es probable que la calidad varíe notablemente entre idiomas y que los acentos o variantes dialectales estén infrarrepresentados.
- Riesgo de alucinación: en TTS, el equivalente es la generación de audio defectuoso, prosodia incorrecta o pronunciación errónea en textos fuera de dominio; no hay datos publicados sobre tasas de error.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de texto por inferencia. La cobertura de 27 idiomas no garantiza calidad homogénea; las lenguas con menos datos (p. ej., bamileke, nyankole) podrían rendir peor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de usar en producción.
- Caveats para producción: no hay benchmarks públicos, ni datos de latencia, ni confirmación de soporte en frameworks de despliegue estándar (vLLM, TGI). La librería `pocket-tts` es poco conocida, lo que añade riesgo de mantenimiento. La clonación de voz plantea consideraciones éticas y legales sobre consentimiento y suplantación.
- Fecha de creación del repositorio: 2026-12-26, lo que indica que es un modelo muy reciente con poca validación comunitaria (0 likes, 36 descargas).

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/MIST-TTS-1.1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

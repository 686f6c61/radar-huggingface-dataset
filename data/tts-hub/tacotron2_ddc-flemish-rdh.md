# tts-hub/tacotron2_ddc-flemish-rdh

## Resumen

Tacotron2-DDC (Flemish) es un modelo de síntesis de voz (text-to-speech) en neerlandés de Flandes (nl-BE), de un solo hablante masculino, desarrollado originalmente por @r-dh y publicado en la versión 0.6.1 de Coqui TTS. El modelo reempaquetado en Hugging Face bajo el identificador `tts-hub/tacotron2_ddc-flemish-rdh` utiliza la librería Coqui TTS y se distribuye con licencia Apache 2.0.

La arquitectura es Tacotron2, un modelo seq2seq basado en atención que convierte texto en espectrogramas mel, combinado con la técnica de doble consistencia de decodificador (DDC) para mitigar los problemas de alineación y atención típicos de los modelos TTS autorregresivos. Se entrenó sobre el dataset dutch-vl-tts, con texto leído procedente de Common Voice en neerlandés de Bélgica.

Es relevante porque cubre una variante lingüística concreta (neerlandés flamenco) poco representada en los sistemas TTS comerciales, y porque el formato Coqui permite integrarlo en pipelines locales de generación de voz sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tacotron2 con doble consistencia de decodificador (DDC); seq2seq con atención texto-a-espectrograma mel |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandés (nl), variante nl-BE (flamenco) |
| Licencia | Apache 2.0 |
| Formato de pesos | repositorio Coqui TTS (0,8 GB); no se indica formato de pesos concreto (checkpoint Coqui) |

## Arquitectura y entrenamiento

Tacotron2 es una red neuronal seq2seq con mecanismo de atención que mapea una secuencia de caracteres/fonemas a un espectrograma mel, seguido habitualmente de un vocoder neuronal para producir la forma de onda. La variante DDC (Double Decoder Consistency) introduce dos decodificadores que trabajan a distintas resoluciones temporales para estabilizar el alineamiento y reducir fallos de atención (repeticiones, omisiones y alucinaciones en la síntesis).

El modelo se entrenó sobre el dataset `fibleep/flemish-mozilla-common-voice` (dutch-vl-tts), con texto procedente de Common Voice en neerlandés de Bélgica. La model card no detalla el número de horas de audio, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales. El repositorio ocupa 0,8 GB en Hugging Face.

## Capacidades

- Síntesis de voz (text-to-speech) en neerlandés de Flandes (nl-BE) para un único hablante masculino.
- Generación de audio a partir de texto mediante la API de Coqui TTS (`tts_to_file`).
- Salida en fichero WAV.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio de entrada.
- Capacidad multilingüe limitada al neerlandés (nl-BE).

## Casos de uso

- Locución de contenido en neerlandés de Flandes para vídeos, pódcast o audiolibros: el modelo sintetiza texto en nl-BE con una voz masculina concreta, adecuada para proyectos editoriales que necesitan una voz consistente sin grabación humana.
- Sistemas de avisos y anuncios en transporte público o comercios locales en Bélgica: al ser un modelo local y ligero, puede desplegarse en dispositivos embebidos para generar mensajes dinámicos en flamenco.
- Accesibilidad web: generación de audio bajo demanda para lectores de pantalla en sitios en neerlandés de Bélgica, integrando Coqui TTS en el backend.
- Prototipado de asistentes de voz en flamenco: permite validar interfaces conversacionales con una voz realista antes de invertir en grabaciones profesionales.
- Generación de voces para videojuegos o aplicaciones interactivas con diálogo en nl-BE, usando la API de Coqui para sintetizar líneas en tiempo de ejecución.
- Investigación en TTS de bajo recurso: sirve como línea base reproducible (Apache 2.0) para comparar técnicas de alineamiento o vocoders sobre neerlandés de Bélgica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,8 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; por el tamaño del modelo, cabría en GPUs consumer como RTX 3060/4060 o superiores, aunque no se confirma en la documentación.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del checkpoint (0,8 GB), aunque no se especifica.
- Opciones de despliegue: Coqui TTS (librería oficial, `TTS.api`), con posibilidad de exportación a otros runtimes según el soporte de Coqui; no se documentan opciones como vLLM, llama.cpp u Ollama (no aplicables a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| tts-hub/tacotron2_ddc-flemish-rdh | nl-BE (flamenco) | Tacotron2 + DDC | Apache 2.0 | Hugging Face / Coqui TTS |
| Tacotron2-DDC (Coqui, neerlandés) | nl | Tacotron2 + DDC | Apache 2.0 | Coqui TTS |
| XTTS v2 (Coqui) | Multilingüe (incluye nl) | Modelo TTS multilingüe con clonación de voz | Coqui Public Model License | Coqui TTS |
| VITS (Coqui, neerlandés) | nl | VITS (end-to-end) | Apache 2.0 | Coqui TTS |

Los datos de parámetros y benchmarks de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo hablante (masculino): no permite cambiar de voz ni clonar hablantes.
- Entrenado únicamente en neerlandés de Flandes (nl-BE); el rendimiento en otras variantes del neerlandés o en otros idiomas no está garantizado.
- Riesgo de alucinación en TTS: pueden aparecer repeticiones, omisiones o artefactos en textos largos o con caracteres fuera del dominio de entrenamiento, aunque DDC mitiga estos problemas.
- La model card no documenta sesgos específicos del hablante ni la composición del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de origen (Common Voice) y del dataset dutch-vl-tts.
- No se documentan requisitos de hardware ni latencias, por lo que el rendimiento en producción debe medirse empíricamente.
- El repositorio se actualizó en diciembre de 2026; conviene verificar la compatibilidad con la versión actual de Coqui TTS.

## Enlaces

- Hugging Face: https://huggingface.co/tts-hub/tacotron2_ddc-flemish-rdh
- Paper Tacotron2: https://arxiv.org/abs/1712.05884
- Artículo sobre Double Decoder Consistency: https://web.archive.org/web/20220814030038/https://erogol.com/solving-attention-problems-of-tts-models-with-double-decoder-consistency=
- Dataset dutch-vl-tts: https://github.com/r-dh/dutch-vl-tts
- Common Voice: https://commonvoice.mozilla.org/en
- Publicación original de Coqui TTS v0.6.1: https://github.com/coqui-ai/TTS/releases/v0.6.1_models/
- Documentación de Coqui TTS: https://coqui-tts.readthedocs.io
- Perfil del autor original: https://github.com/r-dh

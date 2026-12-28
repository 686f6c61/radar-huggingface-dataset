# turkishai/pocket-tts-turkish

## Resumen

Pocket TTS Turkish es un modelo de síntesis de voz (text-to-speech) en turco construido sobre Kyutai Pocket TTS y afinado por turkishai (a partir de los pesos de wite-tech/pocket-tts-turkish). Con unos 109,5 millones de parámetros, seis capas y una salida de audio mono a 24 kHz, el modelo convierte texto turco en voz de forma local, sin conexión a internet, y funciona más rápido que el tiempo real en un único hilo de CPU.

Su relevancia radica en la combinación de tamaño reducido (repo de 0,4 GB y descarga de 440 MB), clonación de voz a partir de unos segundos de audio y control de emoción mediante etiquetas (`mutlu`, `üzgün`, `kızgın`, `şaşkın`, `sakin`). Incluye seis voces sintéticas integradas (tres femeninas y tres masculinas) y un modo de streaming que entrega el primer fragmento de audio en menos de 0,1 segundos tras una preparación inicial de unos 0,4 segundos.

Se publica bajo licencia CC BY 4.0 y el 24 de diciembre de 2026, con actualización el 27 de diciembre de 2026. La model card no documenta detalles de entrenamiento ni resultados de benchmarks, por lo que esta ficha se limita a los datos verificables en los metadatos y en la documentación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 6 capas para TTS (base Kyutai Pocket TTS); detalles internos de decodificación de audio no disponibles |
| Parametros totales | 109.502.146 (incluye el códec de audio) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (pesos en safetensors; el formato de cuantización no se especifica) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors |
| Frecuencia de salida | 24 kHz, mono |
| Rapidez | ~5x tiempo real en un hilo de CPU; ~20x en GPU |
| Voces integradas | 6 (female_1, female_2, female_3, male_1, male_2, male_3) |
| Etiquetas de emocion | mutlu, üzgün, kızgın, şaşkın, sakin |

## Arquitectura y entrenamiento

El modelo está construido sobre Kyutai Pocket TTS (`kyutai/pocket-tts`) y tiene seis capas. El total de 109,5 millones de parámetros incluye el códec de audio, y la salida se genera a 24 kHz en mono. La model card no detalla la composición interna de la arquitectura (codificador de texto, decodificador acústico o códec neural) ni la composición de los datos de entrenamiento más allá de la referencia al conjunto `atasoglu/turkish-emotional-speech-11h` en la documentación de experimentos. No hay información sobre número de tokens, uso de RLHF/DPO o innovaciones técnicas específicas más allá del streaming de audio y la clonación de voz a partir de grabaciones cortas.

Los pesos se mantienen del modelo de wite-tech/pocket-tts-turkish (commit fcbd37c7), y turkishai añade la tarjeta, ejemplos e imágenes. El modelo se distribuye con la librería `pocket-tts` y el paquete Python `pocket-tts-turkish`, que ofrece `TurkishTTS.from_pretrained()`, `generate()`, `stream()` y `voice_from_file()` para clonación.

## Capacidades

- Síntesis de voz turca a partir de texto con salida de audio mono a 24 kHz.
- Clonación de voz a partir de una grabación de pocos segundos (`voice_from_file`).
- Control de emoción con cinco etiquetas: `mutlu` (feliz), `üzgün` (triste), `kızgın` (enfadado), `şaşkın` (sorprendido) y `sakin` (calmado).
- Streaming de audio por fragmentos (`stream`) con primera pieza en menos de 0,1 s tras una llamada inicial de ~0,4 s.
- Seis voces predefinidas sintéticas (no son grabaciones de personas reales).
- Ejecución local sin internet y más rápida que el tiempo real en un único hilo de CPU.
- Formato de salida WAV mediante `save_wav`.
- Soporte de línea de comandos (`pocket-tts-turkish generate --text ...`).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Accesibilidad en dispositivos sin conexión: leer en voz alta notificaciones, correos o documentos en turco usando el paquete local en una CPU, sin depender de servicios en la nube y con latencia de streaming inferior a 0,1 s tras la preparación.
- Asistentes de voz para atención al cliente telefónica: generar respuestas en turco con voces integradas y cambios de emoción (por ejemplo, `sakin` para soporte estándar y `mutlu` para confirmaciones) en un bucle de conversación en tiempo real.
- Lectura de textos administrativos o sanitarios: sintetizar recordatorios de citas, avisos y resultados en turco, ajustando la emoción para transmitir calma o urgencia.
- Clonación de voz para creadores de contenido: replicar la voz de un locutor a partir de una grabación de pocos segundos (`voice_from_file`) para generar narraciones consistentes de vídeos o audiolibros.
- Audiolibros y podcast automatizados: procesar textos largos por lotes con `generate` en GPU (hasta ~20x tiempo real) manteniendo una voz fija por capítulo.
- Sistemas de navegación y anuncios públicos: emitir indicaciones de voz en turco en entornos embebidos con CPU única, aprovechando la velocidad de ~5x tiempo real y el tamaño reducido de 440 MB.
- Investigación en modelos de voz emocional: usar los seis generadores integrados y las cinco etiquetas para construir conjuntos de datos sintéticos de entrenamiento o evaluar la percepción emocional con la documentación de `atasoglu/turkish-emotional-speech-11h`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es de velocidad: ~5x tiempo real en un hilo de CPU y ~20x en GPU, con primer fragmento de streaming en menos de 0,1 s tras una preparación inicial de ~0,4 s.

## Requisitos de hardware

- VRAM estimada: el modelo tiene ~109,5 millones de parámetros en safetensors y el repo pesa 0,4 GB; no se especifica VRAM exacta en la documentación, pero el tamaño permite inferencia en memoria reducida (orden de cientos de MB a ~1 GB según el runtime).
- GPU recomendadas: no hay recomendaciones específicas en la información disponible; la model card indica que en GPU alcanza ~20x tiempo real, por lo que cabe en cualquier GPU moderna con al menos unos pocos GB de VRAM.
- Cabida en GPU de consumo: sí, por tamaño de pesos (440 MB de descarga) el modelo es apto para GPUs de consumo, aunque no se enumeran modelos concretos en la documentación.
- CPU: el punto fuerte del modelo es la ejecución en un hilo de CPU a ~5x tiempo real, sin GPU.
- Opciones de despliegue: librería `pocket-tts` / paquete `pocket-tts-turkish` (Python), línea de comandos `pocket-tts-turkish`, y una demo en navegador en Hugging Face Spaces (`wite-tech/pocket-tts-turkish`). No se documenta compatibilidad con vLLM, llama.cpp ni TGI (es un modelo TTS, no LLM).
- Latencia: primera pieza de streaming en menos de 0,1 s en un hilo de CPU tras una primera llamada de ~0,4 s que prepara la voz.
- Rendimiento: ~5x tiempo real en CPU de un hilo; ~20x en GPU.

## Comparativa con modelos similares

No se proporcionan datos comparativos de otros modelos TTS en la información disponible. Se listan alternativas de la misma base o categoría sin cifras verificadas:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pocket TTS Turkish (turkishai) | 109,5 M (con códec) | No disponible | CC BY 4.0 | Hugging Face, GitHub, Spaces |
| kyutai/pocket-tts (base) | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| wite-tech/pocket-tts-turkish (origen de los pesos) | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni análisis de robustez del modelo.
- Riesgo de alucinación en el sentido de errores de pronunciación o prosodia en textos turcos complejos no evaluado en la información disponible; no hay benchmarks publicados.
- Las voces integradas son sintéticas, diseñadas a partir de descripciones de texto, no grabaciones de personas reales; esto puede limitar la naturalidad percibida.
- El modelo solo soporta turco (idioma `tr`); no se documenta multilingüismo.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar la obra original; la model card indica que la atribución debe hacerse al trabajo original (wite-tech/pocket-tts-turkish).
- No hay información sobre contexto de texto máximo, cuantizaciones disponibles ni requisitos de VRAM detallados; conviene validar el despliegue en producción antes de asumir rendimiento.
- La model card no menciona controles de seguridad sobre clonación de voz; la clonación a partir de grabaciones plantea riesgos de suplantación que deben gestionarse en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta (27 de diciembre de 2026), por lo que el respaldo de la comunidad es todavía muy escaso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/pocket-tts-turkish
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Origen de los pesos: https://huggingface.co/wite-tech/pocket-tts-turkish
- Versión fuente (commit): https://huggingface.co/wite-tech/pocket-tts-turkish/tree/fcbd37c74dc127be846face0ff36062e9a939f7b
- Demo en navegador: https://huggingface.co/spaces/wite-tech/pocket-tts-turkish
- Repositorio Python y CLI: https://github.com/witetech/pocket-tts-turkish
- Datos de voz emocional en turco: https://huggingface.co/datasets/atasoglu/turkish-emotional-speech-11h
- Tarjeta de experimento: https://turkishai-blog.static.hf.space/kartlar/pocket-tts-turkish.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Otros modelos de turkishai: https://turkishai-blog.static.hf.space/modeller.html
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper referenciado en tags: https://arxiv.org/abs/2509.06926

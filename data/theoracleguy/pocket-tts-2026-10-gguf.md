# theoracleguy/pocket-tts-2026-10-GGUF

## Resumen

Pocket TTS GGUF (octubre de 2026) es una colección de conversiones a formato GGUF en BF16 del modelo de síntesis de voz Kyutai Pocket TTS, preparadas por theoracleguy para su uso con la librería audio.cpp y la aplicación OpenVox en Windows. El modelo original lo desarrolla Kyutai y esta conversión no implica reentrenamiento: se ha empaquetado cada variante lingüística junto con su tokenizador, la especificación de modelo de audio.cpp y la configuración de Kyutai con su temperatura por defecto (0,3).

El modelo resuelve la síntesis de voz en dispositivo (on-device) con capacidad de clonación de voz, en un payload muy reducido: los ficheros de la mayoría de idiomas ocupan 219 MB y solo la variante francesa de 24 capas alcanza 672 MB. Con aproximadamente 109,5 millones de pesos y soporte para siete idiomas (inglés, francés, alemán, italiano, portugués, español y neerlandés), es una opción de despliegue local para aplicaciones que necesitan TTS ligero sin depender de APIs en la nube.

Su relevancia en la fecha de publicación radica en que ofrece una vía sencilla para ejecutar TTS multilingüe en hardware modesto mediante audio.cpp, con licencia CC BY 4.0 y una distribución por idioma que permite cargar solo el idioma necesario en memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto a voz; el vocabulario de la model card no especifica la topología interna; la variante francesa tiene 24 capas) |
| Parámetros totales | 109.502.146 (según metadatos del Hub) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 GGUF |
| Idiomas soportados | Inglés, francés, alemán, italiano, portugués, español y neerlandés |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (audio.cpp) |

Tamaños de fichero por idioma: inglés, alemán, italiano, portugués, español y neerlandés, 219 MB cada uno; francés (variante de 24 capas), 672 MB. El tamaño total del repositorio es de 2,0 GB. La temperatura por defecto configurada en los ficheros es 0,3.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un sistema de texto a voz con clonación de voz, empaquetado con tokenizador y especificación de ejecución de audio.cpp. Sí se indica que la variante francesa emplea 24 capas, frente al resto de idiomas, lo que explicaría su mayor tamaño de fichero (672 MB frente a 219 MB).

El entrenamiento original corresponde a Kyutai (referencia en la patente con arXiv:2509.06926 para Pocket TTS) y esta distribución es una conversión directa a BF16 GGUF realizada sin reentrenamiento por theoracleguy, a partir de theoracleguy/pocket-tts-2026-10. No hay datos en la información disponible sobre número de tokens de entrenamiento, composición del dataset, ni sobre uso de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en siete idiomas: inglés, francés, alemán, italiano, portugués, español y neerlandés.
- Clonación de voz (voice-cloning), según las etiquetas del repositorio.
- Ejecución local en dispositivo (on-device) mediante audio.cpp.
- Variante francesa de 24 capas para ese idioma.
- Empaquetado autocontenido: pesos, tokenizador, especificación de modelo audio.cpp y configuración de Kyutai con temperatura por defecto (0,3).
- Integración prevista con la aplicación OpenVox en Windows.
- No se documentan capacidades de traducción simultánea, tool calling ni razonamiento.

## Casos de uso

- Lectura en pantalla de documentos y noticias en español mediante la variante `pocket-tts-spanish-bf16.gguf` (219 MB), con carga rápida en memoria y funcionamiento sin conexión.
- Asistentes de voz locales en aplicaciones de escritorio Windows: OpenVox emplea estos ficheros para responder con voz generada sin enviar texto a servicios externos.
- Clonación de voz con consentimiento explícito para accesibilidad, por ejemplo dar voz a personas con afasia o preservar la voz de un usuario en sus propios contenidos.
- Traducción y doblaje de contenido breve: al disponer de variantes por idioma, se puede encadenar un traductor de texto y luego sintetizar la locución en los siete idiomas cubiertos.
- Apoyo a la lectura en aprendizaje de idiomas, generando pronunciaciones en francés, alemán, neerlandés o inglés con un modelo único y ligero.
- Integración en aplicaciones de automatización o agentes: el tamaño reducido (219 MB) permite embeber TTS en instalaciones donde no caben modelos de voz de cientos de millones de parámetros adicionales.
- Sistema de avisos y notificaciones habladas en aplicaciones de monitorización o domótica por la baja huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria: al estar en BF16, la variante de 219 MB se carga cómodamente en cualquier GPU o CPU con al menos unos cientos de MB libres; la variante francesa de 672 MB requiere notablemente más memoria.
- GPU recomendadas: no se han publicado recomendaciones específicas; por tamaño, cualquier GPU consumer (RTX 2060 en adelante, o incluso tarjetas de gama de entrada) puede ejecutar el modelo; no se requiere A100 ni H100.
- Cabe con holgura en GPUs consumer, e incluso en CPU, como sugiere su catalogación como on-device.
- Despliegue: audio.cpp (librería indicada); aplicación OpenVox en Windows; no se documentan otros backends.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas con otros modelos TTS en la información proporcionada, más allá de que el modelo base es kyutai/pocket-tts y estos ficheros son conversiones GGUF para audio.cpp. La comparación con alternativas de la misma categoría (TTS en dispositivo con clonación de voz) queda como "no disponible".

## Limitaciones y advertencias

- No es un lanzamiento oficial de Kyutai; el repositorio lo mantiene OpenVox y la conversión a GGUF es responsabilidad de theoracleguy.
- El uso está sujeto a los términos de Kyutai: prohibidas la suplantación o clonación de voz sin consentimiento explícito y legal, la desinformación, las llamadas fraudulentas y cualquier contenido ilegal, difamatorio, abusivo o discriminatorio.
- La licencia CC BY 4.0 permite uso comercial siempre que se atribuya correctamente a Kyutai (Pocket TTS) y se indique el cambio de conversión a GGUF.
- No hay información sobre sesgos lingüísticos ni sobre el rendimiento comparado entre los siete idiomas soportados.
- No se documentan las limitaciones de entrada de texto (longitud máxima) ni las condiciones acústicas del audio de referencia para la clonación de voz.
- El modelo no está evaluado con benchmarks públicos en esta información, por lo que la calidad de la síntesis no se puede cuantificar a partir de los datos disponibles.
- La fecha de creación del repositorio es muy reciente (25 de diciembre de 2026) y tiene 0 descargas, lo que añade riesgo de disponibilidad y de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/theoracleguy/pocket-tts-2026-10-GGUF
- Repositorio del modelo base: https://huggingface.co/theoracleguy/pocket-tts-2026-10
- Modelo original de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Paper: https://arxiv.org/abs/2509.06926
- Código y documentación: https://github.com/kyutai-labs/pocket-tts
- Librería audio.cpp: https://github.com/0xShug0/audio.cpp
- Aplicación OpenVox: https://openvoxai.com
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

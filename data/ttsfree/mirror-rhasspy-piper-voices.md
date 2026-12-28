# ttsfree/mirror-rhasspy-piper-voices

## Resumen

`ttsfree/mirror-rhasspy-piper-voices` es un espejo sin modificaciones del repositorio `rhasspy/piper-voices`, que almacena los ficheros de ejecución (modelos ONNX y sus ficheros de configuración JSON) que el servicio TTSFree4U descarga del repositorio original. No es un modelo entrenado por `ttsfree`: su función es salvaguardar la disponibilidad de las voces de Piper en caso de que el repositorio de origen se mueva o desaparezca. Los derechos siguen perteneciendo a los autores originales y el espejo no añade ninguna licencia nueva.

El repositorio ocupa 5,1 GB y contiene múltiples paquetes de voces ONNX de Piper organizados por idioma, variante regional, nombre de voz y calidad (predominantemente `medium`, con alguna variante `x_low`). Los ficheros individuales oscilan entre unos 28 MB y 77 MB, lo que corresponde a modelos ligeros de síntesis de voz a partir de texto, no a un modelo de lenguaje generativo. Cada voz va acompañada de un `.onnx.json` que describe la configuración de inferencia.

Su relevancia radica en el valor operativo: quien despliegue Piper o un motor compatible de TTS puede verificar aquí la integridad de cada fichero mediante los hashes SHA-256 publicados y disponer de una copia fiable de las voces. No hay contribuciones de entrenamiento, evaluación ni desarrollo por parte del autor del espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos ONNX de síntesis de voz Piper (arquitectura exacta: no disponible en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (ficheros ONNX; variantes de calidad `medium` y `x_low`) |
| Idiomas soportados | Múltiples idiomas y variantes regionales, entre ellos af_ZA, ar_JO, bg_BG, ca_ES, cs_CZ, cy_GB, de_DE, el_GR, et_EE, eu_ES, fa_IR, fi_FI y otros (catálogo completo no disponible en la información proporcionada) |
| Licencia | MIT (según la model card); el autor del espejo indica que la clase de derechos en TTSFree4U es no comercial y que las voces no comerciales o con licencia poco clara se eliminan antes de cualquier uso comercial del sitio |
| Formato de pesos | ONNX (`.onnx`) con ficheros de configuración `.onnx.json` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los modelos. En los ficheros publicados figuran modelos de voz Piper exportados a ONNX, hermana de su JSON de configuración, con tamaños de entre aproximadamente 28 MB y 77 MB. Las etiquetas de calidad `medium` y `x_low` corresponden a la nomenclatura de Piper y no a un despliegue de variant por cuantización documentado en esta ficha.

Este repositorio no documenta datos ni procedimientos de entrenamiento: no se indica número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas. Los modelos fueron entrenados y publicados en `rhasspy/piper-voices`; el espejo solo reproduce los ficheros de ejecución de las revisiones fijadas (`6992629d6fdfcf57cbf19cae34e747a532a390f6` y `6f75de497640247e030d7607ac2a5fe335b6f8e9`), con trazabilidad por SHA-256.

## Capacidades

- Conversión de texto a voz (TTS) mediante los modelos ONNX de Piper y sus ficheros JSON de configuración.
- Voces en múltiples idiomas y variantes regionales, incluidos pares relevantes para España como `ca_ES` (voces `upc_ona` y `upc_pau`), `eu_ES` (`antton` y `maider`), así como `de_DE`, `fr_FR` u otros según el catálogo completo del repositorio.
- Soporte de varias etiquetas de calidad por voz (`medium`, `x_low`), lo que permite elegir entre menor tamaño y mayor fidelidad.
- Inferencia local con el motor Piper y bibliotecas compatibles de ONNX Runtime.
- Verificación de integridad de ficheros mediante hashes SHA-256 incluidos en la model card.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento explícito (etiquetas think incluidas).

## Casos de uso

- Atención telefónica o IVR local: usar las voces Piper para generar mensajes pregrabados y respuestas dinámicas en español, catalán o euskera sin depender de servicios en la nube, con bajos requisitos de cómputo por la naturaleza ligera de los modelos ONNX.
- Asistentes domésticos y sistemas de megafonía: integrar una voz `ca_ES` o `eu_ES` en Home Assistant o Rhasspy para avisos en varios idiomas y comprobar la integridad del fichero descargado mediante el SHA-256 publicado.
- Lectura de contenido en aplicaciones móviles o de escritorio: embarcar un modelo `x_low` de 28 MB en una app con recursos limitados para lectura en voz alta sin conexión.
- Generación de audio para accesibilidad: sintetizar avisos y descripciones de pantalla en entornos sin red o con requisitos de privacidad, usando el motor Piper para conversión local.
- Pipelines de audio automatizados: convertir artículos o notificaciones a archivos WAV u OGG desde un servidor Linux con `piper` y verificar los ficheros fuente con los hashes del espejo para reproducibilidad.
- Despliegue de un espejo de respaldo en infraestructura propia: sincronizar el repositorio y comprobar SHA-256 periódicamente para mantener las voces operativas si el repositorio de origen cambia.
- Evaluación de la calidad de varias voces: comparar la misma frase en distintas voces `medium` y `x_low` del catálogo para seleccionar la más adecuada a una aplicación concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con modelos ONNX de 28 MB a 77 MB, el consumo de memoria debería ser muy bajo, aunque no hay cifras documentadas.
- GPU recomendadas: no disponible; al no documentarse requisitos, no consta una GPU concreta recomendada.
- Cabe en GPU de consumo: probable dado el tamaño de los ficheros, pero no está confirmado en la información proporcionada.
- Opciones de despliegue: motor Piper (ejecutable `piper` y sus bindings), ONNX Runtime y cualquier integración compatible con Piper; no se documentan vLLM, llama.cpp, Ollama ni TGI para este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de fichero | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-rhasspy-piper-voices` (espejo) | Voces TTS Piper en ONNX | 28-77 MB por voz | Múltiples (catálogo parcial) | MIT | Hugging Face, 5,1 GB totales |
| `rhasspy/piper-voices` (origen) | Voces TTS Piper en ONNX | Sin cifra específica en la información proporcionada | Múltiples | MIT según la model card citada | Hugging Face |
| Otros modelos TTS (p. ej. MMS-TTS, Kokoro) | TTS neuronal | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparados en la información proporcionada; el espejo no publica métricas de calidad de voz.

## Limitaciones y advertencias

- El repositorio no entrena ni evalúa modelos: cualquier cuestión de sesgo, pronunciación o naturalidad depende de las voces originales de `rhasspy/piper-voices`, cuyas evaluaciones no se detallan.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; al ser TTS, el riesgo relevante es el de errores de pronunciación o prosodia no documentados.
- La model card indica que la clase de derechos en TTSFree4U es no comercial y que las voces no comerciales o con licencia poco clara se eliminan antes del uso comercial del sitio; verificar la licencia aplicable de cada voz antes de un uso comercial.
- La licencia MIT de la model card puede referirse al espejo; los modelos subyacentes pueden tener condiciones distintas por voz.
- El catálogo de idiomas mostrado en la model card está truncado en la información proporcionada, por lo que no consta la lista completa de voces disponibles.
- El espejo fija revisiones concretas del repositorio de origen; no se garantiza la aparición de voces nuevas en `rhasspy/piper-voices`.
- No se documentan puertas de seguridad, moderación de texto ni filtros de contenido.
- El tamaño total del repositorio (5,1 GB) puede requerir almacenamiento considerable en entornos de despliegue.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-rhasspy-piper-voices
- Repositorio de origen: https://huggingface.co/rhasspy/piper-voices
- Servicio que utiliza el espejo: https://ttsfree4u.vercel.app
- Resultados de búsqueda sobre TTSFree: https://ttsfree.com/, https://ttsfree.net/en, https://ttsfree.in/, https://ttsfree.ai/ (páginas de servicios TTSFree; no documentan este repositorio)

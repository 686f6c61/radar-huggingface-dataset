# ttsfree/mirror-thasaladev-rangsiman-moss-tts

## Resumen

`ttsfree/mirror-thasaladev-rangsiman-moss-tts` es un repositorio espejo (mirror) en Hugging Face del modelo de síntesis de voz `thasaladev/rangsiman-moss-tts`, mantenido por el usuario `ttsfree` para que las voces que consume su aplicación TTSFree4U sigan funcionando en caso de que el repositorio original se mueva o desaparezca. No se trata de un modelo entrenado por el autor del espejo: el espejo no añade licencia nueva ni modificaciones sobre los pesos originales, y los derechos permanecen en los autores de origen.

El contenido del repositorio se limita a los ficheros de inferencia en formato ONNX (`model.w8.onnx`, cuantizado a 8 bits, de unos 24,2 MB) y un léxico de pronunciación tailandesa (`th_lexicon.tsv`, unos 2,6 MB), ambos con hash SHA-256 verificado contra la revisión fijada del repositorio origen (`9dc76e373d9628625aaa2f901b51bb29435a98c9`). El tamaño del repositorio se muestra como 0.0 GB, coherente con los ficheros listados.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un artefacto de despliegue de TTS en tailandés pensado para ejecutarse en un runtime ligero (ONNX) con voces sintéticas. Resulta útil para desarrolladores que quieran reproducir la inferencia local de esas voces concretas sin depender del repositorio primario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se describe en la model card; se distribuye como grafo ONNX `model.w8.onnx`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de TTS, no de texto generativo) |
| Tipos de cuantizacion | pesos en 8 bits (`w8.onnx`); no se documentan otras variantes |
| Idiomas soportados | tailandés (según el léxico de pronunciación `th_lexicon.tsv` y la descripción del origen); el campo `language` de los metadatos de Hugging Face figura como no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.w8.onnx`) + léxico TSV (`th_lexicon.tsv`) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna (tipo de red, capas, mecanismo de atención, códec vocacional ni tamaño de parámetros) en la documentación disponible. El único artefacto ejecutable es un grafo ONNX cuantizado a 8 bits de 24.236.420 bytes, lo que indica un modelo orientado a inferencia ligera, probablemente para equipos sin GPU o con recursos limitados, aunque el detalle de capas no está publicado.

En cuanto a los datos de entrenamiento, la nota de atribución del espejo indica que el modelo usa voces sintéticas y frases de Common Voice bajo licencia CC0, y que el léxico se generó con TLTK (licencia BSD-3-Clause). No hay información sobre número de tokens, horas de audio, proceso de entrenamiento, ajuste fino ni técnicas como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas.

## Capacidades

- Síntesis de voz (text-to-speech) en tailandés, con soporte de pronunciación mediante léxico (`th_lexicon.tsv`).
- Inferencia local mediante runtime ONNX.
- Ejecución en CPU previsible dado el tamaño reducido del artefacto.
- No se documentan capacidades de generación de texto, razonamiento, código, visión ni tool calling.
- No se documentan capacidades multilingües más allá del tailandés.
- No se describe modo thinking, audio de entrada ni capacidades de agente.

## Casos de uso

- Lectura de texto en tailandés en aplicaciones web o móviles: el modelo puede integrarse en un frontend o backend que envíe texto al runtime ONNX y devuelva audio, gracias a su tamaño reducido y al formato ONNX portable.
- Voces para asistentes de accesibilidad: lectura de contenidos para usuarios con discapacidad visual en tailandés, ejecutando la inferencia localmente sin depender de servicios externos.
- Generación de avisos hablados en aplicaciones de transporte o comercio electrónico en Tailandia: anuncios cortos y estandarizados donde el léxico de pronunciación ayuda a la consistencia fonética.
- Reproducción offline en dispositivos embebidos: el fichero ONNX de 24 MB puede incluirse en aplicaciones de escritorio o sistemas con recursos limitados para locuciones puntuales.
- Integración en pipelines de TTSFree4U: sustitución o respaldo del repositorio origen si este cambia de ubicación, manteniendo el mismo SHA-256 y, por tanto, la reproducibilidad de las voces.
- Pruebas de integración y auditoría de licencias: el espejo incluye la licencia Apache-2.0 verbatim y hashes verificados, facilitando una revisión de cumplimiento antes de usar las voces en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un grafo ONNX de 24 MB cabe holgadamente en memoria, pero el pico real depende del runtime y del búfer de audio, datos no documentados.
- GPU recomendadas: no se indican. Por tamaño, puede ejecutarse en CPU; GPU no es necesaria en principio.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU moderna (RTX 3060, 4090, etc.) y también en equipos sin GPU, aunque no hay confirmación oficial.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), con o sin soporte de aceleración; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttsfree/mirror-thasaladev-rangsiman-moss-tts | TTS ONNX (tailandés) | no disponible (artefacto de 24,2 MB) | no disponible | Apache-2.0 | Hugging Face (espejo) |
| thasaladev/rangsiman-moss-tts | TTS (origen) | no disponible | no disponible | Apache-2.0 | Hugging Face (repositorio primario) |
| Otros modelos TTS de código abierto (Piper, Coqui, VITS) | TTS | variable | no aplica | variable (MIT/Apache/MPL) | no comparado con datos |

No se dispone de datos de rendimiento del modelo como para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un espejo, no un modelo con desarrollo propio: los derechos y responsabilidades pertenecen a los autores originales; el creador del espejo no asume soporte.
- El repositorio marca 0 descargas y 0 likes en el momento de la consulta, y no existe una ficha de pipeline definida, lo que dificulta evaluar la calidad del modelo.
- El estado del repositorio es de diciembre de 2026; no hay garantía de mantenimiento ni de actualizaciones.
- No se documentan idiomas formales en los metadatos; la evidencia del tailandés procede del léxico y las notas de la model card.
- El campo `model.w8.onnx` está cuantizado a 8 bits, lo que puede implicar pérdida de calidad frente a pesos en mayor precisión; no hay datos comparativos.
- No hay benchmarks publicados; no se puede afirmar calidad objective frente a alternativas.
- La licencia Apache-2.0 permite uso comercial con atribución y manteniendo avisos, pero el espejo advierte que no añade licencia nueva y que los derechos quedan en el origen.
- El repositorio tiene un tamaño de 0.0 GB en Hugging Face aunque contiene ficheros de decenas de MB según la card; puede deberse a la forma de medir o a contenido no alojado; conviene verificar los ficheros reales antes de usarlo en producción.
- No hay demos, papers ni documentación técnica más allá de la model card.

## Enlaces

- Repositorio del espejo: https://huggingface.co/ttsfree/mirror-thasaladev-rangsiman-moss-tts
- Repositorio original: https://huggingface.co/thasaladev/rangsiman-moss-tts
- Aplicación TTSFree4U: https://ttsfree4u.vercel.app
- Referencias sobre TTSFree encontradas en la búsqueda web: https://ttsfree.com/, https://ttsfree.net/en, https://ttsfree.in/ (no son documentación del modelo, sino servicios relacionados)
- Dataset citado en la card (Common Voice, no como enlace directo en el texto): no disponible

# OpenLimi/phonon-31m-uzbek-v8

## Resumen

phonon-31m-uzbek-v8 es un modelo de síntesis de voz (text-to-speech, TTS) en uzbeko desarrollado por OpenLimi (también identificado como BaseLayer), obtenido mediante ajuste fino del modelo base gradium/phonon-31m-en. Emplea la arquitectura Phonon de 31 millones de parámetros (30.788.674 pesos según los metadatos del Hub) y está empaquetado para la librería pocket-tts.

La particularidad técnica del modelo es que sus latentes operan en el espacio del códec de Kyutai Pocket TTS, por lo que la síntesis de audio requiere obligatoriamente el decodificador `eustlb/pocket-tts-mimi-decoder-only`. El decodificador propio de Phonon o el runtime `ptts` producen ruido, según advierte la model card.

Es relevante porque cubre la síntesis de voz en uzbeko, un idioma con escasa oferta de modelos TTS abiertos, con un tamaño muy reducido (repositorio de 0,1 GB) y licencia CC BY 4.0 que permite uso comercial con atribución. El modelo fue creado el 18 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phonon (TTS, ajuste fino de gradium/phonon-31m-en); latentes en el espacio del codec de Kyutai Pocket TTS |
| Parametros totales | 30.788.674 (31M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | uzbeko (uz) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de gradium/phonon-31m-en, una arquitectura TTS de 31 millones de parámetros, y se ha ajustado para uzbeko. Los latentes generados por el modelo se encuentran en el espacio latente del códec de Kyutai Pocket TTS (Mimi), lo que implica que la decodificación a waveform debe hacerse con `eustlb/pocket-tts-mimi-decoder-only`. El tokenizador y la plantilla de chat se heredan de `gradium/phonon-31m-en`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. La model card únicamente indica la arquitectura base, el decodificador requerido y el script de ejemplo (`example.py`) para la puesta en marcha.

## Capacidades

- Síntesis de voz (text-to-speech) en uzbeko a partir de texto.
- Generación de latentes compatibles con el decodificador Mimi de Kyutai Pocket TTS.
- Integración con la librería `pocket-tts`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento.
- Capacidad multilingüe limitada al uzbeko según los metadatos (idiomas: uz).

## Casos de uso

- Audiolibros y narración en uzbeko: el modelo convierte texto uzbeko en voz sintética con un tamaño de 31M parámetros, adecuado para generar contenido narrado de forma local sin GPUs de gran capacidad.
- Asistentes de voz para atención al cliente en uzbeko: integrado en un pipeline TTS que lea respuestas generadas por un LLM, aprovechando el reducido coste de inferencia del modelo.
- Accesibilidad para personas con discapacidad visual: lectura automática de textos en uzbeko en aplicaciones móviles o de escritorio, dado el pequeño tamaño del repositorio (0,1 GB).
- Locución de contenidos educativos: generación de material audio para cursos y plataformas de e-learning en uzbeko.
- Sistemas de megafonía y avisos automatizados: síntesis de anuncios en uzbeko para transporte, comercio o servicios públicos con despliegue en hardware modesto.
- Prototipado de interfaces conversacionales: pruebas de concepto de agentes de voz en uzbeko combinando un LLM con este TTS y el decodificador Mimi requerido.
- Investigación en TTS de bajos recursos: el modelo sirve como referencia de ajuste fino de Phonon a un idioma con pocos recursos, con licencia permisiva para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 31M parámetros y pesos safetensors en un repositorio de 0,1 GB, el modelo es muy ligero y previsiblemente cabe en cualquier GPU consumer, aunque no se especifica la huella exacta.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 31M parámetros, aunque no hay confirmación explícita en la documentación.
- Opciones de despliegue: librería `pocket-tts` (según los tags y la model card) junto con el decodificador `eustlb/pocket-tts-mimi-decoder-only`; se advierte de que el decodificador propio de Phonon y el runtime `ptts` producen ruido.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenLimi/phonon-31m-uzbek-v8 | 31M | no disponible | uzbeko | CC BY 4.0 | Hugging Face (0 descargas) |
| gradium/phonon-31m-en (modelo base) | 31M | no disponible | inglés | no disponible en la información | Hugging Face |
| eustlb/pocket-tts-mimi-decoder-only | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (decodificador requerido) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo genera latentes en el espacio del códec de Pocket TTS; es obligatorio usar `eustlb/pocket-tts-mimi-decoder-only` para obtener audio. El decodificador propio de Phonon o el runtime `ptts` producen ruido.
- El tokenizador y la plantilla de chat deben tomarse de `gradium/phonon-31m-en`.
- Soporte lingüístico limitado al uzbeko; no se documentan otros idiomas.
- No hay datos publicados de benchmarks, latencia, calidad de audio ni evaluación subjetiva (MOS).
- Riesgo de alucinación o artefactos en la síntesis no cuantificado en la documentación.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria a OpenLimi/BaseLayer, Gradium Phonon (Apache 2.0) y Kyutai Pocket TTS (CC BY 4.0).
- El modelo tiene 0 descargas y 0 likes en el Hub, por lo que no cuenta con validación comunitaria.
- No se documentan sesgos conocidos ni restricciones adicionales de uso.

## Enlaces

- Hugging Face: https://huggingface.co/OpenLimi/phonon-31m-uzbek-v8
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Decodificador requerido: https://huggingface.co/eustlb/pocket-tts-mimi-decoder-only

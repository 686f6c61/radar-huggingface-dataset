# Rosasynthesiz/indic-transcribe-flex-fp16

## Resumen

Indic-transcribe-flex-fp16 es una copia en precisión float16 del modelo de reconocimiento automático del habla (ASR) bodhan-ai/indic-transcribe-flex, desarrollado originalmente por Bodhan AI en colaboración con AI4Bharat. El modelo original cubre inglés y 26 lenguas de la India, y su encoder deriva de Canary-1B-v2 de NVIDIA. Esta copia la publica el proyecto Rosasynthesiz para su aplicación de dictado offline Naavil, con el objetivo de ofrecer una descarga de 2,4 GB que no exija autenticación en Hugging Face ni token de acceso.

El cambio respecto al original es exclusivamente de precisión: todos los tensores float32 de model.safetensors se almacenan como float16, mientras que los tensores enteros se mantienen intactos. El resto de archivos (configuración, tokenizadores, scripts de decodificación, extractor de características, licencias) son idénticos byte a byte al repositorio de origen. El modelo tiene 1.222.553.584 parámetros y un tamaño de pesos de aproximadamente 2,45 GB.

Es relevante ahora porque reduce a la mitad el espacio en disco y la huella de memoria respecto al original de 4,9 GB, lo que facilita su despliegue en portátiles y estaciones de trabajo sin GPU dedicada de gran capacidad, manteniendo el mismo pipeline de inferencia y la misma licencia Indic Open Model License v1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo Canary (derivada de NVIDIA Canary-1B-v2), con código de modelado propio (custom_code) |
| Parámetros totales | 1.222.553.584 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16 (esta copia); el original en float32; cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur, bho, hne, bgc, bhb |
| Licencia | Indic Open Model License v1.0 |
| Formato de pesos | safetensors (model.safetensors en float16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura encoder-decoder de Canary-1B-v2 de NVIDIA, adaptada por Bodhan AI y AI4Bharat mediante entrenamiento adicional sobre lenguas de la India. El repositorio incluye implementaciones propias de modelado (modeling_indic_canary.py), configuración (configuration_indic_canary.py), tokenización (tokenization_indic_canary.py) y extracción de características (feature_extraction_indic_canary.py), lo que implica que requiere cargarse con código remoto habilitado. Incorpora además un módulo de identificación de idioma (lid.py) y utilidades para audio de larga duración (long_form.py), lo que sugiere soporte nativo de detección de lengua y segmentación de audios extensos.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste por preferencias. La única modificación documentada en esta copia es la conversión de los tensores float32 a float16 mediante el script scripts/convert_flex_fp16.py, con verificación de que todos los valores convertidos son finitos. Los tensores enteros no se alteran.

## Capacidades

- Reconocimiento automático del habla (transcripción) en inglés y 26 lenguas de la India, incluidas asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, nepalí, oriya, panyabí, sánscrito, tamil, telugu y urdu, entre otras.
- Identificación automática de idioma mediante el módulo lid.py incluido en el repositorio.
- Procesamiento de audio de larga duración mediante long_form.py, orientado a transcripciones de grabaciones extensas.
- Salida de transcripción con puntuación y mayúsculas, según el comportamiento esperado del pipeline automatic-speech-recognition (no confirmado explícitamente en la información disponible).
- Ejecución offline: el modelo puede descargarse una vez y ejecutarse localmente sin conexión, tal como hace la aplicación Naavil.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada más allá del propio ASR, ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz offline en aplicaciones de escritorio: Naavil descarga este modelo una sola vez durante la configuración y lo ejecuta localmente en float16, lo que permite transcribir dictados sin conexión y con una huella de 2,4 GB en disco.
- Transcripción de reuniones y entrevistas en lenguas indias: el modelo cubre 26 idiomas del subcontinente, por lo que puede emplearse para generar actas o subtítulos de audio multilingüe en entornos corporativos o académicos.
- Subtitulado automático de vídeo: el pipeline ASR permite generar pistas de subtítulos en inglés e idiomas indios para plataformas de contenido, con la ventaja de que el modelo puede auto-hospedarse.
- Archivística y digitalización de audio histórico: el soporte de audio de larga duración (long_form.py) y la detección de idioma facilitan procesar colecciones de grabaciones de distinta procedencia lingüística.
- Investigación lingüística y corpus orales: investigadores pueden transcribir entrevistas de campo en lenguas minoritarias como brx, kok, mni o sat, que rara vez están cubiertas por modelos ASR comerciales.
- Servicios públicos y administración: la licencia permite uso gubernamental y sin ánimo de lucro, de modo que organismos pueden desplegar transcripción en lenguas regionales para atención ciudadana o accesibilidad.
- Integración en pipelines de accesibilidad: conversión de voz a texto en tiempo casi real para personas con discapacidad auditiva, ejecutando el modelo en local para preservar la privacidad del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta copia remite al README del modelo original (upstream/README.md) para uso, idiomas y benchmarks, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: en torno a 2,5-3 GB solo para los pesos, más memoria adicional para activaciones y buffers de audio; se recomienda al menos 6-8 GB de VRAM para un funcionamiento holgado.
- GPU recomendadas: NVIDIA A100, H100 o L4 para despliegues de servidor; RTX 4090, RTX 3090 o RTX 4070 para estaciones de trabajo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070 y superiores). También puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: el repositorio incluye scripts propios (indic_transcribe.py, long_form.py) que sugieren un pipeline de inferencia específico; al tratarse de un modelo encoder-decoder con custom_code, requiere cargarse con transformers habilitando código remoto. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| indic-transcribe-flex-fp16 (esta copia) | 1.222.553.584 | 27 (inglés + 26 indios) | Indic Open Model License v1.0 | safetensors float16, 2,4 GB | Pública, sin autenticación |
| bodhan-ai/indic-transcribe-flex (original) | 1.222.553.584 | 27 | Indic Open Model License v1.0 | safetensors float32, 4,9 GB | Requiere inicio de sesión en Hugging Face |
| nvidia/canary-1b-v2 | no disponible en la información | no disponible en la información | CC BY 4.0 | no disponible en la información | Pública |

La comparativa con otras alternativas ASR multilingües (Whisper, MMS, etc.) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Esta copia no está afiliada ni respaldada por Bodhan AI, AI4Bharat ni NVIDIA; para cualquier duda sobre el modelo debe consultarse el repositorio original.
- La conversión a float16 puede introducir una degradación numérica mínima en la precisión de las transcripciones respecto al original en float32; no se han publicado evaluaciones comparativas.
- La licencia exige mantener la atribución exacta "Built with Indic-Transcribe Flex from Bodhan AI / AI4Bharat" y acreditar Canary-1B-v2 de NVIDIA bajo CC BY 4.0 en cualquier redistribución o trabajo derivado.
- El uso del modelo como API o servicio alojado que terceros invoquen requiere aprobación escrita previa de Bodhan AI, con algunas excepciones.
- Un producto construido sobre el modelo que supere 500 millones de usuarios mensuales o 250 millones de dólares de ingresos anuales necesita una licencia separada de Bodhan AI.
- Quedan prohibidos usos dañinos: deepfakes o clones de voz de personas reales sin consentimiento, vigilancia, estafas y desinformación.
- Riesgo de alucinación en la transcripción: como todo modelo ASR, puede generar texto plausible pero incorrecto en audio con ruido, acentos no representados o solapamiento de hablantes.
- La cobertura lingüística se limita a inglés y las lenguas indias listadas; no se documenta soporte de castellano ni de otras lenguas europeas.
- No se dispone de información sobre sesgos demográficos o dialectales específicos del modelo.
- El repositorio incluye código personalizado (custom_code), lo que implica ejecutar código remoto al cargar el modelo con transformers; conviene verificar los SHA256 publicados antes de usarlo en producción.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/Rosasynthesiz/indic-transcribe-flex-fp16
- Modelo original: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Modelo base del encoder: https://huggingface.co/nvidia/canary-1b-v2
- Licencia Indic Open Model License v1.0: https://github.com/Bodhan-AI/bodhan-model-info/blob/main/licenses/indic-open-model-license/v1/Indic_Open_Model_License.md
- Licencia CC BY 4.0 de NVIDIA: https://creativecommons.org/licenses/by/4.0/
- Aplicación Naavil: https://rosasynthesiz.com

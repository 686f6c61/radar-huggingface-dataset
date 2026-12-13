# NeoRoth/oriloq-magpie-marianne-coreml

## Resumen

Magpie Marianne B2 for Oriloq es un modelo de síntesis de voz (text-to-speech) multilingüe derivado de NVIDIA Magpie v2607, adaptado con una voz personalizada denominada Marianne y convertido a Core ML para su ejecución en Apple Silicon. Lo desarrolla NeoRoth como parte del proyecto Oriloq, no se trata de un lanzamiento oficial de NVIDIA. El paquete incluye grafos compilados para inferencia en CPU y Neural Engine, y genera audio mono a 22.050 Hz.

El modelo base, nvidia/magpie_tts_multilingual_357m, cuenta con 357 millones de parámetros y soporta 12 idiomas: árabe, alemán, inglés, español, francés, hindi, italiano, japonés, coreano, portugués, vietnamita y chino. Marianne se ha afinado sobre habla francesa privada, por lo que su rendimiento en el resto de idiomas no ha sido evaluado. El paquete conserva los otros cinco contextos de hablante del modelo original, y el identificador interno de la voz Marianne es `Marion`.

La relevancia de esta ficha es acotada: se publica bajo una licencia propia restrictiva (Oriloq Marianne Model License 1.0), con 0 descargas y 1 like en el momento de la consulta, y sin guía de implementación independiente para Core ML. Su interés principal reside en la conversión a Core ML y en el proceso de fine-tuning de una voz concreta sobre un TTS multilingüe, más que en un uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en NVIDIA Magpie (modelo base magpie_tts_multilingual_357m) con códec de audio NanoCodec; grafos compilados en Core ML |
| Parametros totales | 357M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (grafos Core ML compilados; no se documentan variantes de cuantización) |
| Idiomas soportados | ar, de, en, es, fr, hi, it, ja, ko, pt, vi, zh (12 idiomas; solo fr evaluado para la voz Marianne) |
| Licencia | oriloq-marianne-model-license-1.0 (sujeta a licencias upstream: NVIDIA Open Model License) |
| Formato de pesos | Core ML (grafos compilados); repo de 1,1 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre NVIDIA Magpie v2607, un sistema TTS multilingüe de 357M de parámetros, combinado con el códec neuronal NanoCodec de NVIDIA (nemo-nano-codec-22khz-1.89kbps-21.5fps), que produce audio a 22.050 Hz con una tasa de bits de 1,89 kbps. NeoRoth ha realizado un fine-tuning sobre habla francesa privada para obtener la voz Marianne y posteriormente ha convertido el modelo a Core ML, generando grafos que se ejecutan en CPU y Neural Engine de Apple Silicon (macOS 26 o posterior).

No se distribuyen las grabaciones de entrenamiento ni las recetas de preparación, y no se documenta el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card tampoco detalla innovaciones técnicas adicionales más allá de la conversión a Core ML y la preservación de los cinco contextos de hablante del modelo base.

## Capacidades

- Síntesis de voz multilingüe en 12 idiomas (ar, de, en, es, fr, hi, it, ja, ko, pt, vi, zh), aunque solo el francés ha sido evaluado para la voz Marianne.
- Generación de audio mono a 22.050 Hz mediante el códec NanoCodec.
- Voz personalizada Marianne (identificador interno `Marion`) más cinco contextos de hablante heredados del modelo base.
- Inferencia en CPU y Neural Engine de Apple Silicon mediante Core ML.
- Compatibilidad con el backend Magpie de Oriloq.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura por voz de documentos en francés en aplicaciones de macOS: el modelo genera audio a 22.050 Hz directamente en Neural Engine, adecuado para herramientas de accesibilidad o lectura de textos largos en local.
- Pruebas de integración con el backend Magpie de Oriloq: sirve para validar el pipeline de TTS dentro de las aplicaciones oficiales de Oriloq en Apple Silicon.
- Uso personal con scripts locales: la licencia permite descarga anónima y uso personal autónomo, incluso fuera de Oriloq, con herramientas locales.
- Generación de audio para obras personales, profesionales o comerciales: la licencia permite usar el audio final en trabajos comerciales, siempre que no se ofrezca la síntesis como servicio.
- Evaluación de la conversión Core ML: útil para estudiar cómo se comporta un TTS de 357M parámetros compilado para CPU y Neural Engine en macOS 26 o posterior.
- Prototipado de voces personalizadas: el proceso de fine-tuning de Marianne sobre el modelo base puede servir de referencia para adaptar voces propias, aunque las recetas no se distribuyen.
- No es adecuado para integración en productos de terceros sin permiso escrito previo de NeoRoth, incluidos productos gratuitos o de código abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución en Apple Silicon con macOS 26 o posterior; los grafos usan CPU y Neural Engine.
- Repositorio de 1,1 GB, lo que sugiere un despliegue ligero en equipos de consumo Apple (Mac con chip M1 o superior, presumiblemente).
- No se especifican requisitos de VRAM ni de memoria unificada; al ser Core ML sobre Neural Engine, no aplica el concepto de VRAM de GPU dedicada.
- No hay soporte documentado para GPU NVIDIA, vLLM, llama.cpp, Ollama ni TGI; el formato es exclusivamente Core ML.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magpie Marianne B2 for Oriloq | 357M | 12 (solo fr evaluado) | Core ML | Oriloq Marianne Model License 1.0 | Hugging Face, 0 descargas |
| nvidia/magpie_tts_multilingual_357m | 357M | 12 | no disponible en la informacion | NVIDIA Open Model License | Hugging Face (oficial NVIDIA) |
| nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps | no disponible | no aplica (códec) | no disponible en la informacion | NVIDIA Open Model License (junio 2024) | Hugging Face (oficial NVIDIA) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La voz Marianne solo se ha evaluado en francés; su calidad en los otros 11 idiomas es desconocida.
- La model card advierte de que la calidad puede variar según el texto y la pronunciación.
- No se ofrece guía de implementación independiente ni soporte para Core ML.
- Licencia restrictiva: la integración en otras aplicaciones o servicios, incluidos productos gratuitos o de código abierto, ofertas comerciales de TTS y la redistribución de copias requieren permiso escrito previo de NeoRoth.
- Ofrecer la generación TTS como servicio comercial requiere permiso, incluso si se entrega como archivos de audio.
- No se distribuyen las grabaciones de entrenamiento ni las recetas de preparación, lo que dificulta la reproducibilidad.
- Riesgo de sesgos y alucinaciones no documentado; al ser un modelo TTS, el riesgo principal es de pronunciación incorrecta o artefactos de audio, no de alucinación textual.
- No es un lanzamiento oficial de NVIDIA; los materiales originales y componentes de terceros conservan sus licencias aplicables.
- Sin datos de benchmarks, latencia ni throughput que permitan valorar su rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NeoRoth/oriloq-magpie-marianne-coreml
- Modelo base Magpie: https://huggingface.co/nvidia/magpie_tts_multilingual_357m/tree/19806879b16d3f2ccf28fb112b1bcd16a3c7923e
- Códec NanoCodec: https://huggingface.co/nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps/tree/fc00890b604aa2de298d2641ffc6c5f6caf8c4d7
- Licencia del modelo: LICENSE (en el repositorio)
- Aviso legal: Notice (en el repositorio)
- Procedencia: provenance.json (en el repositorio)
- Licencia NVIDIA Open Model License (24 de octubre de 2025): NVIDIA-Open-Model-License.pdf (en el repositorio)
- Licencia NVIDIA Open Model License (14 de junio de 2024): NVIDIA-Open-Model-License-June-2024.pdf (en el repositorio)

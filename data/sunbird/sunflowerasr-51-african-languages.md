# Sunbird/SunflowerASR-51-african-languages

## Resumen

SunflowerASR-51-african-languages es un modelo de reconocimiento automático del habla (ASR) desarrollado por Sunbird, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino de Whisper large-v3 (1.543 millones de parámetros) orientado a la transcripción de voz en 51 idiomas africanos, además del inglés y el francés. El modelo parte de un punto de control intermedio de la comunidad (`huwenjie333/whisper-v3-ft-af51-0903`) y ha sido entrenado adicionalmente con GRPO (Group Relative Policy Optimization), una técnica de optimización por refuerzo aplicada a la salida de transcripción.

El modelo resuelve un problema recurrente en el ecosistema ASR: la baja cobertura de idiomas africanos en los sistemas comerciales y de código abierto. Al cubrir 51 idiomas de forma simultánea en un único checkpoint de 1,5 mil millones de parámetros, permite desplegar un solo servicio de transcripción para múltiples regiones lingüísticas sin mantener modelos separados por idioma.

Es relevante porque combina una arquitectura estándar y bien soportada (Whisper encoder-decoder, compatible con `transformers`) con un alcance lingüístico poco común. El acceso está restringido (gated) en Hugging Face, por lo que requiere aceptar las condiciones del repositorio antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 1.543.490.560 (~1,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper large-v3, 30 segundos por segmento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/INT8 no publicadas en la información disponible) |
| Idiomas soportados | 51 idiomas africanos + inglés (eng) + francés (fra); lista completa en la sección de enlaces |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3 de OpenAI: un encoder-decoder transformer con atención estándar, diseñado para recibir audio muestreado a 16 kHz y producir transcripciones token a token. El checkpoint base es `openai/whisper-large-v3`, sobre el que se aplicó un primer ajuste fino (`huwenjie333/whisper-v3-ft-af51-0903`) y posteriormente un entrenamiento con GRPO, una variante de optimización por refuerzo que ajusta la política del modelo comparando múltiples transcripciones candidatas.

Los datos de entrenamiento referenciados en las etiquetas del repositorio son `huwenjie333/speech-cer-filtered-0.4-full` y `huwenjie333/speech-cer-filtered-0.4-top200-cer-gap`, conjuntos filtrados por tasa de error de carácter (CER). No se dispone en la información proporcionada del número exacto de tokens de audio, la composición por idioma ni detalles del proceso de RLHF/DPO más allá del uso de GRPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 51 idiomas africanos, inglés y francés.
- Transcripción multilingüe con un único checkpoint, sin necesidad de seleccionar un modelo distinto por idioma.
- Compatible con la librería `transformers` y con el pipeline `automatic-speech-recognition`.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No se documentan capacidades de traducción, diarización de hablantes, detección de idioma explícita, tool calling ni modo de razonamiento.
- No se documentan capacidades de visión, audio en streaming ni procesamiento de audio distinto de la transcripción.

## Casos de uso

- Transcripción de llamadas de atención al cliente en varios países africanos: un único despliegue ASR puede atender conversaciones en swahili, yoruba, hausa, zulú o amhárico sin mantener modelos separados por idioma, lo que simplifica la infraestructura y reduce costes operativos.
- Subtitulado y accesibilidad para medios de comunicación regionales: el modelo puede generar subtítulos en idiomas africanos poco cubiertos por servicios comerciales, integrándose en pipelines de postproducción mediante `transformers`.
- Actas de reuniones y notas de voz en organizaciones multilingües: permite transcribir grabaciones de campo, entrevistas o sesiones de trabajo en las que los participantes alternan entre inglés, francés y lenguas locales.
- Digitalización de archivos de radio y archivos sonoros: sirve para convertir grabaciones históricas o emisiones locales en texto indexable y buscable, facilitando la preservación y el análisis de contenido.
- Investigación lingüística y corpus: los investigadores pueden generar transcripciones a gran escala para estudios de fonética, sociolingüística o construcción de corpus en idiomas con pocos recursos digitales.
- Servicios públicos y salud: transcripción de consultas o llamadas en centros de atención ciudadana donde el idioma predominante no es el inglés ni el francés, siempre que se cumplan los requisitos de privacidad y se valide la precisión por idioma.
- Integración en aplicaciones de voz para desarrolladores: al ser compatible con `transformers` y con endpoints, puede conectarse a un backend que reciba audio y devuelva texto para asistentes, formularios por voz o búsqueda sobre audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas del repositorio mencionan el artículo arXiv 2610.30663, pero no se incluyen métricas concretas (WER/CER por idioma, comparativas con Whisper large-v3 u otros modelos) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 3-4 GB para los pesos de 1,54 mil millones de parámetros, más memoria para activaciones y buffers de audio; en la práctica se recomienda al menos 8 GB de VRAM para un uso cómodo con lotes pequeños.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de producción con alto throughput; RTX 4090 o RTX A6000 para entornos de desarrollo y cargas moderadas.
- Compatibilidad con GPU de consumo: sí, el modelo cabe en GPUs de consumo como RTX 3090, RTX 4090 o incluso tarjetas con 8-12 GB si se usa fp16 y lotes reducidos; en cuantización INT8 o con llama.cpp (si se generan pesos compatibles) podría caber en GPUs de 6-8 GB, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documenta soporte oficial para vLLM, TGI, Ollama o llama.cpp en la información disponible, aunque al ser un modelo Whisper estándar podría adaptarse a servidores de inferencia compatibles con Whisper.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SunflowerASR-51-african-languages | ~1,54 mil millones | Whisper large-v3 (30 s por segmento) | 51 africanos + eng + fra | Apache 2.0 | Gated en Hugging Face |
| openai/whisper-large-v3 | ~1,55 mil millones | 30 s por segmento | ~99 idiomas (cobertura desigual en africanos) | MIT | Abierto |
| huwenjie333/whisper-v3-ft-af51-0903 | ~1,54 mil millones | 30 s por segmento | 51 africanos + eng + fra | no disponible | Abierto (checkpoint base del ajuste) |
| Whisper large-v2 | ~1,55 mil millones | 30 s por segmento | ~99 idiomas | MIT | Abierto |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de métricas de rendimiento para establecer diferencias cuantitativas de precisión entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre datos filtrados por CER, la cobertura y calidad pueden variar de forma notable entre los 51 idiomas.
- Riesgo de alucinación: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en audio con ruido, acentos no representados o idiomas con pocos datos de entrenamiento.
- Limitaciones de contexto e idioma: la ventana de audio estándar de Whisper es de 30 segundos por segmento; audios más largos requieren segmentación previa. La precisión en idiomas con pocos recursos puede ser inferior a la de inglés o francés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar las condiciones de Hugging Face antes de la descarga.
- Caveats para producción: no se publican benchmarks ni cuantizaciones oficiales; se recomienda validar el WER/CER por idioma con datos propios antes de desplegar en producción, y revisar los términos del modelo base Whisper large-v3 (MIT) y del checkpoint intermedio.
- El modelo no incluye detección de idioma explícita ni diarización; para flujos con múltiples hablantes o idiomas mezclados en un mismo audio será necesario añadir componentes externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunbird/SunflowerASR-51-african-languages
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Checkpoint intermedio: https://huggingface.co/huwenjie333/whisper-v3-ft-af51-0903
- Dataset de entrenamiento (full): https://huggingface.co/datasets/huwenjie333/speech-cer-filtered-0.4-full
- Dataset de entrenamiento (top200-cer-gap): https://huggingface.co/datasets/huwenjie333/speech-cer-filtered-0.4-top200-cer-gap
- Artículo arXiv referenciado en las etiquetas: https://arxiv.org/abs/2610.30663

Idiomas soportados (etiquetas del repositorio): eng, ach, afr, aka, amh, bam, bem, ber, cgg, dag, dga, ewe, fra, ful, hau, ibo, kab, kau, kik, kin, kln, koo, kpo, led, lgg, lin, lth, lug, luo, luy, mlg, myx, nbl, nya, nyn, orm, pcm, ruc, rwm, sna, som, sot, swa, teo, tsn, ttj, wol, xho, xog, yor, zul.

# Seyfipolat/med-live-translate-modeller

## Resumen

MED LIVE TRANSLATE models es un repositorio agregado de modelos de reconocimiento automático del habla (ASR) y traducción automática empaquetados para la aplicación de subtitulado en directo MED LIVE TRANSLATE, desarrollada por Seyfipolat (SiberNietzche). No se trata de un modelo entrenado desde cero, sino de una colección de pesos convertidos y cuantizados a formatos de inferencia eficiente (CTranslate2 int8 y ggml de whisper.cpp) a partir de modelos Whisper de OpenAI y de variantes ajustadas para kurdo kurmanji por el autor samil24, más un modelo de traducción NLLB-200 destilado de Meta.

El objetivo del repositorio es ofrecer un conjunto coherente de artefactos listos para desplegar en Windows, macOS, Linux y Android que cubren la transcripción de audio en kurdo kurmanji, turco, inglés y árabe, junto con traducción offline entre esos idiomas. La relevancia actual radica en que el kurmanji es un idioma con escasa cobertura en los sistemas ASR comerciales, y este paquete proporciona versiones cuantizadas de Whisper small y large adaptadas a ese idioma, además de una copia de Whisper large-v3-turbo para ASR general multilingüe.

El repositorio ocupa 5,6 GB y contiene seis artefactos principales: dos modelos Whisper kurmanji en CTranslate2 int8, dos equivalentes en ggml de whisper.cpp con cuantización q5, una copia de Whisper large-v3-turbo int8 y un NLLB-200 destilado de 600M en CTranslate2 int8. Las licencias son heterogéneas: Apache-2.0 para los modelos kurmanji, MIT para el turbo y CC-BY-NC-4.0 para el NLLB, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper ASR); Transformer seq2seq (NLLB-200) |
| Parámetros totales | Whisper small: ~244M; Whisper large: ~1.550M; Whisper large-v3-turbo: ~809M; NLLB-200 distilled: 600M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (Whisper); 512 tokens de texto (NLLB-200) |
| Tipos de cuantización | int8 (CTranslate2), q5_0 y q5_1 (ggml) |
| Idiomas soportados | ku (kurmanji), tr, en, ar, multilingual |
| Licencia | Mixta por modelo: Apache-2.0 (kurmanji), MIT (turbo), CC-BY-NC-4.0 (NLLB-200) |
| Formato de pesos | CTranslate2 (int8) y ggml (whisper.cpp) |

## Arquitectura y entrenamiento

Los modelos ASR derivan de la familia Whisper de OpenAI, un transformer encoder-decoder con atención estándar que procesa ventanas de 30 segundos de audio representadas como espectrogramas mel y genera tokens de texto de forma autorregresiva. Las variantes kurmanji son ajustes finos de samil24 sobre Whisper small y Whisper large-v3, entrenados específicamente para kurdo kurmanji; el repositorio no documenta el volumen de datos ni la composición del dataset de esos ajustes, por lo que esa información se considera no disponible. El proceso aplicado aquí es únicamente de conversión de formato y cuantización: los pesos safetensors originales se transforman a CTranslate2 int8 y a ggml q5_0/q5_1, y los ficheros de tokenizer provienen de openai/whisper-small y openai/whisper-large-v3.

El modelo de traducción es facebook/nllb-200-distilled-600M, un transformer seq2seq multilingüe destilado de NLLB-200, convertido a CTranslate2 int8 con tokenizer tomado de la variante de 1.3B. Whisper large-v3-turbo es una variante de OpenAI con decoder reducido a 4 capas (frente a 32 del large-v3), lo que rebaja el coste de decodificación manteniendo el encoder. No se documenta en la información disponible ningún proceso de RLHF, DPO ni innovaciones de decodificación especulativa; las únicas optimizaciones son las derivadas de la cuantización int8 y del uso de CTranslate2/whisper.cpp como runtimes.

## Capacidades

- Reconocimiento automático del habla en kurdo kurmanji con los modelos Whisper small y large adaptados.
- Reconocimiento multilingüe general (turco, inglés, árabe y otros) con Whisper large-v3-turbo.
- Traducción offline entre los idiomas cubiertos por NLLB-200 distilled 600M.
- Subtitulado en directo con latencia baja gracias a los formatos CTranslate2 int8 y ggml.
- Ejecución en CPU y GPU mediante CTranslate2 y whisper.cpp, incluido Android con los binarios ggml.
- Detección y uso del token de idioma "tr" en los modelos kurmanji, según indica la model card, para transcribir kurmanji.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido, ya que son modelos ASR y de traducción, no LLM conversacionales.

## Casos de uso

- Subtitulado en directo de clases, charlas o reuniones en kurdo kurmanji: el modelo whisper-large-kurmanji-ct2 en int8 permite transcribir audio en streaming con CTranslate2 sobre GPU o CPU, cubriendo un idioma con poca oferta comercial.
- Traducción de subtítulos kurmanji a turco, inglés o árabe: combinando la salida ASR con nllb-600M-ct2 se obtiene un pipeline de traducción completamente offline, útil en contextos con conectividad limitada.
- Aplicaciones móviles Android de accesibilidad: los binarios ggml q5_1 de whisper-small-kurmanji están pensados para ejecutarse en dispositivo sin conexión, reduciendo el consumo de batería y datos.
- Transcripción de reuniones médicas o administrativas en turco e inglés: whisper-turbo-int8 ofrece ASR multilingüe de calidad con un decoder ligero que reduce el coste por minuto de audio.
- Generación de actas y resúmenes a partir de audio: la transcripción ASR sirve como entrada a un LLM posterior para resumir, ya que el repositorio no incluye capacidades de resumen propias.
- Investigación lingüística sobre kurmanji: los pesos ajustados permiten evaluar el rendimiento de Whisper en un idioma de bajos recursos y comparar variantes small frente a large.
- Sistemas de traducción en kioscos o puestos de atención presencial: el pipeline ASR + NLLB cabe en un equipo con GPU consumer y funciona sin conexión, adecuado para entornos con privacidad estricta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: whisper-small-kurmanji-ct2 int8 ronda 250-400 MB en GPU; whisper-large-kurmanji-ct2 int8 en torno a 1,5-2 GB; whisper-turbo-int8 aproximadamente 0,8-1,2 GB; nllb-600M-ct2 int8 alrededor de 0,6-1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el pipeline completo; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan con margen amplio. Para el modelo large en producción se recomienda al menos 8 GB.
- Cabe en GPU consumer: sí, tanto el small como el turbo y el NLLB en tarjetas de 4-6 GB; el large kurmanji en int8 también cabe en 4 GB con holgura.
- Opciones de despliegue: faster-whisper (CTranslate2), whisper.cpp (binarios ggml), y cualquier runtime compatible con CTranslate2; el NLLB se sirve con CTranslate2 o con el servidor de traducción de la app.
- Latencia y throughput: no disponibles de forma oficial; en la práctica, CTranslate2 int8 con compute_type="int8_float16" en GPU ofrece latencia baja para streaming, pero no se publican cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MED LIVE TRANSLATE (whisper-large-kurmanji-ct2) | ~1.550M | 30 s | ku, tr, en, ar | Apache-2.0 | Hugging Face, CTranslate2 |
| openai/whisper-large-v3 | ~1.550M | 30 s | multilingüe (99 idiomas) | MIT | Hugging Face, múltiples runtimes |
| openai/whisper-large-v3-turbo | ~809M | 30 s | multilingüe | MIT | Hugging Face |
| samil24/whisper-large-kurmanji-v1 | ~1.550M | 30 s | ku | Apache-2.0 | Hugging Face (safetensors) |

La ventaja diferencial frente a whisper-large-v3 es la cobertura específica de kurmanji y el empaquetado ya cuantizado para CTranslate2 y whisper.cpp; frente al modelo original de samil24, este repositorio aporta los formatos de inferencia listos para producción y el pipeline de traducción con NLLB.

## Limitaciones y advertencias

- La licencia del NLLB-200 es CC-BY-NC-4.0, lo que prohíbe el uso comercial del componente de traducción sin licencia adicional de Meta.
- Las licencias son mixtas por modelo; es obligatorio revisar el fichero UCUNCU_TARAF_LISANSLARI.md antes de redistribuir o desplegar.
- Los modelos kurmanji se activan con el token de idioma "tr", un detalle no estándar que puede confundir a quien espere "ku".
- Whisper procesa ventanas de 30 segundos; para audio largo es necesario segmentar y gestionar solapamientos, lo que puede introducir errores en los límites.
- Riesgo de alucinación en pasajes con ruido, silencios o audio musical, comportamiento conocido de la familia Whisper.
- El rendimiento en kurmanji depende del ajuste fino de samil24 y no se documentan métricas WER en esta información.
- No hay soporte de tool calling ni razonamiento multi-paso; el repositorio no es un LLM y no debe usarse como tal.
- La fecha de creación del repositorio (2026) y la ausencia de descargas indican un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Seyfipolat/med-live-translate-modeller
- Código de la aplicación: https://github.com/SiberNietzche/MED-LIVE-TRANSLATE
- Licencias de terceros: https://github.com/SiberNietzche/MED-LIVE-TRANSLATE/blob/main/UCUNCU_TARAF_LISANSLARI.md
- Modelo base kurmanji small: https://huggingface.co/samil24/whisper-small-kurmanji-v10
- Modelo base kurmanji large: https://huggingface.co/samil24/whisper-large-kurmanji-v1
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Faster-whisper turbo int8: https://huggingface.co/Zoont/faster-whisper-large-v3-turbo-int8-ct2
- NLLB-200 distilled 600M: https://huggingface.co/facebook/nllb-200-distilled-600M
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/

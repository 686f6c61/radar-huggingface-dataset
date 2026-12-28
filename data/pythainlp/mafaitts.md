# pythainlp/MaFaiTTS

## Resumen

MaFaiTTS (มะไฟ TTS) es un modelo de síntesis de voz (text-to-speech) en tailandés desarrollado por PyThaiNLP, la organización que mantiene las herramientas de procesamiento de lenguaje natural en tailandés más utilizadas de la comunidad. Se trata de un ajuste fino (finetune) del modelo base openbmb/VoxCPM2, una arquitectura de difusión para TTS, entrenado específicamente sobre 29,91 horas de voz tailandesa grabada en estudio. El resultado es un modelo autónomo de TTS en tailandés que opera a 48 kHz y que soporta tanto diseño de voz (voice design) como clonación de voz (voice cloning) de forma nativa, sin traductores intermedios.

La relevancia de MaFaiTTS radica en que cubre un nicho poco atendido: la síntesis de voz en tailandés de alta calidad. La mayoría de los modelos TTS multilingües de código abierto ofrecen cobertura limitada o de baja calidad en tailandés, mientras que MaFaiTTS está entrenado exclusivamente con datos de estudio en ese idioma y expone capacidades de control de voz (género, edad, tono, emociones) mediante descripciones textuales. Con 2.290.004.544 parámetros y una licencia Apache-2.0, es apto para uso comercial y despliegue en producción.

El modelo se distribuye en formato safetensors a través de la librería `voxcpm`, con un tamaño de repositorio de 5,0 GB, y cuenta con un notebook de demostración en Google Colab y un repositorio en GitHub para facilitar su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (diffusion) basada en VoxCPM2; ajuste fino de openbmb/VoxCPM2 |
| Parametros totales | 2.290.004.544 (2,29 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandés (nativo) e inglés; clonación cruzada con japonés. Metadatos del Hub listan 27 idiomas: zh, en, ar, my, da, nl, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 48 kHz |
| Libreria | voxcpm |
| Tamano del repositorio | 5,0 GB |
| Dataset de entrenamiento | pythainlp/MaFaiTTS-v1-dataset (29,91 horas de voz tailandesa de estudio) |
| Modelo base | openbmb/VoxCPM2 |

## Arquitectura y entrenamiento

MaFaiTTS emplea una arquitectura de difusión para TTS heredada de VoxCPM2 (openbmb), sobre la que se ha realizado un ajuste fino con datos específicos de tailandés. El modelo base VoxCPM2 es un sistema TTS de difusión que genera audio directamente a partir de texto y condiciones de voz, y MaFaiTTS lo especializa para el idioma tailandés mediante entrenamiento con 29,91 horas de voz grabada exclusivamente en estudio, lo que garantiza una alta calidad acústica y una distribución de habla controlada.

El proceso de entrenamiento se documenta en el dataset pythainlp/MaFaiTTS-v1-dataset. No se dispone de información detallada sobre el número total de tokens de audio, la composición exacta del dataset (proporción de hablantes, géneros, estilos), ni sobre si se aplicaron técnicas de RLHF o DPO. La inferencia se controla mediante parámetros como `cfg_value` (escala de guiado libre de clasificador, valor recomendado 2.0) e `inference_timesteps` (pasos de difusión, valor recomendado 10), lo que permite ajustar el equilibrio entre calidad y velocidad de generación.

Una innovación destacable es el soporte nativo de "voice design" mediante descripciones textuales en tailandés e inglés (sin traductor intermedio), que permite controlar género, edad, tono, estilo anime, emociones (angry, sad, happy), estilo de presentador de noticias, documental o susurro. Además, soporta clonación de voz zero-shot y cross-lingual a partir de un archivo de referencia (`reference_wav_path`) o de un prompt de audio con transcripción (`prompt_wav_path` + `prompt_text`).

## Capacidades

- Síntesis de voz (text-to-speech) en tailandés nativo a 48 kHz.
- Diseño de voz (voice design) mediante descripciones textuales en tailandés e inglés, con control de género, edad, tono, emociones y estilos (presentador de noticias, documental, susurro, estilo anime).
- Clonación de voz zero-shot a partir de un audio de referencia.
- Clonación de voz cross-lingual (tailandés, inglés y japonés).
- Generación de audio controlada por parámetros de inferencia (`cfg_value`, `inference_timesteps`).
- Soporte de la librería `voxcpm` para carga e inferencia (`VoxCPM.from_pretrained`).
- Metadatos del Hub declaran cobertura de 27 idiomas, aunque la model card solo detalla tailandés, inglés y japonés para clonación.
- No se documenta soporte de tool calling, function calling ni capacidades de agente (es un modelo TTS, no un LLM).
- No se documenta soporte de visión ni audio de entrada más allá de la referencia para clonación.

## Casos de uso

- **Locución de noticias y boletines informativos en tailandés**: el modelo permite generar voces con estilo de presentador de noticias mediante descripciones textuales (por ejemplo, "ผู้ประกาศข่าว"), lo que resulta adecuado para medios digitales que necesitan producir audio informativo de forma automatizada a 48 kHz.
- **Atención al cliente automatizada en tailandés**: con clonación zero-shot, una empresa puede replicar la voz de un locutor autorizado para generar respuestas de voz en sistemas IVR o asistentes telefónicos, manteniendo coherencia de marca.
- **Audiolibros y contenido educativo**: la capacidad de controlar edad, tono y emociones permite generar narraciones con distintas voces para materiales didácticos o libros hablados en tailandés, ajustando el estilo según el público objetivo.
- **Doblaje y localización cross-lingual**: la clonación cross-lingual (tailandés, inglés, japonés) permite doblar contenido audiovisual manteniendo la voz del hablante original, útil para localización de vídeos y podcasts.
- **Accesibilidad y lectura de textos**: integración en aplicaciones de lectura en voz alta para personas con discapacidad visual, aprovechando la salida a 48 kHz y el control de velocidad mediante los parámetros de inferencia.
- **Generación de contenido para redes sociales y publicidad**: creación rápida de locuciones con estilos emocionales (angry, sad, happy) y estilos anime o documental para vídeos cortos y campañas, sin necesidad de estudio de grabación.
- **Prototipado de personajes y videojuegos**: diseño de voces de personajes mediante descripciones textuales, útil en fases de preproducción para validar casting de voz antes de contratar actores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. Con 2,29 mil millones de parámetros en precisión completa (fp32), el peso del modelo ronda los 9,2 GB; en fp16/bf16, aproximadamente 4,6 GB, a lo que hay que sumar el overhead de la arquitectura de difusión y los buffers de audio a 48 kHz. El repositorio ocupa 5,0 GB, lo que sugiere pesos en precisión reducida.
- **GPU recomendadas**: no disponibles en la documentación. Por tamaño, una GPU con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) debería ser suficiente en fp16; para producción con concurrencia, se recomiendan A100, H100 o L40S.
- **Cabe en consumer GPU**: previsiblemente sí en GPUs consumer con 8 GB o más en precisión reducida, aunque no hay confirmación oficial en la model card.
- **Opciones de despliegue**: la librería oficial es `voxcpm` (`VoxCPM.from_pretrained`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. Existe un notebook de Google Colab para pruebas.
- **Latencia y throughput estimados**: no disponibles. La model card recomienda `inference_timesteps=10` y `cfg_value=2.0`, lo que sugiere que la latencia depende del número de pasos de difusión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaFaiTTS (pythainlp) | 2,29 mil millones | No disponible | Tailandés nativo, inglés, japonés (clonación); 27 en metadatos | Apache-2.0 | Hugging Face, GitHub, Colab |
| openbmb/VoxCPM2 (modelo base) | No disponible | No disponible | Multilingüe (metadatos del Hub) | No disponible en la informacion proporcionada | Hugging Face |
| Otros TTS multilingües de código abierto (p. ej. XTTS, Bark) | No disponible en la informacion proporcionada | No disponible | Multilingüe | No disponible en la informacion proporcionada | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas. La comparación más directa es con su modelo base openbmb/VoxCPM2, del que MaFaiTTS es un ajuste fino especializado en tailandés con 29,91 horas de datos de estudio.

## Limitaciones y advertencias

- **Sesgos conocidos**: el entrenamiento se realizó exclusivamente con 29,91 horas de voz tailandesa de estudio, lo que puede introducir sesgos hacia voces y estilos presentes en ese corpus y limitar la diversidad de acentos o dialectos tailandeses.
- **Riesgo de alucinación**: como modelo de difusión para TTS, puede generar artefactos acústicos o pronunciaciones incorrectas en textos fuera de dominio; la model card recomienda pruebas exhaustivas y evaluación de seguridad antes de desplegar en producción.
- **Limitaciones de idioma**: aunque los metadatos listan 27 idiomas, la model card solo detalla tailandés e inglés para diseño de voz y clonación cross-lingual con japonés; el rendimiento en el resto de idiomas no está documentado.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base openbmb/VoxCPM2, no disponible en la información proporcionada.
- **Caveats para producción**: no se documentan requisitos de hardware, latencia ni throughput; la calidad depende de los parámetros `cfg_value` e `inference_timesteps`; la clonación de voz plantea riesgos de uso indebido (suplantación de identidad) que requieren controles adicionales.
- **Dependencia de la librería `voxcpm`**: el despliegue está ligado a esta librería, sin soporte documentado para otros runtimes de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/pythainlp/MaFaiTTS
- GitHub: https://github.com/PyThaiNLP/MaFaiTTS
- Demo Google Colab: https://colab.research.google.com/github/PyThaiNLP/MaFaiTTS/blob/main/MaFaiTTS_v1_Demo-colab.ipynb
- Dataset: https://huggingface.co/datasets/pythainlp/MaFaiTTS-v1-dataset
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

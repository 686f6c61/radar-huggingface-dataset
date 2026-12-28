# pythainlp/MaFaiTTS-v1

## Resumen

MaFaiTTS (มะไฟ TTS) es un modelo de síntesis de voz (text-to-speech) en tailandés e inglés desarrollado por PyThaiNLP, el colectivo de referencia en procesamiento de lenguaje natural en tailandés. Se trata de un ajuste fino (fine-tune) del modelo base openbmb/VoxCPM2, adaptado específicamente para producir voz en tailandés a 48 kHz con calidad de estudio, entrenado sobre 29,91 horas de audio de estudio en tailandés. El modelo combina dos capacidades: diseño de voz (voice design) mediante descripciones textuales y clonación de voz zero-shot, incluyendo clonación cross-lingual.

La relevancia de MaFaiTTS radica en que cubre un hueco importante: la mayoría de sistemas TTS de alta calidad están optimizados para inglés o chino, mientras que el tailandés —un idioma tonal con seis tonos y una fonología compleja— suele quedar relegado a voces sintéticas de baja naturalidad. MaFaiTTS ofrece una alternativa nativa en tailandés con control fino sobre género, edad, tono, emociones y estilos (locutor de noticias, documental, susurro), manteniendo además soporte para inglés y clonación cross-lingual con japonés.

Con aproximadamente 2.290 millones de parámetros y un repositorio de 5,0 GB en formato safetensors, se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones significativas. Su librería de inferencia es `voxcpm`, y el modelo está pensado para despliegue tanto en entornos de investigación como en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para TTS basado en VoxCPM2 (fine-tune de openbmb/VoxCPM2) |
| Parámetros totales | 2.290.004.544 (~2,29 mil millones) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | Tailandés (nativo), inglés; clonación cross-lingual con japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 48 kHz |
| Librería de inferencia | voxcpm |
| Modelo base | openbmb/VoxCPM2 |
| Dataset de entrenamiento | pythainlp/MaFaiTTS-v1-dataset (29,91 horas de habla tailandesa de estudio) |
| Tamaño del repositorio | 5,0 GB |

## Arquitectura y entrenamiento

MaFaiTTS se construye sobre VoxCPM2 de OpenBMB, un modelo de difusión para síntesis de voz. El ajuste fino se ha realizado sobre 29,91 horas de habla tailandesa grabada exclusivamente en estudio, lo que explica la calidad de 48 kHz y la naturalidad de la voz resultante. El modelo hereda la arquitectura de difusión del base, que genera audio a partir de representaciones latentes mediante un proceso iterativo de denoising, con control sobre el número de pasos de inferencia (`inference_timesteps`, típicamente 10) y el parámetro de clasificador libre de guía (`cfg_value`, típicamente 2.0).

La innovación principal del ajuste es la adaptación nativa al tailandés sin traductor intermedio ("zero translator"), es decir, el modelo procesa directamente texto tailandés y descripciones de voz en tailandés. Además, el modelo soporta dos modos de condicionamiento: diseño de voz mediante descripciones textuales entre paréntesis al inicio del texto (por ejemplo, género, edad, tono, emoción, estilo), y clonación de voz mediante un audio de referencia (`reference_wav_path`) o un par audio+texto (`prompt_wav_path` + `prompt_text`). No se han publicado detalles sobre el proceso de entrenamiento (RLHF, DPO, composición exacta del dataset más allá de las horas y el idioma) en la información disponible.

## Capacidades

- Síntesis de voz en tailandés nativo a 48 kHz con calidad de estudio.
- Síntesis de voz en inglés.
- Diseño de voz (voice design) mediante descripciones textuales en tailandés e inglés: control de género, edad, tono, estilo anime, emociones (enfadado, triste, feliz), estilo de locutor de noticias, documental y susurro.
- Clonación de voz zero-shot en tailandés, inglés y japonés mediante audio de referencia.
- Clonación de voz cross-lingual (usar una voz de referencia en un idioma para sintetizar texto en otro).
- Control de la inferencia mediante `cfg_value` (guía) e `inference_timesteps` (pasos de difusión).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se documenta soporte de visión ni audio de entrada más allá de los audios de referencia para clonación.

## Casos de uso

- **Locución de noticias y boletines en tailandés**: el modelo permite generar voces con estilo de locutor de noticias mediante descripciones textuales, adecuado para medios digitales que necesitan producir boletines informativos en tailandés de forma automatizada con calidad de 48 kHz.
- **Audiolibros y narración en tailandés**: con control de edad, tono y estilo documental, el modelo puede narrar textos largos con una voz consistente, y la clonación zero-shot permite reproducir la voz de un narrador concreto a partir de una muestra de referencia.
- **Clonación de voz para accesibilidad**: usuarios que han perdido la voz pueden clonar su propia voz a partir de grabaciones previas y generar mensajes personalizados en tailandés o inglés, gracias a la clonación cross-lingual.
- **Doblaje y localización de contenido**: la clonación cross-lingual con japonés y la capacidad de sintetizar en inglés y tailandés permiten doblar contenido audiovisual manteniendo la identidad vocal del hablante original.
- **Asistentes de voz y atención al cliente en tailandés**: integrado en un pipeline de diálogo, el modelo puede generar respuestas habladas naturales en tailandés con emociones controladas (tono amable, formal, etc.), algo crítico en un idioma tonal donde la entonación afecta al significado.
- **Generación de contenido para videojuegos y animación**: el control de estilo anime, emociones y susurro permite crear voces de personajes diferenciadas sin necesidad de contratar actores de voz para cada personaje.
- **Prototipado rápido de voces para investigación en TTS tailandés**: al ser un modelo abierto Apache-2.0 con demo en Google Colab, sirve como base para experimentos académicos sobre síntesis de voz en tailandés y clonación cross-lingual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 2,29 mil millones de parámetros en precisión completa (fp32), el modelo ocuparía aproximadamente 9,2 GB solo en pesos; en fp16/bf16, unos 4,6 GB; en cuantización de 8 bits, unos 2,3 GB. No se documentan cuantizaciones oficiales, por lo que estas cifras son estimaciones basadas en el número de parámetros.
- **GPU recomendadas**: no se especifican en la documentación. Por tamaño, una GPU con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) debería ser suficiente en fp16; para producción con mayor throughput, A100 o H100.
- **¿Cabe en consumer GPU?**: sí, previsiblemente en GPUs consumer con 8 GB o más en fp16, aunque no hay confirmación oficial.
- **Opciones de despliegue**: la librería oficial es `voxcpm` (Python), con carga mediante `VoxCPM.from_pretrained("pythainlp/MaFaiTTS-v1", load_denoiser=False, optimize=False)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a modelos de difusión de audio).
- **Latencia y throughput**: no disponibles. El parámetro `inference_timesteps` (10 por defecto) controla el coste computacional de la difusión, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Frecuencia de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaFaiTTS-v1 | ~2,29 mil millones | Tailandés, inglés (+ clonación japonés) | 48 kHz | Apache-2.0 | Hugging Face (pythainlp/MaFaiTTS-v1) |
| openbmb/VoxCPM2 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (openbmb/VoxCPM2) |
| Otros TTS tailandeses open source | No disponible | Tailandés | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (TTS tailandés open source). El único modelo directamente comparable es el base openbmb/VoxCPM2, del que no se detallan parámetros ni idiomas en la información disponible.

## Limitaciones y advertencias

- **Idioma**: el modelo está optimizado para tailandés; aunque soporta inglés, no se documenta su calidad en inglés ni en otros idiomas más allá de la clonación cross-lingual con japonés.
- **Riesgo de alucinación en audio**: como todo modelo generativo de TTS, puede producir artefactos, pronunciaciones incorrectas o prosodia inadecuada, especialmente en textos largos o con caracteres poco frecuentes. El autor recomienda pruebas exhaustivas antes de producción.
- **Sesgos**: el entrenamiento se realizó sobre 29,91 horas de habla tailandesa de estudio, lo que puede limitar la diversidad de acentos, dialectos y voces regionales de Tailandia.
- **Clonación de voz**: la capacidad de clonación zero-shot plantea riesgos de uso indebido (suplantación de identidad, deepfakes de audio). El autor recomienda evaluaciones de seguridad adaptadas al caso de uso.
- **Licencia**: Apache-2.0 permite uso comercial, pero el autor recomienda pruebas y evaluación de seguridad antes de despliegues en producción.
- **Documentación técnica limitada**: no se publican detalles sobre arquitectura interna, cuantizaciones, requisitos de hardware ni benchmarks, lo que dificulta la evaluación rigurosa del rendimiento.
- **Dependencia de la librería `voxcpm`**: el modelo requiere esta librería específica, lo que puede limitar la portabilidad a otros frameworks de inferencia.
- **Contexto y longitud de texto**: no se documenta la longitud máxima de texto por inferencia ni el contexto del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/pythainlp/MaFaiTTS-v1
- GitHub: https://github.com/PyThaiNLP/MaFaiTTS
- Demo Google Colab: https://colab.research.google.com/github/PyThaiNLP/MaFaiTTS/blob/main/MaFaiTTS_v1_Demo-colab.ipynb
- Dataset: https://huggingface.co/datasets/pythainlp/MaFaiTTS-v1-dataset
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

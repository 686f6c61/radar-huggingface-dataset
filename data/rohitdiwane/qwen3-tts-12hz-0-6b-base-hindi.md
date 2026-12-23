# rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-hindi

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-hindi es un ajuste fino (fine-tuning) del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-Base de Qwen, especializado en hindi y con capacidad multihablante (364 voces). Lo publica el usuario rohitdiwane en Hugging Face bajo licencia Apache 2.0. El modelo resuelve la generación de voz en hindi a partir de texto, un idioma con menos recursos que el inglés en el ecosistema TTS open source.

El ajuste se realizó mediante LoRA (rango 32, alfa 64) sobre las capas del transformer, entrenando además los embeddings de hablante e idioma, la proyección de texto y la cabeza del códec. Los pesos LoRA ya están fusionados en el repositorio. El modelo base tiene 905.788.672 parámetros totales (aproximadamente 0,9B) y el repositorio ocupa 2,5 GB en formato safetensors.

Es relevante porque ofrece una alternativa ligera y de licencia permisiva para TTS en hindi con selección de hablante, entrenada sobre el corpus IndicVoices-R de AI4Bharat (51,3 horas, 22.189 clips, 364 hablantes). No obstante, el autor indica que no se realizó una evaluación formal y que el checkpoint se eligió por escucha subjetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en transformer (Qwen3-TTS, códec a 12 Hz); no se detalla la arquitectura interna completa |
| Parametros totales | 905.788.672 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-TTS-12Hz-0.6B-Base, un modelo de texto a voz con representación de audio a 12 Hz. El ajuste empleó LoRA con rango 32 y alfa 64 sobre las capas del transformer, y además se entrenaron los embeddings de hablante y de idioma, la proyección de texto y la cabeza del códec. Se añadió una nueva etiqueta de idioma `hindi` inicializada a partir del inglés.

El entrenamiento usó el subconjunto hindi del dataset IndicVoices-R de AI4Bharat (CC BY 4.0): 364 hablantes, 22.189 clips y 51,3 horas de audio. Los clips tienen entre 1 y 15 segundos, se remuestrearon a 24 kHz y llevan transcripciones normalizadas; se excluyeron los hablantes con menos de 20 clips. Se usó una tasa de aprendizaje de 1e-4 para LoRA y 1e-5 para el resto de pesos, batch de 2 con acumulación de gradiente de 8, durante 4 épocas en una GPU NVIDIA A10G.

La pérdida de entrenamiento bajó de 2,970 (época 1) a 2,667 (época 3), mientras que la pérdida de validación subió de 3,044 a 3,160, lo que sugiere sobreajuste a partir de la primera época. El repositorio contiene la época 3, seleccionada por escucha subjetiva, sin evaluación formal.

## Capacidades

- Síntesis de voz en hindi a partir de texto (pipeline text-to-speech).
- Selección de hablante entre 364 voces disponibles mediante el parámetro `speaker`.
- Voces tanto masculinas como femeninas (se muestran ejemplos de ambos géneros en la model card).
- Generación de audio a 24 kHz (según el remuestreo del dataset de entrenamiento).
- Uso mediante la librería `qwen_tts` con `Qwen3TTSModel.generate_custom_voice`.
- Listado programático de hablantes soportados con `get_supported_speakers()`.
- No se documentan capacidades de clonación de voz zero-shot, tool calling, agentes ni multilingüismo más allá del hindi.

## Casos de uso

- Atención al cliente en hindi: el modelo permite generar respuestas habladas con una voz concreta seleccionada entre las 364 disponibles, útil para IVR o asistentes telefónicos en hindi.
- Audiolibros y narración de contenidos: generación de audio a partir de texto en hindi con voces consistentes por hablante, adecuado para convertir artículos o documentos en audio.
- Accesibilidad: lectura en voz alta de interfaces o notificaciones para usuarios hindi, con elección de voz masculina o femenina según preferencia.
- Locuciones para vídeo y formación: producción de narraciones en hindi para material educativo o corporativo sin necesidad de grabación humana.
- Sistemas de megafonía y avisos automatizados: generación de avisos breves en hindi con voces predefinidas para transporte, comercio o administración.
- Prototipado de asistentes de voz: integración en pipelines de desarrollo de asistentes conversacionales en hindi, aprovechando la API de `qwen_tts` y el tamaño reducido del modelo (0,9B parámetros) para pruebas rápidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de entrenamiento y validación por época, sin métricas objetivas como MOS, WER ni comparaciones con otros sistemas TTS.

| Epoca | Train loss | Validation loss |
|---|---|---|
| 1 | 2.970 | 3.044 |
| 2 | 2.829 | 3.073 |
| 3 | 2.667 | 3.160 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 0,9B parámetros en bfloat16, la huella de pesos ronda los 1,8 GB, a lo que hay que sumar el códec y buffers de inferencia.
- GPU recomendadas: el entrenamiento se hizo en NVIDIA A10G; para inferencia se espera que quepa en GPU de consumo con suficiente VRAM, aunque no se documentan requisitos mínimos.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 6-8 GB o más de VRAM, pero no hay confirmación en la información disponible.
- Opciones de despliegue: la model card solo muestra uso con la librería `qwen_tts` en PyTorch (`device_map="cuda:0"`, `dtype=torch.bfloat16`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia estructural, el modelo se basa en Qwen3-TTS-12Hz-0.6B-Base (mismo tamaño, multilingüe, licencia Apache 2.0), pero no se ofrecen métricas que permitan comparar rendimiento con alternativas TTS en hindi.

| Modelo | Parametros | Contexto | Licencia | Idiomas |
|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base-hindi | 905.788.672 | No disponible | Apache 2.0 | Hindi |
| Qwen3-TTS-12Hz-0.6B-Base | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Muchos hablantes tienen pocos clips, por lo que algunas voces pueden parecerse menos a la original.
- La pérdida de validación aumentó tras la época 1, lo que indica sobreajuste; el checkpoint elegido (época 3) se seleccionó por escucha subjetiva.
- No se realizó evaluación formal (sin MOS, WER ni pruebas objetivas).
- El texto largo y el texto mixto hindi-inglés no han sido probados.
- Solo se soporta hindi; no hay capacidades multilingües documentadas.
- Riesgo de alucinación o artefactos de audio no cuantificado; al no haber evaluación formal, la calidad en producción es incierta.
- Licencia Apache 2.0: permite uso comercial, pero el dataset de entrenamiento (IndicVoices-R) es CC BY 4.0, por lo que conviene revisar las obligaciones de atribución.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-hindi
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Dataset IndicVoices-R: https://huggingface.co/datasets/ai4bharat/indicvoices_r
- Muestras de audio: https://huggingface.co/rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-hindi/resolve/main/samples/

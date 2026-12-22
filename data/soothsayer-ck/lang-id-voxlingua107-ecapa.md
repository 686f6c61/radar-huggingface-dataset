# Soothsayer-CK/lang-id-voxlingua107-ecapa

## Resumen

`Soothsayer-CK/lang-id-voxlingua107-ecapa` es una conversión a formato GGUF del modelo de identificación de idioma por voz `speechbrain/lang-id-voxlingua107-ecapa`, desarrollado originalmente por SpeechBrain. El modelo determina cuál de 107 idiomas se está hablando a partir de una señal de audio, resolviendo el problema de enrutamiento lingüístico previo a pipelines de transcripción, traducción o atención al cliente multilingüe.

El modelo original emplea una arquitectura ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network), una red neuronal convolucional con atención por canales diseñada específicamente para tareas de verificación de hablante y clasificación de audio. Cuenta con aproximadamente 21,24 millones de parámetros y se distribuye aquí como un único fichero GGUF de 85,0 MB en precisión F32.

La relevancia de esta ficha radica en que la conversión a GGUF facilita la integración del modelo en el ecosistema de inferencia local (llama.cpp y derivados), algo poco habitual para modelos de clasificación de audio de SpeechBrain, que normalmente se sirven en formato PyTorch. Es una copia de terceros, no oficial, mantenida por el autor Soothsayer-CK para el proyecto Soothsayer Saga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red convolucional con atención por canales y agregación temporal) |
| Parámetros totales | 21.244.679 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de audio, no de texto) |
| Tipos de cuantización | F32 (fichero GGUF `lang-id-voxlingua107-ecapa-F32.gguf`, 85,0 MB) |
| Idiomas soportados | 107 idiomas (identificación, no generación) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tarea (pipeline) | audio-classification |
| Modelo base | speechbrain/lang-id-voxlingua107-ecapa |
| Tamaño del repositorio | 0,1 GB |
| Checksums | Fichero `SHA256SUMS` incluido |

## Arquitectura y entrenamiento

El modelo base es una ECAPA-TDNN, una variante de TDNN que incorpora módulos de atención por canales (SE-Res2Block), agregación multi-capa de características y una capa de pooling estadístico con atención. Esta arquitectura fue diseñada para tareas de verificación de hablante y se ha reutilizado con éxito para identificación de idioma, ya que captura patrones espectrales y temporales robustos a variaciones de locutor.

El entrenamiento original procede del corpus VoxLingua107, un conjunto de datos de audio multilingüe con 107 clases de idioma. No se dispone en la información proporcionada de detalles sobre el número exacto de horas de audio, la composición del dataset ni si se aplicaron técnicas de ajuste fino con datos adicionales. La conversión a GGUF realizada por Soothsayer-CK no modifica los pesos del modelo original: el fichero GGUF es el de "handy-computer", sin cambios, según indica la model card.

## Capacidades

- Identificación del idioma hablado entre 107 clases a partir de un fragmento de audio.
- Clasificación de audio de entrada única (pipeline `audio-classification`).
- Salida de etiqueta de idioma (y presumiblemente puntuaciones por clase, aunque no se detalla en la información disponible).
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No soporta tool calling, function calling ni agentes.
- No dispone de modo de razonamiento ni capacidades multimodales más allá del audio.
- Capacidad multilingüe limitada a la clasificación de 107 idiomas; no traduce ni transcribe.

## Casos de uso

- Enrutamiento previo a transcripción: antes de enviar un audio a un modelo ASR (por ejemplo, Whisper), el sistema consulta este clasificador para seleccionar el modelo o configuración de idioma adecuados, reduciendo errores de transcripción en entornos multilingües.
- Atención al cliente multilingüe: al recibir una llamada o mensaje de voz, el modelo identifica el idioma del usuario en milisegundos y deriva la conversación al agente o flujo automatizado correspondiente.
- Moderación de contenido en plataformas de audio: detectar automáticamente el idioma de clips subidos por usuarios para aplicar políticas de contenido específicas por región o idioma.
- Indexación y búsqueda de archivos de audio: etiquetar automáticamente grabaciones, pódcasts o archivos de archivo con su idioma para facilitar búsquedas y filtrado.
- Preprocesamiento en pipelines de traducción automática: determinar el idioma de origen de un audio antes de invocar un sistema de traducción de voz a texto o de texto a texto.
- Análisis de grabaciones de call center: clasificar llamadas por idioma para generar estadísticas de demanda lingüística y asignar recursos humanos.
- Integración en aplicaciones locales con llama.cpp: al estar en formato GGUF, puede embeberse en aplicaciones de escritorio o edge que ya usan el ecosistema GGUF para otros modelos, evitando dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, exactitud por idioma ni comparaciones con otros clasificadores de idioma.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F32 (el fichero GGUF ocupa 85,0 MB y el modelo tiene 21,24 M de parámetros).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; también puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) y en dispositivos edge con recursos limitados.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF; el modelo original puede servirse con SpeechBrain (PyTorch). No se dispone de información sobre soporte en vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soothsayer-CK/lang-id-voxlingua107-ecapa (esta ficha) | 21,24 M | 107 | GGUF | Apache-2.0 | Hugging Face |
| speechbrain/lang-id-voxlingua107-ecapa | 21,24 M | 107 | PyTorch (SpeechBrain) | Apache-2.0 | Hugging Face |
| speechbrain/lang-id-voxlingua107-xvector | no disponible en la información | 107 | PyTorch (SpeechBrain) | Apache-2.0 | Hugging Face |

La diferencia principal entre esta ficha y el modelo base es el formato: GGUF frente a PyTorch. El modelo xvector de SpeechBrain es la alternativa más ligera de la misma familia, pero no se dispone de sus parámetros exactos en la información proporcionada.

## Limitaciones y advertencias

- Es una copia de terceros no oficial: SpeechBrain no avala esta conversión, según indica la propia model card.
- El modelo solo clasifica idioma; no transcribe, traduce ni genera texto.
- No se han publicado métricas de precisión ni evaluación por idioma en la información disponible, por lo que el rendimiento real en cada una de las 107 clases es desconocido.
- Riesgo de confusión entre idiomas cercanos (por ejemplo, variedades del español, portugués y gallego) no cuantificado en la documentación disponible.
- El modelo está pensado para fragmentos de audio; el rendimiento en audios muy cortos o con ruido de fondo no está documentado.
- Aunque la licencia es Apache-2.0 (permite uso comercial), la ausencia de benchmarks y de documentación sobre sesgos hace recomendable validar el modelo en el dominio concreto antes de producción.
- La model card no detalla la composición del dataset de entrenamiento ni posibles sesgos de representación por idioma.
- El repositorio tiene muy pocas descargas (31) y ningún "like", lo que sugiere poca validación comunitaria de esta conversión concreta.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Soothsayer-CK/lang-id-voxlingua107-ecapa
- Modelo base en Hugging Face: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Repositorio de SpeechBrain: https://github.com/speechbrain/speechbrain
- Corpus VoxLingua107: no se proporciona enlace en la información disponible.

# snkii/Sori-1B-MCQ

## Resumen

Sori-1B-MCQ es un modelo de decisión multimodal de audio desarrollado por el usuario snkii. No es un modelo generativo al uso: su función es la extracción de características y la clasificación mediante elección múltiple (multiple-choice), devolviendo probabilidades calibradas sobre un conjunto de opciones dado. Está construido a partir de una fusión de dos modelos base: el encoder LiquidAI/LFM2.5-Encoder-350M y el modelo de audio nvidia/audio-flamingo-next-hf, lo que da lugar a un total de 1.051.659.137 parámetros.

El modelo se distribuye bajo la licencia propietaria "sori-academic-license", con acceso restringido (gated) que exige aceptar condiciones en Hugging Face. Está etiquetado con el pipeline audio-text-to-text y soporta únicamente el idioma inglés. Su enfoque en probabilidades calibradas y tareas de elección múltiple lo orienta a evaluación automatizada, clasificación de respuestas y sistemas de decisión sobre contenido de audio.

La relevancia de este modelo radica en su especialización: frente a los modelos de audio generativos, Sori-1B-MCQ ofrece una interfaz de decisión determinista y calibrada, útil para pipelines de evaluación, moderación o selección de respuestas donde se necesita una puntuación fiable por opción en lugar de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de encoder de audio (LFM2.5-Encoder-350M) y modelo de audio (audio-flamingo-next-hf); no se detalla la arquitectura interna exacta |
| Parametros totales | 1.051.659.137 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | sori-academic-license (otra, propietaria; acceso restringido) |
| Formato de pesos | safetensors |
| Pipeline | audio-text-to-text |
| Tarea | feature-extraction, audio-question-answering, multiple-choice |
| Modelos base | LiquidAI/LFM2.5-Encoder-350M, nvidia/audio-flamingo-next-hf |
| Tamano del repositorio | 2.9 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo se construye mediante la combinación de un encoder de audio (LiquidAI/LFM2.5-Encoder-350M) y un modelo de audio de NVIDIA (audio-flamingo-next-hf). La información disponible no detalla el mecanismo exacto de fusión ni la arquitectura resultante, más allá de la etiqueta "merge" en los modelos base y la presencia de código personalizado (custom_code) en la librería transformers. El resultado es un modelo de aproximadamente 1.050 millones de parámetros orientado a la extracción de características de audio y a la clasificación por elección múltiple.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La etiqueta "calibrated-probabilities" sugiere que el entrenamiento o el post-procesado incluye un mecanismo de calibración de las puntuaciones de salida, aunque no se detalla su implementación.

## Capacidades

- Comprensión de audio: procesa entradas de audio junto con texto para tareas de audio-question-answering.
- Clasificación por elección múltiple: devuelve probabilidades calibradas sobre un conjunto de opciones, adecuado para sistemas de decisión.
- Extracción de características: puede utilizarse como extractor de representaciones de audio y texto.
- Audio-text-to-text: genera salidas textuales a partir de audio y texto de entrada.
- Probabilidades calibradas: las puntuaciones de salida están calibradas, lo que facilita su uso en umbrales y decisiones automatizadas.
- Soporte multilingüe: limitado al inglés.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio generativo: no disponible.

## Casos de uso

- Evaluación automatizada de respuestas: el modelo puede puntuar opciones de respuesta sobre contenido de audio, usando sus probabilidades calibradas para seleccionar la opción más probable en benchmarks de comprensión auditiva.
- Moderación de contenido audio: clasificar clips o transcripciones en categorías predefinidas (por ejemplo, apto/no apto) aprovechando la interfaz de elección múltiple y las probabilidades calibradas.
- Sistemas de decisión en atención al cliente: seleccionar entre respuestas candidatas a partir de una consulta de audio, usando la puntuación calibrada para elegir la opción más fiable.
- Anotación asistida de datasets de audio: extraer características y generar etiquetas de elección múltiple para pre-anotar grandes corpus de audio en inglés.
- Enrutamiento de consultas de voz: clasificar una consulta de audio en una de varias categorías (soporte técnico, ventas, incidencias) mediante la salida de probabilidades.
- Investigación en evaluación de modelos de audio: utilizar el modelo como juez o clasificador calibrado en experimentos de comparación de sistemas de comprensión auditiva.
- Filtrado de calidad en pipelines de ASR: decidir entre hipótesis alternativas de transcripción puntuando cada una con el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.051 millones de parámetros, en precisión completa (fp32) se requieren aproximadamente 4,2 GB; en fp16/bf16, unos 2,1 GB; en cuantización de 8 bits, alrededor de 1,1 GB; en 4 bits, unos 0,6 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores en fp16, y en GPUs de datacenter (A100, H100) para despliegues de mayor throughput.
- GPU de consumo: sí, previsiblemente en modelos con 8 GB de VRAM o más en fp16.
- Opciones de despliegue: transformers (librería indicada, con custom_code); no se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| Sori-1B-MCQ | 1.051.659.137 | no disponible | audio-text-to-text, MCQ | sori-academic-license | restringido (gated) |
| LiquidAI/LFM2.5-Encoder-350M | 350M (encoder) | no disponible | encoder de audio | no disponible | no disponible |
| nvidia/audio-flamingo-next-hf | no disponible | no disponible | audio-text-to-text | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés, lo que limita su uso en entornos en castellano u otros idiomas.
- Licencia: "sori-academic-license" es una licencia propietaria y restrictiva; es necesario revisar sus términos antes de cualquier uso comercial.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede dificultar la reproducibilidad y la integración automatizada.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse presumiblemente con datos en inglés puede heredar sesgos culturales y lingüísticos de esos corpus.
- Alucinación: al ser un modelo de clasificación y extracción de características, el riesgo de alucinación es menor que en modelos generativos, pero no se documenta su comportamiento fuera de distribución.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide planificar su uso con audios largos o conversaciones multi-turno extensas.
- Documentación escasa: no hay información sobre datos de entrenamiento, calibración ni evaluación, lo que dificulta valorar su fiabilidad en producción.
- Sin soporte confirmado de tool calling ni agentes: no apto para pipelines agénticos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/snkii/Sori-1B-MCQ
- Modelo base LiquidAI/LFM2.5-Encoder-350M: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M
- Modelo base nvidia/audio-flamingo-next-hf: https://huggingface.co/nvidia/audio-flamingo-next-hf

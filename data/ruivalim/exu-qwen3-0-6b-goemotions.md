# Ruivalim/exu-qwen3-0.6b-goemotions

## Resumen

exu-qwen3-0.6b-goemotions es un modelo experimental de clasificación de emociones publicado por Ruivalim dentro del ecosistema de su toolkit Exu. Se construye sobre el cuerpo de Qwen/Qwen3-0.6B (596 millones de parámetros) al que se le sustituye la cabeza de lenguaje por una cabeza de decisión mínima: una capa LayerNorm de 1024 dimensiones seguida de una proyección lineal a un escalar. El modelo no genera texto en ningún momento; para cada comentario construye 28 secuencias cortas (una por cada etiqueta de GoEmotions), puntúa cada una en el estado oculto del último token y aplica un softmax sobre las 28 puntuaciones para obtener una distribución de probabilidad calibrada.

El interés del checkpoint es metodológico antes que práctico: sirve como ejemplo reproducible de la ruta de decoder del toolkit Exu y demuestra que un cuerpo de 0,6B con una cabeza de una sola dimensión puede competir con clasificadores BERT-base y ModernBERT-base en una tarea de etiquetado multi-etiqueta con objetivos blandos. El autor lo publica explícitamente como sonda de investigación, no como producto, y advierte de que los pesos están en un formato propio que el paquete `exu-base` todavía no carga.

La relevancia actual radica en su enfoque de decisión calibrada: en lugar de entrenar un clasificador discriminativo clásico, reutiliza un modelo de lenguaje como extractor de representaciones y entrena con una regla de puntuación propia (log score más 0,75 veces spherical score), midiendo NLL, Brier y ECE en lugar de solo accuracy. El resultado es un modelo pequeño (2,4 GB de repo), entrenado en aproximadamente 61 minutos sobre una única RTX 5090 y con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (cuerpo Qwen3-0.6B) con cabeza de decisión LayerNorm(1024) + Linear(1024, 1); sin cabeza de lenguaje |
| Parámetros totales | 596.052.993 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (secuencias truncadas durante el entrenamiento; 5 de 58.007 preguntas fueron cortadas) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente float32/bfloat16; el autor no documenta cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato de sonda de investigación con runtime propio, no convertible directamente al formato de checkpoint de `exu-base`) |

## Arquitectura y entrenamiento

El modelo parte del cuerpo de Qwen3-0.6B, un transformer decoder de 596 millones de parámetros, y elimina por completo la cabeza de lenguaje. En su lugar se entrena una cabeza de decisión compuesta por `LayerNorm(1024)` seguida de `Linear(1024, 1)`, que produce una puntuación escalar por cada secuencia candidata. Para clasificar un comentario se generan 28 secuencias, una por emoción, con la plantilla `State: {"text":"<comment>"}` / `type: choice` / `Question: Which emotion does this comment express?` / `Candidate: <emotion>` / `Decision:<|im_end|>`. Cada secuencia se puntúa en el estado oculto del token final y el softmax sobre las 28 puntuaciones constituye la distribución de salida. El modelo nunca genera tokens.

El entrenamiento consistió en una sola época sobre los 46.370 comentarios de entrenamiento de GoEmotions, semilla 17, con AdamW (learning rate 1e-5 en el cuerpo y 1e-4 en la cabeza), batch 8 con acumulación de gradiente 2, pesos en float32 bajo autocast bfloat16, gradient checkpointing y secuencias limitadas a 128 tokens. La función de pérdida es un reward compuesto de Exu: log score más 0,75 veces spherical score, ambos objetivos estrictamente propios (proper scoring rules). Una temperatura de calibración se ajustó sobre un split reservado y se almacena en `config.json`. El entrenamiento completo llevó unos 61 minutos en una RTX 5090. Una segunda época empeoró el NLL de test (1,8704 frente a 1,8435), por lo que se publica el checkpoint de una época.

## Capacidades

- Clasificación de emociones en comentarios de Reddit: distribución de probabilidad sobre las 28 etiquetas de GoEmotions (admiración, diversión, enfado, gratitud, alegría, etc.).
- Salida calibrada: probabilidades con temperatura ajustada, evaluables mediante NLL, Brier score y ECE.
- Manejo de objetivos blandos: entrenado contra la proporción de anotadores por etiqueta, no contra una etiqueta mayoritaria dura.
- Puntuación por candidato: el diseño permite, en teoría, formular preguntas con listas de opciones distintas en tiempo de petición; el checkpoint publicado solo ha visto una instrucción y una lista de opciones.
- No genera texto, no soporta tool calling, no soporta agentes, no tiene modo thinking, visión ni audio.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Análisis de sentimiento fino en foros y comunidades: el modelo devuelve una distribución sobre 28 emociones en lugar de una polaridad binaria, lo que permite medir matices como gratitud frente a alegría en comentarios de soporte.
- Moderación asistida (no automática): como señal auxiliar para priorizar comentarios con alta probabilidad de enfado o desprecio, siempre con revisión humana y sin usar el modelo como herramienta clínica o de moderación autónoma.
- Investigación en calibración: sirve como baseline reproducible para comparar reglas de puntuación propias (log score, spherical score) frente a entropía cruzada clásica en tareas de clasificación con etiquetas blandas.
- Evaluación de representaciones de modelos pequeños: permite medir cuánta información emocional conserva un cuerpo Qwen3-0.6B sin cabeza de lenguaje, útil para estudiar destilación y reutilización de backbones.
- Análisis de encuestas o feedback abierto: procesar respuestas de texto libre y agregar distribuciones de emoción por segmento de usuarios, con la ventaja de que las probabilidades calibradas permiten estimar incertidumbre.
- Docencia y prototipado de toolkits: ejemplo completo y ligero (3 GB de VRAM, runtime de un solo script) para entender el flujo de decisión de Exu antes de entrenar modelos propios con `exu-train --backbone decoder`.

## Benchmarks y rendimiento

Resultados sobre el split de test de GoEmotions (5.884 comentarios, objetivos blandos), calibrados con una temperatura ajustada en un split reservado. Fuente: BENCHMARKS.md del repositorio exu-base, sección 10.

| Modelo | NLL | Brier | Accuracy | ECE |
|---|---|---|---|---|
| este modelo (semilla 17, una época) | 1,8435 | 0,2142 | 0,5648 | 0,135 |
| misma receta, tres semillas | 1,8417 ± 0,0019 | 0,2134 ± 0,0011 | 0,5587 ± 0,0092 | 0,116 ± 0,017 |
| answerdotai/ModernBERT-base con lectura marker de Exu, tres épocas, tres semillas | 1,8549 ± 0,0119 | 0,2174 | 0,5542 | 0,102 |
| google-bert/bert-base-uncased, misma configuración | 1,8676 ± 0,0076 | 0,2195 | 0,5514 | 0,110 |
| prior de frecuencia de etiquetas (sin modelo) | 2,8267 | no disponible | 0,2927 | no disponible |

El autor señala que NLL y Brier son las métricas estrictamente propias y las que deben compararse; la accuracy se mide contra la etiqueta mayoritaria de cada comentario y, con objetivos blandos, un pronóstico perfectamente honesto presenta ECE distinto de cero.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB libres según el autor (cuerpo de 0,6B más las 28 secuencias de hasta 128 tokens).
- GPU recomendadas: cualquier GPU con 3 GB o más de VRAM; el autor entrenó en una RTX 5090 y el runtime funciona en CPU de forma lenta.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con al menos 3 GB libres.
- Opciones de despliegue: el repositorio incluye `exu_probe_infer.py`, que constituye el runtime completo (construye las 28 secuencias, ejecuta el cuerpo, aplica la cabeza y la temperatura de `config.json`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el coste por petición implica 28 pasadas cortas por el cuerpo de 0,6B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NLL (GoEmotions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exu-qwen3-0.6b-goemotions | 596 M | 128 tokens | 1,8435 | Apache-2.0 | Hugging Face, runtime propio |
| ModernBERT-base con lectura marker de Exu | no disponible | no disponible | 1,8549 ± 0,0119 | no disponible | referencia en BENCHMARKS.md |
| bert-base-uncased con lectura marker de Exu | 110 M (BERT-base) | 512 tokens | 1,8676 ± 0,0076 | Apache-2.0 (modelo base) | Hugging Face |
| prior de frecuencia de etiquetas | 0 | no aplica | 2,8267 | no aplica | no aplica |

La comparación relevante es frente a clasificadores encoder clásicos: el modelo de Exu obtiene mejor NLL y Brier que ModernBERT-base y BERT-base bajo la misma lectura, aunque con mayor ECE en la ejecución de una sola semilla.

## Limitaciones y advertencias

- Formato de pesos: están en el formato de una sonda de investigación con runtime propio; el paquete `exu-base` no carga este fichero y el modelo no se ha convertido a su formato de checkpoint.
- Una sola pregunta: el modelo se entrenó con exactamente una instrucción y una lista de 28 opciones; no hay medición de su comportamiento con otra pregunta u otras opciones.
- No es una herramienta de moderación ni clínica: GoEmotions son comentarios de Reddit etiquetados por anotadores humanos, con sus sesgos y su lenguaje característico.
- Una época y una semilla: las tres semillas de la receta coinciden dentro de 0,004 de NLL, pero no se ajustó ni comprobó nada más allá.
- Idioma: solo inglés; no se documenta soporte para castellano ni otros idiomas.
- Contexto limitado a 128 tokens durante el entrenamiento; comentarios más largos se truncan.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto), pero las distribuciones pueden ser sobreconfiadas o sesgadas según el dominio de entrada.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja explícitamente usar el checkpoint como producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ruivalim/exu-qwen3-0.6b-goemotions
- Repositorio del toolkit Exu: https://github.com/ruivalim/exu-base
- Benchmarks del toolkit (sección 10): https://github.com/ruivalim/exu-base/blob/main/BENCHMARKS.md
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions

# rtz-ai/whisper-levantine-lora-recipe

## Resumen

`rtz-ai/whisper-levantine-lora-recipe` es una receta de adaptación (no un modelo con pesos publicados) para especializar Whisper en el reconocimiento de voz de un único hablante de árabe levantino. El repositorio lo publica RTZ AI y contiene la configuración de entrenamiento, las mediciones y los resultados, pero no los pesos adaptados ni el audio, porque se trata de grabaciones privadas de una persona. El objetivo es documentar cómo un ajuste LoRA de bajo coste sobre un Whisper ya adaptado al árabe dialectal reduce drásticamente la tasa de error de palabra (WER) en un dominio muy concreto: voz de micrófono de un solo locutor.

La relevancia técnica está en dos hallazgos concretos. Primero, Whisper requiere una relación `lora_alpha / r ≈ 0.2` (r=32, alpha=6) en lugar del valor habitual de 2.0 usado en modelos de lenguaje; con el ajuste convencional todos los experimentos colapsaron en salidas vacías o decodificadores repetitivos. Segundo, el colapso del decodificador se manifiesta en épocas y no en pasos, y no se detecta solo con WER: hay que vigilar la longitud de salida y el tiempo de decodificación.

El resultado medido es una reducción de 186 a 56 errores sobre un conjunto de test retenido de 607 palabras (WER del 30,6% al 9,2% en el asistente en producción), partiendo de un modelo base de la familia Whisper large-v3 con adaptación dialectal previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder) con adaptador LoRA |
| Parámetros totales | no disponible (hereda los de whisper-large-v3) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper large-v3, 30 s por segmento) |
| Tipos de cuantización | no disponible (entrenamiento en fp32, autocast bf16) |
| Idiomas soportados | árabe (ar), con foco en dialecto levantino |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (los pesos adaptados no se publican; solo la receta) |

## Arquitectura y entrenamiento

La base es `oddadmix/whisper-large-v3-arabic-dialectal-v2`, un Whisper large-v3 ya adaptado al árabe dialectal, cargado en fp32 con `attn_implementation="sdpa"`. Sobre él se aplica un adaptador LoRA con r=32, `lora_alpha=6` (relación alpha/r ≈ 0,2), dropout 0,05 y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1` y `fc2`. El entrenamiento usa learning rate 1e-4, warmup del 10% de los pasos, batch 2 con acumulación de gradiente 4, autocast bf16 y gradient checkpointing.

Los datos son 65,1 minutos de audio de un único hablante (649 clips únicos de micrófono, con el canal de micrófono duplicado hasta 1.037 muestras) más muestras de repetición (rehearsal) de datos dialectales generales para evitar el olvido catastrófico. La longitud se limita a 2,8 épocas y el mejor checkpoint (378, ~2,8 épocas) se fusiona en el modelo base. La innovación clave documentada es que Whisper no tolera la relación alpha/r típica de los LLM: con alpha = 2×r todos los experimentos colapsaron, y el colapso se detecta contando épocas y monitorizando la longitud de salida y el tiempo de decodificación (32 s → 147 s → 181 s durante el colapso), no solo el WER, ya que la pérdida de validación seguía bajando después de alcanzar el mejor WER.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe levantino para un hablante concreto.
- Transcripción de audio de micrófono con normalización de variantes ortográficas dialectales (اللي/يلي, هاد/هادا) y eliminación de puntuación árabe (؟ ، ؛) en la evaluación.
- Adaptación de locutor (speaker adaptation) mediante LoRA sobre un modelo dialectal preexistente.
- No incluye: generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking.
- Capacidad multilingüe limitada al árabe (etiqueta `ar`); no se documentan otros idiomas.
- La receta es reutilizable para otros hablantes, pero el resultado no se transfiere entre locutores.

## Casos de uso

- Asistente de voz personal para un usuario concreto: el modelo adaptado se sirve con vLLM y logra un WER del 9,2% en el asistente en vivo, adecuado para dictado y comandos de un solo hablante.
- Transcripción de notas de voz propias: con 65 minutos de audio del usuario se obtiene una mejora de 30,6% a 9,4% de WER en test retenido, útil para diarios, reuniones grabadas o apuntes personales.
- Sustitución de un ASR genérico en un pipeline de subtitulado para un locutor recurrente (podcast, creador de contenido) donde el vocabulario y el acento son estables.
- Prototipado de adaptación de locutor en investigación: la receta documenta hiperparámetros, curvas de colapso y rendimientos decrecientes (10 min → 16 errores; 25,4 min → 12; 35,1 min → 11) para reproducir el experimento con otro hablante.
- Evaluación de estrategias LoRA en modelos encoder-decoder de audio: el hallazgo alpha/r ≈ 0,2 frente a 2,0 es directamente aplicable a otros ajustes de Whisper.
- Despliegue en servidor propio con vLLM para entornos donde el audio no puede salir de la infraestructura (el autor entrenó y sirvió en su propio servidor GPU).

## Benchmarks y rendimiento

Conjunto de test retenido: 607 palabras de árabe levantino, nunca usadas en entrenamiento ni en selección de checkpoint.

| Sistema | Errores / 607 | WER |
|---|---|---|
| Qwen3-ASR-1.7B (modelo genérico sustituido) | 186 | 30,6% |
| Esta adaptación (fusionada, servida con vLLM) | 57 | 9,4% |
| El mismo modelo en el asistente de voz en vivo | 56 | 9,2% |

Comparaciones sobre la misma base:

| Conjunto | Modelo base | Tras LoRA |
|---|---|---|
| 212 palabras (usado para elegir checkpoint, optimista) | 65 errores (30,7%) | 12 errores (5,7%) |
| 607 palabras retenidas, variante turbo | 180 errores (29,7%) | 70 errores (11,5%) |

Rendimientos decrecientes con audio de micrófono (mismo conjunto de evaluación):

| Audio de micrófono | Mejores errores |
|---|---|
| 10 min | 16 |
| 25,4 min | 12 |
| 35,1 min | 11 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al derivar de Whisper large-v3 (~1,55 mil millones de parámetros) se sitúa en el rango de 6-10 GB en fp16, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; el autor solo indica que entrenó y sirvió en su propio servidor GPU.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; por tamaño de la base es plausible en GPUs de consumo con VRAM suficiente, pero no se documenta.
- Opciones de despliegue: vLLM (usado por el autor para servir el modelo fusionado); otras opciones no mencionadas.
- Latencia y throughput: no disponible; se documenta el tiempo de decodificación en el conjunto de evaluación durante el colapso (32 s → 147 s → 181 s), no la latencia en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER en el test de 607 palabras | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta adaptación (Whisper large-v3 + LoRA) | base large-v3 | no disponible | 9,2-9,4% | Apache-2.0 (receta) | Solo receta, sin pesos |
| Qwen3-ASR-1.7B | 1,7B | no disponible | 30,6% | no disponible | Modelo público |
| whisper-large-v3-arabic-dialectal-v2 (base) | large-v3 | no disponible | 30,7% (en el set de 212 palabras) | Apache-2.0 | Público |
| whisper-large-v3-turbo-arabic-dialectal-v2 | turbo | no disponible | 29,7% (en el set de 607) | no disponible | Público |

## Limitaciones y advertencias

- Un solo hablante en una sola sala: demuestra que pocos datos específicos bastan para una tarea, pero no dice nada sobre otros hablantes levantinos.
- Solo audio de micrófono: en llamadas telefónicas de banda estrecha el mismo modelo alcanzó un 73% de WER sobre 1.539 palabras; las llamadas requieren su propio modelo.
- De los 57 errores restantes, unos 15 cambian el significado; el resto son una letra, un espacio o una terminación.
- Los pesos adaptados y el audio no se publican por privacidad, por lo que no se puede usar el modelo directamente, solo reproducir la receta.
- Riesgo de colapso del decodificador si se usa la relación alpha/r habitual (2,0): produce salidas vacías o repetitivas y el WER por sí solo no lo detecta.
- Sesgos conocidos: no documentados; al ser un modelo de un solo locutor, cualquier uso fuera de ese perfil no está validado.
- Licencia Apache-2.0 para la receta; el uso comercial de los pesos derivados depende de la licencia del modelo base y de los datos del hablante, no verificada aquí.

## Enlaces

- Hugging Face: https://huggingface.co/rtz-ai/whisper-levantine-lora-recipe
- Artículo con la historia completa: https://ridahelwani.com/writing/levantine-speech-model-186-to-56/
- Modelo base: https://huggingface.co/oddadmix/whisper-large-v3-arabic-dialectal-v2
- Publicado por RTZ AI: https://rtz.ai

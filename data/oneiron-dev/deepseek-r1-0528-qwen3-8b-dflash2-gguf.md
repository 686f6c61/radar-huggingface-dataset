# oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF

## Resumen

DFlash2 es un modelo borrador (draft model) para decodificación especulativa, desarrollado por oneiron-dev, que acelera la inferencia de DeepSeek-R1-0528-Qwen3-8B en llama.cpp. Se distribuye en formato GGUF y funciona como un modelo auxiliar de 1.572.324.608 parámetros que propone hasta 15 tokens candidatos por paso; el modelo objetivo los verifica en una sola pasada y conserva el prefijo coincidente.

El resultado publicado por el autor es un incremento de velocidad de 1,77x en un benchmark ponderado con 80 prompts de MT-Bench en una RTX 4090 con un solo usuario y decodificación greedy: 156,25 tokens/s sin borrador frente a 276,98 tokens/s con DFlash2. El modelo fue entrenado sobre las propias respuestas de DeepSeek, incluyendo su razonamiento, y requiere unos 1,6 GB adicionales de VRAM sobre el modelo objetivo.

Su relevancia radica en que permite reducir la latencia de un modelo de razonamiento de 8B en hardware de consumo sin cambiar el modelo principal, a costa de un pequeño consumo extra de memoria y de la posibilidad de alterar empates cercanos entre tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (draft-dflash2), ejecutado junto a DeepSeek-R1-0528-Qwen3-8B en llama.cpp |
| Parametros totales | 1.572.324.608 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa `-c 4096`) |
| Tipos de cuantizacion | Q4_0 (archivo `deepseek-r1-0528-qwen3-8b-dflash2-5l-Q4_0-mix-d2t98k-Q4_0.gguf`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa diseñado específicamente para DeepSeek-R1-0528-Qwen3-8B. Su nombre de archivo indica una configuración de 5 capas (`5l`), cuantización mixta Q4_0 (`Q4_0-mix`) y un parámetro `d2t98k`. Durante la generación propone hasta 15 tokens candidatos (`--spec-draft-n-max 15`) que el modelo objetivo verifica simultáneamente, aceptando el prefijo coincidente.

Según la model card, el entrenamiento se realizó sobre las respuestas generadas por el propio DeepSeek-R1-0528-Qwen3-8B, incluyendo su razonamiento (etiquetas think). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. El modelo funciona únicamente con DeepSeek-R1-0528-Qwen3-8B; el autor ofrece un drafter separado para Qwen3-8B estándar.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa en llama.cpp (tipo `draft-dflash2`).
- Aceleración de la inferencia de DeepSeek-R1-0528-Qwen3-8B: 1,77x en el benchmark ponderado del autor.
- Mayor ganancia en tareas de matemáticas (3,08x) que en tareas de escritura (1,29x), según las mediciones publicadas.
- Soporte de muestreo probabilístico del borrador (`--spec-draft-sampling probabilistic`), recomendado con los ajustes de DeepSeek (temperatura 0,6, top-p 0,95).
- No es un modelo de propósito general: no genera respuestas finales por sí mismo ni dispone de capacidades de visión, audio o tool calling propias.
- Idioma: únicamente inglés, según los metadatos.

## Casos de uso

- Aceleración de inferencia local en una sola GPU: desplegar DeepSeek-R1-0528-Qwen3-8B con DFlash2 en una RTX 4090 para reducir la latencia por token de 156,25 a 276,98 tokens/s en el escenario medido, útil en asistentes interactivos de un solo usuario.
- Razonamiento matemático interactivo: el autor reporta una mejora de 3,08x en tareas de matemáticas, por lo que resulta adecuado para herramientas de resolución de problemas paso a paso donde el tiempo de respuesta es crítico.
- Generación de código en local: al ser un modelo de razonamiento de 8B, puede servir en asistentes de programación con contexto moderado (la configuración de ejemplo usa 4096 tokens) y con la ventaja de velocidad del borrador.
- Servidores de desarrollo y pruebas: usar llama-server con `--spec-type draft-dflash2` para validar pipelines de generación antes de escalar a despliegues con batching.
- Evaluación de técnicas de decodificación especulativa: sirve como caso de estudio reproducible para comparar drafters entrenados sobre el modelo objetivo frente a decodificación estándar.
- Investigación sobre latencia en modelos de razonamiento: permite medir el impacto del borrador en tareas con cadenas de pensamiento largas, donde el número de tokens generados es elevado y la ganancia por token se acumula.

## Benchmarks y rendimiento

| Metrica | DeepSeek R1 0528 Qwen3 8B solo | Con DFlash2 | Mejora |
|---|---|---|---|
| Throughput ponderado (tokens/s) | 156,25 | 276,98 | 1,77x |
| Tareas de matematicas | no disponible | no disponible | 3,08x |
| Tareas de escritura | no disponible | no disponible | 1,29x |

Condiciones del benchmark: RTX 4090, un usuario, 80 prompts de MT-Bench, decodificación greedy, ajustes de benchmark (no los valores por defecto del servidor). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM adicional: aproximadamente 1,6 GB sobre la memoria que ocupa DeepSeek-R1-0528-Qwen3-8B.
- GPU recomendada en las mediciones: RTX 4090.
- Cabe en GPU de consumo si el modelo objetivo (8B en Q4_K_M) más el borrador y la caché KV caben en la VRAM disponible; el autor advierte de comprobar que la tarjeta tenga espacio.
- Despliegue: llama.cpp `b12377` o superior con `--spec-type draft-dflash2`; el ejemplo usa `llama-server` con `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Throughput estimado: 276,98 tokens/s en el benchmark del autor (RTX 4090, un usuario, greedy).
- El autor indica que para servir a múltiples usuarios puede ser más rápido usar decodificación por lotes en lugar del borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-DFlash2 (este) | 1.572.324.608 | no disponible | 1,77x de aceleracion sobre el modelo objetivo | apache-2.0 | GGUF en Hugging Face |
| Qwen3-8B-DFlash2-GGUF (oneiron-dev) | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face; solo para Qwen3-8B estándar |
| DeepSeek-R1-0528-Qwen3-8B (modelo objetivo) | no disponible en la informacion | no disponible | 156,25 tokens/s solo en el benchmark del autor | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con DeepSeek-R1-0528-Qwen3-8B; no es compatible con otros modelos.
- La verificación de varios tokens a la vez puede alterar empates cercanos entre tokens, por lo que el texto puede cambiar respecto a la generación sin borrador incluso con decodificación greedy. Si se necesita exactamente el texto original, hay que prescindir del borrador.
- La ganancia depende de la tarea: 3,08x en matemáticas frente a 1,29x en escritura.
- Para múltiples usuarios concurrentes, la decodificación por lotes puede ser más rápida que el borrador.
- Consume unos 1,6 GB extra de VRAM, lo que puede impedir su uso en tarjetas con poco margen de memoria.
- Idioma limitado a inglés según los metadatos.
- Requiere llama.cpp b12377 o superior; versiones anteriores no soportan `--spec-type draft-dflash2`.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo no genera respuestas finales, sino candidatos verificados por el modelo objetivo.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Drafter para Qwen3-8B: https://huggingface.co/oneiron-dev/Qwen3-8B-DFlash2-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF/resolve/main/oneiron-release.json
- GGUF del modelo objetivo (usado en los ejemplos): https://huggingface.co/unsloth/DeepSeek-R1-0528-Qwen3-8B-GGUF

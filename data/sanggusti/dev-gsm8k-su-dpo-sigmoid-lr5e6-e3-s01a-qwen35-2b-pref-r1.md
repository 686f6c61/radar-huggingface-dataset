# sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con variante sigmoide, según el nombre del run) derivado de Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de "native-preference-tuning" orientado a lenguas con pocos recursos. El modelo está especializado en razonamiento aritmético sobre GSM8K en idioma sundanés (`su`), partiendo de pares de preferencia generados a partir del dataset `sanggusti/gsm8k-su-rft-pairs` (345 filas).

Se trata de un checkpoint de desarrollo (pilot/smoke run) con 55 descargas y sin likes, entrenado con LoRA (r=16, alpha=32, todos los módulos lineales) durante 3 épocas y learning rate 2e-4 con scheduler coseno. Su relevancia es acotada: sirve como evidencia experimental de que el ajuste por preferencias sobre un modelo de 2B puede mejorar (o al menos mantener) el rendimiento en tareas matemáticas en una lengua de bajos recursos sin degradar significativamente el inglés.

El repo ocupa 3.9 GB en formato safetensors y usa la arquitectura `qwen3_5_text` de la librería transformers. No hay información pública sobre licencia efectiva del checkpoint más allá del campo `license: mit` en el frontmatter de la model card, ni sobre idiomas soportados fuera del sundanés e inglés evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 text (transformer decoder-only, familia Qwen3.5) |
| Parametros totales | no disponible (el recuento del repo no está verificado; el nombre del run indica base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | `su` (sundanés) para entrenamiento/evaluación; inglés evaluado como referencia. Otros idiomas: no disponible |
| Licencia | MIT (según frontmatter de la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante LoRA con rango 16, alpha 32, dropout 0.05 y módulos objetivo `k_proj`, `in_proj_b`, `in_proj_z`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `o_proj`, `v_proj`, `in_proj_a` y `q_proj` (todos los módulos lineales). El método es DPO con función de pérdida sigmoide (según el nombre del run: `dpo-sigmoid`) y learning rate 5e-6 en el nombre del run, aunque la tabla de hiperparámetros de la model card indica `learning_rate 0.0002`; esta discrepancia no está resuelta en la información disponible.

El entrenamiento usa 345 filas del dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0`), con batch size 4, 3 épocas, warmup ratio 0.03, weight decay 0.0, `train_on_inputs: True`, `max_grad_norm: 1.0` y scheduler coseno con `scheduler_num_cycles: 0.5`. No se documenta número de tokens de entrenamiento, composición del dataset ni si hubo etapas previas de SFT o RLHF más allá del propio DPO.

## Capacidades

- Generación de texto en sundanés e inglés (evaluado en ambos).
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K.
- Ajuste por preferencias que, según la evaluación, mantiene el rendimiento en inglés (0.8089 en GSM8K-en) mientras se especializa en sundanés.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el entrenamiento sobre GSM8K implica cadenas de razonamiento, pero no se documenta un modo agente.
- Capacidades multilingües: limitadas a `su` e `en` en la evaluación; no se documentan otros idiomas.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible (semilla 11, hiperparámetros documentados) para comparar métodos DPO en sundanés frente a SFT o RFT sobre la misma base Qwen3.5-2B.
- Evaluación comparativa de modelos pequeños en matemáticas: con 1319 ejemplos de dev eval en `su` y `en`, permite medir el efecto de la especialización lingüística sobre el rendimiento aritmético sin necesidad de GPUs de gran memoria.
- Generación de soluciones matemáticas escolares en sundanés: el modelo puede resolver problemas de aritmética elemental en dicho idioma, útil para prototipos de tutores educativos locales.
- Baseline para estudios de transferencia cross-lingual: al evaluar el mismo checkpoint en GSM8K-en (0.8089) y GSM8K-su (0.3093) se puede cuantificar la brecha de rendimiento entre idiomas y usarla como referencia en experimentos posteriores.
- Filtrado y anotación de datos matemáticos en sundanés: el modelo puede generar soluciones candidatas que luego se revisan manualmente para construir datasets de entrenamiento adicionales.
- Prototipos de asistentes conversacionales en sundanés: aunque no hay soporte documentado de tool calling ni de contexto largo, el modelo es utilizable para respuestas de un solo turno en tareas acotadas de cálculo y razonamiento.

## Benchmarks y rendimiento

| Benchmark | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| GSM8K-su | dev eval (fuera de la matriz) | 0.3093 [0.285, 0.335] (Wilson 95%) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |
| GSM8K-en | dev eval (fuera de la matriz) | 0.8089 [0.787, 0.829] (Wilson 95%) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

El scorer es `numeric_match_locale`, con temperatura de decodificación 0.0 y máximo de 2048 tokens. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. Los valores de la columna "Base" y "Delta" no están cumplimentados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo ocupa 3.9 GB en safetensors; con cuantización a 8 bits o 4 bits el modelo podría caber en GPUs consumer de 8-16 GB, pero no hay datos publicados que lo confirmen.
- GPU recomendadas: no disponible. Por el tamaño declarado en el nombre del run (base 2B), cabría esperar viabilidad en RTX 3060/4060/4090, A10, L4 o superiores, pero es una inferencia no verificada.
- Cabe en GPU consumer: probablemente sí en GPUs con 8 GB o más en cuantización de 4 bits, aunque no está confirmado.
- Opciones de despliegue: transformers (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-su-dpo-sigmoid-...-qwen35-2b-pref-r1 | no disponible (base Qwen3.5-2B) | no disponible | su: 0.3093; en: 0.8089 | MIT (frontmatter) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ajuste DPO en lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas publicadas con otros checkpoints del mismo estudio ni con modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparámetros más allá del nombre del run no están registrados en el repo, lo que limita la reproducibilidad exacta.
- Discrepancia entre el learning rate del nombre del run (5e-6) y el de la tabla de hiperparámetros (0.0002): conviene verificar antes de reutilizar la configuración.
- Rendimiento bajo en sundanés (0.3093) frente a inglés (0.8089): la brecha de ~50 puntos porcentuales indica que la especialización lingüística no compensa la diferencia de recursos.
- Riesgo de alucinación: no se documenta evaluación de fidelidad factual ni de tasas de alucinación.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: el frontmatter declara MIT, pero la licencia de la model card no está reflejada en los metadatos de Hugging Face (`license: no disponible` en la ficha del repo). Verificar antes de uso comercial.
- Idiomas: solo `su` e `en` evaluados; no hay garantía de comportamiento correcto en otros idiomas.
- Contexto: no se documenta la longitud máxima de contexto, lo que impide planificar usos con prompts largos.
- Uso en producción: no recomendado sin evaluación adicional; el modelo no documenta tool calling, modo agente ni cuantizaciones listas para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Dataset de entrenamiento: `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0105497c49c4352713cac1dffc24f576e`)
- Dataset de evaluación (su): `sanggusti/gsm8k-su@f1708e79`
- Dataset de evaluación (en): `sanggusti/gsm8k-en@7b1298ef`
- Modelo base: Qwen/Qwen3.5-2B (referenciado en la model card; enlace directo no incluido en la información proporcionada)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.

# sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1

## Resumen

`gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino (SFT con LoRA) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` en Hugging Face. Forma parte de un estudio de preference tuning nativo (configuración `s01a_language_medium`, semilla 11) orientado a tareas de razonamiento matemático sobre el conjunto de datos GSM8K en inglés.

El ajuste se realizó mediante RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) con adaptadores LoRA de rango 16 sobre todos los módulos lineales del transformer, entrenando durante 3 épocas sobre 914 filas del dataset `sanggusti/gsm8k-en-rft`. El resultado es un modelo de 2 B de parámetros (según la nomenclatura del base) pensado para investigación en entornos de bajos recursos y para estudiar el efecto de la sintonización por preferencias en dominios matemáticos.

Su relevancia es limitada pero concreta: sirve como punto de comparación reproducible dentro de una matriz experimental más amplia, no como un modelo de producción. El checkpoint está marcado explícitamente como no evaluado por su autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención lineal (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 2 B (según el modelo base `Qwen/Qwen3.5-2B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión de entrenamiento) |
| Idiomas soportados | inglés (`en`) declarado en la model card; la etiqueta `indonesian-languages` aparece en los tags pero la model card solo declara `en` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamano del repositorio | 7,7 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales |
| Dataset de entrenamiento | `sanggusti/gsm8k-en-rft` (914 filas, revisión `5c8d0bac...`) |
| Descargas | 328 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con módulos de proyección para atención lineal (`in_proj_a`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `out_proj`), lo que indica un mecanismo de atención híbrido o lineal en lugar de atención softmax clásica. El checkpoint resultante mantiene los pesos del base y añade los deltas LoRA fusionados o en formato adaptador (el repo ocupa 7,7 GB, coherente con un modelo de 2 B en fp32/bf16 más los adaptadores).

El entrenamiento consistió en RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) con los siguientes hiperparámetros: `batch_size` 4, `learning_rate` 2e-4, scheduler coseno con `warmup_ratio` 0,03 y `scheduler_num_cycles` 0,5, `weight_decay` 0,0, `max_grad_norm` 1,0, `train_on_inputs=True`, 3 épocas sobre 914 filas del dataset `sanggusti/gsm8k-en-rft`. Los módulos objetivo LoRA incluyen todas las proyecciones lineales del bloque (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones de atención lineal).

No se reporta información sobre RLHF, DPO u otros métodos de alineación más allá del RFT-SFT descrito. No hay datos sobre composición del dataset más allá del número de filas y su origen GSM8K en inglés.

## Capacidades

- Generación de texto en inglés con foco en razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos).
- Razonamiento multi-paso guiado por cadenas de pensamiento, inducido por el formato de los datos de RFT.
- Conversación multi-turno básica (el pipeline es `text-generation` y el modelo está etiquetado como `conversational`).
- No hay evidencia de soporte de tool calling o function calling en la información disponible.
- No hay evidencia de capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) más allá de las que herede del base.
- Capacidades multilingües: limitadas al inglés según la model card; la etiqueta `indonesian-languages` en los tags no está respaldada por la documentación del autor.

## Casos de uso

- Investigación sobre preference tuning en dominios matemáticos: el checkpoint sirve como celda concreta (`s01a_language_medium`, semilla 11) dentro de una matriz experimental reproducible, útil para comparar variantes de RFT-SFT frente a otros métodos.
- Evaluación de LoRA sobre modelos pequeños: permite estudiar cómo se comporta un adaptador de rango 16 entrenado sobre 914 ejemplos en un modelo de 2 B, midiendo transferencia y olvido catastrófico.
- Prototipado de asistentes de resolución de problemas aritméticos en inglés: el modelo puede generar soluciones paso a paso para problemas de primaria/secundaria, aunque sin garantías de corrección.
- Generación de datos sintéticos para destilación: al estar ajustado sobre GSM8K, puede producir trazas de razonamiento que sirvan como material adicional de entrenamiento para modelos más pequeños.
- Banco de pruebas de pipelines de inferencia: su tamaño reducido permite desplegarlo en GPUs de consumo para validar integraciones con `transformers`, `vLLM` o `llama.cpp` antes de escalar a modelos mayores.
- Estudio de sesgos y alucinación en modelos matemáticos pequeños: al estar explicitamente marcado como no evaluado, es un caso útil para medir tasas de error en problemas GSM8K sin sesgo de selección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evals of this checkpoint found in `logs/` (unevaluated)" y "Unevaluated: matrix cells planned but never run (no sweep exports)".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 2 B en bf16, se requieren del orden de 4-6 GB de VRAM, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del base (2 B) es plausible que quepa en GPUs de 8 GB o superiores, pero no hay verificación en la model card.
- Opciones de despliegue: el repo usa la librería `transformers` y está etiquetado como `endpoints_compatible`. No se mencionan `vLLM`, `llama.cpp`, `Ollama` ni `TGI`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1` | 2 B (base) | no disponible | LoRA RFT-SFT sobre GSM8K-en | MIT | Hugging Face (328 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2 B | no disponible | sin ajuste específico | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01a_language_medium` | 2 B (base) | no disponible | variantes de semilla/método | MIT (presumible) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint no evaluado: el autor declara explícitamente que no se ejecutaron evaluaciones, por lo que no hay evidencia cuantitativa de mejora sobre el base.
- Entrenado sobre un dataset muy pequeño (914 filas) y durante solo 3 épocas, lo que aumenta el riesgo de sobreajuste a GSM8K y de degradación en tareas generales.
- Riesgo de alucinación en problemas matemáticos fuera de la distribución de GSM8K; no hay verificación de corrección.
- Sesgos conocidos: no disponibles; al entrenarse solo con datos en inglés, el rendimiento en otros idiomas puede degradarse respecto al base.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener sus propias condiciones que el usuario debe verificar.
- La etiqueta `indonesian-languages` aparece en los tags sin respaldo en la model card, lo que genera ambigüedad sobre el soporte real de ese idioma.
- El tamaño del repo (7,7 GB) es superior al esperado para un modelo de 2 B en bf16, lo que sugiere que puede contener pesos en mayor precisión o artefactos adicionales; conviene inspeccionar el repo antes de desplegar.
- No apto para producción sin evaluación previa: la model card lo clasifica como `research`.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft

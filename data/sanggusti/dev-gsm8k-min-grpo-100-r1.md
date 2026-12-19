# sanggusti/dev-gsm8k-min-grpo-100-r1

## Resumen

`sanggusti/dev-gsm8k-min-grpo-100-r1` es un checkpoint de investigación derivado de `Qwen/Qwen3.5-2B` mediante ajuste fino con preferencias (GRPO) y adaptadores LoRA, orientado a mejorar el razonamiento aritmético en el idioma minangkabau (`min`). Lo publica el usuario `sanggusti` como parte de un estudio de "native preference tuning" y corresponde a una ejecución de desarrollo no registrada, no a un modelo de producción.

El modelo se distribuye en formato `safetensors` con la librería `transformers` y licencia MIT. El repositorio ocupa 3,9 GB, aunque el autor advierte que el recuento de parámetros no está verificado. La model card documenta únicamente la configuración del adaptador LoRA (r=16, alpha=32, dropout=0,05) y resultados de evaluación sobre GSM8K en minangkabau e inglés; no se registra información sobre datos de entrenamiento ni hiperparámetros más allá del adaptador.

Su relevancia es metodológica: sirve como referencia para estudiar cómo se comporta el ajuste con preferencias en un idioma de bajos recursos, comparando la precisión en `min` (0,2585) frente a la retención en inglés (0,7938) sobre el mismo conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`); adaptadores LoRA sobre el modelo base |
| Parametros totales | No disponible (recuento sin verificar; el autor indica que no se infiera del tamaño de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos `safetensors`) |
| Idiomas soportados | Minangkabau (`min`) como idioma de entrenamiento; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 sobre un conjunto amplio de módulos: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos de proyección de estado `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`. La presencia de estos últimos sugiere que el modelo base incorpora componentes de atención lineal o híbrida junto con atención estándar, aunque la model card no detalla la arquitectura interna.

El método de ajuste es GRPO (Group Relative Policy Optimization), una técnica de optimización con preferencias basada en recompensas por grupo. No se registran en el repositorio los datos de entrenamiento, el número de tokens, la composición del dataset ni detalles de RLHF/DPO adicionales. La model card indica explícitamente que se trata de una ejecución de desarrollo (pilot/smoke) fuera del registro del estudio, y que los hiperparámetros más allá de la configuración del adaptador no están documentados.

## Capacidades

- Generación de texto conversacional en minangkabau e inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmético y resolución de problemas de matemáticas de primaria (GSM8K), foco del ajuste.
- Evaluación específica con el scorer `numeric_match_locale` sobre GSM8K en `min` y `en`.
- Capacidades multilingües limitadas al par `min`/`en` documentado; no se detallan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación sobre ajuste con preferencias en idiomas de bajos recursos: el checkpoint permite reproducir y comparar el efecto de GRPO sobre Qwen3.5-2B en minangkabau frente a inglés, usando los mismos conjuntos de evaluación (`sanggusti/gsm8k-min` y `sanggusti/gsm8k-en`).
- Evaluación de transferencia lingüística: sirve para medir cuánto rendimiento en inglés se retiene (0,7938) tras un ajuste centrado en `min` (0,2585), útil para estudiar olvido catastrófico en adaptadores LoRA.
- Prototipado de asistentes educativos en minangkabau: como base para experimentos de resolución de problemas matemáticos escolares en ese idioma, aunque con precisión baja (≈26 %).
- Estudio de metodologías de recompensa numérica: el scorer `numeric_match_locale` y los intervalos de Wilson documentados permiten analizar la fiabilidad estadística de evaluaciones con muestras pequeñas (n=1319).
- Referencia para ingeniería de adaptadores LoRA: la configuración de módulos objetivo (incluidos `in_proj_*`) sirve como plantilla para ajustar modelos Qwen3.5-2B en otras tareas.
- Auditoría de reproducibilidad: al ser una ejecución de desarrollo con datos de entrenamiento no registrados, es útil como caso de estudio sobre trazabilidad en publicaciones de modelos.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2585 [0,236; 0,283] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7938 [0,771; 0,815] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Los intervalos son de Wilson al 95 %. No hay referencia del modelo base disponible (las evaluaciones de desarrollo están fuera de la matriz del estudio), por lo que no se puede calcular la mejora respecto a Qwen3.5-2B sin ajustar. El modo de decodificación no está registrado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explícitamente que no se infiera el tamaño de pesos ni la VRAM a partir del recuento de parámetros sin verificar; el repositorio ocupa 3,9 GB en `safetensors`.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño real de los pesos de Qwen3.5-2B, que no se detalla.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-grpo-100-r1` | No disponible (base Qwen3.5-2B) | No disponible | min: 0,2585; en: 0,7938 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre) | No disponible | No disponible | No disponible | Hugging Face |
| Otros checkpoints del estudio `sanggusti` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run) fuera del registro del estudio; no apto para producción sin validación adicional.
- Datos de entrenamiento no registrados en el repositorio; no se puede auditar la composición del dataset ni el número de tokens.
- Hiperparámetros más allá de la configuración del adaptador LoRA no documentados.
- Precisión baja en minangkabau (0,2585) frente a inglés (0,7938), lo que sugiere un ajuste insuficiente o un problema de transferencia en el idioma objetivo.
- No hay referencia del modelo base, por lo que no se puede verificar si el ajuste mejora o degrada el rendimiento respecto a Qwen3.5-2B.
- Modo de decodificación no registrado, lo que dificulta la reproducibilidad exacta de las métricas.
- Recuento de parámetros sin verificar; no se deben inferir requisitos de VRAM a partir del tamaño del repositorio.
- Licencia MIT permite uso comercial, pero el estado de desarrollo y la falta de documentación desaconsejan su uso en entornos productivos.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-grpo-100-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación (min): `sanggusti/gsm8k-min@d468efb6`
- Dataset de evaluación (en): `sanggusti/gsm8k-en@7b1298ef`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

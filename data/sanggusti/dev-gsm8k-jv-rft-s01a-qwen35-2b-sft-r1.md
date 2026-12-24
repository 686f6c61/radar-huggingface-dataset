# sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1

## Resumen

`dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1` es un adaptador LoRA publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`, obtenido dentro de un estudio de ajuste por preferencias nativas (serie `s01a_language_medium`) con el método RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning). Su objetivo es mejorar el rendimiento en razonamiento matemático de nivel escolar (GSM8K) en javanés (`jv`), un idioma de bajos recursos.

El checkpoint se etiqueta como versión de desarrollo (pilot/smoke run) y está pensado para investigación: la propia model card advierte de que es un checkpoint de desarrollo y que no se registraron los datos de entrenamiento ni los hiperparámetros más allá de la configuración del adaptador. El repositorio ocupa 3,9 GB en formato `safetensors` y se distribuye bajo licencia MIT.

La relevancia actual reside en que documenta una línea de trabajo reproducible (con configuración de serie, pines de revisiones de dataset, exportaciones de evaluación y registro de experimentos) para evaluar hasta qué punto el ajuste con datos de preferencia mejora el razonamiento matemático en lenguas infrarrepresentadas, comparando además el comportamiento en inglés con el mismo protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text`), adaptador LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (el recuento de parámetros del repo figura sin verificar; no se debe inferir el tamaño de los pesos a partir de él) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene `safetensors`; no se documentan variantes cuantizadas) |
| Idiomas soportados | Javanés (`jv`) como idioma objetivo de entrenamiento; evaluación adicional en inglés (`en`). El campo de idiomas de la ficha de Hugging Face figura como no disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (adaptador LoRA en Transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con los siguientes hiperparámetros declarados en la model card: `r = 16`, `alpha = 32`, `dropout = 0.05`, con módulos objetivo `down_proj`, `out_proj`, `o_proj`, `in_proj_b`, `k_proj`, `in_proj_qkv`, `v_proj`, `gate_proj`, `in_proj_z`, `q_proj`, `in_proj_a`, `up_proj` y `up_proj`. La nomenclatura de estos módulos indica una arquitectura con proyecciones de atención especializadas (tipo QKV lineal con puertas de estado), coherente con la familia Qwen 3.5.

El procedimiento es RFT-SFT: generación de respuestas candidatas, filtrado por recompensa (rechazo) y ajuste supervisado posterior sobre las muestras seleccionadas. No se registra en el repositorio el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO. Tampoco se documentan técnicas de inferencia como decodificación especulativa.

## Capacidades

- Generación de texto conversacional en formato de chat (`conversational`).
- Razonamiento aritmético de nivel GSM8K, con especial foco en javanés: 0,3002 de exactitud en el conjunto de evaluación `jv` (n = 1319).
- Razonamiento aritmético en inglés: 0,7657 de exactitud en el conjunto de evaluación `en` (n = 1319), lo que sugiere transferencia parcial pero una brecha notable respecto al inglés.
- Capacidad multilingüe limitada y no documentada formalmente: solo se declara `jv` como idioma de entrenamiento y se evalúa en `en`.
- Al ser un adaptador LoRA sobre un modelo base, hereda las capacidades de texto del base, pero no se documentan tool calling, function calling, modo agente ni razonamiento multi-paso más allá del dominio matemático evaluado.
- No se documentan capacidades de visión ni audio.
- No se documenta un modo de razonamiento explícito (etiquetas think) para este checkpoint.

## Casos de uso

- Evaluación académica de ajuste por preferencias en lenguas de bajos recursos: usar `sanggusti/gsm8k-jv@2b92d78b` como banco de pruebas reproducible junto con el adaptador para medir el efecto de RFT-SFT sobre razonamiento matemático en javanés.
- Investigación de transferencia entre idiomas: comparar la exactitud en `jv` (0,3002) y en `en` (0,7657) con el mismo conjunto de 1319 ejemplos para cuantificar el gap multilingüe de un modelo de 2B.
- Línea base para experimentos de datos y currículo: reutilizar la configuración de serie (`configs/series/s01a_language_medium.yaml`) como punto de partida para variantes de la serie `s01a` con distintos idiomas o presupuestos de datos.
- Reproducción de pipelines LoRA: servir como ejemplo de integración de adaptadores con la librería `transformers` y de pinning de revisiones de dataset (`data/dataset_revisions.json`).
- Prototipado de asistentes educativos en javanés: integrar el adaptador en una demo de resolución paso a paso de problemas aritméticos escolares, siempre con revisión humana dada la exactitud del 30 %.
- Estudio de calibración y confianza: usar las métricas con intervalos de Wilson 95 % publicadas como referencia para análisis estadísticos de detectabilidad en modelos de 2B.
- Fine-tuning incremental sobre dominio: partir del adaptador como inicialización para ajustes posteriores con datos javanés propios, dado que el checkpoint es de desarrollo y no está validado en producción.

## Benchmarks y rendimiento

Evaluación declarada en la model card, con scorer `numeric_match_locale` e intervalos de confianza de Wilson al 95 %:

| Eval | Condición | Exactitud | n | Base | Delta | Conjunto de evaluación |
|---|---|---|---|---|---|---|
| jv | dev eval (fuera de la matriz) | 0,3002 [0,276; 0,326] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |
| en | dev eval (fuera de la matriz) | 0,7657 [0,742; 0,788] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se publican métricas base de referencia ni comparativas con otros adaptadores; no se informa la configuración de decodificación empleada.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no documenta tamaño de pesos ni requisitos; el tamaño de repo (3,9 GB) corresponde a artefactos almacenados y el propio autor advierte de que el recuento de parámetros no está verificado, por lo que no se debe inferir la VRAM a partir de él.
- GPU recomendadas: no disponible. Por el nombre del base (`Qwen/Qwen3.5-2B`) se espera un perfil de inferencia de rango bajo, pero no hay mediciones publicadas en la ficha.
- Ajuste en GPU de consumo: no disponible (no documentado).
- Opciones de despliegue: la ficha está marcada como `endpoints_compatible`, por lo que es compatible con Inference Endpoints de Hugging Face; con `transformers` puede cargarse aplicando el adaptador sobre `Qwen/Qwen3.5-2B`. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI, ni variantes GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos publicados en la ficha para construir una comparativa con alternativas de la misma categoría (modelos de 2B ajustados para matemáticas en javanés o en lenguas de bajos recursos). Lo único explícitamente comparable que aparece es el modelo base:

| Modelo | Parametros | Contexto | Rendimiento GSM8K jv | Rendimiento GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1 | No disponible (base Qwen3.5-2B) | No disponible | 0,3002 (n=1319) | 0,7657 (n=1319) | MIT | Adaptador LoRA en Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | ? (no evaluado en la matriz) | ? (no evaluado en la matriz) | No disponible | Hugging Face |

Otras alternativas de la misma categoría: no disponible.

## Limitaciones y advertencias

- Es un checkpoint de desarrollo (pilot/smoke run); no está validado para producción.
- No se registran los datos de entrenamiento ni hiperparámetros más allá de la configuración del adaptador (`lora_r`, `lora_alpha`, `lora_dropout`, `target_modules`), lo que impide reproducir el entrenamiento o hacer auditoría de datos.
- No existe referencia base en la evaluación: las columnas `Base` y `Delta` figuran como desconocidas, de modo que no se puede afirmar que el adaptador mejore al modelo base.
- Exactitud baja en javanés (0,3002, IC 95 % [0,276; 0,326]): conviene tratar las salidas como sugerencias sujetas a verificación humana, particularmente en aplicaciones educativas.
- Riesgo de alucinación no cuantificado: no se ofrece tasa de error por paso, solo coincidencia numérica exacta; los razonamientos intermedios no están evaluados.
- Brecha multilingüe marcada: 0,7657 en inglés frente a 0,3002 en javanés con el mismo tamaño de evaluación.
- El recuento de parámetros del repositorio está sin verificar; no se deben extrapolar requisitos de memoria ni latencias a partir de él.
- No se documenta la longitud de contexto efectiva ni el comportamiento en conversaciones largas.
- La licencia MIT permite uso comercial, pero la documentación del base `Qwen/Qwen3.5-2B` no se detalla en esta ficha y debe consultarse para cumplir sus términos antes de un despliegue productivo.
- No se documenta la configuración de decodificación usada en la evaluación, lo que dificulta la comparación directa con otros resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revisión `2b92d78b`)
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `7b1298ef`)
- Referencias de linaje citadas en la model card (no verificables desde la búsqueda): `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` (sección 3)

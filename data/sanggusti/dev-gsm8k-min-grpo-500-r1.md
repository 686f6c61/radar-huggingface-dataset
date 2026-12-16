# sanggusti/dev-gsm8k-min-grpo-500-r1

## Resumen

`sanggusti/dev-gsm8k-min-grpo-500-r1` es un checkpoint de ajuste fino derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de "native-preference-tuning". El modelo se ha entrenado con GRPO (Group Relative Policy Optimization) sobre datos de GSM8K en la variante linguistica `min`, con el objetivo de evaluar tecnicas de ajuste por preferencias en un idioma de bajos recursos.

Se trata de un checkpoint de desarrollo (pilot/smoke run) fuera del registro principal del estudio, por lo que no cuenta con hiperparametros completos ni con datos de entrenamiento documentados en la model card. La relevancia es fundamentalmente metodologica: sirve como referencia reproducible para investigaciones sobre RL/GRPO aplicado a razonamiento matematico en lenguas minoritarias, no como modelo de produccion.

El checkpoint ocupa 3.9 GB en el repositorio y se distribuye en formato safetensors para la libreria `transformers`, con arquitectura `qwen3_5_text` y adaptadores LoRA aplicados sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 text (transformer decoder-only, base `Qwen/Qwen3.5-2B`) |
| Parametros totales | No disponible (el recuento del hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | `min` (segun el campo `language` de la model card) |
| Licencia | MIT (segun frontmatter de la model card); no disponible en metadatos del hub |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3.9 GB |
| Metodo de ajuste | GRPO (LoRA: r=16, alpha=32, dropout=0.05) |
| Modulos objetivo LoRA | `gate_proj`, `k_proj`, `out_proj`, `down_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_b`, `up_proj`, `in_proj_z`, `in_proj_a`, `q_proj` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5, y se ha ajustado mediante GRPO (Group Relative Policy Optimization), una variante de RL sin modelo critico que compara grupos de respuestas generadas para una misma pregunta. El ajuste se aplica con LoRA de rango 16 y alpha 32 sobre doce modulos lineales de la atencion y el MLP, incluyendo proyecciones especificas de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`).

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases previas de SFT o DPO. La tabla de datos de entrenamiento aparece vacia. El checkpoint se describe explicitamente como un "dev run" fuera del registro del estudio, con hiperparametros no registrados mas alla del nombre del run. No se reportan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento matematico orientado a problemas tipo GSM8K.
- Ajuste por preferencias via GRPO sobre el modelo base Qwen3.5-2B.
- Capacidad multilingue limitada al idioma `min` segun la model card (no se documenta cobertura adicional).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.
- No se documenta soporte de contexto largo mas alla del que herede del modelo base (no disponible).

## Casos de uso

- Investigacion en RL para modelos pequeños: el checkpoint sirve como referencia reproducible de un run GRPO sobre Qwen3.5-2B con LoRA, util para comparar curvas de recompensa y estabilidad del entrenamiento frente a otros runs.
- Estudio de transferencia entre idiomas: al evaluarse en `min` y en `en` sobre el mismo split (1319 ejemplos), permite medir cuanto del razonamiento matematico adquirido en un idioma de bajos recursos transfiere al ingles.
- Baseline para ablaciones de hiperparametros LoRA: con r=16, alpha=32 y dropout=0.05 documentados, es un punto de partida para probar rangos mayores o menores en el mismo pipeline.
- Prototipado de evaluacion con `numeric_match_locale`: el checkpoint y su scorer asociado sirven para validar pipelines de evaluacion de respuestas numericas con intervalos de Wilson al 95%.
- Docencia y formacion: ejemplo real de un run GRPO con model card que documenta lineage, pines de dataset y exports de evaluacion, util para ensenar trazabilidad experimental.
- Pruebas de smoke en infraestructura de entrenamiento: al ser un run de desarrollo, es adecuado para validar pipelines de carga con `transformers` antes de lanzar runs completos.

## Benchmarks y rendimiento

Los datos de evaluacion provienen de la model card. El scorer es `numeric_match_locale`, con temperatura de decodificacion 0.0, max tokens 2048 e intervalos de Wilson al 95%. La referencia base aparece como "?" en la tabla original.

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0.2866 [0.263, 0.312] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0.7892 [0.766, 0.810] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No hay comparacion con otros modelos publicada en la informacion disponible. El delta frente al modelo base no se reporta (aparece como "?").

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repositorio ocupa 3.9 GB en safetensors, pero el recuento de parametros del hub no esta verificado y no se debe inferir el tamano real a partir de ese dato.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del tamano real del modelo base `Qwen/Qwen3.5-2B` y del formato de carga (pesos completos o adaptadores LoRA fusionados).
- Opciones de despliegue: `transformers` (libreria declarada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-grpo-500-r1` | No disponible | No disponible | min: 0.2866; en: 0.7892 (n=1319) | MIT (model card) | Hugging Face, 49 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (por nombre) | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Otros runs del estudio native-preference-tuning | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparametros mas alla del nombre del run no estan registrados en el repositorio.
- La tabla de datos de entrenamiento aparece vacia; no se conoce la composicion ni el volumen del dataset usado.
- El delta frente al modelo base no se reporta, por lo que no se puede confirmar que el ajuste GRPO mejore al base.
- La accuracy en `min` (0.2866) es baja en terminos absolutos; el modelo no es adecuado para tareas de matematicas en produccion en ese idioma.
- La licencia MIT aparece en el frontmatter de la model card pero no en los metadatos del hub; conviene verificarla antes de uso comercial.
- El idioma soportado se declara como `min`; no hay evidencia de cobertura multilingue amplia.
- No se documentan mitigaciones de sesgo, tasas de alucinacion ni evaluaciones de seguridad.
- El recuento de parametros del hub no esta verificado; no se debe usar para estimar VRAM ni costes de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-grpo-500-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.

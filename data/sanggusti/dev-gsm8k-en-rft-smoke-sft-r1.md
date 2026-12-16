# sanggusti/dev-gsm8k-en-rft-smoke-sft-r1

## Resumen

`sanggusti/dev-gsm8k-en-rft-smoke-sft-r1` es un checkpoint de ajuste fino (LoRA) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning". Se trata de un experimento de desarrollo (smoke/pilot run) entrenado con la técnica RFT-SFT sobre un subconjunto de 914 filas del dataset `sanggusti/gsm8k-en-rft`, orientado a mejorar el razonamiento matemático en inglés.

El modelo no está registrado en ninguna serie experimental oficial ni ha sido evaluado: la propia model card indica explícitamente que no existen resultados de benchmarks asociados. Su relevancia es, por tanto, exclusivamente metodológica y de trazabilidad de experimentos, no de rendimiento en producción. El repositorio ocupa 3,9 GB y se distribuye en formato safetensors con la librería `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tag `qwen3_5_text`); detalles internos no disponibles |
| Parámetros totales | No disponible (recuento sin verificar; no inferir del tamaño del repo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | Inglés (según `language: [en]` de la model card) |
| Licencia | MIT (según frontmatter de la model card; el campo de licencia de HF aparece como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32` y `lora_dropout: 0.05`. Los módulos objetivo del adaptador incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y varios módulos de proyección de atención lineal (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), lo que sugiere que el modelo base incorpora capas de atención con proyecciones específicas, aunque no se detalla la arquitectura completa.

El entrenamiento se realizó sobre 914 filas del dataset `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con cobertura de 0,914. No se documentan el número total de tokens, la composición detallada del dataset ni si hubo fases adicionales de RLHF o DPO. La model card describe el método como "RFT-SFT (LoRA)" dentro de un estudio de preferencia nativa, pero no se registran hiperparámetros más allá de los del adaptador LoRA.

## Capacidades

- Generación de texto en inglés, heredada del modelo base `Qwen/Qwen3.5-2B`.
- Razonamiento matemático orientado a problemas de tipo GSM8K, dado el dataset de entrenamiento.
- Ajuste específico mediante LoRA sobre módulos de atención y MLP.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés documentado en la model card.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el checkpoint sirve como referencia para replicar la técnica RFT-SFT con LoRA sobre `Qwen/Qwen3.5-2B` y el dataset `sanggusti/gsm8k-en-rft`, permitiendo comparar hiperparámetros del adaptador.
- Investigación en métodos de preferencia: al formar parte de un estudio de "native-preference-tuning", puede usarse como punto de partida para analizar cómo el ajuste LoRA afecta al razonamiento matemático en modelos de 2B.
- Evaluación comparativa de checkpoints intermedios: útil para medir el efecto de un smoke run frente a versiones posteriores del mismo estudio, siempre que se ejecuten evaluaciones propias dado que el autor no las ha publicado.
- Generación de problemas matemáticos de nivel escolar en inglés: el ajuste sobre GSM8K en inglés lo hace potencialmente adecuado para tareas de resolución de problemas aritméticos de varios pasos, aunque sin garantías de rendimiento al no estar evaluado.
- Banco de pruebas para pipelines de `transformers`: al estar en safetensors y con `library_name: transformers`, puede integrarse en scripts de carga y generación para validar infraestructura antes de usar checkpoints mayores.
- Estudio de trazabilidad y reproducibilidad: el repositorio incluye referencias a `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/` y `docs/experiments.md`, lo que lo convierte en un caso práctico para diseñar sistemas de registro de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evals of this checkpoint found in `logs/` (unevaluated)."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (3,9 GB) corresponde a los pesos en safetensors, pero el recuento de parámetros no está verificado y no debe inferirse de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-en-rft-smoke-sft-r1` | No disponible | No disponible | Sin evaluar | MIT (según model card) | Hugging Face |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (según nombre) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos alternativos.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparámetros más allá del nombre del run no están registrados en el repositorio.
- Sin evaluar: no existen exportaciones de sweep que referencien este checkpoint, por lo que no hay evidencia de rendimiento.
- Entrenado únicamente en inglés y sobre un subconjunto de 914 filas, lo que limita la generalización.
- La licencia aparece como MIT en el frontmatter de la model card, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.
- Al derivar de un modelo base de 2B, es previsible una capacidad limitada en tareas complejas de razonamiento, aunque no hay mediciones que lo confirmen.
- Riesgo de alucinación y sesgos: no documentados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-rft-smoke-sft-r1
- Dataset: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

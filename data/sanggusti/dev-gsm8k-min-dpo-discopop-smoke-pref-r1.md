# sanggusti/dev-gsm8k-min-dpo-discopop-smoke-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-smoke-pref-r1` es un checkpoint de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native preference tuning" para lenguas de bajos recursos. El modelo aplica una variante de DPO denominada DiscOpop (DPO con pérdida SFT adicional sobre la respuesta elegida) sobre un conjunto de 329 pares de preferencia del dataset `sanggusti/gsm8k-min-rft-pairs`, orientado a razonamiento matemático (GSM8K) en lengua minangkabau (`min`).

Se trata de una ejecución de desarrollo de tipo piloto o smoke test, fuera de registro, sin evaluación publicada. El repositorio ocupa 3,9 GB y se distribuye en formato safetensors bajo la librería `transformers`, con arquitectura declarada `qwen3_5_text` y adaptadores LoRA sobre el modelo base. Su relevancia es metodológica más que de rendimiento: documenta un pipeline reproducible de ajuste por preferencias para una lengua de bajos recursos, aunque el checkpoint en sí no debe considerarse listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); ajuste mediante LoRA |
| Parametros totales | No disponible (recuento de parámetros sin verificar; no inferir del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; resto no disponible |
| Licencia | MIT (según frontmatter de la model card; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5, y se ajusta con LoRA de rango 16, `lora_alpha` 32 y `lora_dropout` 0,05. Los módulos objetivo cubren las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`), el MLP (`gate_proj`, `up_proj`, `down_proj`) y los módulos de estado/entrada característicos de la arquitectura híbrida de Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`), lo que confirma que el modelo base incorpora componentes de atención lineal o SSM junto con atención estándar.

El método de ajuste es DiscOpop, que combina la pérdida DPO con una pérdida SFT sobre la respuesta elegida. Los datos provienen de `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura declarada de 0,329. No se registran hiperparámetros adicionales (tasa de aprendizaje, épocas, tamaño de lote) ni detalles del dataset más allá del recuento. No hay información sobre RLHF adicional, datos de preentrenamiento ni innovaciones de decodificación.

## Capacidades

- Generación de texto en el dominio del ajuste (razonamiento matemático tipo GSM8K) en lengua minangkabau.
- Ajuste por preferencias orientado a alinear respuestas correctas frente a incorrectas en tareas de aritmética de varios pasos.
- Capacidades heredadas del modelo base Qwen3.5-2B (generación, razonamiento, código, multilingüismo), aunque no verificadas en este checkpoint.
- Soporte de tool calling y function calling: no disponible (no documentado para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: solo `min` está declarado; el resto no disponible.
- Modo de razonamiento explícito (etiquetas think): no documentado para este checkpoint.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como referencia reproducible de una ejecución DiscOpop sobre 329 pares, útil para comparar métodos DPO/ORPO/SFT en minangkabau.
- Evaluación de razonamiento matemático en minangkabau: permite medir la transferencia de GSM8K a una lengua con pocos datos y comprobar el efecto del ajuste por preferencias frente al modelo base.
- Punto de partida para ajustes posteriores: al ser un LoRA de rango 16 sobre Qwen3.5-2B, puede fusionarse o combinarse con otros adaptadores para experimentos de currículo.
- Docencia y reproducción de pipelines: ilustra el flujo completo (dataset de pares, hiperparámetros LoRA, método DiscOpop) para formar a investigadores en preference tuning.
- Pruebas de humo en infraestructura de entrenamiento: un checkpoint de 3,9 GB con 329 filas es adecuado para validar tuberías de entrenamiento y evaluación antes de escalar.
- Análisis de sesgo y calidad en lenguas minoritarias: permite inspeccionar cómo un modelo de 2B ajustado con pocos datos se comporta en aritmética y si degrada capacidades generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el checkpoint está sin evaluar ("No evals of this checkpoint found in `logs/` (unevaluated)").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parámetros no está confirmado y no debe inferirse del tamaño del repo (3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-dpo-discopop-smoke-pref-r1` | No disponible | No disponible | Sin evaluar | MIT | Hugging Face (54 descargas) |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (según nombre) | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Otros ajustes DPO para lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones verificadas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de desarrollo (piloto/smoke run): los hiperparámetros más allá del nombre de la ejecución no están registrados en el repositorio.
- Sin evaluación: no hay exportaciones de sweep que referencien este checkpoint, por lo que no se conoce su calidad real.
- Cobertura de datos limitada: 329 filas con cobertura 0,329 sobre el dataset de pares, insuficiente para generalización robusta.
- Ámbito restringido: el ajuste se centra en GSM8K en minangkabau; el comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: no evaluado; el ajuste por preferencias con pocos datos puede reforzar respuestas plausibles pero incorrectas.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de HF figura como no disponible; conviene verificar antes de uso comercial.
- Caveat de producción: no apto para despliegue en producción sin evaluación previa y sin verificación de las capacidades heredadas del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-smoke-pref-r1
- Dataset: `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`)
- Modelo base: `Qwen/Qwen3.5-2B`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

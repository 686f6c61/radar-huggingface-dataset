# sanggusti/dev-gsm8k-min-kto-smoke-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-kto-smoke-pref-r1` es un checkpoint de ajuste fino derivado de `Qwen/Qwen3.5-2B` mediante KTO (Kahneman-Tversky Optimization), una técnica de optimización por preferencias. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo en un entorno de desarrollo no registrado, orientado a lenguas de bajos recursos, en concreto el idioma minangkabau (`min`).

El modelo se entrena sobre un conjunto de 329 filas del dataset `sanggusti/gsm8k-min-rft-pairs`, una adaptación al minangkabau de problemas matemáticos de tipo GSM8K. El ajuste se realiza con LoRA (r=16, alpha=32) sobre módulos de atención y MLP del transformer base, lo que da lugar a un checkpoint de aproximadamente 3,9 GB en formato safetensors.

Es relevante como ejemplo de flujo de trabajo de preferencia aplicado a una lengua de bajos recursos con un modelo base pequeño (2B), pero debe tratarse como un artefacto experimental: el propio autor lo etiqueta como ejecución de tipo smoke/pilot, sin evaluación publicada y fuera del registro formal del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `qwen3_5_text`, base `Qwen/Qwen3.5-2B`) |
| Parametros totales | No disponible (el recuento del Hub no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | `min` (minangkabau) como idioma de entrenamiento declarado; resto no disponible |
| Licencia | MIT (según la model card; el campo de licencia del Hub figura como no disponible) |
| Formato de pesos | safetensors (`library_name: transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 en su variante de 2.000 millones de parámetros. Sobre esa base se aplica un ajuste LoRA con rango 16, alpha 32 y dropout 0,05, cubriendo los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los módulos de proyección internos `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`. La presencia de estos últimos indica que el bloque base incorpora componentes de tipo state-space o híbridos además de la atención estándar.

El entrenamiento usa KTO, una variante de optimización por preferencias que trabaja con pares de respuestas etiquetadas como deseables o indeseables en lugar de comparaciones directas. El dataset `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`) aporta 329 filas con una cobertura declarada de 0,329. No se documentan el número de tokens de entrenamiento, la composición completa del dataset, la existencia de fases previas de SFT o RLHF, ni innovaciones técnicas adicionales más allá del propio esquema LoRA+KTO.

## Capacidades

- Generación de texto en minangkabau (`min`) como idioma de entrenamiento declarado.
- Resolución de problemas matemáticos de estilo GSM8K, dado el dataset de ajuste empleado.
- Ajuste por preferencias: el checkpoint está optimizado para producir respuestas preferidas frente a alternativas indeseables según las etiquetas del dataset.
- Herencia de las capacidades del modelo base `Qwen/Qwen3.5-2B` (generación, razonamiento, código), aunque no se han evaluado tras el ajuste.
- Soporte de tool calling / function calling: no disponible (no documentado para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al idioma declarado `min`; el resto no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en optimización por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo KTO con LoRA afecta a un modelo base de 2B en minangkabau, comparando con el modelo base sin ajustar.
- Evaluación de problemas matemáticos en minangkabau: puede emplearse para generar respuestas a problemas de tipo GSM8K traducidos al minangkabau y medir la tasa de acierto frente al modelo base.
- Línea base para experimentos de ajuste posteriores: al ser un smoke run, es útil como referencia inicial antes de escalar a datasets mayores o a configuraciones LoRA más amplias.
- Estudio de la transferencia de preferencias entre idiomas: permite analizar si el ajuste KTO en un idioma de bajos recursos degrada o preserva las capacidades del modelo base en otros idiomas.
- Prototipado de asistentes educativos en minangkabau: como prueba de concepto para tutores de matemáticas en ese idioma, siempre que se valide la calidad de las respuestas antes de cualquier uso real.
- Análisis de artefactos de entrenamiento: útil para auditar cómo se registran hiperparámetros, revisiones de dataset y linaje en un flujo de ajuste experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint está sin evaluar ("unevaluated") y que no hay exportaciones de evaluación en `logs/` que lo referencien.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros del Hub no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se publica con `library_name: transformers`, por lo que la vía natural es Hugging Face Transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-kto-smoke-pref-r1` | No disponible (base 2B) | No disponible | Sin evaluar | MIT (según model card) | Hugging Face, 51 descargas |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Otros checkpoints KTO sobre Qwen3.5-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría. La única comparación razonable es frente al modelo base `Qwen/Qwen3.5-2B`, del que este checkpoint es un ajuste LoRA+KTO, pero no hay métricas publicadas para ninguno de los dos en la información disponible.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparámetros más allá del nombre de la ejecución no están registrados en el repositorio.
- Sin evaluar: no hay exportaciones de evaluación que referencien este checkpoint, por lo que su calidad real es desconocida.
- Fuera del registro del estudio: la configuración de serie es "none" y la ejecución queda fuera del registro formal, lo que dificulta la trazabilidad.
- Cobertura de datos limitada: 329 filas con cobertura 0,329, insuficiente para extraer conclusiones robustas sobre el comportamiento del modelo.
- Sesgos conocidos: no disponibles, pero al entrenarse sobre un dataset pequeño y traducido es probable que herede sesgos del modelo base y del proceso de traducción.
- Riesgo de alucinación: no cuantificado; el ajuste con KTO sobre un dataset pequeño puede aumentar la tendencia a producir respuestas plausibles pero incorrectas.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el único idioma declarado es `min`; el comportamiento en otros idiomas no está verificado.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia del Hub figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de cualquier uso comercial.
- Caveat para producción: no debe desplegarse en producción sin una evaluación propia y sin verificar la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-smoke-pref-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper de KTO: no disponible en la información proporcionada
- Blog o repositorio del autor: no disponible en la información proporcionada

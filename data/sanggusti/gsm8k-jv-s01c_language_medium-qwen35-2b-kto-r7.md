# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio denominado "native-preference-tuning" (configuración `s01c_language_medium`). Su objetivo es mejorar el rendimiento en razonamiento aritmético en javanés (`jv`), un idioma de bajos recursos, entrenando sobre pares de preferencia derivados del conjunto `sanggusti/gsm8k-jv-rft-pairs` (325 filas).

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, todos los módulos lineales) fusionado o asociado al base de 2B, con licencia MIT y formato safetensors para la librería `transformers`. La evaluación publicada muestra una mejora de +5,31 puntos de exactitud numérica en javanés (de 0,2350 a 0,2881) con una regresión mínima en inglés (-0,08 puntos, de 0,7908 a 0,7900).

Es relevante porque documenta de forma reproducible un experimento de alineación multilingüe en un idioma infrarrepresentado, con hiperparámetros, revisiones de dataset y particiones de evaluación fijadas. No obstante, se declara explícitamente como artefacto de investigación, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, módulo `qwen3_5_text`); ajuste fino con adaptadores LoRA sobre todos los módulos lineales |
| Parametros totales | No disponible (el recuento del hub no está verificado y no debe inferirse; el base es `Qwen/Qwen3.5-2B`) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la información proporcionada (la longitud máxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Javanés (`jv`) como idioma objetivo de entrenamiento; el base Qwen3.5-2B es multilingüe, pero la model card solo declara `jv` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA (rango 16, alpha 32, dropout 0,05) sobre todos los módulos lineales, incluyendo proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de MLP (`gate_proj`, `up_proj`, `down_proj`), además de módulos específicos del bloque (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`). El método de alineación es KTO (`loss_type: kto`) con beta 0,1, sobre pares de preferencia del dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas, revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`).

Hiperparámetros destacados: learning rate 5e-06 con scheduler coseno (0,5 ciclos, warmup 0,03), 3 épocas, batch efectivo de 4 (per_device 2 × grad accumulation 2), `max_length` 3072, `max_grad_norm` 1,0, weight decay 0,0 y `train_on_inputs: True`. La semilla es 77. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto conversacional en javanés y en el resto de idiomas cubiertos por el base Qwen3.5-2B.
- Razonamiento aritmético de tipo GSM8K (problemas verbales de matemáticas de primaria) en javanés, con mejora medida de +5,31 puntos sobre el base.
- Evaluación con `numeric_match_locale` a temperatura 0,0 y hasta 2048 tokens de generación.
- Capacidad multilingüe heredada del base (no verificada específicamente en esta ficha; la model card solo declara `jv`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación reproducible en alineación multilingüe: el checkpoint incluye configuración de serie, revisiones de dataset y particiones de evaluación fijadas, lo que permite replicar el experimento KTO en javanés y comparar contra el base con la misma semilla y split.
- Evaluación de métodos de preferencia en idiomas de bajos recursos: sirve como punto de comparación para medir cuánto mejora KTO frente a SFT o DPO en un idioma con pocos datos (325 pares), usando el delta de +5,31 puntos como referencia.
- Estudio de regresión multilingüe: el par de métricas (javanés +5,31, inglés -0,08) permite analizar el compromiso entre mejora en el idioma objetivo y olvido catastrófico en inglés.
- Generación de soluciones aritméticas en javanés para conjuntos GSM8K traducidos: el modelo puede producir cadenas de razonamiento y respuesta numérica en `jv` con exactitud del 28,81 % en el split evaluado.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede servir como inicialización para experimentos adicionales de preferencia o SFT en javanés sin partir del base.
- Prototipado de asistentes conversacionales en javanés: con 2B de parámetros y licencia MIT, es viable desplegarlo en hardware modesto para pruebas de concepto de chat en ese idioma, asumiendo las limitaciones de precisión aritmética.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split.

| Evaluación | Condición | Exactitud | n | Base | Delta (pp) | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7900 [0,767; 0,811] | 1319 | 0,7908 | -0,08 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | KTO nativo en javanés | 0,2881 [0,264; 0,313] | 1319 | 0,2350 | +5,31 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 3,9 GB en safetensors; el tamaño del modelo base es de 2B parámetros, pero no se debe inferir VRAM a partir del recuento no verificado del hub.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del base (2B) y el uso de LoRA, cabría esperar viabilidad en GPUs de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado en la documentación del modelo.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (KTO sobre Qwen3.5-2B) | Base 2B + LoRA (total no disponible) | No disponible | 0,2881 (n=1319) | MIT | Hugging Face, 91 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del modelo) | No disponible | 0,2350 (n=1319) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (ajuste por preferencias en javanés sobre un base de 2B) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer el alcance; no está pensado para producción.
- Exactitud baja en javanés: 0,2881 sobre GSM8K-jv, es decir, aproximadamente 7 de cada 10 problemas fallan; no es adecuado para tareas aritméticas donde se requiera fiabilidad.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; el modelo es un ajuste de 2B con datos limitados (325 pares).
- Sesgos: no se documentan análisis de sesgo; el entrenamiento con 325 filas de un único dataset puede introducir sesgos de dominio y de estilo.
- Cobertura de idiomas: la model card solo declara `jv`; el comportamiento en otros idiomas depende del base y no está verificado, salvo la evaluación de regresión en inglés.
- Restricciones de licencia: MIT permite uso comercial, pero al ser un artefacto de investigación y derivar de Qwen3.5-2B, conviene revisar también la licencia del modelo base antes de un uso comercial.
- Datos no disponibles: no se documentan cuantizaciones, requisitos de hardware, latencia ni soporte de tool calling; cualquier despliegue en producción requeriría validación propia.
- Fecha de creación futura (2026-12-10) en los metadatos del hub: conviene verificar la procedencia y la integridad del repositorio antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación en inglés: `sanggusti/gsm8k-en@7b1298ef` (referenciado en la model card)
- Dataset de evaluación en javanés: `sanggusti/gsm8k-jv@2b92d78b` (referenciado en la model card)
- Configuración de serie, pines de datos y ledger del estudio: rutas internas del repositorio del autor (`configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md`), sin URL pública disponible.

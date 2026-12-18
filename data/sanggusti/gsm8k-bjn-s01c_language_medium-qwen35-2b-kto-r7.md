# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

Este checkpoint es un ajuste fino por preferencias del modelo Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de preference tuning nativo (configuración s01c_language_medium). El objetivo es mejorar el razonamiento matemático en banjar (bjn), una lengua indonesia de bajos recursos, mediante KTO (Kahneman-Tversky Optimization) sobre pares de preferencia generados con RFT (Rejection Fine-Tuning) a partir de GSM8K traducido.

El modelo se distribuye como adaptador LoRA fusionado en formato safetensors con la librería transformers, y su relevancia radica en que documenta de forma reproducible una mejora medible de +7,73 puntos de precisión en bjn (de 0,3450 a 0,4223) sin degradar el rendimiento en inglés (+0,23 puntos), lo que resulta útil como referencia metodológica para ajuste de modelos pequeños en lenguas de bajos recursos.

Al tratarse de un checkpoint de investigación con 56 descargas y sin likes, su interés es principalmente académico y experimental, no de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 text (tipo `qwen3_5_text`, transformer decoder-only) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length` de 3072, pero no se especifica el contexto nativo del modelo base) |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizar; el adaptador LoRA se entrenó con `lora_r` 16 y `lora_alpha` 32) |
| Idiomas soportados | banjar (`bjn`) como idioma de entrenamiento; inglés (`en`) evaluado como regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante KTO (Kahneman-Tversky Optimization), un método de optimización por preferencias que no requiere pares emparejados de elegido/rechazado. El entrenamiento emplea LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (`all-linear`), incluyendo proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones de estado interno (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`), lo que sugiere una arquitectura híbrida con componentes recurrentes o SSM en el modelo base.

Los hiperparámetros documentados incluyen `learning_rate` 5e-06, `batch_size` 4 (con `per_device_batch_size` 2 y acumulación de gradiente 2), 3 épocas, `max_length` 3072, `beta` 0,1, `lr_scheduler_type` cosine con `scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0 y `train_on_inputs` True. La semilla es 77. El conjunto de datos es `sanggusti/gsm8k-bjn-rft-pairs` (revisión `ef600368cdfda4fadea303c982d21a5baa44e185`), con 422 filas y cobertura 0,422.

## Capacidades

- Generación de texto conversacional en banjar y en inglés, con soporte de plantilla de chat (`conversational`).
- Razonamiento matemático de nivel escolar vía GSM8K, con mejora documentada en bjn (+7,73 puntos) y en inglés (+0,23 puntos) frente al modelo base.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: entrenado específicamente para banjar; el inglés se evalúa como control de regresión. Otros idiomas del modelo base no están verificados.
- Capacidad especial: checkpoint de investigación de preference tuning, no un modelo generalista de producción.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Investigación en preference tuning de lenguas de bajos recursos: el checkpoint sirve como punto de referencia reproducible (semilla 77, hiperparámetros completos) para comparar KTO frente a otros métodos (DPO, ORPO) en banjar sobre GSM8K.
- Evaluación de regresión multilingüe: el par de evaluaciones bjn/en permite estudiar si el ajuste en una lengua de bajos recursos degrada el rendimiento en inglés, algo crítico al diseñar pipelines de fine-tuning para modelos pequeños.
- Generación de datos sintéticos en banjar: el modelo puede producir soluciones paso a paso a problemas matemáticos de GSM8K en bjn, útiles para ampliar el dataset `gsm8k-bjn-rft-pairs` o construir nuevos pares de preferencia.
- Tutoría matemática básica en banjar: para entornos educativos locales que necesiten explicaciones en esa lengua, siempre con supervisión humana por la tasa de acierto del 42,23 %.
- Baseline para experimentos de LoRA/KTO: al documentar módulos objetivo y rango, sirve como plantilla de configuración para adaptar Qwen3.5-2B a otras lenguas indonesias de bajos recursos.
- Estudio de calibración de intervalos de confianza: la model card reporta intervalos Wilson al 95 % (0,396–0,449 en bjn), lo que facilita analizar la significancia estadística de mejoras en datasets pequeños (n=1319).

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos Wilson al 95 %, sobre n=1319 en cada condición:

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| bjn | checkpoint KTO nativo | 0,4223 [0,396; 0,449] | 1319 | 0,3450 | +7,73 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | regresión en inglés, checkpoint KTO | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 | `sanggusti/gsm8k-en@7b1298ef` |

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no debe inferirse de ese dato. Para un modelo base de 2B en safetensors, la inferencia en fp16 suele requerir del orden de 4–6 GB de VRAM, y en cuantización de 4 bits alrededor de 1,5–2,5 GB, pero estos valores son orientativos y no están confirmados en la información disponible.
- GPU recomendadas: no disponible. Para un modelo de 2B, GPUs consumer como RTX 3060/4060/4090 serían suficientes en cuantización, pero no hay confirmación en la model card.
- Cabe en GPU consumer: probablemente sí en cuantización, sin datos confirmados.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r7) | no disponible (base 2B) | no disponible | bjn 0,4223; en 0,7930 | MIT | Hugging Face, 56 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | no disponible | bjn 0,3450; en 0,7908 | no disponible en la información | Hugging Face |
| Alternativas de ajuste en lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación documentada es frente al modelo base Qwen/Qwen3.5-2B.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica `pool_exclude` y un LID (language identification) por debajo del umbral de 0,90, por lo que la calidad de los datos y la evaluación en banjar no están plenamente validadas.
- Precisión absoluta moderada: 0,4223 en bjn implica que el modelo falla en más de la mitad de los problemas GSM8K en esa lengua; no es apto para uso sin supervisión en contextos educativos o de producción.
- Riesgo de alucinación: inherente a un modelo de 2B ajustado con datos sintéticos de RFT; no hay evaluación de alucinación ni de fidelidad en la model card.
- Sesgos conocidos: no documentados, pero los datasets de GSM8K traducidos y los pares de preferencia generados automáticamente pueden introducir sesgos de traducción y de selección.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de redistribuir o desplegar comercialmente.
- Cobertura de entrenamiento limitada: 422 filas con cobertura 0,422 sobre el dataset; el ajuste es pequeño y puede no generalizar a dominios matemáticos fuera de GSM8K.
- Contexto: el entrenamiento usó `max_length` 3072, pero no se documenta el contexto nativo del modelo base ni el comportamiento más allá de esa longitud.
- Modelo de investigación: 56 descargas, 0 likes, sin documentación de tool calling, agentes ni cuantizaciones; no recomendado como modelo generalista de producción.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de pares de preferencia: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluación bjn (referenciado en la model card): `sanggusti/gsm8k-bjn@87328ed9`
- Dataset de evaluación en inglés (referenciado en la model card): `sanggusti/gsm8k-en@7b1298ef`
- Configuración de la serie (referenciada): `configs/series/s01c_language_medium.yaml`
- Pines de revisiones de datos (referenciado): `data/dataset_revisions.json`
- Ledger del estudio (referenciado): `docs/experiments.md`, sección 3

# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de investigación derivado de `Qwen/Qwen3.5-2B` mediante ajuste fino supervisado con LoRA (RFT-SFT) sobre el conjunto `sanggusti/gsm8k-en-rft`, un dataset de 914 filas de problemas aritméticos de GSM8K en inglés. Lo publica el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuración `s01b_language_medium`, semilla 11) orientado a medir cómo el ajuste en un idioma afecta al rendimiento en otros idiomas de bajos recursos (indonesio, javanés, minangkabau, sundanés).

El modelo resuelve un problema concreto de evaluación: cuantificar la transferencia y el olvido entre idiomas cuando se hace SFT sobre un corpus en inglés. El checkpoint reporta una precisión de 0,8052 en GSM8K inglés (frente a 0,7908 del modelo base, +1,44 puntos) y mejoras de entre +2,50 y +6,14 puntos en anclas en indonesio, javanés, minangkabau y sundanés, lo que sugiere una transferencia positiva del razonamiento aritmético entre idiomas.

Es relevante ahora porque documenta de forma trazable (revisiones de dataset fijadas por hash, intervalos de Wilson al 95 %, configuración de hiperparámetros completa) el efecto de un ajuste LoRA pequeño sobre un modelo de 2B, un formato cada vez más común para estudios de alineación multilingüe reproducibles. No es un modelo para producción: es un artefacto de investigación con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones precomputadas) |
| Idiomas soportados | Inglés declarado en la model card (`language: [en]`); el campo de idiomas de Hugging Face figura como no disponible. Se evalúa además en indonesio, javanés, minangkabau y sundanés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamano del repo | 3,9 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | SFT con LoRA (RFT-SFT), LoRA r=16, alpha=32, dropout=0,05, todos los módulos lineales |
| Dataset de entrenamiento | `sanggusti/gsm8k-en-rft`, revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`, 914 filas |
| Hiperparametros | batch_size 4, lr 2e-4, cosine, warmup_ratio 0,03, 3 épocas, weight_decay 0,0, max_grad_norm 1,0, train_on_inputs True |
| Descargas / likes | 69 descargas, 0 likes |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con arquitectura transformer decoder-only y pipeline de generación de texto. La model card no detalla el número exacto de capas, dimensiones ocultas, mecanismo de atención ni función de activación del base, por lo que esos datos figuran como no disponibles. Los módulos objetivo del LoRA (`k_proj`, `q_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) indican que el base incorpora tanto proyecciones de atención estándar como bloques con proyecciones de tipo SSM o híbridas (los `in_proj_*` y `out_proj` son característicos de capas de espacio de estado), aunque la model card no lo confirma explícitamente.

El entrenamiento es un SFT con LoRA de rango 16 y alpha 32 sobre 914 filas del dataset `gsm8k-en-rft`, con 3 épocas, tasa de aprendizaje 2e-4 con scheduler coseno y warmup del 3 %. Se usa `train_on_inputs: True`, es decir, la pérdida se calcula también sobre los tokens de entrada. No se documenta RLHF, DPO ni otra etapa de preferencia en este checkpoint concreto, pese a que la etiqueta `preference-tuning` aparece en los tags del repositorio (probablemente heredada del estudio marco). No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las 914 filas de GSM8K en inglés.

## Capacidades

- Generación de texto en inglés con foco en razonamiento aritmético de varios pasos (problemas de tipo GSM8K).
- Resolución de problemas matemáticos de primaria y secundaria con respuesta numérica final, evaluada con el scorer `numeric_match_locale` a temperatura 0,0 y hasta 2048 tokens de generación.
- Transferencia cross-lingual documentada: el ajuste en inglés mejora el rendimiento en indonesio (+3,41 puntos), javanés (+6,14), minangkabau (+2,50) y sundanés (+2,88) respecto al base, medido en anclas en inglés.
- Evaluación en condiciones "round-trip" (rt) para indonesio, javanés, minangkabau y sundanés, con precisiones de 0,7263, 0,6732, 0,6444 y 0,6899 respectivamente.
- Conversacional según los tags del repositorio (`conversational`), aunque la model card no documenta plantilla de chat ni formato de prompt.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Investigación en transferencia cross-lingual: usar el checkpoint como referencia para medir cuánto razonamiento aritmético en inglés se transfiere a idiomas de bajos recursos, comparando la precisión en las anclas `gsm8k-id`, `gsm8k-jv`, `gsm8k-min` y `gsm8k-su` frente al base sin ajustar.
- Reproducción de experimentos de alineación: el estudio fija revisiones de dataset por hash y semilla (seed 11), lo que permite reproducir el entrenamiento y verificar los deltas reportados (+1,44 en inglés nativo, +3,41 en indonesio, etc.).
- Línea base para estudios de olvido catastrófico: al ser un ajuste LoRA de rango 16 sobre un 2B, sirve como punto de comparación para medir si ajustes mayores o en otros idiomas degradan el rendimiento en inglés o en las lenguas de bajos recursos.
- Evaluación de metodologías de scoring numérico: el uso de `numeric_match_locale` con temperatura 0,0 y 2048 tokens de generación lo convierte en un banco de pruebas para pipelines de evaluación de matemáticas que deben extraer y normalizar respuestas numéricas.
- Estudio de configuraciones LoRA: los hiperparámetros completos (r, alpha, dropout, módulos objetivo, scheduler) permiten replicar y variar la configuración para analizar sensibilidad del ajuste en modelos pequeños.
- Docencia y formación en ajuste fino: el tamaño de 2B y el uso de LoRA lo hacen manejable en hardware de consumo para demostrar el flujo completo de SFT, evaluación con intervalos de Wilson y análisis de deltas frente al base.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %, n=1319 en todos los conjuntos. El delta es la diferencia en puntos de precisión frente al modelo base evaluado en el mismo split.

| Eval | Condicion | Precision | Base | Delta | Dataset |
|---|---|---|---|---|---|
| en | nativo (entrenamiento y evaluación en inglés) | 0,8052 [0,783; 0,826] | 0,7908 | +1,44 | `sanggusti/gsm8k-en@7b1298ef` |
| en (pro1) | nativo sobre la reinstanciación pro1 | 0,7498 [0,726; 0,772] | 0,7460 | +0,38 | `sanggusti/gsm8k-en-pro1@aea87643` |
| id | ancla en inglés (entrenado en en) | 0,6960 [0,671; 0,720] | 0,6619 | +3,41 | `sanggusti/gsm8k-id@4123fdb5` |
| id (rt) | split round-trip | 0,7263 [0,702; 0,750] | no disponible | no disponible | `sanggusti/gsm8k-id-rt@8f456925` |
| jv | ancla en inglés (entrenado en en) | 0,2964 [0,272; 0,322] | 0,2350 | +6,14 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (rt) | split round-trip | 0,6732 [0,647; 0,698] | no disponible | no disponible | `sanggusti/gsm8k-jv-rt@7412f485` |
| min | ancla en inglés (entrenado en en) | 0,3025 [0,278; 0,328] | 0,2775 | +2,50 | `sanggusti/gsm8k-min@d468efb6` |
| min (rt) | split round-trip | 0,6444 [0,618; 0,670] | no disponible | no disponible | `sanggusti/gsm8k-min-rt@32a21140` |
| su | ancla en inglés (entrenado en en) | 0,2729 [0,250; 0,298] | 0,2441 | +2,88 | `sanggusti/gsm8k-su@f1708e79` |
| su (rt) | split round-trip | 0,6899 [0,664; 0,714] | no disponible | no disponible | `sanggusti/gsm8k-su-rt@83cd9ad4` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks fuera de GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 3,9 GB en safetensors, lo que sugiere pesos en precisión de 16 bits o superior; para un modelo de 2B en bf16 cabría esperar del orden de 5-6 GB de VRAM incluyendo overhead, pero es una estimación no verificada y el recuento de parámetros no está confirmado.
- GPU recomendadas: no disponible en la documentación. Dado el tamaño del modelo base (2B), cabría esperar ejecución cómoda en GPUs de consumo con 8-16 GB (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para lotes grandes, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no disponible de forma explícita; por tamaño de base (2B) es plausible en GPUs de 8 GB o más con cuantización, sin confirmación del autor.
- Opciones de despliegue: el repo declara `transformers` y `endpoints_compatible`; no se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión propia. No hay configuración documentada para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1 | Base Qwen3.5-2B, LoRA r=16 (total no disponible) | No disponible | 0,8052 | MIT | Hugging Face, 69 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del modelo) | No disponible | 0,7908 | No disponible en esta ficha | Hugging Face |
| Alternativas de 2B para matemáticas | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card solo proporciona la comparación frente al modelo base `Qwen/Qwen3.5-2B`, que es la referencia directa y el único punto de comparación con datos. No se dispone de resultados de otros modelos de 2B (por ejemplo, variantes de Llama, Gemma o Phi de tamaño similar) en la información proporcionada, por lo que no se incluyen cifras comparativas adicionales.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está validado para uso en producción.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de alucinación; el modelo está ajustado específicamente en problemas aritméticos de GSM8K, por lo que su comportamiento fuera de ese dominio es desconocido.
- Sesgo de dominio: el ajuste se realizó sobre 914 filas de GSM8K en inglés; el rendimiento en otras tareas de razonamiento, código o conversación abierta no está medido.
- Limitaciones de idioma: el entrenamiento es solo en inglés (`language: [en]`). Las evaluaciones en indonesio, javanés, minangkabau y sundanés muestran precisiones absolutas bajas en las anclas en inglés (0,27-0,70), aunque las condiciones round-trip alcanzan 0,64-0,73. El soporte multilingüe real no está garantizado.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero al ser un artefacto de investigación sin garantías, el uso comercial no está respaldado por validación.
- Caveat de evaluación: los deltas frente al base son pequeños en inglés nativo (+1,44 puntos) y el intervalo de confianza al 95 % de la precisión (0,783-0,826) se solapa parcialmente con el del base; las mejoras en idiomas de bajos recursos son mayores pero parten de bases muy bajas.
- Recuento de parámetros no verificado: el aviso de Hugging Face indica que el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos; cualquier estimación de VRAM a partir de 3,9 GB es aproximada.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones cuantizadas en el repo, lo que limita el despliegue en entornos sin GPU.
- Formato de prompt no documentado: aunque el tag `conversational` está presente, no se especifica plantilla de chat ni formato de instrucciones, lo que puede afectar a la reproducibilidad de la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.

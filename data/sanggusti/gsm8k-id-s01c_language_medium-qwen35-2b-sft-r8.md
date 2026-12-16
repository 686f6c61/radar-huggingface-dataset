# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8` es un checkpoint de ajuste fino con LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de research sobre preference tuning nativo en lenguas de bajos recursos. El entrenamiento combina RFT (rejection sampling fine-tuning) con SFT sobre el dataset `sanggusti/gsm8k-id-rft` (807 filas, revisión fija `d5054fad`), centrado en razonamiento aritmético en indonesio.

El modelo resuelve el problema de degradación de capacidades matemáticas en lenguas indonesias: partiendo de un base de 2B parámetros, mejora la precisión en GSM8K en indonesio de 0,6619 a 0,6998 (+3,79 puntos) y en javanés de 0,2350 a 0,3086 (+7,35 puntos), sin pérdida apreciable en inglés (delta 0,00). Su relevancia es metodológica: demuestra que un ajuste LoRA de bajo coste sobre un modelo pequeño puede transferir razonamiento matemático a lenguas de bajos recursos manteniendo el rendimiento en inglés.

Se trata de un artefacto de investigación con 42 descargas, licencia MIT declarada en la model card (aunque el campo de licencia de Hugging Face figura como no disponible) y un tamaño de repositorio de 3,9 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Indonesio (id) declarado en la model card; evaluado tambien en javanes (jv), banjar (bjn), minangkabau (min), sundanés (su) e ingles (en) |
| Licencia | MIT (segun la model card; el campo de licencia de Hugging Face indica no disponible) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parámetros de la familia Qwen3.5. El ajuste se realiza mediante LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo que abarcan todas las proyecciones lineales del modelo: `v_proj`, `q_proj`, `k_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos de entrada de los mecanismos de atención lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que confirma la presencia de capas de atención lineal en la arquitectura base.

El entrenamiento se ejecuta durante 3 épocas con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03 y `max_grad_norm` 1,0. El conjunto de datos `sanggusti/gsm8k-id-rft` contiene 807 filas con cobertura de 0,807, generadas mediante rejection sampling fine-tuning sobre GSM8K traducido al indonesio. La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens, con intervalos de confianza Wilson al 95%.

## Capacidades

- Razonamiento aritmético y resolución de problemas matemáticos de nivel escolar (GSM8K) en indonesio.
- Transferencia cross-lingüe a lenguas indonesias relacionadas: javanés, banjar, minangkabau y sundanés.
- Generación de texto en indonesio e inglés (el inglés se mantiene sin degradación tras el ajuste).
- Mantenimiento de capacidades del modelo base Qwen3.5-2B en inglés (delta 0,00 en la evaluación de regresión).
- No se documentan capacidades de tool calling, function calling, agentes o visión en la model card.
- No se documenta modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Investigación en ajuste de modelos para lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para estudiar la transferencia de razonamiento matemático desde indonesio hacia lenguas relacionadas, con métricas y revisiones de dataset fijadas.
- Evaluación de olvido catastrófico: la comparación sistemática en inglés (delta 0,00) permite validar que el ajuste LoRA no degrada el rendimiento original, útil en pipelines de investigación sobre regularización lingüística.
- Generación de datasets sintéticos de matemáticas en indonesio: el modelo puede usarse para producir soluciones paso a paso que luego se filtran con verificadores numéricos.
- Tutoría matemática en indonesio para niveles escolares: el modelo resuelve problemas de GSM8K con precisión del 69,98%, adecuado para entornos educativos con verificación humana.
- Baseline en estudios de RFT frente a SFT clásico: el checkpoint forma parte de una serie (`s01c_language_medium`) que permite comparar configuraciones de entrenamiento con semillas y revisiones fijas.
- Prototipado de asistentes multilingües en el archipiélago indonesio: la mejora en javanés (+7,35) y minangkabau (+4,47) lo hace útil para experimentos de cobertura lingüística regional.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, n=1319 por condición, intervalos Wilson al 95%.

| Eval | Condicion | Accuracy | Base | Delta |
|---|---|---|---|---|
| id | Nativo (entrenamiento y eval en indonesio) | 0,6998 [0,674; 0,724] | 0,6619 | +3,79 |
| id (pro1) | Re-instanciacion pro1 | 0,6528 [0,627; 0,678] | 0,6096 | +4,32 |
| en | Regresion en ingles (olvido) | 0,7908 [0,768; 0,812] | 0,7908 | +0,00 |
| jv | Pivote indonesio (entrenado en id) | 0,3086 [0,284; 0,334] | 0,2350 | +7,35 |
| bjn | Pivote indonesio (entrenado en id) | 0,3904 [0,364; 0,417] | 0,3450 | +4,55 |
| min | Pivote indonesio (entrenado en id) | 0,3222 [0,298; 0,348] | 0,2775 | +4,47 |
| su | Pivote indonesio (entrenado en id) | 0,2699 [0,247; 0,295] | 0,2441 | +2,58 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 4-5 GB para 2B parámetros más overhead de contexto (estimación orientativa; el tamaño del repo es 3,9 GB en safetensors).
- En cuantización de 8 bits: alrededor de 2-3 GB; en 4 bits: 1,5-2 GB (estimación orientativa; no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para fp16; A100/H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB y superiores; en 4 bits cabe en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama si se convierten los pesos a GGUF (no se publican versiones GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K indonesio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA SFT) | 2B | No disponible | 0,6998 | MIT (model card) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,6619 | No disponible | Hugging Face |
| Alternativas de 2B en lenguas indonesias | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base muestra la ganancia del ajuste: +3,79 puntos en indonesio, +7,35 en javanés y sin pérdida en inglés. No se dispone de datos de otros modelos de tamaño similar entrenados específicamente para GSM8K en indonesio en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope". No está validado para producción.
- Riesgo de alucinación: como todo modelo de 2B parámetros en tareas matemáticas, puede producir cadenas de razonamiento plausibles pero incorrectas; el accuracy en indonesio es del 69,98%, insuficiente para uso sin verificación.
- Rendimiento bajo en lenguas regionales: javanés (0,3086), sundanés (0,2699), minangkabau (0,3222) y banjar (0,3904) quedan muy por debajo del indonesio, lo que limita su uso directo en esas lenguas.
- Contexto y cuantizaciones no documentados: no se especifica la longitud de contexto ni se publican pesos cuantizados, lo que complica el despliegue en entornos con recursos limitados.
- Licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Datos de entrenamiento pequeños: 807 filas con cobertura 0,807, lo que puede provocar sobreajuste a la distribución de GSM8K traducido y escasa generalización fuera de ese dominio.
- Sin documentación de tool calling, agentes ni modo de razonamiento explícito; no apto para pipelines que requieran esas capacidades.
- Idiomas declarados únicamente `id` en la model card; el soporte de otras lenguas se infiere de las evaluaciones, no de una declaración oficial.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su

# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino mediante LoRA y RFT-SFT (rejection fine-tuning seguido de supervisión) desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de "native-preference-tuning" (serie `s01b_language_medium`) orientado a evaluar cómo el entrenamiento en un único idioma (inglés) afecta al rendimiento aritmético en otros idiomas, en particular lenguas de bajos recursos de Indonesia (javanés, minangkabau, sundanés).

El modelo resuelve el problema concreto de razonamiento matemático elemental de tipo GSM8K (problemas verbales de primaria) y está pensado como artefacto de investigación, no como producto listo para producción. Su interés radica en que permite medir la transferencia cero-shot desde inglés hacia idiomas de bajos recursos: el checkpoint mejora ligeramente el rendimiento en inglés (+0,30 puntos) pero produce ganancias mayores en javanés (+4,17), minangkabau (+1,82) y sundanés (+1,67), lo que lo convierte en una pieza útil para estudiar transferencia cross-lingüística en modelos pequeños.

Se publica con licencia MIT, en formato safetensors compatible con `transformers`, con 82 descargas y sin likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B, tipo `qwen3_5_text`) |
| Parametros totales | No disponible de forma verificada (el recuento no esta verificado; el modelo base es de 2B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (idioma de entrenamiento); evaluado ademas en javanes, minangkabau y sundanes |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint se obtiene del modelo base Qwen/Qwen3.5-2B mediante un ajuste fino LoRA (r=16, alpha=32, dropout=0,05, todos los modulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_*`). Se entrenó durante 3 epocas con batch_size=4, learning rate 2e-4, scheduler coseno con warmup_ratio=0,03, weight_decay=0 y max_grad_norm=1,0, seed 22. El dataset de entrenamiento es `sanggusti/gsm8k-en-rft` (revision `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0,914, correspondiente a una version en inglés de GSM8K con datos de rechazo/refinamiento.

La innovacion metodologica del estudio no reside en la arquitectura, sino en el protocolo experimental: se entrena exclusivamente en inglés y se evalúa en varios idiomas de bajos recursos, comparando contra el modelo base fijado en el mismo split. Las evaluaciones usan el scorer `numeric_match_locale` con temperatura 0,0 y 2048 tokens maximos, con intervalos de confianza Wilson al 95 %.

## Capacidades

- Generacion de texto y razonamiento aritmetico elemental (problemas verbales tipo GSM8K).
- Resolucion de problemas matematicos de primaria con cadenas de razonamiento paso a paso.
- Generacion autoregresiva estandar compatible con `transformers` y endpoints compatibles.
- Capacidad multilingue limitada: entrenado solo en ingles, pero con transferencia positiva observada a javanes, minangkabau y sundanes.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.
- No se documentan modos de pensamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Investigacion en transferencia cross-lingüistica: usar el checkpoint para medir como un ajuste fino en ingles afecta al rendimiento aritmetico en idiomas de bajos recursos, comparando contra el base Qwen/Qwen3.5-2B en los mismos splits.
- Estudio de preferencias nativas: reproducir el protocolo RFT-SFT del estudio `s01b_language_medium` para analizar el efecto de distintos idiomas de entrenamiento en un modelo de 2B.
- Evaluacion de modelos pequeños para matematicas: servir como referencia de baseline para modelos de 2B parametros en tareas GSM8K.
- Prototipado de tutores de matematicas elementales en ingles: el modelo alcanza 0,7938 de exactitud en GSM8K-en, suficiente para demos academicas.
- Pruebas de robustez multilingue: evaluar la degradacion del rendimiento cuando se consulta en javanes, minangkabau o sundanes sin entrenamiento especifico.
- Benchmarking de tecnicas de cuantizacion: el checkpoint safetensors de 3,9 GB permite comparar tecnicas de compresion sobre un modelo base conocido.
- Reproducibilidad de experimentos: los pines de dataset y revision estan documentados, lo que facilita replicar exactamente el entrenamiento en entornos de investigacion.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max_tokens 2048, n=1319 por split. Intervalos Wilson al 95 %. Delta en puntos de exactitud respecto al base fijado.

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | nativo (entrenamiento y evaluacion coinciden) | 0,7938 [0,771, 0,815] | 1319 | 0,7908 | +0,30 |
| en (pro1) | nativo en re-instanciacion pro1 | 0,7498 [0,726, 0,772] | 1319 | 0,7460 | +0,38 |
| id | ancla en ingles (entrenado en en) | 0,6929 [0,668, 0,717] | 1319 | 0,6619 | +3,11 |
| id (rt) | split round-trip | 0,7430 [0,719, 0,766] | 1319 | no disponible | no disponible |
| jv | ancla en ingles (entrenado en en) | 0,2767 [0,253, 0,301] | 1319 | 0,2350 | +4,17 |
| jv (rt) | split round-trip | 0,6717 [0,646, 0,697] | 1319 | no disponible | no disponible |
| min | ancla en ingles (entrenado en en) | 0,2957 [0,272, 0,321] | 1319 | 0,2775 | +1,82 |
| min (rt) | split round-trip | 0,6482 [0,622, 0,674] | 1319 | no disponible | no disponible |
| su | ancla en ingles (entrenado en en) | 0,2608 [0,238, 0,285] | 1319 | 0,2441 | +1,67 |
| su (rt) | split round-trip | 0,6785 [0,653, 0,703] | 1319 | no disponible | no disponible |

## Requisitos de hardware

- El tamano del repo es de 3,9 GB, lo que sugiere pesos en precision completa o BF16/FP16 del modelo base de 2B mas adaptadores; el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- Para inferencia en BF16 de un modelo de 2B se estiman del orden de 4-5 GB de VRAM, aunque el dato exacto no esta proporcionado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; un modelo de 2B en BF16 suele caber en GPU consumer de 8 GB o superiores, pero esto no esta confirmado en la model card.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2 | 2B (base) | no disponible | 0,7938 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0,7908 | no disponible en la informacion | Hugging Face |
| Alternativas de 2B para matematicas | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible en la informacion proporcionada es contra el propio modelo base, que obtiene 0,7908 en GSM8K-en frente a 0,7938 del checkpoint. No se han documentado comparaciones contra otros modelos de la misma categoria en la model card.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para produccion.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo de 2B ajustado con LoRA sobre GSM8K, es esperable un razonamiento fragil fuera del dominio aritmetico.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: entrenado solo en ingles; el rendimiento en javanes, minangkabau y sundanes es bajo (0,26-0,30 en el ancla en ingles), aunque las variantes round-trip alcanzan 0,65-0,74.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial, aunque el caracter de investigacion desaconseja su uso en produccion.
- Caveat importante: el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El checkpoint es un adaptador LoRA sobre Qwen/Qwen3.5-2B; su uso requiere cargar el base y aplicar el adaptador o usar el repo tal cual con `transformers`.
- Los intervalos de confianza Wilson al 95 % se solapan con el base en varios splits, por lo que las mejoras pueden no ser estadisticamente significativas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Splits de evaluacion: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-en-pro1`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-id-rt`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-jv-rt`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-min-rt`, `sanggusti/gsm8k-su`, `sanggusti/gsm8k-su-rt` (todos en Hugging Face bajo el usuario `sanggusti`).
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

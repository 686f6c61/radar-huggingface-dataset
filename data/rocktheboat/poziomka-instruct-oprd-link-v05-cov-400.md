# RockTheBoat/poziomka-instruct-OPRD-Link-v05-cov-400

## Resumen

Poziomka Instruct OPRD-Link v0.5 cov-400 es un modelo experimental de tipo MoE (Mixture of Experts) en polaco, publicado por el usuario RockTheBoat en Hugging Face. Se trata de una continuación del checkpoint OPRD-Link v0.5 cov-200, entrenada hasta el paso 400 mediante destilación de conocimiento (knowledge distillation) con coincidencia de varianza y covarianza, combinada con supervisión por replay (supervised replay). El modelo base declarado es `cpral/poziomka_instruct_eksperyment_bieg15_5214`.

El modelo cuenta con 4.119.797.632 parámetros totales según los metadatos del Hub, se distribuye en formato safetensors y requiere `trust_remote_code` para cargar su código personalizado. La model card reporta una puntuación media de Łodyga de 2,25 en tres ejecuciones (2,67 en el primer turno, 1,84 en el segundo), lo que indica que está orientado a tareas conversacionales multi-turno en polaco.

Es relevante para desarrolladores e investigadores que siguen experimentos de destilación sobre arquitecturas MoE en idiomas distintos del inglés, aunque su carácter marcadamente experimental, la ausencia de licencia declarada y la falta de benchmarks estándar aconsejan tratarlo como un checkpoint de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`bailing_moe`) |
| Parametros totales | 4.119.797.632 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (`pl`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `bailing_moe`, una variante de transformer con mezcla de expertos (MoE), cargada mediante código personalizado (`custom_code`). El modelo declara 4.119.797.632 parámetros totales, pero no se especifica cuántos son activos por token ni la configuración interna de expertos, cabezas o capas.

El entrenamiento se describe como una continuación de OPRD-Link v0.5 cov-200 hasta el paso 400, combinando tres técnicas: destilación de conocimiento (etiquetada como `knowledge-distillation`), coincidencia de varianza y covarianza (variance and covariance matching), y supervisión por replay. El código de entrenamiento está publicado en el repositorio de GitHub del autor (`https://github.com/adamo1139/OPRD-Link`), aunque no se detallan en la model card el volumen de tokens, la composición del dataset ni si se aplicó RLHF o DPO.

La innovación destacable es el esquema OPRD-Link, una variante de destilación que intenta alinear las distribuciones internas del estudiante con las del profesor mediante coincidencia de dos estadísticos (media/varianza y covarianza) junto con repetición de datos supervisados para mitigar el olvido catastrófico. Todo el proceso está etiquetado explícitamente como experimental.

## Capacidades

- Generación de texto en polaco, en particular en formato conversacional de dos turnos según la evaluación Łodyga reportada.
- Destilación estructural: el modelo está pensado para reproducir el comportamiento de un modelo profesor mediante coincidencia de estadísticos internos.
- No se documentan capacidades de razonamiento matemático avanzado, generación de código, visión ni audio.
- No se documenta soporte explícito de tool calling ni de function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Idiomas: únicamente polaco (`pl`) declarado en los metadatos.
- Capacidades especiales: ninguna documentada (no se menciona thinking mode, visión ni audio).

## Casos de uso

- Investigación en destilación de modelos MoE: el checkpoint permite comparar el efecto de la coincidencia de varianza y covarianza respecto a OPRD-Link v0.5 cov-200 en el mismo esquema de entrenamiento.
- Evaluación de olvido catastrófico: la supervisión por replay incluida en el esquema lo hace útil para estudiar cómo se preservan las capacidades instructivas tras el ajuste por destilación.
- Reproducción de experimentos: el código está publicado en GitHub, por lo que se puede reejecutar el entrenamiento con el mismo pipeline para validar los resultados Łodyga citados.
- Baseline para modelos instructivos en polaco: sirve como punto de comparación en proyectos que entrenan modelos pequeños instructivos en este idioma.
- Estudio de conformidad y licencias: al no tener licencia declarada, puede emplearse como cobaya para auditar cómo se publican checkpoints experimentales sin licencia en el Hub.
- Exploración de arquitecturas `bailing_moe`: utilizable para probar la carga y el comportamiento de código personalizado en despliegues de investigación (por ejemplo, con `transformers` y `trust_remote_code` habilitado en entornos aislados).

## Benchmarks y rendimiento

En la información disponible únicamente se reporta la métrica Łodyga: una puntuación media de 2,25 en tres ejecuciones, con 2,67 en el primer turno y 1,84 en el segundo. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar comparables.

| Benchmark | Resultado | Notas |
|---|---|---|
| Łodyga (media global) | 2,25 | Media de tres ejecuciones |
| Łodyga turno 1 | 2,67 | Media de tres ejecuciones |
| Łodyga turno 2 | 1,84 | Media de tres ejecuciones |
| MMLU / HumanEval / GSM8K | no disponible | No publicados |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (float32): aproximadamente 16,5 GB solo por pesos, más activaciones y KV cache, por lo que se recomienda un GPU con 24 GB o más.
- VRAM estimada en bfloat16/float16: aproximadamente 8,2 GB por pesos, más activaciones y KV cache, cómodo en GPUs de 24 GB.
- Si el modelo se cuantiza a 8 bits, la huella rondaría 4,1 GB; a 4 bits, unos 2,1 GB, aunque no se han verificado cuantizaciones publicadas en la información disponible.
- GPUs recomendadas: A100 40/80 GB, H100 o cualquier GPU profesional con más de 24 GB para trabajo experimental; un RTX 4090 (24 GB) debería ser suficiente en bfloat16 según el tamaño de pesos.
- Cabe en GPU de consumidor con 24 GB (RTX 3090, RTX 4090) en bf16; con cuantización adecuada podría caber en GPUs de 12-16 GB, aunque este extremo no está validado.
- Opciones de despliegue: al requerir `trust_remote_code` y tratarse de una arquitectura `bailing_moe`, su integración con vLLM, llama.cpp, Ollama o TGI no está documentada; el autor recomienda revisar el código antes de habilitar `trust_remote_code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poziomka Instruct OPRD-Link v05 cov-400 | 4,12 B (total, MoE) | no disponible | Łodyga 2,25 (media de 3 ejecuciones) | no disponible | Hugging Face |
| cpral/poziomka_instruct_eksperyment_bieg15_5214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| OPRD-Link v0.5 Cov-200 (checkpoint anterior) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no permitecomparar frente a modelos como Mistral, Qwen, Bielik u otros MoE europeos, ya que no se aportan datos de benchmarks estandar ni licencia equiparable.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin contactar al autor y confirmar las condiciones.
- Modelo marcadamente experimental: el propio autor lo etiqueta como experimental y como continuación de un checkpoint intermedio (cov-200 → cov-400).
- Requiere `trust_remote_code`: es imprescindible auditar el código antes de ejecutarlo, especialmente en entornos compartidos o de producción.
- Solo polaco: no se han documentado capacidades en castellano ni en inglés, y la ventana de contexto no está publicada.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K u otros) que permitan verificar el rendimiento frente a otros modelos.
- El valor Łodyga 2,25 procede de tres ejecuciones únicas y sin republicación parcial; la varianza entre turnos (2,67 frente a 1,84) sugiere degradación notable en el segundo turno.
- Sin datos sobre sesgos, riesgo de alucinación ni estabilidad en producción; la ausencia de una licencia clara añade incertidumbre legal.
- Descargas y likes registrados en el Hub: 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v05-cov-400
- Repositorio de código de entrenamiento: https://github.com/adamo1139/OPRD-Link
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214

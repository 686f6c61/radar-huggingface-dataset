# SabaPivot/inkling2-mini-lens-translator

## Resumen

Inkling2-mini-lens-translator es un conjunto de traductores de lente (interpretability lens) desarrollado por SabaPivot para el modelo base thinkingmachines/Inkling-2-Mini, un modelo de Thinking Machines Lab cuya arquitectura ejecuta su núcleo tres veces («looped») mezclando los estados intermedios de forma distinta en cada pasada. El repositorio no contiene un modelo generativo nuevo, sino pesos accesorios que permiten leer conceptos intermedios del modelo base antes de que este emita su respuesta final.

El método entrena diez traductores de rango bajo sobre estados normalizados en capas concretas de las pasadas 2 y 3 del núcleo, de modo que las capas congeladas restantes puedan decodificar un concepto intermedio (por ejemplo, la palabra que rima o el resultado de un primer paso de razonamiento). El resultado declarado por el autor es una puntuación pública de 380/390 preguntas (97,50 % de media en los conjuntos A–D, con 507,1 s de ejecución) en la fase 1 del challenge «looped lens».

Es relevante ahora porque la interpretabilidad de modelos con bucles recurrentes internos es un problema abierto y este repositorio aporta pesos reproducibles con hash SHA-256 y una segunda variante con compuerta (`gated_v16i.safetensors`) para preguntas de dos pasos. El repo ocupa 3,5 GB en safetensors, tiene licencia MIT y va dirigido a investigadores de mecánica interpretable, no a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductores de lente de rango bajo (variante relativa del tuned lens afín) aplicados sobre estados normalizados de 10 localizaciones de lectura (capas 25–29, 34, 36, 38–40; pasadas 2 y 3 del núcleo) |
| Parametros totales | No disponible (el modelo base es thinkingmachines/Inkling-2-Mini; el repo ocupa 3,5 GB) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (`runon_dec05_c10adm.safetensors`, `gated_v16i.safetensors`) |

## Arquitectura y entrenamiento

El componente principal es un traductor por localización de lectura: para un estado normalizado `x = h/r`, con `r = sqrt(mean(h^2) + 1e-6)`, se aplica una corrección de rango bajo definida por las matrices `U` y `V`, un sesgo `c` y una escala `s`, según `z = s·r[x + (xU)V + c]`. Cada traductor se entrena con entropía cruzada más una penalización de margen frente a la respuesta final, de modo que las capas congeladas restantes de Inkling decodifiquen el concepto intermedio a partir de `z`. Siguiendo la propuesta J++, se descartan tokens sin letras ni dígitos durante el entrenamiento.

Las diez localizaciones de lectura se sitúan en capas tardías del núcleo: la pasada 2 usa las capas 13–17 y la pasada 3 las capas 10, 12, 14–16 (etiquetas 25–29, 34, 36, 38–40). Se entrenó con las particiones de entrenamiento de WebQuestions y SciQ, prompts al estilo WorkspaceBench siguiendo a Gurnee et al., y ejemplos escritos por el propio Inkling. La décima localización (pasada 2, capa 13) y el entrenamiento continuado sobre prompts de modulación dirigida elevaron las respuestas correctas de 4.353 a 4.409 sobre 5.198 casos locales, y las puntuaciones «hold-in-mind» de 184 a 207 sobre 246. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

La variante `gated_v16i.safetensors` es un traductor de dos pasos que actúa en las visitas 43, 44, 46 y 47, reentrenado sobre enunciados generados por código a partir de hechos de Wikidata y sobre preguntas WorkspaceBench de dos pasos escritas para otros modelos (mitad de ajuste). Se excluyeron del ajuste las filas que comparten respuesta o entidad con las preguntas públicas de WorkspaceBench de Inkling, y una prueba lineal sobre el estado normalizado selecciona entre el traductor original y el reentrenado cuando se dispara la compuerta.

## Capacidades

- Lectura de conceptos intermedios («lens readout») en estados tardíos del núcleo de Inkling-2-Mini antes de la emisión del token final.
- Predicción del concepto objetivo a partir de un voto agregado de diez localizaciones de lectura.
- Evaluación en preguntas de opción múltiple de los conjuntos públicos A–D del challenge looped lens.
- Soporte de preguntas de dos pasos mediante la variante con compuerta (`gated_v16i`).
- Filtrado de tokens sin letras ni dígitos, siguiendo J++.
- Capacidades multilingües, tool calling, agentes, visión, audio y modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Investigación de mecánica interpretable: inspeccionar qué concepto representa Inkling-2-Mini en capas tardías de las pasadas 2 y 3 antes de generar la respuesta final, para estudiar su razonamiento recurrente.
- Evaluación de representaciones verbales: usar los traductores para comprobar si una representación intermedia es verbalizable, replicando experimentos al estilo de Gurnee et al. sobre WorkspaceBench.
- Depuración de alucinaciones: comparar el concepto leído por la lente con el token emitido para detectar desviaciones entre el estado latente y la salida.
- Replicación del challenge looped lens: cargar `runon_dec05_c10adm.safetensors` con el hash SHA-256 indicado y reproducir la puntuación pública de 380/390 en los conjuntos A–D.
- Esrudio de preguntas de dos pasos: emplear `gated_v16i.safetensors` para seguir la cadena de conceptos en verificaciones intermedias (visitas 43, 44, 46 y 47).
- Análisis de rima y generación creativa: el caso documentado en la model card muestra la lectura de la palabra que rima en pareados escritos por Inkling, con 133 aciertos sobre 149 pareados retenidos fuera de entrenamiento.

## Benchmarks y rendimiento

| Dataset A | Dataset B | Dataset C | Dataset D | Aprobadas | Puntuación oficial | Tiempo de ejecución |
|---|---|---|---|---|---|---|
| 100/100 | 90/90 | 98/100 | 92/100 | 380/390 | 97,50 % | 507,1 s |

Otros resultados declarados por el autor, sin tabla pública de comparación con otros modelos:

- 56 respuestas correctas adicionales sobre 5.198 casos locales.
- 4.409 de 5.198 aciertos tras añadir la décima localización de lectura (frente a 4.353).
- Puntuación «hold-in-mind» de 207 sobre 246 con las diez localizaciones fijas y entrenamiento continuado (frente a 184).
- 133 de 149 pareados retenidos de entrenamiento con la rima correcta entre cinco opciones.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repo pesa 3,5 GB en safetensors; no es un modelo generativo completo y su inferencia requiere cargar además el modelo base thinkingmachines/Inkling-2-Mini.
- VRAM estimada para el repositorio de traductores: no disponible con precisión; por tamaño de archivo, el conjunto de pesos requiere varios GB de memoria junto con los estados de activación del modelo base.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y `huggingface_hub.hf_hub_download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la única medida publicada es el tiempo de ejecución de la fase 1 pública, 507,1 s para 390 preguntas.

## Comparativa con modelos similares

| Modelo | Tipo | Localizaciones | Puntuación pública | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SabaPivot/inkling2-mini-lens-translator | Traductor de lente (10 lecturas) | Capas 25–29, 34, 36, 38–40 | 380/390 (97,50 %) | MIT | Hugging Face |
| mlyang721/inkling2-gated-translator-lens | Traductor con compuerta | No disponible | No disponible | No disponible | Hugging Face |
| nick-rui/looped-lens-inkling2-mini | Restart translators | Todas las capas restantes | No disponible | No disponible | Hugging Face |
| Luciano665/residual-scream-looped-lens | Lente residual | No disponible | No disponible | No disponible | Hugging Face |

La model card cita además el trabajo de Goodfire sobre interpretación de Inkling 2 Mini, que lee a través de la coda, pero no proporciona cifras comparables.

## Limitaciones y advertencias

- Los traductores dependen de las etiquetas de capa y de la arquitectura exacta de Inkling-2-Mini; cualquier cambio de revisión del modelo base puede invalidar los pesos.
- No es un modelo generativo: solo produce lecturas intermedias y no responde preguntas por sí mismo.
- El entrenamiento se apoya en ejemplos generados por Inkling, lo que puede introducir sesgos específicos del modelo base y de los prompts de entrenamiento.
- En la variante `gated_v16i`, los umbrales de la compuerta se fijaron con las preguntas públicas de WorkspaceBench de Inkling; existe riesgo de sobreajuste a los conjuntos de evaluación.
- No se han documentado sesgos demográficos ni lingüísticos, ni idiomas soportados.
- Riesgo de alucinación de la lectura: la lente puede identificar conceptos plausibles pero incorrectos, como muestran los 10 fallos sobre 390 preguntas.
- Licencia MIT, pero el uso comercial está condicionado por la licencia del modelo base thinkingmachines/Inkling-2-Mini, no incluida en esta información.
- La model card está parcialmente truncada (sección final sobre `gated_v16i`), por lo que pueden faltar detalles de la variante con compuerta.

## Enlaces

- Hugging Face: https://huggingface.co/SabaPivot/inkling2-mini-lens-translator
- Pesos de la versión presentada: https://huggingface.co/SabaPivot/inkling2-mini-lens-translator/tree/f818df8b0d0f218fdcafe2c23ddbd5e160dcc596
- Modelo base: https://thinkingmachines.ai/news/inkling-2-mini/
- Tuned Lens (paper): https://arxiv.org/abs/2303.08112
- Leaderboard NDIF del challenge: https://ndif-looped-lens-challenge.hf.space/
- Goodfire, Interpreting Inkling 2 Mini: https://www.goodfire.com/research/interpreting-inkling-2-mini
- J++ Lens: https://github.com/safety-research/jpp_lens
- Gurnee et al., Verbalizable Representations: https://transformer-circuits.pub/2026/workspace/index.html
- WorkspaceBench: https://github.com/camila-blank/workspace-bench
- nick-rui, notas de commit: https://huggingface.co/nick-rui/looped-lens-inkling2-mini/commit/84dcbbf1dd7801ea99ef649ca1b74d78d1673a81
- mingly, model card: https://huggingface.co/mlyang721/inkling2-gated-translator-lens/blob/5bda620550c0227f5c1f586602c9b9a65a3b0c42/README.md
- Billy1900, descripción v5: https://github.com/Billy1900/looped-lens-challenge/blob/9fd976406a0e9a7bc819c841cb51b24e4b1e167f/README.md
- Residual Scream, model card: https://huggingface.co/Luciano665/residual-scream-looped-lens/blob/2c8263fb709a9a9dff6d5d70f8d43910142449f7/README.md

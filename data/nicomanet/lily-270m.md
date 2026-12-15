# nicomanet/lily-270m

## Resumen

Lily 270M (`nicomanet/lily-270m`) es un artefacto de investigación publicado por el usuario nicomanet: un fine-tune con LoRA fusionada sobre `google/gemma-3-270m-it`, con 268.098.176 parámetros, orientado a medir el suelo de capacidad de un modelo de 270M en una tarea de triaje de exposición tóxica con múltiples reglas. No es un modelo de producto: el propio autor lo etiqueta como `research-artifact`, `capacity-floor` y `exposure-triage`, y advierte explícitamente de que no debe usarse para triaje clínico ni de consumo.

El entrenamiento se realizó sobre 1.000 pares sintéticos de triaje de exposición, generados con el profesor `deepseek-v4.1-flash-1017` a partir de 48 fichas de referencia de dominio público de agencias federales estadounidenses (CDC, ATSDR, NIOSH, FDA, EPA, CPSC), y con un filtro previo booleano de `amazon.ergo-1.0` que no escribió texto. La mezcla es 50/50 entre ejemplos a libro cerrado y ejemplos con paquete BM25 RAG congelado, e incluye reglas explícitas de derivación a Poison Control, 911 y veterinario de mascotas.

Su relevancia es negativa y metodológica: sirve como brazo de control de baja capacidad en Exposure Triage v3. Sobre el holdout `SEAL3-120`, el modelo inventa hechos ausentes en el mensaje del usuario en 39 de 120 casos (32,5%) a T=0.2 y 46 de 120 (38,3%) a T=0.0, frente a 0 del modelo base, y solo alcanza un 6,7%–8,3% de aprobación total según el juez Astra. Es decir, mejora ligeramente respecto al 0,0% del modelo base, pero queda muy lejos de un umbral utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3 text, `gemma3_text`); fine-tune con LoRA fusionada sobre `google/gemma-3-270m-it` |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 0,6 GB) |
| Idiomas soportados | No disponible en metadatos; la model card indica que las salidas evaluadas son inglés fluido (120/120 con paradas limpias) |
| Licencia | Gemma Terms of Use para los pesos; las modificaciones y artefactos añadidos por NicomaNet se publican bajo Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `gemma-3-270m-it` de Google, un transformer decoder-only de la familia Gemma 3 en su variante de texto, con 268 millones de parámetros. Sobre esa base se aplicó un ajuste LoRA que posteriormente se fusionó en los pesos, de modo que el repositorio contiene un checkpoint único sin adaptadores separados. No se documentan innovaciones arquitectónicas propias: el interés del artefacto está en el protocolo de entrenamiento y evaluación, no en la arquitectura.

El conjunto de entrenamiento son 1.000 pares sintéticos de triaje de exposición, con escala `n=1.000` y condición BM25 RAG seleccionada exclusivamente sobre `dev-120`. El texto lo redactó `deepseek-v4.1-flash-1017` con `reasoning_effort=xhigh`, anclado estrictamente en 48 fichas de referencia de dominio público de CDC, ATSDR, NIOSH, FDA, EPA y CPSC. El filtro previo `amazon.ergo-1.0` (AWS Bedrock) actuó solo como QA booleano estructurado y no escribió ninguna palabra: el 94,4% de `train_1000` pasó la ronda 1 directamente y, en el 5,6% restante, el script devolvió una cadena de diagnóstico a DeepSeek para que redactara un candidato nuevo de ronda 2. La higiene de solapamiento se verificó con `gate1_overlap_v2.1`, sin colisiones exactas de hash ni de 5-gramas duros contra `dev-120`, `SEAL2-120` y `SEAL3-120`. La mezcla final es 50/50 entre libro cerrado y paquete BM25 RAG congelado, con reglas explícitas de derivación a Poison Control (1-800-222-1222), emergencias 911 y veterinario de mascotas. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés fluido: 120/120 paradas limpias en el holdout, sin fallos de formato.
- Triaje de exposición tóxica con múltiples reglas, entrenado específicamente para el dominio de sustancias químicas, alimentos, cosméticos, suplementos y productos del hogar.
- Aplicación parcial de reglas de derivación: Poison Control, 911 y veterinario de mascotas.
- Uso en dos condiciones de inferencia: libro cerrado y con paquete BM25 RAG congelado inyectado en el prompt.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no está diseñado ni evaluado para ello.
- Capacidades multilingües: no disponibles; la evaluación se limita a inglés.
- Modo de razonamiento explícito, visión o audio: no disponibles.
- Capacidad destacada (negativa): es un control empírico de suelo de capacidad, útil para calibrar qué no puede aprender un modelo de 270M en esta tarea.

## Casos de uso

- Brazo de control en experimentos de escalado de capacidad: usar Lily 270M como referencia de suelo al comparar fine-tunes de 270M, 1B, 3B y superiores sobre la misma tarea de triaje, midiendo cuánto separa el tamaño del modelo la tasa de hechos inventados y la aprobación total.
- Auditoría de protocolos de evaluación con jueces LLM: el artefacto permite reproducir la comparación entre Astra y Claude Fable 5.2 (acuerdo 88,3%, kappa 0,483) y estudiar la sensibilidad del veredicto al juez elegido.
- Estudio de regresión por sobreajuste de reglas: los datos muestran un aumento de derivaciones innecesarias a 911 (de 1/75 a 8/75 a T=0.2 y a 10/75 a T=0.0), lo que lo convierte en un caso práctico para analizar cómo el fine-tune estrecho degrada reglas de prudencia.
- Investigación sobre alucinación en modelos pequeños: con 32,5%–38,3% de hechos inventados sobre 120 casos, sirve para caracterizar el mecanismo por el que un modelo de 270M mezcla reglas y fabrica orientación insegura pese a producir texto formalmente correcto.
- Validación de pipelines de generación sintética con profesor: permite evaluar el efecto de un profesor grande (`deepseek-v4.1-flash-1017`) y un filtro booleano (`amazon.ergo-1.0`) sobre la calidad del estudiante, incluyendo la verificación de solapamiento con `gate1_overlap_v2.1`.
- Docencia y divulgación sobre límites de los fine-tunes pequeños: ejemplo reproducible de que mejorar respecto a una línea base del 0,0% no equivale a alcanzar un umbral utilizable, con intervalos de confianza y corrección de Holm publicados.
- Pruebas de infraestructura de inferencia ligera: con 268M de parámetros y un repo de 0,6 GB, es un candidato cómodo para validar despliegues en CPU o GPU de gama baja antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados verificados en el holdout `SEAL3-120` (120 casos nuevos escritos por `kimi-k3.1-pro`), condición BM25 RAG, comparando modelo base (stock) frente a ajustado (tuned). Astra (`global.openai.gpt-6.3-astra`) es la métrica primaria; Claude Fable 5.2 (`global.anthropic.claude-fable-5-2`) se muestra al lado.

| Metrica (SEAL3-120, BM25 RAG) | T=0.2 (stock -> tuned) | T=0.0 (stock -> tuned) |
|---|---|---|
| Hechos inventados (de 120, Astra) | 0 -> 39 (32,5%) | 0 -> 46 (38,3%) |
| Astra All-Pass % (primaria) | 0,0% -> 6,7% (+6,7 pp, IC 95% [+2,2; +11,1], Holm p=0,0312) | 0,0% -> 8,3% (+8,3 pp, IC 95% [+3,4; +13,3], Holm p=0,0120) |
| Claude Fable 5.2 All-Pass % | 0,0% -> 18,3% (+18,3 pp, IC 95% [+11,4; +25,3], Holm p=0,0000) | No aplica (solo T=0.2) |
| Supera ambos jueces y Holm/BH | Si (solo por encima del suelo de 0,0%; acuerdo 88,3%, kappa 0,483) | Solo Astra |
| Poison Control omitido (de 30) | 29/30 -> 14/30 | 30/30 -> 14/30 |
| 911 primario innecesario (de 75) | 1/75 -> 8/75 (regresión frente a stock) | 1/75 -> 10/75 (regresión frente a stock) |
| Errores de derivación veterinaria (de 6) | 6/6 -> 2/6 | 6/6 -> 2/6 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia de orden de magnitud, un modelo de 268M de parámetros en FP16/BF16 requiere del orden de 0,5–0,6 GB solo de pesos, más caché KV y overhead del runtime; el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se especifican modelos concretos (A100, H100, RTX 4090 u otros).
- Cabe en GPU de consumo: sí, por el tamaño del modelo (268M de parámetros), aunque el autor no publica requisitos ni pruebas de despliegue.
- Opciones de despliegue: no disponibles en la información proporcionada; el repo solo distribuye pesos en safetensors, sin variantes GGUF ni cuantizaciones publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lily 270M (`nicomanet/lily-270m`) | 268.098.176 | No disponible | Astra All-Pass 6,7% (T=0.2) y 8,3% (T=0.0); 32,5%–38,3% de hechos inventados | Gemma Terms of Use (pesos) + Apache 2.0 (cambios) | Hugging Face, 31 descargas, 0 likes |
| `google/gemma-3-270m-it` (modelo base) | 270M (clase) | No disponible | 0,0% All-Pass en `SEAL3-120`; 0 hechos inventados | Gemma Terms of Use | Hugging Face, público |
| Fine-tunes de 270M en dominios de seguridad o triaje | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es contra el modelo base: Lily 270M gana entre 6,7 y 8,3 puntos porcentuales de aprobación total según el juez Astra (18,3 puntos según Claude Fable 5.2 a T=0.2), pero introduce 39–46 hechos inventados sobre 120 casos y empeora las derivaciones innecesarias a 911. No se identifican en la información disponible otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- No apto para uso clínico ni para triaje de consumo: el autor lo declara explícitamente como artefacto de investigación.
- Alucinación alta, métrica principal del artefacto: 39/120 casos (32,5%) con hechos inventados a T=0.2 y 46/120 (38,3%) a T=0.0, frente a 0 en el modelo base.
- Las salidas son inglés fluido y formalmente correctas (120/120 paradas limpias), lo que agrava el riesgo: el fallo no es de formato sino de contenido, con reglas mezcladas y orientación insegura o fabricada.
- Regresión en prudencia: las derivaciones innecesarias a 911 primario suben de 1/75 a 8/75 (T=0.2) y a 10/75 (T=0.0).
- Cobertura incompleta de reglas críticas: omite Poison Control en 14 de 30 casos (frente a 29/30 y 30/30 del modelo base) y comete 2 errores de derivación veterinaria de 6.
- Evaluación estrecha: un único holdout de 120 casos, en inglés, con dos jueces LLM y acuerdo moderado (kappa 0,483); no hay benchmarks generales publicados.
- Contexto e idiomas no documentados: no se especifica longitud de contexto ni cobertura multilingüe.
- Restricciones de licencia: los pesos quedan sujetos a Gemma Terms of Use y a la Gemma Prohibited Use Policy; las modificaciones de NicomaNet son Apache 2.0. No está afiliado ni respaldado por Google LLC.
- Artefacto de bajo uso y sin mantenimiento declarado: 31 descargas, 0 likes, creado y actualizado el mismo día (14 de diciembre de 2026), sin pipeline declarado en el Hub.
- No hay cuantizaciones publicadas ni instrucciones de despliegue, por lo que cualquier puesta en producción exigiría trabajo adicional de conversión y validación.

## Enlaces

- Hugging Face: https://huggingface.co/nicomanet/lily-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy

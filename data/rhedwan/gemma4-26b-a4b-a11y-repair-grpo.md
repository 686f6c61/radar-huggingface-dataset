# rhedwan/gemma4-26b-a4b-a11y-repair-grpo

## Resumen

Gemma 4 26B-A4B HTML Accessibility Repair es un ajuste fino del modelo multimodal `google/gemma-4-26B-A4B-it` desarrollado por el usuario rhedwan para la competicion White Circle Halo (pista `ft-gemma`). El modelo esta especializado en una tarea muy concreta: recibir una seccion HTML del mundo real que contiene violaciones de accesibilidad WCAG y devolver esa misma seccion reparada dentro de un unico bloque de codigo `html`, preservando el texto visible, los enlaces, las imagenes, los controles de formulario y los atributos protegidos (`href`, `src`, `action`, `name`, `type`).

La relevancia del modelo radica en que el modelo base ya corrige violaciones WCAG cuando mantiene el DOM intacto, pero fallaba las comprobaciones de estructura HTML en el 57,8% de las secciones de test (391 de 676) al anadir elementos envolventes o atributos no solicitados. Este ajuste reduce esas fallas estructurales mediante un pipeline de dos etapas: un ReST-SFT verificado seguido de un GRPO offline on-policy. El resultado es un modelo que pasa de 256/676 reparaciones completas (37,9%) en el modelo base a 512/676 (75,7%) en el modelo ajustado sobre el conjunto de test held-out.

El modelo tiene 25.805.936.206 parametros totales (arquitectura MoE con 4B activos, segun el sufijo A4B del nombre base), se distribuye bajo licencia Apache 2.0, soporta multiples idiomas y su pipeline es `image-text-to-text`. El repositorio ocupa 51,6 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de google/gemma-4-26B-A4B-it) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (segun el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it` (revision fijada `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`), un transformer con mezcla de expertos (MoE) de 26B parametros totales y 4B activos. El ajuste se realizo con la herramienta Halo en dos etapas verificadas. La primera etapa, ReST-SFT (`gemma4-rsft-r1`), uso SFT con `train_on_completions_only: true`, `packing: true`, `max_length: 8192`, LoRA de atencion con `r=64` y `alpha=128`, tasa de aprendizaje `5e-5`, 2 epocas y 184 pasos empaquetados (635 s en 1x H200) sobre 2.775 reparaciones reales verificadas con `grade = 1.0` que cubren las 13 reglas WCAG del split de entrenamiento M2 (3.111 filas del dataset `rhedwan/halo-a11y-repair-dataset`). Esta etapa elevo la validacion de 67/91 (73,6%) a 81/91 (89,0%) y el `pass@8` de entrenamiento de 70,36% a 94,34%.

La segunda etapa, GRPO offline on-policy (`gemma4-rsft-grpo-r1`), genero 8 rollouts frescos desde `gemma4-rsft-r1/merged` con `temperature=0.8` y `top_p=0.95`, produciendo 24.888 completaciones calificadas offline por Chromium `axe-core` 4.14.1 y el verificador de estructura (M4 desactivado). De ahi se obtuvieron 657 grupos de contraste on-policy puros (5.256 completaciones). Una epoca de GRPO offline con `advantage_method: z_norm`, `policy_gradient_formulation: prob_weighted`, `kl_beta: 0.04`, tasa `5e-6`, LoRA de atencion `r=64`/`alpha=128`, 329 pasos y 2.586 s en 1x H200 redujo a la mitad las fallas estructurales restantes en validacion (de 6 a 3), con divergencia selectiva (`positive/kl_mean = 0.0024` frente a `negative/kl_mean = 0.0422`), alcanzando 84/91 (92,3%, +17/-0 frente al base, `p = 1.53e-5`). Como detalle de paridad, durante el entrenamiento se uso una plantilla no-thinking que preservaba las etiquetas think en los turnos del asistente; al fusionar los adaptadores en CPU (`merge_peft_adapters.py --streaming`) se restauro la `chat_template.jinja` original de Google, de modo que los llamadores estandar de vLLM y Transformers no necesitan plantilla personalizada.

## Capacidades

- Generacion de texto y reparacion de HTML accesible: recibe una seccion HTML con violaciones WCAG y devuelve la seccion reparada en un unico bloque `html`.
- Preservacion de contenido: mantiene texto visible, enlaces, imagenes, controles de formulario y atributos protegidos (`href`, `src`, `action`, `name`, `type`).
- Cobertura de reglas WCAG: entrena sobre 13 reglas, con resultados medidos en `select-name`, `image-alt`, `link-name`, `button-name`, `label`, `frame-title` y `aria-input-field-name`.
- Capacidades multimodales heredadas del modelo base (`image-text-to-text`).
- Soporte multilingue heredado del modelo base.
- Razonamiento y matematicas preservados: sin regresion en GSM8K ni MMLU tras el ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona el uso de etiquetas think en la plantilla de entrenamiento.

## Casos de uso

- Reparacion automatizada de accesibilidad en pipelines de CI/CD: el modelo puede integrarse como paso de correccion que recibe secciones HTML con violaciones detectadas por `axe-core` y devuelve el HTML reparado, reduciendo las fallas estructurales en un 64,2% frente al modelo base.
- Auditoria y remediacion de sitios web existentes: dado que el modelo alcanza un 91,1% de media macro-domain en 23 dominios no vistos, es adecuado para procesar secciones de sitios reales de dominios diversos sin reentrenamiento.
- Correccion de formularios y controles de acceso: la mejora en la regla `select-name` (de 2,6% a 43,4% de reparaciones completas) lo hace util para reparar selectores y etiquetas de formularios en aplicaciones web.
- Reparacion de imagenes y enlaces sin texto alternativo: con un 98,8% en `image-alt` y un 96,9% en `link-name` sobre el test held-out, es adecuado para tareas de remediacion masiva de contenido multimedia y navegacion.
- Generacion de HTML accesible en herramientas de autoria: puede usarse como validador-corrector en editores o CMS que generan HTML y necesitan garantizar conformidad WCAG antes de publicar.
- Procesamiento de contenido multilingue: al heredar el soporte multilingue del modelo base y mostrar resultados en dominios como `ekitistate.gov.ng` (100% de reparaciones completas), sirve para sitios en varios idiomas.
- Evaluacion de conformidad WCAG en produccion: combinado con `axe-core`, puede usarse para medir y corregir regresiones de accesibilidad en revisiones de codigo.

## Benchmarks y rendimiento

Resultados sobre el split de test held-out de 676 secciones no vistas (23 dominios no vistos), evaluado en 1x Modal H200 con vLLM en `bfloat16`, `--moe-backend triton`, CUDA graphs, greedy (`temperature=0`, `seed=42`, `max_tokens=4096`), calificado offline por Chromium `axe-core` 4.14.1 y el verificador de estructura HTML:

| Metrica | Base Gemma 4 26B-A4B | Modelo ajustado | Cambio |
|---|---:|---:|---:|
| Reparaciones completas (greedy, 676 filas) | 256/676 (37,9%) | 512/676 (75,7%) | +256 (+37,9 pp) |
| Nota media M1 (0-1) | 0,3627 | 0,7544 | +0,3917 (IC 95% +0,3541 a +0,4290) |
| Transiciones pareadas de reparacion completa | — | +260 ganadas / -4 perdidas | McNemar exacto p = 1,36e-71 |
| Media macro-domain (23 dominios no vistos) | 57,6% | 91,1% | +33,4 pp |
| Dominios con 100% reparaciones completas | 4/23 | 16/23 | +12 |
| 22 dominios fuera de thepihut.com (410 filas) | 252/410 (61,5%) | 400/410 (97,6%) | +148 (+36,1 pp) |
| Dominio nigeriano ekitistate.gov.ng (30 filas) | 28/30 (93,3%) | 30/30 (100,0%) | +2 (+6,7 pp) |
| Fallas de estructura (parseables) | 391 | 140 | -251 (-64,2%) |
| Penalizaciones por atajo de alt vacio (grade = 0,6) | 27 | 5 | -22 (-81,5%) |
| Secciones con nuevas violaciones axe | 1 | 0 | -1 |
| pass@4 muestreado a temp=1.0 (676 filas) | 39,6% | 93,0% (629/676) | +53,4 pp |

Reparaciones completas por regla en test held-out (greedy):

| Regla | Filas | Base | Modelo ajustado | Pareado (+/-) |
|---|---:|---:|---:|---:|
| select-name | 272 | 7 (2,6%) | 118 (43,4%) | +111/-0 |
| image-alt | 170 | 107 (62,9%) | 168 (98,8%) | +62/-1 |
| link-name | 163 | 81 (49,7%) | 158 (96,9%) | +80/-3 |
| button-name | 60 | 33 (55,0%) | 59 (98,3%) | +26/-0 |
| label | 48 | 33 (68,8%) | 47 (97,9%) | +14/-0 |
| frame-title | 21 | 21 (100,0%) | 21 (100,0%) | +0/-0 |
| aria-input-field-name | 1 | 0 (0,0%) | 0 (0,0%) | +0/-0 |

Comprobaciones de regresion de capacidad general (2x Modal H200, greedy, `temperature=0`, `seed=42`):

| Benchmark | Base | Modelo ajustado | Delta | Pareado (+/-) | McNemar exacto p |
|---|---:|---:|---:|---:|---:|
| GSM8K (1.319 problemas) | 96,59% (1.274/1.319) | 96,82% (1.277/1.319) | +0,23 pp | +6/-3 | 0,508 (n.s.) |
| MMLU (570 estratificados, 57 materias) | 74,74% (426/570) | 75,09% (428/570) | +0,35 pp | +7/-5 | 0,774 (n.s.) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 25,8B parametros totales y pesos safetensors en el repositorio de 51,6 GB, la inferencia en `bfloat16` requiere al menos el tamano de los pesos completos mas overhead; se recomienda consultar la documentacion del modelo base para estimaciones por cuantizacion.
- GPU recomendadas: el autor evaluo en 1x H200 (inferencia y entrenamiento) y 2x H200 (comprobaciones de regresion). La evaluacion uso vLLM con `--moe-backend triton` y CUDA graphs.
- Cabida en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (usado en la evaluacion con `bfloat16`, `--moe-backend triton`, greedy); Transformers (`AutoModelForImageTextToText`, `AutoTokenizer`); llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles de forma explicita; se documentan tiempos de entrenamiento (635 s para la etapa SFT y 2.586 s para la etapa GRPO en 1x H200) pero no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rhedwan/gemma4-26b-a4b-a11y-repair-grpo | 25,8B (4B activos) | no disponible | 75,7% reparaciones completas (test held-out) | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25,8B (4B activos) | no disponible | 37,9% reparaciones completas (test held-out) | Apache 2.0 | Hugging Face |
| Modelos comparables de reparacion HTML/WCAG | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La regla `select-name` sigue siendo el punto debil: solo el 43,4% de reparaciones completas en test held-out, frente a tasas superiores al 96% en el resto de reglas medidas.
- La regla `aria-input-field-name` no logro ninguna reparacion completa (0/1) en el conjunto de test.
- Persisten 140 fallas de estructura parseables en el test held-out (frente a 391 del base), por lo que el modelo aun puede anadir elementos o atributos no solicitados en algunos casos.
- Riesgo de alucinacion: no evaluado de forma explicita en la informacion proporcionada; al generar HTML, existe riesgo de introducir contenido o atributos no presentes en la entrada.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto del modelo base no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base `google/gemma-4-26B-A4B-it` y sus terminos de uso.
- El modelo se entreno y evaluo con una plantilla de chat concreta; aunque se restauro la plantilla original de Google al fusionar los adaptadores, los llamadores deben usar la `chat_template.jinja` estandar.
- La evaluacion se realizo con `axe-core` 4.14.1 y un verificador de estructura propio; los resultados pueden variar con otras versiones de herramientas de auditoria.
- El modelo esta especializado en reparacion de accesibilidad HTML; su uso fuera de esa tarea no esta validado mas alla de las comprobaciones de GSM8K y MMLU.

## Enlaces

- Hugging Face: https://huggingface.co/rhedwan/gemma4-26b-a4b-a11y-repair-grpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/rhedwan/halo-a11y-repair-dataset
- Repositorio Halo: https://github.com/whitecircle/halo
- Herramienta axe-core: https://github.com/dequelabs/axe-core

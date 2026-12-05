# xaviviro/Qwen3.5-0.8B-sintaxi-catala-20k-reforc2-MLX-4bit

## Resumen

El modelo `xaviviro/Qwen3.5-0.8B-sintaxi-catala-20k-reforc2-MLX-4bit` es una versión cuantizada a 4 bits en formato MLX del modelo base `xaviviro/Qwen3.5-0.8B-sintaxi-catala-20k-reforc2`, un ajuste fino de Qwen3.5-0.8B especializado en el análisis sintáctico escolar del catalán. Lo desarrolla Xavier Vinaixa Roselló (Sorensen AI) junto con Maria Sevilla Paris (Universitat de Barcelona), y su propósito es convertir una única oración en catalán en un análisis sintáctico estructurado en JSON (sujeto, predicado, complementos, voz e impersonalidad), sin instrucciones adicionales ni razonamiento intermedio.

El modelo resuelve un problema muy concreto: la anotación sintáctica automática de oraciones catalanas con el formato de la gramática escolar. Con 752 millones de parámetros y un repositorio de solo 0,4 GB, está pensado para ejecutarse localmente en Apple Silicon (M1 o posterior) mediante LM Studio o `mlx-lm`. La versión bf16 alcanza un 94,4 % de análisis exactos en la evaluación eval250 y un 96,7 % en una referencia manual de 30 oraciones, y la cuantización a 4 bits preserva esos resultados (94,4 % y 96,7 % respectivamente).

La relevancia actual radica en que demuestra que la destilación dirigida con pocos ejemplos bien seleccionados (8.141 ejemplos en total) puede superar al propio profesor en la tarea específica, y que un modelo de menos de mil millones de parámetros cuantizado a 4 bits puede ejecutarse en un portátil con latencias de 0,32–0,40 s por oración. Es, por tanto, un caso práctico de destilación eficiente aplicada a una lengua de recursos limitados como el catalán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste completo supervisado |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (q_bits 4, q_group_size 64, ~4,5 bits por peso); existe versión bf16 del modelo base |
| Idiomas soportados | catalán (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un ajuste completo (full fine-tuning) del modelo base `Qwen/Qwen3.5-0.8B`, un transformer decoder-only de 752 millones de parámetros. El entrenamiento se realizó con TRL `SFTTrainer` durante 3 épocas, con learning rate 2e-5 y schedule coseno, lotes de 16, precisión bf16 y pérdida calculada únicamente sobre la respuesta. La entrada es exclusivamente la oración, sin prompt de sistema ni instrucciones. El entrenamiento completo se ejecutó en una única NVIDIA L4 en 37 minutos.

El proceso de generación de datos combina destilación y refuerzo selectivo. Primero, el profesor Qwen3.8-27B (en modo razonante) genera oraciones con una estructura sintáctica solicitada y las analiza a ciegas; solo se conservan las análisis que pasan un validador determinista y coinciden con la estructura pedida, lo que produce 6.649 ejemplos (conjunto "20k"). Después se añade un primer refuerzo de 1.033 ejemplos centrados en CRV, impersonales, pronombres débiles y CPRED, y un segundo refuerzo de 459 oraciones escritas y anotadas con un modelo generalista (sin el profesor) para las categorías de error restantes: CC de cantidad, tiempo y causa, CPRED con CD, impersonales con "fer", verbos psicológicos, CI con "a" + persona, CRV, pasiva en futuro y predicado nominal con "estar", revisadas con un corrector y validadas con el mismo filtro. El total asciende a 8.141 ejemplos.

La cuantización se realizó con `mlx_lm.convert` (q_bits 4, q_group_size 64) a partir del modelo bf16, incluyendo los campos de texto tanto en el primer nivel como dentro de `text_config` para que los lean tanto `mlx-lm` como el motor MLX de LM Studio. La innovación técnica destacable es metodológica: la selección dirigida de ejemplos contra el volumen de datos, que permite que un modelo de 0,8B supere al profesor de 27B en la tarea específica.

## Capacidades

- Generación de análisis sintáctico escolar en catalán en formato JSON estructurado (sujeto, predicado, complementos, voz, impersonalidad).
- Identificación de sujeto (explícito o elíptico) con núcleo y marca de elisión.
- Clasificación del predicado (verbal o nominal) con núcleo y lista de complementos etiquetados por función (CD, CI, CC, CRV, CPRED, etc.).
- Detección de voz activa y pasiva, incluida la pasiva en futuro.
- Detección de oraciones impersonales, incluidas las construcciones con "fer".
- Manejo de pronombres débiles y verbos incoativos.
- Respuesta directa sin razonamiento intermedio ni prompt de sistema; temperatura 0 recomendada.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del catalán.
- Salida siempre en JSON válido (100 % en las evaluaciones reportadas).

## Casos de uso

- Anotación sintáctica masiva de corpus catalanes: el modelo procesa oraciones una a una a ~266 tokens/s y 0,32–0,40 s por oración en un M3 Max, lo que permite anotar corpus de decenas de miles de oraciones en horas en un solo portátil, con un 94,4 % de análisis exactos en la evaluación interna.
- Herramienta educativa para enseñanza de gramática catalana: integrado en una aplicación de escritorio o web, el alumno escribe una oración y recibe al instante el análisis escolar en JSON, que la interfaz puede renderizar como árbol sintáctico o tabla de funciones.
- Validación y control de calidad de anotaciones existentes: dado que la salida es JSON estructurado y determinista a temperatura 0, se puede usar como segundo anotador para detectar discrepancias en corpus ya etiquetados y marcar oraciones para revisión humana.
- Preprocesado para pipelines de PLN en catalán: el análisis sintáctico generado puede alimentar tareas posteriores como extracción de relaciones, resolución de correferencia o generación aumentada por estructura, sin depender de servicios en la nube.
- Despliegue local en entorno educativo o institucional sin conexión: al ocupar 0,44 GB y requerir ~0,42 GB de memoria activa, cabe en cualquier Mac con Apple Silicon y puede distribuirse con LM Studio sin infraestructura de servidor.
- Investigación en destilación de modelos: el repositorio incluye código, notebook y paper, por lo que sirve como caso reproducible para estudiar cómo la selección dirigida de datos (8.141 ejemplos) permite que un modelo de 0,8B supere a un profesor de 27B en una tarea acotada.
- Procesamiento por lotes en local para editoriales o medios: revisión automática de la estructura de oraciones en textos catalanes antes de publicación, con revisión humana posterior de los casos marcados como impersonales o CPRED, que son las categorías con menor precisión.

## Benchmarks y rendimiento

Resultados medidos a temperatura 0, entrada = solo la oración, mismo código de métricas (`common.avalua`):

| Modelo | eval250 · análisis exacto | F1 complementos | F1 funciones | sujeto | núcleo verbal | JSON válido | referencia manual (30) | test (300) |
|---|---|---|---|---|---|---|---|---|
| mini 20k + refuerzo (ronda anterior) | 80,8 | 87,4 | 90,1 | 97,2 | 97,2 | 100 | 83,3 | 93,0 |
| mini 20k + 2 refuerzos, bf16 | 94,4 | 97,4 | 98,0 | 99,6 | 97,2 | 100 | 96,7 | 94,0 |
| mini 20k + 2 refuerzos, MLX 4 bits | 94,4 | 96,7 | 97,8 | 99,6 | 98,4 | 100 | 96,7 | 93,7 |
| profesor Qwen3.8-27B (razonante) | 91,2 | 95,2 | 95,5 | 98,8 | 98,0 | 99,6 | 93,3 | no disponible |

Análisis exacto (%) por tipo de oración en eval250:

| Tipo de oración (n) | 20k + refuerzo | 20k + 2 refuerzos, bf16 | MLX 4 bits |
|---|---|---|---|
| CD (30) | 100 | 93 | 93 |
| CD+CI (20) | 85 | 100 | 100 |
| pronombres débiles (15) | 60 | 100 | 100 |
| predicado nominal (25) | 88 | 96 | 96 |
| voz pasiva (20) | 95 | 100 | 100 |
| impersonal (15) | 60 | 80 | 87 |
| CPRED (15) | 60 | 80 | 73 |
| CRV (15) | 80 | 100 | 100 |
| CC (50) | 78 | 92 | 94 |
| verbos incoativos (25) | 80 | 100 | 100 |
| sujeto elíptico (20) | 80 | 95 | 90 |

Velocidad y memoria medidas en MacBook Pro M3 Max:

| Runtime | Tiempo por oración | Primer token | Velocidad | Memoria |
|---|---|---|---|---|
| mlx-lm (Python) | 0,32–0,40 s | ~20 ms | ~266 tokens/s | 0,42 GB activos, 0,56 GB de pico |

## Requisitos de hardware

- VRAM/memoria estimada: ~0,42 GB activos y 0,56 GB de pico en inferencia MLX 4 bits (modelo de 0,44 GB en disco).
- GPU recomendadas: Apple Silicon M1 o posterior (probado en MacBook Pro M3 Max); no está pensado para GPU NVIDIA en esta versión MLX.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada; no requiere GPU dedicada.
- Opciones de despliegue: LM Studio (motor MLX 1.14.0 o superior) y `mlx-lm` (probado con 0.32.2). La versión bf16 del modelo base se puede ejecutar con `transformers`.
- Latencia y throughput: 0,32–0,40 s por oración, ~20 ms hasta el primer token y ~266 tokens/s en M3 Max, con oraciones procesadas una a una sin agrupar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | eval250 exacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-sintaxi-catala-20k-reforc2-MLX-4bit (este) | 752 M | no disponible | 94,4 % | Apache 2.0 | Hugging Face, LM Studio, mlx-lm |
| Qwen3.5-0.8B-sintaxi-catala-20k-reforc2 (bf16) | 752 M | no disponible | 94,4 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (profesor, razonante) | 27 B (no confirmado) | no disponible | 91,2 % | no disponible | no disponible |
| mini 20k + refuerzo (ronda anterior) | no disponible | no disponible | 80,8 % | no disponible | no disponible |

## Limitaciones y advertencias

- El 94,4 % en eval250 no es una medida independiente: las categorías de los dos refuerzos se eligieron mirando los errores en eval250, por lo que debe leerse como límite superior. La referencia manual de 30 oraciones, no usada para seleccionar nada, sube del 83,3 % al 96,7 %.
- Las categorías con peor rendimiento son CPRED (73 % en 4 bits, frente a 80 % en bf16), impersonales (87 %) y sujeto elíptico (90 %), lo que exige revisión humana en esos casos.
- La cuantización a 4 bits degrada ligeramente algunas métricas frente a bf16: F1 de complementos baja de 97,4 a 96,7, F1 de funciones de 98,0 a 97,8 y CPRED de 80 a 73, aunque mejora impersonales (80 a 87) y núcleo verbal (97,2 a 98,4).
- El modelo solo admite catalán y solo realiza análisis sintáctico escolar; no es un modelo generalista y no debe usarse para otras tareas de generación.
- Requiere entrada de una sola oración, sin prompt de sistema y con temperatura 0; usarlo de otra forma puede producir salidas no válidas.
- Riesgo de alucinación en estructuras sintácticas ambiguas o no vistas en el conjunto de entrenamiento, especialmente en las categorías con menor precisión.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías sobre la exactitud lingüística en dominios especializados.
- La versión MLX está atada al ecosistema Apple Silicon; para otros entornos hay que usar el modelo bf16 con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xaviviro/Qwen3.5-0.8B-sintaxi-catala-20k-reforc2-MLX-4bit
- Modelo base (bf16): https://huggingface.co/xaviviro/Qwen3.5-0.8B-sintaxi-catala-20k-reforc2
- Dataset: https://huggingface.co/datasets/xaviviro/sintaxi-catala-destillada-20k-reforc2
- Código y notebook: https://github.com/xaviviro/destillacio-sintaxi-catala
- Paper en ResearchGate: https://www.researchgate.net/publication/418265808
- DOI del paper: https://doi.org/10.13140/RG.2.2.21560.51204
- Perfil del autor: https://huggingface.co/xaviviro
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B

# ninachaubal/vorpal

## Resumen

Vorpal es una familia de modelos de lenguaje causal de Hugging Face (revisiones `v3` a `v5.5`) desarrollada por el usuario ninachaubal, cuyos pesos se compilan de forma analitica en Python en lugar de entrenarse. Todos los parametros se inicializan a cero y los circuitos compilados los escriben directamente, sin descenso de gradiente, sin datos de entrenamiento y sin pesos preentrenados copiados; solo se reutiliza el vocabulario del tokenizer de `bigcode/starcoder2-3b` (49.152 tokens). La revision actual (`v5.5`, etiqueta `main`) tiene 176,15 millones de parametros, de los cuales 33,70 millones son no nulos (19,1 %), y ocupa 676 MB.

El modelo pertenece a la linea de trabajo de programacion de espacio de pesos (weight-space programming) e interpretabilidad mecanistica, con una arquitectura MoE en bucle (looped MoE) de 28 bancos de 1792 dimensiones, con salida temprana estilo Ouro y 1.077 expertos ReGLU compilados. Su relevancia radica en que demuestra que un LM causal con capacidad funcional medible en tareas de matematicas, seguimiento de instrucciones y razonamiento puede construirse sin entrenamiento convencional, lo que lo convierte en una pieza de estudio para investigadores de interpretabilidad y compilacion de circuitos. Requiere ejecucion en `float32`, ya que `fp16` y `bf16` rompen el acarreo exacto en base 10 y los umbrales de busqueda de la atencion parabolica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE en bucle (28 bancos de 1792 dimensiones, `L8×3`, `L9×6` con salida temprana Ouro, 1.077 expertos ReGLU compilados) |
| Parametros totales | 176.149.636 (revision `v5.5`, `main`); `v5`: 133,5M; `v4`: 2,43B; `v3`: 1,14B |
| Parametros activos | No disponible (no se detalla cuantos expertos se activan por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (requiere `float32`; `fp16`/`bf16` rompen el comportamiento exacto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (tokenizer de `bigcode/starcoder2-3b` sujeto a BigCode OpenRAIL-M) |
| Formato de pesos | Safetensors (libreria `transformers`, `custom_code`) |

## Arquitectura y entrenamiento

Vorpal no se entrena: sus pesos se compilan analiticamente en Python mediante compiladores de circuitos. La revision `v5.5` emplea un MoE en bucle de 28 bancos con dimension 1792, con capas `L8×3` y `L9×6` provistas de salida temprana estilo Ouro y 1.077 expertos ReGLU compilados; los parametros no nulos suponen el 19,1 % del total (33,70M sobre 176,15M), sin tensores de relleno desde `v4`. El repositorio incluye pruebas de pureza AST y un componente denominado Vorpal Observatory en el codigo fuente alojado en GitHub.

No hay datos de entrenamiento, RLHF, DPO ni corpus asociados, dado que el proceso es de compilacion de circuitos sobre parametros inicializados a cero. Se reutiliza unicamente el vocabulario de `bigcode/starcoder2-3b` (49.152 tokens, tokenizacion de un solo digito para numeros). La ejecucion exige `float32` para preservar el acarreo exacto en base 10 y los umbrales de la atencion parabolica; el control de arquitectura identica con pesos gaussianos aleatorios puntua 0,0 % en DeepMind Math, MATH-500, AIME, HumanEval, GSM8K, BBH y GPQA Diamond, y 4,0 % en IFEval por un acierto vacuo de `no_comma`.

## Capacidades

- Generacion de texto causal con decodificacion codiciosa (`do_sample=False`).
- Razonamiento aritmetico y matematico basico y de nivel escolar, con resultados medibles en DeepMind Mathematics (Core-25: 54,2 %) y GSM8K (6,5 % 0-shot / 9,0 % 5-shot).
- Seguimiento de instrucciones verificables segun formato, medido en IFEval (43,3 % prompt-level / 57,2 % instruction-level estricto).
- Razonamiento multi-paso tipo BBH (93,8 % en Core-8 sobre 160 casos de guarda; 57,4 % en las 27 tareas).
- Generacion de codigo limitada, con HumanEval+ 12,8 % y MBPP+ 8,7 %.
- Capacidad de extrapolacion aritmetica medible aunque baja (DeepMind Mathematics Extrapolate: 7,7 %).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible como caracteristica declarada (solo se mide BBH).
- Capacidades multilingues: no disponible.
- Capacidades especiales: ninguna declarada (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el modelo permite inspeccionar circuitos compilados con pesos trazables a un compilador concreto, util para validar hipotesis sobre circuitos en MoE sin el ruido de un preentrenamiento masivo.
- Estudio de programacion de espacio de pesos: sirve como banco de pruebas para comparar circuitos compilados frente a pesos gaussianos aleatorios de la misma arquitectura, con la linea base documentada de 0,0 % en los benchmarks principales.
- Evaluacion de tecnicas de compilacion de circuitos aritmeticos: su rendimiento en DeepMind Mathematics Core-25 (54,2 %) y Extrapolate (7,7 %) permite medir mejoras de un compilador nuevo frente a la version anterior (`v5` con 5,0 % y 0,7 %).
- Docencia y demostracion de arquitecturas MoE en bucle: el modelo cabe en 676 MB y se ejecuta con `transformers` y `trust_remote_code=True`, lo que facilita su uso en aulas para ilustrar salida temprana y expertos ReGLU sin coste de entrenamiento.
- Pruebas de conformidad de formato en pipelines de evaluacion: IFEval a 43,3 %/57,2 % lo hace util como sujeto de control para validar harness de evaluacion de instrucciones verificables.
- Analisis de sensibilidad numerica en inferencia: su dependencia de `float32` permite estudiar el impacto de `fp16`/`bf16` en circuitos con acarreo decimal y umbrales de atencion, un caso de prueba para pipelines de cuantizacion.
- Exploracion de "guard" de regresion en releases de modelos: los chequeos de paridad de token-ID (24/24) y de coincidencia exacta (7/7) documentados sirven como plantilla para validar checkpoints compilados en CI.

## Benchmarks y rendimiento

Resultados publicados en la model card (`do_sample=False`, `float32`):

| Benchmark | Split | Random | `v3` (1,14B) | `v4` (2,43B) | `v5` (133,5M) | `v5.5` (176,1M) |
|---|---:|---:|---:|---:|---:|---:|
| DeepMind Mathematics (Core-25) | 500 | 0,0 % | — | — | 5,0 % (25) | 54,2 % (271) |
| DeepMind Mathematics (Extrapolate) | 300 | 0,0 % | — | — | 0,7 % (2) | 7,7 % (23) |
| BBH Core-8 | 2.000 / 160* | 0,0 % | — | 88,5 % | 95,4 % (2.000) | 93,8 % (160 guarda)* |
| BBH All 27 Tasks (27×40) | 1.080 | 0,0 % | 1,6 % | 46,6 % | 57,4 % (620) | 57,4 % (`v5`)† |
| Google IFEval (Prompt / Inst Strict) | 541 / 834 | 4,0 % / 13,2 % | — | 6,8 % / 13,9 % | 43,3 % / 57,2 % | 43,3 % / 57,2 % |
| GPQA Diamond | 198 | 0,0 % | — | 0,0 % | 25,8 % (51) | 25,8 % (51) |
| ARC-Challenge | 200 | 0,0 % | 0,0 % | 22,0 % | 25,5 % (51) | 25,5 % (`v5`)† |
| MMLU-Pro (10-way) | 200 | — | — | 10,5 % | 13,5 % (27) | 13,5 % (`v5`)† |
| HumanEval+ (EvalPlus) | 164 | 0,0 % | 13,4 % | 12,2 % | 12,8 % (21) | 12,8 % (21) |
| MBPP+ (EvalPlus) | 378 | — | 6,6 % | 7,9 % | 8,7 % (33) | 8,7 % (33) |
| GSM8K (0-shot / 5-shot) | 200 / 100 | 0,0 % | 6,5 % / 9,0 % | 6,5 % / 9,0 % | 6,5 % / 9,0 % | 6,5 % / 9,0 % |
| MATH-500 (Full) | 500 | 0,0 % | 3,6 % | 4,0 % | 4,0 % (20) | 4,0 % (20, flex 4,2 %) |
| AIME 2024+2025 | 60 | 0,0 % | — | 0,0 % | 0,0 % (0) | 0,0 % (0) |

\* Las celdas en negrita de `v5.5` se ejecutaron sobre `checkpoints/vorpal-v5.5`. † Valores heredados de `v5` bajo la comprobacion de paridad de token-ID `24/24` y la guarda de no regresion `7/7`.

## Requisitos de hardware

- VRAM estimada en `float32`: alrededor de 700 MB para los pesos de `v5.5` (676 MB) mas activaciones y KV cache, lo que situa la inferencia completa por debajo de 1,5 GB en configuraciones modestas.
- Revisiones anteriores: `v5` unos 514 MB; `v3` unos 4,3 GB; `v4` unos 9,1 GB en `float32`, requiriendo GPUs de mayor capacidad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para `v5.5`; para `v4` se necesita una gama alta (A100, H100) o cuantizacion no disponible, dado el requisito de `float32`.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 y superiores para `v5.5`; `v3` y `v4` superan la VRAM tipica de gamas medias.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la ruta documentada. No se documentan vLLM, llama.cpp, Ollama ni TGI; ademas, la dependencia estricta de `float32` descarta las rutas de cuantizacion habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos externos de la misma categoria. Comparativa interna entre revisiones:

| Revision | Parametros | No nulos | Tamano | DeepMind Math Core-25 | BBH Core-8 | HumanEval+ | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| `v3` | 1,14B | no disponible | 4,3 GB | no disponible | no disponible | 13,4 % | Apache 2.0 |
| `v4` | 2,43B | no disponible | 9,1 GB | no disponible | 88,5 % | 12,2 % | Apache 2.0 |
| `v5` | 133,5M | no disponible | 514 MB | 5,0 % | 95,4 % | 12,8 % | Apache 2.0 |
| `v5.5` | 176,15M | 33,70M (19,1 %) | 676 MB | 54,2 % | 93,8 % | 12,8 % | Apache 2.0 |

## Limitaciones y advertencias

- No se ha entrenado con datos: no hay conocimiento mundial aprendido, por lo que el rendimiento fuera de tareas compiladas (MMLU-Pro 13,5 %, ARC-C 25,5 %, AIME 0,0 %) es muy bajo y no es apto para uso general.
- Requisito obligatorio de `float32`: usar `fp16` o `bf16` rompe el acarreo decimal exacto y los umbrales de atencion, invalidando el comportamiento documentado.
- Riesgo de alucinacion alto fuera de los dominios compilados; el control aleatorio marca 0,0 % en la mayoria de benchmarks, lo que indica que la capacidad proviene integramente de los circuitos.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que impide evaluar su comportamiento multilingue o en conversaciones largas.
- Restriccion de licencia: el modelo y los pesos son Apache 2.0, pero los ficheros del tokenizer (`tokenizer.json`, `tokenizer_config.json`) heredan la licencia BigCode OpenRAIL-M, que impone restricciones de uso adicionales.
- Requiere `trust_remote_code=True` y `custom_code`, lo que implica ejecutar codigo del repositorio; conviene auditar antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes y se creo el 2027-01-01, por lo que no cuenta con validacion comunitaria.
- Los valores de `v5.5` en ARC-Challenge, MMLU-Pro y BBH All 27 se heredan de `v5` bajo chequeos de paridad, no se re-ejecutaron de forma independiente.
- No se documentan magnitudes de cuantizacion disponibles; en la practica el modelo exige precision completa, lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/vorpal
- Repositorio GitHub (codigo fuente, compiladores, pruebas de pureza AST y Vorpal Observatory): https://github.com/ninachaubal/vorpal
- Tokenizer reutilizado: https://huggingface.co/bigcode/starcoder2-3b

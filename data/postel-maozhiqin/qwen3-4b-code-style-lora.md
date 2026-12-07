# postel-MaoZhiqin/qwen3-4b-code-style-lora

## Resumen

qwen3-4b-code-style-lora es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3-4B por el autor postel-MaoZhiqin (毛治钦, Leo Postel). No es un modelo completo, sino un ajuste fino supervisado (SFT) de bajo rango que modifica exclusivamente el estilo de escritura de los bloques de codigo generados por el modelo base, sin alterar el texto explicativo que los rodea. Su objetivo es homogeneizar la forma en que Qwen3-4B escribe funciones utilitarias en Python, C++, Kotlin y C#.

El adaptador resuelve un problema muy concreto: la inconsistencia estilistica en las anotaciones de tipo y el manejo de casos borde en el codigo generado. Concretamente, fuerza el uso de tipos abstractos para los parametros (por ejemplo, `collections.abc` y `numbers` en Python, tipos nativos en el resto de lenguajes), tipos concretos para los valores de retorno, tratamiento explicito de entradas vacias, division por cero y numeros negativos, y la produccion de una implementacion completa en lugar de fragmentos de ejemplo.

Es relevante por su caracter acotado y transparente: el autor documenta con claridad que el adaptador no mejora la capacidad de programacion del modelo base, solo la presentacion del codigo. Con 516 muestras de entrenamiento y un unico objetivo estilistico, es un ejemplo de ajuste fino quirurgico y de bajo coste (entrenado en una GPU de consumo AMD Radeon RX 7900 XT bajo ROCm) orientado a equipos que necesiten salidas de codigo homogeneas en pipelines automatizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | no disponible para el adaptador; el modelo base Qwen3-4B tiene 4 mil millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max_length de entrenamiento); contexto del base segun Qwen3-4B |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | zh, en (validado solo con prompts en chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), combinable con el base |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=16, alpha=32 y dropout=0.05 sobre los modulos de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo Qwen3-4B. El entrenamiento se realizo durante 5 epocas (258 pasos por epoca, 1290 pasos de optimizacion totales) con un batch efectivo de 2 (per_device=1, gradient_accumulation=2), learning rate de 2e-4 y longitud maxima de 2048 tokens. Se empleo perdida assistant-only, es decir, solo se calcula el error sobre los turnos del asistente. El stack fue transformers 5.x, peft 0.21 y trl 1.17, ejecutado en una AMD Radeon RX 7900 XT con ROCm.

El dataset consta de 516 pares (question, answer) en los que el prompt del usuario es una necesidad en chino y la respuesta es una version estilizada: el modelo base genero primero la respuesta y despues solo se reescribieron los bloques de codigo al estilo objetivo, manteniendo intacto el texto explicativo. La cobertura tematica se limita a funciones utilitarias pequenas (manipulacion de cadenas, operaciones numericas, iterables, E/S de ficheros) en Python, C++, Kotlin y C#. No se aplico RLHF ni DPO, ni se realizo particion de validacion, early stopping o seleccion del mejor checkpoint.

## Capacidades

- Generacion de codigo en Python, C++ y Kotlin, y C# con la salvedad de que a veces produce fragmentos sin `using` y por tanto no compilables directamente.
- Aplicacion de un estilo uniforme de anotacion de tipos: tipos abstractos en parametros y tipos concretos en retornos.
- Tratamiento explicito de casos borde en el codigo generado: entradas vacias, division por cero y valores negativos.
- Generacion de docstrings en las salidas de Python.
- Produccion de implementaciones completas dentro de un unico bloque de codigo, en lugar de multiples fragmentos de ejemplo.
- Conversacion multi-turno y generacion de texto heredadas del modelo base Qwen3-4B.
- Soporte de modo thinking del base, aunque el ejemplo de uso de la model card lo desactiva con `enable_thinking=False`.
- Capacidades multilingues limitadas a chino e ingles, con validacion unicamente sobre prompts en chino.

## Casos de uso

- Estandarizacion de code review automatizado: el adaptador permite que un pipeline de generacion de sugerencias de codigo produzca salidas con un estilo de tipos homogeneo, lo que simplifica la revision y reduce ruido en los diffs propuestos.
- Generacion de utilidades de cadena y conversion en proyectos con convenciones estrictas: el modelo aplica sistematicamente tipos abstractos en parametros y concretos en retornos, util para equipos que exigen esa convencion en Python.
- Scaffolding de funciones pequenas en C++ y Kotlin: para tareas de manipulacion de contenedores, conversion de tipos o E/S de ficheros, el adaptador entrega una implementacion unica y completa con manejo de casos borde.
- Generacion de ejemplos didacticos: las salidas incluyen tratamiento explicito de entradas vacias y division por cero, lo que las hace adecuadas para materiales de formacion que ensenen buenas practicas defensivas.
- Prototipado rapido de utilidades en C#: aunque el autor advierte de la posible ausencia de `using`, el adaptador sirve para generar esqueletos de funciones que despues se completan manualmente.
- Homogeneizacion de asistentes de codigo internos: al ser un adaptador ligero (0,1 GB) sobre Qwen3-4B, puede desplegarse junto al base en un asistente conversacional que responda en chino con codigo de estilo consistente.
- Generacion de docstrings en Python: el adaptador anade docstrings a las funciones generadas, lo que facilita la documentacion automatica de utilidades internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparaciones cualitativas entre el base y el adaptador en el repositorio de entrenamiento (`eval/results/`), reproducibles con `python eval/compare_langs.py` y `python eval/compare_style.py`, pero no aporta cifras numericas ni metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen3-4B. En fp16 el base requiere del orden de 8 GB, y el adaptador anade una cantidad marginal (repo de 0,1 GB).
- GPU recomendadas: el adaptador se entreno en una AMD Radeon RX 7900 XT (20 GB) bajo ROCm; para inferencia del base en fp16 es suficiente una GPU con 8-10 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para el base en fp16, y en configuraciones menores si se cuantiza el base (aunque la cuantizacion del adaptador no esta documentada).
- Opciones de despliegue: transformers + peft (metodo documentado con `merge_and_unload`), y en principio cualquier stack compatible con el base Qwen3-4B (vLLM, llama.cpp, Ollama, TGI) tras fusionar el adaptador, si bien la model card solo documenta la via transformers/peft.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3-4b-code-style-lora | adaptador sobre 4B | 2048 (entrenamiento) | LoRA SFT de estilo | apache-2.0 | Solo modifica estilo de bloques de codigo; no mejora capacidad |
| Qwen/Qwen3-4B (base) | 4B | segun base | modelo completo | apache-2.0 | Capacidad de codigo original, sin estilo uniforme |
| Adaptadores LoRA de code-generation genericos | variable | variable | LoRA | variable | Orientados a mejorar capacidad, no a homogeneizar estilo |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador solo unifica el formato del codigo; no mejora la correccion ni la capacidad de programacion del modelo base.
- La distribucion de entrenamiento se limita a funciones utilitarias pequenas; clases, codigo asincrono, peticiones de red y problemas algoritmicos quedan fuera de distribucion y pueden degradarse o provocar APIs inventadas.
- Las salidas en C# pueden carecer de directivas `using` y no ser compilables como fichero completo.
- No se realizo particion de validacion, early stopping ni seleccion del mejor checkpoint; las 5 epocas son un valor empirico.
- Solo se valido con prompts en chino, pese a que la model card declara zh y en como idiomas.
- Riesgo de alucinacion heredado del base, especialmente en dominios fuera de distribucion.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B.

## Enlaces

- Hugging Face: https://huggingface.co/postel-MaoZhiqin/qwen3-4b-code-style-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- GitHub del autor: https://github.com/re-ITRT

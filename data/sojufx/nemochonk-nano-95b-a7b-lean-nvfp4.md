# sojufx/NemoChonk-Nano-95B-A7B-Lean-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Lean-NVFP4 es una variante cuantizada en NVFP4 del modelo Mistral 5 Nano (NemoChonk Nano 95B-A7B), un transformer de mezcla de expertos (MoE) de 95.000 millones de parámetros totales y 7.000 millones activos, publicado por el usuario sojufx sobre los pesos base de mistralai/NemoChonk-Nano-95B-A7B-Preview y el fine-tune detectivevoke/Mistral-5-Nano-Concise. El objetivo de esta publicacion es reducir el numero de tokens de razonamiento consumidos durante la inferencia (un 58-59% menos en las pruebas del autor) manteniendo una precision casi identica, de modo que un mismo trabajo termine unas 2,4 veces antes en tiempo de generacion.

El autor no ha entrenado ningun modelo: ha interpolado linealmente el 75% de la diferencia entre el fine-tune Concise v2 y los pesos originales de Mistral (312 matrices del tronco en BF16) y ha empaquetado el resultado en el formato NVFP4 de su build previo, pensado para GPUs Blackwell con SM121 (NVIDIA DGX Spark y GB10). En una unica DGX Spark mide 88-89 tok/s con un usuario y 205-209 tok/s con cuatro usuarios, con 1M de contexto, vision y tool calling activos. Es relevante ahora porque ofrece una receta reproducible de despliegue de un MoE de 95B en hardware de escritorio para centros de datos compacto, con licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados, encoder de vision y drafter MTP |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (7.000 millones) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; tronco y matrices modificadas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other" en Hugging Face) |
| Formato de pesos | Formato consolidado de Mistral (`params.json`, `tekken.json`), 66 GB |

## Arquitectura y entrenamiento

Se trata de un transformer de tipo MoE con 95B de parametros totales y 7B activos por token, lo que aproximadamente multiplica por 13,5 la capacidad de parametros frente al coste computacional de un 7B denso. El checkpoint incluye encoder de vision, cabecera de salida y drafter MTP (multi-token prediction) para decodificacion especulativa. Los expertos enrutados estan almacenados en NVFP4 (formato de punto flotante de 4 bits de NVIDIA para Blackwell) mientras que el tronco y las 312 matrices modificadas permanecen en BF16; el layout de tensores sigue el de la build NVFP4 previa del autor.

No hay entrenamiento adicional en este checkpoint: la variante Lean se construye interpolando pesos con la formula `Lean = original + 0,75 x (Concise v2 - original)` sobre 312 matrices del tronco, partiendo del fine-tune Mistral-5-Nano-Concise de detectivevoke (que a su vez ajusto el modelo original de Mistral). El 75% se eligio porque el 100% de la fuerza Concise reducia demasiado la fiabilidad en tareas de codigo de varios pasos (16 de 18 correctas con 0,75 frente a 18 de 18 con el 75% combinado). No se incorporan datos de preentrenamiento, RLHF ni DPO propios de esta version.

## Capacidades

- Generacion de texto y razonamiento en modo conciso ("thinking mode" reducido): consume un 58-59% menos de tokens en razonamiento segun las pruebas del autor.
- Generacion de codigo: 156 de 164 tareas HumanEval correctas en la configuracion del autor; soporta tareas de codigo multi-paso.
- Matematicas: 59 de 60 preguntas GSM8K correctas.
- Tool calling / function calling: 64 de 64 llamadas correctas en la prueba del autor.
- Capacidades multimodales: incluye encoder de vision segun el checkpoint.
- Contexto largo de hasta 1M de tokens.
- Decodificacion especulativa mediante drafter MTP incluido en el checkpoint.
- Compatible con `reasoning_effort: high` y parametros de muestreo recomendados por Mistral (temperature 1.0, top_p 1.0, min_p 0.005).
- Idiomas soportados: no disponible.

## Casos de uso

- Asistentes de codigo en local sobre DGX Spark: con 1M de contexto y decodificacion especulativa, el modelo puede recibir repositorios completos y responder en aproximadamente 2,4 veces menos tiempo de generacion que la version original, adecuado para revisiones de codigo y generacion de parches.
- Atencion al cliente multi-turno con contexto largo: la ventana de 1M tokens permite mantener historiales extensos y documentos de referencia sin truncado.
- Agentes autonomos con tool calling: las 64 llamadas de la prueba del autor, todas correctas, permiten encadenar pasos con herramientas en flujos multi-step.
- Analisis de documentos con imagenes: el encoder de vision permite extraer informacion de capturas, tablas o diagramas junto a texto.
- Razonamiento matematico asistido: con 59/60 en GSM8K y modo conciso, sirve para resolución paso a paso con menor consumo de tokens y por tanto menor coste por consulta.
- Despliegue en infraestructura Blackwell de borde: 4 usuarios simultaneos a 205-209 tok/s en una sola DGX Spark es suficiente para entornos de desarrollo interno o prototipos de producto.
- Evaluacion y experimentacion con tecnicas de reduccion de razonamiento: el checkpoint es un punto de control reproductible para estudiar el compromiso entre tokens usados y precision en MoE cuantizados en NVFP4.

## Benchmarks y rendimiento

Pruebas del autor a temperatura 0 con `reasoning_effort: high`, una ejecucion por pregunta en su DGX Spark (original el 23 de diciembre de 2026, Lean el 25 de diciembre de 2026):

| Prueba | Original | Lean | Tokens |
|---|---:|---:|---:|
| HumanEval (164 tareas de codigo) | 159 correctas, 218.771 tokens | 156 correctas, 90.268 tokens | -59% |
| GSM8K (60 preguntas de mates) | 59 correctas, 16.027 tokens | 59 correctas, 6.687 tokens | -58% |
| Tool calls (64) | no ejecutado | 64 correctas, 2.073 tokens | no disponible |

Rendimiento en una DGX Spark con la receta del autor, temperatura 0, 512 tokens de salida: 88-89 tok/s con un usuario y 205-209 tok/s con cuatro usuarios (codigo y prosa, 25 de diciembre de 2026). Aunque los tok/s son similares al original, al consumir un 58% menos de tokens los trabajos terminan unas 2,4 veces antes en tiempo de escritura.

## Requisitos de hardware

- 66,2 GB de pesos: en NVFP4 con tronco BF16 cabe en una GPU con 128 GB de memoria unificada como la DGX Spark (GB10) o en GPU de datacenter con >= 80 GB si el tronco BF16 y el encoder de vision se acomodan en la misma unidad.
- GPU recomendadas: NVIDIA DGX Spark / GB10 (SM121) como objetivo declarado; no se confirma compatibilidad con GPUs anteriores a Blackwell porque los expertos usan NVFP4 y el motor propio de Mistral no carga este layout todavia.
- No cabe en GPUs de consumo clasicas (RTX 4090 de 24 GB) dado el tamano de 66 GB; haria falta cuantizacion adicional, no disponible en este checkpoint.
- Opciones de despliegue: la receta del autor en github.com/sojufx/Mistral5-Nano-Lean-NVFP4-DGX-Spark, que construye todo lo necesario. No consta soporte para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento medido: 88-89 tok/s (1 usuario) y 205-209 tok/s (4 usuarios) en una DGX Spark; latencias por peticion no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Lean-NVFP4 (este) | 95B totales / 7B activos | 1M | HumanEval 156/164, GSM8K 59/60, 64/64 tool calls | Mistral 5 Ecosystem Open-Weight License | Hugging Face y receta en GitHub |
| NemoChonk-Nano-95B-A7B-Preview (original) | 95B / 7B | 1M | HumanEval 159/164, GSM8K 59/60; 58-59% mas tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| detectivevoke/Mistral-5-Nano-Concise | 95B / 7B | 1M | no disponible en la informacion | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95B / 7B | 1M | no disponible en la informacion | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

## Limitaciones y advertencias

- Compromiso de precision: Lean acerto 3 tareas de codigo HumanEval menos que el original (156 frente a 159); el autor indica que podria ser azar dado el tamano de la prueba o una perdida real en codigo dificil.
- Ningun entrenamiento propio: la interpolacion de pesos puede degradar comportamientos no medidos en HumanEval, GSM8K y tool calls.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; como cualquier modelo de 7B activos conviene verificar salidas en produccion.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License impone condiciones especificas para negocios de Model-as-a-Service y para empresas con mas de 1.000 millones de dolares de ingresos; revisar LICENSE.md antes de uso comercial.
- Compatibilidad de despliegue limitada: el layout NVFP4 de expertos no lo carga el motor oficial de Mistral todavia y no consta soporte en vLLM, llama.cpp u Ollama; hay que usar la receta del autor.
- Tamano de 66,2 GB impide ejecucion en GPU de consumo; requiere hardware Blackwell o memoria unificada de 128 GB.
- Los resultados de benchmarks son del autor, con una sola ejecucion por pregunta a temperatura 0, sin intervalos de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Lean-NVFP4
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fine-tune Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Build NVFP4 previa del autor: https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Receta de despliegue en DGX Spark: https://github.com/sojufx/Mistral5-Nano-Lean-NVFP4-DGX-Spark
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
- Model card original de Mistral: README.upstream.md dentro del repositorio de Hugging Face

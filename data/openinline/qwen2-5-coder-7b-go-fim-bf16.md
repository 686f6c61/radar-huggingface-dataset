# OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16

## Resumen

OpenInline Go FIM 7B es un ajuste fino del modelo base Qwen2.5-Coder-7B, desarrollado por OpenInline, especializado en completado de codigo Go mediante la modalidad fill-in-the-middle (FIM). El modelo recibe texto a ambos lados del cursor y predice la insercion intermedia, lo que lo hace adecuado para integrarse en editores de codigo que necesitan sugerencias contextuales en linea. Se publica en formato BF16 como checkpoint autonomo y sirve de base para las versiones cuantizadas del proyecto (MLX-8bit, MLX-4bit y GGUF).

La arquitectura subyacente es un transformer decoder-only Qwen2 con 7.615.616.512 parametros totales (aproximadamente 7,6 mil millones), heredada integramente de Qwen2.5-Coder-7B. El ajuste se realizo mediante LoRA sobre las proyecciones de atencion de las capas 16 a 27, que posteriormente se fusionaron en el checkpoint final en FP32 y se redondearon a BF16. El resultado es un modelo experimental (version v0.1.0-rc1) orientado exclusivamente a la tarea FIM en Go, no a conversacion general.

Su relevancia radica en que demuestra un flujo de especializacion ligero y reproducible: con solo 4.325.376 parametros entrenables sobre una base congelada y una pasada sobre 20.000 huecos seleccionados del dataset Go Fix SFT, se obtiene una mejora medible en la tasa de inserciones exactas frente al modelo base. La licencia Apache 2.0 facilita su adopcion comercial, aunque el modelo hereda las limitaciones y atribuciones del Qwen original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); MLX-8bit, MLX-4bit y GGUF en repos hermanos |
| Idiomas soportados | no disponible (especializado en codigo Go) |
| Licencia | Apache 2.0 (con licencia Qwen original y aviso de atribucion) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B Base, un transformer decoder-only denso con atencion causal estandar. El ajuste consistio en un LoRA de rango 16 y alpha 32 aplicado a las proyecciones query, key, value y output de las capas 16 a 27, manteniendo la base congelada en BF16. Se entreno durante una pasada sobre 20.000 huecos seleccionados del dataset sumpterc/go-fix-sft, con un total de 4.325.376 parametros FP32 entrenables. La validacion sobre 453 huecos selecciono el paso 320 como checkpoint final.

La fusion se realizo en 48 matrices de atencion en FP32, redondeando una sola vez a BF16; los embeddings de entrada y la cabeza de salida se mantuvieron separados. El entrenamiento uso atencion eager, microbatches de 2 y semilla 702, con validacion en los pasos 0, 160 y 320. La innovacion principal no es arquitectonica sino de flujo: un ajuste LoRA muy ligero y reproducible que especializa un modelo de codigo general en una tarea FIM concreta para un lenguaje, con trazabilidad completa del dataset y del proceso en el repositorio de entrenamiento.

## Capacidades

- Completado fill-in-the-middle de codigo Go: genera la insercion entre un prefijo y un sufijo delimitados por las etiquetas FIM de Qwen (fim_prefix, fim_suffix, fim_middle).
- Prediccion de expresiones, operandos y fragmentos cortos de codigo con preservacion de espacios en blanco.
- Especializacion en correccion y completado de huecos en proyectos Go reales, entrenado sobre 20.000 huecos seleccionados.
- Uso sin plantilla de chat y con decodificacion greedy, tal como indica la model card.
- Compatibilidad con Transformers, MLX-LM y llama.cpp (mediante las versiones cuantizadas del proyecto).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado en editores de codigo: el modelo recibe el texto antes y despues del cursor y sugiere la insercion intermedia, integrandose en el flujo de OpenInline u otros editores que soporten FIM. Es su proposito principal y el escenario para el que fue entrenado.
- Correccion de huecos en refactorizaciones: dado un fragmento Go con una parte eliminada o pendiente, el modelo propone el codigo que falta respetando el contexto circundante.
- Generacion de operandos y expresiones en lineas incompletas: util para completar sumas, llamadas a funciones o asignaciones a partir del sufijo ya presente.
- Asistencia en pipelines de CI sobre codigo Go: puede emplearse para sugerir parches o completar fragmentos en herramientas internas, aunque requiere revision humana por el riesgo de APIs inventadas.
- Prototipado de asistentes de codigo especializados: sirve como base para experimentar con FIM en otros lenguajes mediante nuevos ajustes LoRA sobre el mismo esqueleto.
- Despliegue local en estaciones de trabajo: las variantes MLX-8bit y MLX-4bit permiten ejecucion en equipos Apple Silicon, y la GGUF en llama.cpp, facilitando pruebas sin infraestructura de GPU dedicada.
- Investigacion sobre especializacion ligera: el modelo y su repositorio de entrenamiento documentan un flujo reproducible de LoRA sobre base congelada con validacion por pasos, util para estudiar tecnicas de ajuste eficiente.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el modelo base cuantizado a 8 bits, el mismo base con el adaptador LoRA y el checkpoint BF16 fusionado. Las metricas miden inserciones exactas (incluyendo espacios en blanco) y casos confirmados como correctos.

| Modelo | Exact /200 | Exact /582 | Behavioral /107 | HumanEval-X /146 |
|---|---:|---:|---:|---:|
| Q8 base | 115 | 303 | 61 | 138 |
| Q8 base + LoRA | 130 | 345 | 69 | 139 |
| Fused BF16 | 130 | 345 | 68 | 139 |

La primera columna cubre dos huecos cortos de cada uno de 100 proyectos Go; la segunda usa 582 huecos de regresion fijos. La columna Behavioral cuenta pases confirmados sobre 107 casos y HumanEval-X sobre 146 tareas elegibles de un conjunto de 164. El base Q8 tuvo 2 casos behavioral y 0 de HumanEval-X sin resolver; el BF16 fusionado agoto el tiempo en 4 peticiones que se completaron al reintentar, conservando las puntuaciones originales. Las comparaciones entre runtimes reflejan diferencias de servicio y decodificacion ademas de precision, y las puntuaciones no miden la aceptacion por parte de desarrolladores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 18-20 GB de VRAM para contexto moderado.
- GPU recomendadas para BF16: A100, H100, L40S o RTX 4090 (24 GB). En GPUs de 16 GB no cabe en BF16 y conviene usar cuantizacion.
- Cabe en GPU de consumo: si, mediante las variantes MLX-8bit, MLX-4bit o GGUF; la version 4-bit reduce el peso a aproximadamente 4-5 GB.
- Opciones de despliegue: Transformers (BF16), MLX-LM (variantes MLX), llama.cpp (GGUF) y text-generation-inference segun los tags del repo. El ejemplo de la model card se ejecuta en CPU con Transformers.
- Latencia y throughput: no disponibles. La model card menciona ejecucion en un Mac Studio con peticiones seriales de OpenInline y un build local de oMLX, sin cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B | 7,6 B | no disponible | FIM en Go | Apache 2.0 | Hugging Face (BF16, MLX, GGUF) |
| Qwen2.5-Coder-7B (base) | 7,6 B | no disponible | Codigo general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | no disponible | Codigo e instrucciones | Apache 2.0 | Hugging Face |

La comparativa directa con otros modelos FIM especializados en Go no esta disponible en la informacion proporcionada. Frente a su base, el ajuste mejora la tasa de inserciones exactas (de 115 a 130 sobre 200 y de 303 a 345 sobre 582) y los pases behavioral (de 61 a 69), con un coste nulo en HumanEval-X (138 a 139).

## Limitaciones y advertencias

- Modelo experimental (v0.1.0-rc1): no debe tratarse como un producto estable en produccion sin validacion adicional.
- Riesgo de APIs inventadas y comportamiento incorrecto: la model card recomienda revisar las sugerencias por texto duplicado, APIs inventadas y logica erronea.
- Posible memorizacion: el analisis del autor detecta coincidencias con ventanas de entrenamiento en 79 de 1.818 salidas del adaptador y 93 del base; las pantallas aplicadas no descartan por completo la memorizacion.
- El codigo generado puede reproducir material de terceros y requerir atribucion.
- Solo se documenta la tarea FIM en Go; no se garantiza buen rendimiento en otros lenguajes ni en conversacion general.
- No se dispone de informacion sobre sesgos, cobertura de idiomas naturales ni longitud de contexto soportada.
- Licencia Apache 2.0 con herencia de la licencia Qwen original: revisar el aviso de cambios y atribucion antes de uso comercial.
- No adjuntar el adaptador a un checkpoint ya fusionado, ya que aplicaria la especializacion dos veces; los pesos Instruct y 1.5B son incompatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- Version MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- Version MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- Version GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/sumpterc/go-fix-sft
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Proyecto OpenInline: https://github.com/OpenInline/OpenInline

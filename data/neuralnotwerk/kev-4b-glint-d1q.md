# NeuralNotwerk/kev-4b-Glint-d1q

## Resumen

Kev-4b-Glint-d1q es una conversión cuantizada del modelo `jaredpalmer/kev-4b` a los formatos `d1q` (enteros y coma flotante de baja precisión) del Glint Decision Server (`gds`), un servidor de inferencia especializado en responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. Lo publica el usuario NeuralNotwerk el 28 de diciembre de 2026 con licencia Apache 2.0 y pipeline declarado `text-classification`.

El modelo original es un adaptador LoRA de rango 16 más una cabeza de decisión montados sobre `Qwen/Qwen3.5-4B-Base` (revisión `1001bb4d826a52d1f399e183466143f4da7b741b`). El adaptador se fusionó en float32 con la base y, posteriormente, 200 matrices del tronco resultante (almacenadas como 208 lineales enteras) se recodificaron en formatos de 8 y 4 bits, enteros o flotantes, calibrados con GPTQ sobre estadísticas de activaciones reales.

Su relevancia es de nicho: no es un modelo de chat ni de generación de texto libre, sino un clasificador/decisor pensado para ejecutarse únicamente dentro de Glint, sobre hardware de matriz entera de Intel, AMD y NVIDIA o en CPU. El repositorio ocupa 46,7 GB y reparte varios ficheros safetensors de distinto formato numérico (el mayor, 4,9 GB). Con 0 descargas y 1 like en el momento de la consulta, es un artefacto muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B-Base con adaptador LoRA de rango 16 fusionado y cabeza de decisión (`head.pt`) |
| Parametros totales | no disponible (modelo base de 4B segun el nombre `kev-4b`) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 x int8 (`w8a8`, `w8a8e`), int4 x int8 (`w4a8`), int4 x int4 mixto (`int4`), int4 x int4 completo (`int4-all`), NVFP4 (mencionado, no ejecutado en Blackwell) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`*.d1q.safetensors`), mas `tokenizer.json` y `config.json` en `release/` |

Tamano de ficheros principales:

| Fichero | Descripcion | Tamano |
|---|---|---|
| `kev-4b-w8a8.d1q.safetensors` | Pesos y activaciones int8 | 4,87 GB |
| `kev-4b-w8a8e.d1q.safetensors` | Igual, desde modelo ecualizado | 4,87 GB |
| `kev-4b-w4a8.d1q.safetensors` | Pesos int4, activaciones int8 | 3,08 GB |
| `kev-4b-int4.d1q.safetensors` | int4 x int4 mixto con secciones criticas en int8 | 4,53 GB |
| `kev-4b-int4-all.d1q.safetensors` | int4 x int4 en todas las matrices | 3,08 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B-Base`, un transformer denso de la familia Qwen3.5, al que se le ha aplicado un adaptador LoRA de rango 16 junto con una cabeza de decisión. El adaptador se fusiona en float32 con la base y despues se recodifican 200 matrices del tronco, almacenadas como 208 lineales enteras, en formatos de 8 y 4 bits. La nomenclatura de la model card distingue capas `gdn_in`, `gdn_out`, `attention input`, `attention output`, `feed-forward input` y `feed-forward output` por nivel, lo que sugiere bloques híbridos con componentes tipo gated/delta-net en determinados niveles y atención en otros (L3, L7, L11, L15, L19, L23, L27, L31).

No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el pipeline declarado es de clasificación, no de generación. La innovación técnica principal es la cuantización calibrada: GPTQ resuelve cada código de peso frente a estadísticas de activación de peticiones reales y las escalas de peso salen de una búsqueda sobre esas mismas estadísticas, sin redondeo simple. En los ficheros enteros, el factor de paso de las entradas se calibra por matriz; en los flotantes, el paso de cada fila se toma en ejecución de su valor máximo y los pesos se resuelven contando ese ruido. Se menciona además una variante "ecualizada" (`w8a8e`) que reduce ligeramente la deriva respecto al modelo en float32.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: `noul`, `choice` y `score`, según el servidor Glint Decision Server.
- Clasificación de texto y toma de decisiones discretas; el pipeline declarado es `text-classification`.
- Ejecución restringida: los ficheros solo funcionan dentro de Glint (`gds`), no son pesos cargables en frameworks genéricos.
- Multiples formatos numéricos seleccionables según el hardware: entero nativo en Intel, AMD y NVIDIA, con anchos de 8 y 4 bits.
- No se documentan capacidades de generación libre, tool calling, agentes, visión, audio, matemáticas ni razonamiento multi-paso.
- Idiomas soportados: no disponible.

## Casos de uso

- Enrutamiento de peticiones en un pipeline de decisión: el modelo responde `choice` o `score` sobre un estado y permite escoger rama o política en un servidor interno, con la ventaja de ejecutarse en formatos enteros de bajo coste.
- Clasificación de tickets o incidencias dentro del servidor Glint: al ser un modelo de clasificación con respuesta tipada, encaja como paso previo a la asignación de colas o prioridades.
- Decisión en el borde sobre CPU o NPU: los ficheros `w8a8` y `w4a8` incluyen rutas de ejecución en CPU y en Rockchip RK3588 (NPU), lo que permite desplegar el decisor fuera de un centro de datos, aunque con rendimientos documentados muy distintos.
- Aceleración en GPU Intel con SYCL: la model card reporta 5.055 tokens/s con `w8a8` y 5.023 con `w8a8e` en SYCL nativo, útil para servidores de alto volumen que ya usen ese stack.
- Aceleración en GPU AMD con HIP: se reportan 7.036 tokens/s con `w8a8`, 7.054 con `w8a8e` y 3 cambios de respuesta en el peor caso, adecuado para flotas AMD con requisitos de precisión moderados.
- Aceleración en GPU NVIDIA con CUDA hasta Ada: se reportan 8.641 tokens/s (`w8a8`) y 8.735 tokens/s (`w8a8e`) con 4 y 5 respuestas cambiadas de 261 respectivamente, útil cuando se necesita el máximo rendimiento asumiendo una deriva pequeña frente al float32.
- Despliegue con Vulkan en portátiles o equipos de escritorio: se documentan 2.739-2.784 tokens/s en Intel y AMD y 3.031-3.003 tokens/s en NVIDIA bajo Vulkan nativo, una vía para puestos de trabajo sin stack CUDA/SYCL/HIP.
- Validación de precisión en entornos de investigación: los ficheros `int4` (3 cambios de 261 en el peor caso) y `int4-all` (42 cambios, no recomendado) permiten medir el coste de bajar de 8 a 4 bits antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes). Lo que sí publica la model card son métricas de deriva frente al modelo float32 sobre 261 respuestas, con error medio, percentil 99 y máximo, además de 4 cambios en la mejor configuración. La model card marca todos los ficheros como "outside our limits", es decir, el autor considera que la deriva supera su umbral de aceptación; los valores se reproducen a continuación tal como aparecen.

## Requisitos de hardware

- Tamano de los pesos cuantizados: 4,87 GB (`w8a8` y `w8a8e`), 4,53 GB (`int4` mixto) y 3,08 GB (`w4a8` e `int4-all`). Recomendable reservar VRAM o RAM por encima de esas cifras para activaciones y estado del servidor.
- GPU con soporte nativo de operaciones enteras: Intel (SYCL), AMD (HIP) y NVIDIA (CUDA hasta arquitectura Ada). El soporte de NVFP4 es solo en Blackwell y no ha sido probado por el autor.
- GPU sin soporte de las instrucciones: bajo Vulkan, AMD e NVIDIA requieren "no driver has it" y se ejecuta como int8 o como shader aritmético; Apple Metal está sin probar (shader aritmético en el caso `w8a8`).
- CPU: los ficheros `w8a8` y `w8a8e` corren en CPU nativo a 86 y 75 tokens/s respectivamente, con 4 cambios de 261 respuestas. Los formatos `w4a8` e `int4` en CPU se ensanchan a int8 y no se juzgan.
- NPU Rockchip RK3588: sin probar en los formatos int4, ensanchado a int8; opción nativa int4 más lenta en `w4a8`.
- Rendimiento de tokens/s documentado en el peor caso: CPU 86 (`w8a8`) y 75 (`w8a8e`); SYCL 5.055 y 5.023; HIP 7.036 y 7.054; CUDA 8.641 y 8.735; Vulkan Intel 2.739 y 2.744; Vulkan AMD 2.784 y 2.772; Vulkan NVIDIA 3.031 y 3.003.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`); no se documentan vLLM, llama.cpp, Ollama, TGI ni cuantizadores GGUF/AWQ/GPTQ estándar.
- Latencia: no disponible más allá del throughput de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| `NeuralNotwerk/kev-4b-Glint-d1q` | base 4B (no disponible el detalle) | no disponible | d1q safetensors int8/int4/NVFP4 | Apache 2.0 | solo Glint (`gds`) |
| `jaredpalmer/kev-4b` | base 4B con LoRA rango 16 + cabeza | no disponible | original (no d1q) | no disponible en esta fuente | no disponible |
| `Qwen/Qwen3.5-4B-Base` | 4B denso | no disponible | safetensors float | no disponible en esta fuente | vLLM, llama.cpp, TGI, transformers |

No se dispone de modelos comparables de la misma categoría (decisores tipados cuantizados para servidor Glint), por lo que la comparativa se limita a las tres entradas anteriores y queda marcada como "no disponible" en cuanto a rendimiento comparado.

## Limitaciones y advertencias

- La model card declara todos los ficheros como "outside our limits": en la mejor configuración (`w8a8e` en HIP y Vulkan AMD) cambian hasta 3 de 261 respuestas; en `int4-all` cambian 42 de 261 (16,1%), y el propio autor lo marca como "not recommended".
- La cuantización int4 x int4 completa degrada gravemente la salida; el formato `int4` mixto (4,53 GB) es la alternativa recomendada.
- El modelo solo funciona dentro de Glint Decision Server; no es portable a un runtime estándar de transformers ni a servidores de inferencia convencionales.
- La ejecución en CUDA Blackwell (NVFP4 nativo) no ha sido probada; Apple Metal tampoco. El soporte en Vulkan para NVIDIA depende de drivers inexistentes según la model card.
- En CPU el rendimiento es bajo (75-86 tokens/s) y la deriva es mayor (4 cambios de 261), por lo que no es adecuado para cargas interactivas.
- Riesgo de alucinación no documentado, pero al ser un clasificador con respuesta tipada conviene tratar las salidas como probabilidad o decisión, no como texto verificado.
- Idiomas soportados no disponibles; al estar en un pipeline de decisión restringido no hay garantía de cobertura multilingüe.
- Licencia Apache 2.0, sin restricción de uso comercial conocida, pero se recomienda revisar la licencia del modelo base (Qwen3.5) antes de producción.
- Repositorio muy reciente (creado el 28 de diciembre de 2026) con 0 descargas y 1 like: sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/kev-4b-Glint-d1q
- Modelo base: https://huggingface.co/jaredpalmer/kev-4b
- Base subyacente: https://huggingface.co/Qwen/Qwen3.5-4B-Base (revisión `1001bb4d826a52d1f399e183466143f4da7b741b`)
- Servidor Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- `RECIPE.md`: incluido en el repositorio del modelo (no se enlaza un enlace directo en la información disponible)
- Paper, blog, demo: no disponible en la información proporcionada

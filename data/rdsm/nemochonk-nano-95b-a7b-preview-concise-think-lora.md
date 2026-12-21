# rdsm/NemoChonk-Nano-95B-A7B-Preview-concise-think-lora

## Resumen

NemoChonk-Nano-95B-A7B-Preview-concise-think-lora es un adaptador LoRA de BF16 de 7,25 MiB publicado por el usuario rdsm sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE de 95B parámetros totales con 7B activos y arquitectura mistral_large5. El adaptador se ha disenado para comprimir el razonamiento verbose del modelo base: reduce el numero de tokens de pensamiento en tareas de matematicas olimpicas, programacion con sandbox y logica CSP, manteniendo la precision de la respuesta final.

El adaptador tiene 3.801.088 parametros entrenables, aproximadamente el 0,004% de los 95B del modelo base, y se ha entrenado de forma autonoma en una unica Apple M1 Max de 64 GB en 146,3 segundos con un pico de 18,67 GiB de memoria unificada. La idea clave es que el adaptador solo se activa durante la fase de pensamiento (entre las etiquetas think) y se desactiva por completo en el prefill y tras el cierre del bloque de razonamiento, de modo que el comportamiento posterior a la respuesta no se altera respecto al modelo base.

Su relevancia actual es metodologica: demuestra que es posible aplicar compresion organica del razonamiento a nivel de pesos mediante self-distillation Best-of-4 verificada y LoRA sobre las ultimas capas, sin modificar los pesos base y sin necesidad de GPU de datacenter. No obstante, es una publicacion de investigacion autonoma, con cero descargas y cero likes en el momento de redactar esta ficha, y el propio autor advierte de que debe evaluarse en tareas propias antes de usarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base MoE mistral_large5 (40 capas: 32 Gated DeltaNet + 8 Sparse MQA, 3-stream Wide-Residual, Lightning MTP, 512 expertos top-10) |
| Parametros totales | 3.801.088 parametros entrenables en el adaptador (0,004% del modelo base de 95B) |
| Parametros activos | 7B en el modelo base (el adaptador no cambia el regimen de activacion) |
| Longitud de contexto | No disponible (no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | BF16 para el adaptador; el modelo base usa expertos nativos MXFP4 segun la model card |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_weights.safetensors, 7,25 MiB en BF16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a L32-L37 en mlp.shared_experts (rutas de entrada y w2 con ReLU²) y a L38-L39 en la entrada del MLP denso, mas un readout_lora de rango 64 situado antes de lm_head. El entrenamiento se realizo en dos fases sobre una Apple M1 Max de 64 GB: primero se ejecutaron las capas L0-L31 congeladas en mx.no_grad para cachear en disco los estados Wide-Residual de tres flujos [3, T, 3072] de la capa L31, y despues se descargaron esas capas (-41,5 GiB) para entrenar solo L32-L39 y lm_head (~11 GiB) con el VJP nativo de quantized_matmul de MLX. Se uso un peso de perdida 4x sobre los tokens de cierre del bloque de pensamiento, CE de lm_head troceada en filas de 128, LR coseno de 8e-5 a 1e-5 durante 3 epocas y una particion de 44 ejemplos de entrenamiento y 8 de validacion.

Los datos de entrenamiento proceden de self-distillation Best-of-4 estrictamente disjunta respecto a los 209 prompts de evaluacion (max_jaccard = 0,25, cero problemas compartidos): 40 prompts duros (16 de matematicas, 14 de programacion en sandbox, 10 de logica) con 4 rollouts cada uno (160 en total), de los que se verificaron programaticamente 143 y se seleccionaron 52 trazas ganadoras concisas en 37 de los 40 prompts. La relacion media entre la mejor traza y la mas larga fue de 0,408, lo que implica un 59,2% de compresion organica en los objetivos de entrenamiento. La validacion convergio con val_loss de 0,6458 a 0,4629 (-28,3%) y val_close_nll de 5,3751 a 0,2108 (factor 176x). El autor indica que se rechazaron tres alternativas previas: topes fijos de tokens (hard=832), steering estatico de activaciones de 54 KiB y reasoning_effort=low nativo, todas ellas con caidas de precision en matematicas olimpicas.

## Capacidades

- Generacion de texto con razonamiento conciso: el adaptador reduce la longitud del bloque de pensamiento sin degradar la respuesta final en las tareas evaluadas.
- Matematicas de nivel olimpico: el autor reporta 8/8 en el conjunto ciego de matematicas olimpicas con scale=0,80 y 7/8 con scale=1,00, frente a 4/8 del reasoning_effort=low nativo.
- Programacion en sandbox: 6/6 en tareas de codigo duro con scale=0,80.
- Logica CSP: 4/4 en tareas de logica con scale=0,80.
- Activacion condicional por etiquetas think: el adaptador solo actua durante el bloque de pensamiento y queda desactivado en el prefill y tras el cierre, preservando el comportamiento posterior.
- Preservacion del modelo base: perplejidad en held-out de 22,4871 con 0,000000 de deriva, 9/9 en Needle-in-a-Haystack (100%) y sintaxis de codigo en la respuesta final identica bit a bit al modelo base.
- Compatibilidad con runtime MLX y con el fork oMLX del autor para Apple Silicon.
- Tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico de competicion con presupuesto de tokens ajustado: el adaptador reduce de forma mediana un 46,2% los tokens de pensamiento (3609 a 1940) y acelera el tiempo mediano hasta la respuesta 2,44x (96,3 s a 39,5 s), lo que permite resolver problemas olimpicos en entornos con limite de tiempo o de tokens mas estrictos sin perder precision en el conjunto evaluado.
- Generacion de codigo en pipelines de evaluacion automatica: al mantener identica la sintaxis de la respuesta final y reducir las truncaciones sin cierre a la mitad (22,2% a 11,1%), resulta adecuado para ejecuciones ciegas con max_tokens=8192 donde el coste dominante es el razonamiento previo a la solucion.
- Investigacion sobre compresion de razonamiento: el repositorio documenta una receta reproducible de self-distillation Best-of-4 con verificacion programatica y LoRA congelado en las ultimas capas, util como referencia metodologica para experimentos similares en modelos MoE.
- Prototipado local en Apple Silicon: el adaptador cabe en 7,25 MiB y el entrenamiento completo cabe en 64 GB de memoria unificada en una M1 Max, por lo que sirve para experimentar con ajuste fino de razonamiento sin acceso a GPU de datacenter.
- Despliegue de bajo coste con el modelo base cuantizado: al ser un LoRA pequeno sobre un MoE de 7B activos con expertos MXFP4, puede combinarse con el modelo base para servir en hardware de gama alta de consumo o estaciones Apple Silicon con el runtime MLX/oMLX del autor.
- Evaluacion comparativa de estrategias de control de razonamiento: el adaptador permite reproducir la comparacion frente a topes fijos de tokens, steering estatico y reasoning_effort=low en el mismo conjunto ciego de 18 tareas, util para decidir que mecanismo aplicar en produccion.

## Benchmarks y rendimiento

El autor reporta resultados sobre un conjunto ciego de 18 tareas duras (8 de matematicas olimpicas, 6 de programacion en sandbox y 4 de logica CSP) con max_tokens=8192, temperatura 1,0 y min_p=0,005:

| Metrica | Base / alternativa | Adaptador |
|---|---|---|
| Tokens de pensamiento (mediana) | 3609 | 1940 (-46,2%) |
| Tokens de pensamiento (media) | 4256 | 2965 (-30,3%) |
| Tiempo mediano hasta respuesta | 96,3 s | 39,5 s (2,44x) |
| Tiempo medio hasta respuesta | No disponible en detalle | 1,63x |
| Truncaciones sin cierre | 22,2% | 11,1% |
| Matematicas olimpicas, scale=1,00 | 4/8 con reasoning_effort=low | 7/8 (+37,5 pp) |
| Suite completa, scale=0,80 | No disponible | 18/18 (100%) |
| Compresion en 14 tareas organicas, scale=0,80 | No disponible | -34,9% (p = 2^-14) |
| Perplejidad held-out | 22,4871 | 22,4871 (0,000000 deriva) |
| Needle-in-a-Haystack | 9/9 | 9/9 (100%) |

No hay resultados publicados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: 7,25 MiB en BF16, despreciable frente al modelo base.
- VRAM del modelo base: no disponible en la informacion proporcionada; el entrenamiento del adaptador congelando L0-L31 requirio 18,67 GiB de pico en memoria unificada y el modelo base completo con expertos MXFP4 se ejecuta en una M1 Max de 64 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (el autor uso una M1 Max de 64 GB); no se proporcionan recomendaciones para A100, H100 o RTX 4090.
- Despliegue: libreria MLX y el fork oMLX del autor (regismesquita/rdsm-omlx-chonk-m1max, version 0.8.6rc2+m1max-optimised-rdsm) con runtime de LoRA activado por etiquetas think. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo mediano hasta respuesta de 39,5 s con el adaptador frente a 96,3 s del base en el conjunto ciego de 18 tareas con max_tokens=8192; no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el conjunto ciego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-concise-think-lora | 3,8M entrenables sobre 95B MoE / 7B activos | No disponible | 18/18 con scale=0,80; 7/8 en matematicas con scale=1,00 | Apache 2.0 | Hugging Face, 0 descargas |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B MoE / 7B activos | No disponible | Referencia; 4/8 en matematicas con reasoning_effort=low | No disponible | Hugging Face |
| Topes fijos de tokens (hard=832) | No aplica (estrategia) | No disponible | 9/18 (-27,8 pp); 3/8 en matematicas (-62,5 pp) | No aplica | No aplica |
| Steering estatico de activaciones (54 KiB) | No aplica (estrategia) | No disponible | +2,0% de compresion, sin ganancia organica | No aplica | No aplica |

No se dispone de comparativas con otros adaptadores LoRA de compresion de razonamiento en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion de investigacion autonoma: el propio autor advierte de que el adaptador se diseno y entreno de forma autonoma, sin demostraciones SFT escritas por humanos ni jueces LLM externos, y recomienda evaluarlo en tareas propias antes de usarlo en produccion.
- Trazabilidad minima: el repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0,0 GB, por lo que conviene verificar la integridad del archivo adapter_weights.safetensors con el SHA-256 publicado (96f2893034c59200f943d3805657f2a84f1c17979de5229a387f33af2c01cd01).
- Dependencia de runtime especifico: requiere el fork oMLX del autor con soporte de LoRA condicionado por etiquetas think; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Comportamiento dependiente de la escala: a scale=1,00 se obtiene 7/8 en matematicas olimpicas y a scale=0,80 se alcanza 18/18, por lo que el rendimiento es sensible al hiperparametro de escala del adaptador.
- Evaluacion limitada: los resultados provienen de un unico conjunto ciego de 18 tareas (8 de matematicas, 6 de codigo, 4 de logica) y no hay datos de MMLU, HumanEval, GSM8K ni de capacidades multilingues.
- Idiomas y sesgos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se reporta una evaluacion especifica de alucinacion; la preservacion de la perplejidad y de Needle-in-a-Haystack sugiere que el comportamiento posterior al cierre del bloque de pensamiento no cambia, pero no lo garantiza en dominios fuera del conjunto evaluado.
- Licencia Apache 2.0 en el adaptador: permite uso comercial, pero el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview no tiene licencia indicada en la informacion disponible, por lo que deben revisarse sus terminos antes de un uso comercial.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/rdsm/NemoChonk-Nano-95B-A7B-Preview-concise-think-lora
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork oMLX para Apple M1 Max: https://github.com/regismesquita/rdsm-omlx-chonk-m1max

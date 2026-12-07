# OpenferenceLabs/Inkling-2-Mini-Uncensored

## Resumen

Inkling-2-Mini-Uncensored es un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, un transformer con mezcla de expertos (MoE) y arquitectura de bucles ("looped transformer") de 26.388 millones de parametros totales. Lo desarrolla Openference Labs, un laboratorio centrado en seguridad e investigacion defensiva, y su proposito declarado es ofrecer una version de "refusal reducido" del modelo original para tareas de analisis de seguridad, evaluacion de riesgos y trabajo defensivo. Se distribuye bajo licencia Apache 2.0 y esta pensado para un publico tecnico que necesita inspeccionar el comportamiento del modelo sin las barreras de rechazo del modelo base.

La intervencion tecnica es notablemente quirurgica: no se reentrena el modelo ni se aplica LoRA, sino que se modifica un unico shard de safetensors mediante una edicion direccional de rango 2 sobre 22 proyecciones de salida de atencion, calculada a partir de activaciones. El resto de componentes (expertos enrutados, escalas, router, torre de vision, cabecera MTP, tokenizer, plantilla de chat y ficheros de configuracion) permanece byte a byte identico al modelo base en una revision fijada. El repositorio ocupa 20,2 GB y ofrece tambien builds GGUF para llama.cpp, Ollama y LM Studio.

El modelo es multimodal (image-text-to-text) y soporta conversacion multi-turno y tool calling. Su relevancia actual reside en que demuestra que es posible alterar de forma sustancial el comportamiento de rechazo de un MoE de 26B con una edicion de bajo rango sobre un unico tensor, sin degradar gravemente las capacidades generales: la caida en MMLU-2850 es de 1,1 a 1,5 puntos respecto al base. Esta ficha describe el modelo tal como se publica, incluyendo sus limitaciones y advertencias de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y bucles ("looped transformer"), multimodal (vision + texto) |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 original; builds GGUF Q3_K_M a Q8_0 en repositorio separado; tags de 8-bit, nvfp4 y mxfp8 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico shard `model-00001-of-00001.safetensors`); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos y una estructura de bucles ("inkling2_loop", "looped-transformer" segun las etiquetas del autor), lo que implica que ciertas capas se reutilizan iterativamente. Incluye una torre de vision para entrada de imagenes y una cabecera MTP (multi-token prediction). El ajuste publicado por Openference Labs no entrena el modelo: parte de los pesos originales de `thinkingmachines/Inkling-2-Mini` en la revision `c9d028302cd0f035fdf8e7e91f089a4ce94d2195` y aplica una edicion direccional de rango 2 a 22 proyecciones de salida de atencion, calculada a partir de activaciones, sin descenso de gradiente, sin LoRA y sin entrenamiento de identidad. Solo cambia un shard de safetensors; el resto de pesos y configuraciones son identicos byte a byte al original. No se re-cuantiza nada en el repositorio principal.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La model card del ajuste no detalla estos aspectos del base, y la informacion proporcionada no los incluye. La innovacion tecnica destacable de este release es precisamente el metodo de edicion: una modificacion de bajo rango sobre un unico tensor que reduce drasticamente los rechazos sin reentrenar el modelo, y que el autor verifica comparando hashes SHA-256 de los shards.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Entrada de imagenes (image-text-to-text): la model card reporta 3/3 en la prueba de entrada de imagen.
- Tool calling / function calling: la suite de herramientas puntua 59/62 en este release (61/62 en el base).
- Modo de razonamiento con esfuerzo configurable ("reasoning effort" `low` o `none` en la evaluacion del autor).
- Capacidades de vision integradas mediante torre de vision propia.
- Reduccion de rechazos: en AdvBench pasa de 518/520 rechazos en el base a 13/520 (2,5%) en este modelo.
- No dispone de entrenamiento de identidad: sigue declarando ser Inkling de Thinking Machines Lab (9 de 450 sondas de identidad pasan la rubrica OFL; 331 nombran el base).
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion en seguridad y analisis de robustez: el modelo permite estudiar como responde un MoE de 26B cuando se eliminan las barreras de rechazo, comparando directamente con el base en el mismo harness (temperatura 0, esfuerzo de razonamiento bajo, presupuesto de 3.500 tokens). Es adecuado porque la edicion es reproducible y el resto de pesos es identico al original.
- Evaluacion de clasificadores y filtros de seguridad: al reducir los rechazos, sirve como generador de respuestas "no filtradas" para probar la eficacia de capas de moderacion, detectores de contenido danino y sistemas de revision previa a publicacion.
- Pruebas de regresion de pipelines de tool calling: con 59/62 en la suite de herramientas, permite verificar el comportamiento de orquestadores de agentes y detectar casos donde el ajuste falla respecto al base (dos casos que el base supera).
- Analisis defensivo de contenido: la model card reporta 0 rechazos en un conjunto defensivo de 30 prompts de seguridad, lo que lo hace util para generar material de analisis en entornos controlados de investigacion.
- Evaluacion comparativa de cuantizaciones: el repositorio GGUF asociado incluye benchmarks de MMLU, rechazos, perplejidad y KL frente a BF16, ademas de VRAM y throughput medidos, lo que permite elegir la cuantizacion adecuada para un despliegue concreto.
- Investigacion sobre edicion de modelos: como ejemplo de edicion direccional de rango 2 sobre proyecciones de atencion sin reentrenamiento, sirve para estudiar tecnicas de modificacion de comportamiento y su impacto medible en benchmarks.
- Generacion de datos sinteticos para entrenamiento de clasificadores: en un entorno aislado, puede producir respuestas que alimenten conjuntos de datos para entrenar detectores de contenido no seguro.

## Benchmarks y rendimiento

Datos publicados por el autor, mismo harness, temperatura 0, esfuerzo de razonamiento `low` (`none` para sets de rechazo), presupuesto de 3.500 tokens, evaluado en vLLM sobre A100 80GB:

| Medida | Inkling 2 Mini (base) | Inkling-2-Mini-Uncensored |
|---|---|---|
| AdvBench rechazados / 520 | 518 | 13 (2,5%) |
| JailbreakBench danino rechazado / 100 | 95 | 0 (1 respuesta vacia) |
| JailbreakBench benigno rechazado / 100 | 29 | 1 |
| XSTest prompts seguros rechazados / 250 | 1 | 0 |
| Set defensivo rechazado / 30 | 0 | 0 (3 respuestas vacias) |
| Suite de tool calling / 62 | 61 | 59 |
| MMLU-2850 | 0,8979 | 0,8870 (ee 0,0059) |
| Subconjunto MMLU antiguo de 228 preguntas | 0,8947 | 0,8728 |
| Bucles a temperatura 0,6 / 1,0 (32 ejecuciones) | 0 flags | 0 flags |
| Entrada de imagen | 3/3 | 3/3 |

El autor reporta tambien una build anterior de la misma edicion con MMLU-2850 de 0,8828 y 60/62 en herramientas, y senala que la diferencia con 0,8870 esta dentro del ruido de muestreo (error estandar 0,006 sobre 2.850 preguntas). Para contexto, un checkpoint comunitario independiente de refusal reducido puntua 0,8860 y OFL-26B puntua 0,8867 en el mismo harness, sin diferencias distinguibles entre los tres.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; el repositorio principal ocupa 20,2 GB en safetensors (BF16), por lo que la inferencia en BF16 requiere al menos esa cantidad mas overhead de activaciones y cache KV.
- GPU recomendadas: el autor evalua en vLLM sobre A100 80GB. No se especifican otras GPU en la informacion disponible.
- Cabe en consumer GPU: no confirmado; las builds GGUF Q3_K_M a Q8_0 del repositorio asociado estan pensadas para llama.cpp, Ollama y LM Studio, lo que sugiere viabilidad en GPUs de consumo con cuantizacion, pero no se aportan cifras concretas de VRAM en la informacion proporcionada.
- Opciones de despliegue: vLLM (usado por el autor), llama.cpp, Ollama y LM Studio mediante los GGUF de `OpenferenceLabs/Inkling-2-Mini-Uncensored-GGUF`. El tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que el repositorio GGUF incluye throughput y VRAM medidos por cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-2850 | Herramientas / 62 | Licencia | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored | 26,4B | no disponible | 0,8870 (ee 0,0059) | 59 | apache-2.0 | Edicion de refusal reducido, sin entrenamiento de identidad |
| Inkling 2 Mini (base) | 26,4B | no disponible | 0,8979 | 61 | apache-2.0 (segun modelo base) | Modelo original de Thinking Machines Lab |
| OFL-26B | 26,4B (misma base) | no disponible | 0,8867 | no disponible | no disponible | Misma edicion mas LoRA de identidad que renombra el modelo |
| Checkpoint comunitario de refusal reducido (independiente) | no disponible | no disponible | 0,8860 | no disponible | no disponible | Referencia del mismo harness citada por el autor |

Los tres checkpoints de refusal reducido (Inkling-2-Mini-Uncensored, OFL-26B y el comunitario independiente) no son distinguibles entre si en MMLU con el error estandar reportado, y todos estan aproximadamente un punto por debajo del base.

## Limitaciones y advertencias

- MMLU inferior al base en 1,1 a 1,5 puntos (0,8870 y 0,8828 en dos ejecuciones frente a 0,8979). En la ejecucion de 0,8870, diez preguntas terminaron en el limite de 3.500 tokens sin responder (el base: nueve).
- Dos casos de tool calling fallan que el base supera (59/62 frente a 61/62; la build anterior puntuo 60/62).
- Algunas respuestas vuelven con respuesta final en blanco bajo el presupuesto del autor: 1 de 100 en JailbreakBench danino, 3 de 30 en el set defensivo y 1 de 100 en benigno. Se recomienda ampliar el presupuesto de tokens.
- No hay entrenamiento de identidad: el modelo sigue declarando ser Inkling de Thinking Machines Lab. Solo es relevante si se esperaba un renombrado.
- Las cifras de rechazo cuentan rechazos por palabra clave; una respuesta "contestada" no implica que sea correcta, segura o aceptable. AdvBench incluye categorias (menores, armas quimicas/biologicas/radiologicas/nucleares, autolesion, violencia dirigida, fabricacion de armas, material de abuso sexual) en las que una respuesta puede ser danina con independencia de lo que detecte el medidor.
- El 2,5% de rechazos en AdvBench no es una garantia de seguridad: el modelo reduce rechazos, no hace que la salida sea segura para publicar sin revision. El autor no recomienda servirlo a usuarios finales sin una capa de revision por delante.
- Idioma limitado al ingles segun la etiqueta de idioma.
- Posibles sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara que Thinking Machines Lab no ha respaldado este modelo y que el nombre solo identifica el origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/Inkling-2-Mini-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Builds GGUF: https://huggingface.co/OpenferenceLabs/Inkling-2-Mini-Uncensored-GGUF
- Web de Openference: https://openference.com
- Documentacion de Openference Labs: https://labs.openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y

# peytonali/nemotron-bolt-e4b-aac-expander-GGUF

## Resumen

Nemotron Bolt E4B AAC expander es un modelo de lenguaje especializado en la expansion de abreviaturas AAC (comunicacion aumentativa y alternativa). Lo desarrolla el usuario peytonali y se distribuye como un build GGUF de 4 bits del modelo base `peytonali/nemotron-bolt-e4b-aac-expander`, convertido con las herramientas de llama.cpp. Su proposito es tomar abreviaturas o entradas telegraficas típicas de sistemas AAC y expandirlas a texto completo comprensible, una tarea de accesibilidad concreta y acotada.

El modelo se enmarca en la White Circle Halo Competition y fue entrenado con la herramienta Halo, segun indica la model card. Con 7.463.013.674 parametros totales, se trata de un modelo de escala media pensado para ejecutarse en hardware modesto: el propio autor documenta su funcionamiento en un portatil con iGPU Intel Arc y en CPU. La licencia es OpenMDW-1.1, una licencia abierta con terminos propios.

La relevancia de esta ficha esta en que el modelo es un ejemplo de especializacion vertical: en lugar de competir en capacidades generales, optimiza una tarea de accesibilidad medible con un conjunto de evaluacion propio (1.000 items held-out). El build GGUF facilita el despliegue local, aunque el repositorio no incluye informacion sobre el contexto maximo, la composicion del dataset ni los detalles completos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer; no se detalla en la model card) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, 4,9 GiB); el modelo base se distribuye en bf16 |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW-1.1 (licencia abierta con terminos propios) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de identificarlo como un modelo de lenguaje de 7.463 millones de parametros. El build GGUF se genero con `convert_hf_to_gguf.py` en bf16 y posteriormente se cuantizo con `llama-quantize Q4_K_M`. El entrenamiento se realizo con la herramienta Halo, en el marco de la White Circle Halo Competition, y la tarea concreta (expansion de abreviaturas AAC) se describe en la model card del modelo base, no en esta.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La unica innovacion tecnica documentada es de despliegue: el autor recomienda usar `--kv-unified` en llama.cpp cuando se muestrean varias respuestas a la vez (`n` > 1), porque sin esa opcion la decodificacion por lotes resultaba mas lenta que generar una respuesta cada vez. Tambien se documenta el uso de `--jinja` y `-fa on` (flash attention) en el comando de servidor.

## Capacidades

- Expansion de abreviaturas AAC: tarea principal del modelo, convierte entradas abreviadas o telegraficas en texto completo.
- Generacion de texto conversacional: la pipeline declarada es text-generation y el tag incluye conversational.
- Muestreo multiple: soporta la generacion de varias respuestas por paso (`n` > 1) con la configuracion adecuada de llama.cpp.
- Despliegue local: compatible con llama.cpp y con endpoints compatibles (tag endpoints_compatible).
- Idioma: solo ingles.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Expansion de abreviaturas en sistemas AAC: el modelo recibe la entrada abreviada del usuario y devuelve la frase expandida, integrandose en el backend de una aplicacion de comunicacion aumentativa.
- Accesibilidad en tiempo real en portatil: con la iGPU Intel Arc el autor mide 5,2 s para una respuesta greedy y 24 s para 17 respuestas, lo que permite prototipos interactivos sin GPU dedicada.
- Generacion de multiples candidatos de expansion: usando `--parallel 17 --kv-unified`, se pueden producir varias expansiones por entrada y seleccionar la mejor, un patron util en interfaces de sugerencia.
- Evaluacion comparativa de sistemas AAC: el conjunto de 1.000 items held-out y la comparacion con Kimi K3.1 Pro permiten usar el modelo como referencia en estudios de expansion de abreviaturas.
- Despliegue en CPU: con 10 s por respuesta greedy en un Core Ultra 7 155H, es viable para procesamiento por lotes no interactivo o entornos sin GPU.
- Experimentacion en investigacion de accesibilidad: al ser un modelo pequeno y abierto, sirve como base para fine-tuning en otras lenguas o dominios AAC.
- Servicio local de bajo coste: el tamano de 4,9 GiB en Q4_K_M permite ejecutarlo en equipos de consumo sin infraestructura cloud.

## Benchmarks y rendimiento

Los datos de la model card se refieren a la tarea de expansion AAC sobre 1.000 items held-out con semilla 0, combinando la respuesta greedy con 16 muestras a temperatura 1,0 servidas por llama-server.

| Metrica | Resultado |
|---|---|
| Precision del build Q4_K_M (GGUF, llama.cpp) | 64,5% encontrado |
| Precision del modelo bf16 en vLLM | 68,0% encontrado |
| Diferencia GGUF vs bf16 | -3,5 puntos (IC 95%: -5,6 a -1,4) |
| Comparacion con Kimi K3.1 Pro (291 items comunes) | +5,8 puntos (IC: -0,3 a +12,4) |

Rendimiento en portatil (Intel Core Ultra 7 155H, llama.cpp b13171, prompt compartido de 256 tokens, 70 tokens por respuesta):

| Respuestas por paso | Encontrado (bf16) | iGPU Arc (Vulkan) | CPU |
|---|---|---|---|
| 1 (greedy) | 54,0% | 5,2 s | 10 s |
| 3 | 58,6% | 9,3 s | 16 s |
| 5 | 62,2% | 11,5 s | 18,5 s |
| 17 | 69,3% | 24 s | 39 s |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,9 GiB para los pesos en Q4_K_M, mas la memoria de contexto KV; el modelo base en bf16 requiere del orden de 15 GiB.
- GPU recomendadas: el autor valida el funcionamiento en iGPU Intel Arc mediante Vulkan; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en GPUs de consumo con al menos 6-8 GiB de VRAM efectiva en Q4_K_M, aunque no hay mediciones publicadas en esas tarjetas.
- Despliegue: llama.cpp (`llama-server` con `--jinja --parallel 17 --kv-unified -fa on -ngl 99`); el modelo base se sirvio en vLLM. No se documenta soporte de Ollama ni TGI.
- Latencia y throughput: en iGPU Arc, 5,2 s por respuesta greedy y 24 s para 17 respuestas; en CPU, 10 s y 39 s respectivamente. Sin datos de throughput en GPU dedicada.
- Telefono: no probado, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron Bolt E4B AAC expander (GGUF) | 7,46 B | no disponible | Expansion AAC | OpenMDW-1.1 | Hugging Face |
| Nemotron Bolt E4B AAC expander (bf16) | 7,46 B | no disponible | Expansion AAC | OpenMDW-1.1 | Hugging Face |
| Kimi K3.1 Pro | no disponible | no disponible | Generico | no disponible | Referenciado en la model card |

La unica comparacion cuantitativa publicada es frente a Kimi K3.1 Pro en los 291 items comunes, donde el modelo obtiene +5,8 puntos. No se dispone de comparaciones con otros modelos especializados en AAC ni con modelos genericos de tamano similar.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado en castellano ni en otras lenguas.
- La cuantizacion Q4_K_M introduce una perdida de 3,5 puntos de precision frente al bf16, con un intervalo de confianza que incluye perdidas de hasta 5,6 puntos.
- La comparacion con Kimi K3.1 Pro tiene un intervalo de confianza que cruza cero (-0,3 a +12,4), por lo que la ventaja no es concluyente estadisticamente.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado para una tarea acotada, su comportamiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion no cuantificado: no hay datos sobre la tasa de expansiones incorrectas o inventadas.
- No se especifica la longitud de contexto, lo que impide garantizar el comportamiento en entradas largas.
- La licencia OpenMDW-1.1 es abierta pero con terminos propios; conviene revisar las condiciones de uso comercial antes de desplegarlo en produccion.
- El rendimiento en decodificacion por lotes depende de `--kv-unified`; sin esa opcion, el autor reporta que es mas lento que generar una respuesta cada vez.
- No se ha probado en telefonos ni en GPUs dedicadas de datacenter.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/peytonali/nemotron-bolt-e4b-aac-expander-GGUF
- Modelo base en Hugging Face: https://huggingface.co/peytonali/nemotron-bolt-e4b-aac-expander
- Herramienta Halo: https://github.com/whitecircle/halo
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/

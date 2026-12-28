# NeuralNotwerk/kev-4b-Glint-d1q

## Resumen

kev-4b-Glint-d1q es una version cuantizada en enteros de 8 bits del modelo de decision Kev-4B (jaredpalmer/kev-4b), publicada por NeuralNotwerk para su uso exclusivo en el servidor Glint Decision Server (gds). El modelo original es un adaptador LoRA de rango 16 con una cabeza de puntero montado sobre la base Qwen/Qwen3.5-4B-Base; esta build fusiona el adaptador en la base y recodifica 200 matrices del tronco (208 linears enteros) como codigos de 8 bits siguiendo el formato propietario d1q, con pesos y activaciones cuantizados a int8 (w8a8).

El modelo no genera texto libre: responde consultas tipadas (noul, choice, score) sobre un estado. Se distribuye en dos variantes de 4,9 GB cada una: w8a8 y w8a8e. El repositorio ocupa 9,8 GB e incluye ficheros safetensors, tokenizer.json, config.json y una receta de reproduccion (RECIPE.md). Es relevante para quienes despliegan decisiones deterministas en hardware de matrices enteras (Intel, AMD, NVIDIA o CPU) verificando la deriva numerica frente al modelo original en float32, documentada en la model card. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: gated-delta-net y atencion (32 capas), adaptador LoRA rango 16 y cabeza de puntero fusionados sobre Qwen/Qwen3.5-4B-Base |
| Parametros totales | 4B en base (no se desglosa el conteo exacto tras la fusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como limite oficial; el mayor contexto medido en pruebas fue de 9.554 tokens |
| Tipos de cuantizacion | int8 w8a8 con codigos d1q (pesos int8 x activaciones int8); variante w8a8e con ecualizacion previa de canales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors d1q (kev-4b-w8a8.d1q.safetensors y kev-4b-w8a8e.d1q.safetensors, 4,9 GB cada uno); solo ejecutable en Glint Decision Server |

## Arquitectura y entrenamiento

El modelo encadena una base Qwen/Qwen3.5-4B-Base (revision 1001bb4d826a52d1f399e183466143f4da7b741b) con un adaptador LoRA de rango 16 y una cabeza de puntero del proyecto original kev-4b. La fusion se hizo en float32 y despues 200 matrices del tronco concatenado (almacenadas como 208 linears enteros) se recodificaron en codigos int8. Permanecen en float: embeddings, normas, convolucion de la gated-delta-net, gates, recurrencia y norma de salida, productos de atencion y la cabeza de puntero.

Cada codigo entero se resolvio mediante GPTQ contra estadisticas de activacion extraidas de 250 peticiones reales de decision (724 preguntas, 328.240 tokens), sin redondeo directo de pesos. En la variante w8a8e, antes de la resolucion se escalan los canales de entrada de cada matriz entera frente a sus pesos para que los canales pequenos pierdan menos en el paso a 8 bits (herramienta eq.py), manteniendo la misma funcion computada. Las sumas enteras coinciden bit a bit con la simulacion en Python (208 de 208 productos en una peticion dorada) en el backend CPU.

## Capacidades

- Clasificacion y decision sobre un estado: responde preguntas tipadas noul (si/no), choice (eleccion entre opciones) y score (puntuacion).
- Integracion exclusiva con Glint Decision Server (gds): el modelo solo se ejecuta dentro de ese servidor.
- Ejecucion en hardware entero: matrices enteras en tarjetas Intel, AMD (HIP) y NVIDIA (CUDA, pendiente de medir) o en CPU.
- Procesamiento de peticiones de texto con contextos medidos de hasta 9.554 tokens.
- Reproducibilidad numerica: coincidencia bit a bit entre backend CPU y simulacion de Python.
- No soporta generacion de texto libre, tool calling, agentes ni vision segun la informacion disponible.

## Casos de uso

- Clasificacion binaria en produccion (noul): decidir si una condicion se cumple a partir de un estado serializado; la naturaleza determinista y verificable frente a float32 encaja con logicas de gateo.
- Seleccion de opcion entre alternativas (choice): enrutar una peticion hacia uno de varios destinos comparando puntuaciones; la model card demuestra 98,3% de acuerdo con el modelo original en las 58 respuestas choice del conjunto de validacion.
- Puntuacion comparativa (score): ordenar candidatos con una puntuacion continua; en 40 peticiones inventadas (120 respuestas) la diferencia media fue de 0,0094 en w8a8 y 0,0082 en w8a8e.
- Despliegue en CPU sin GPU: el backend CPU (EPYC 7532, 20 hilos no ociosos) completo 86 peticiones en 2.546,7 s, con mediana de 5.948 ms por peticion de menos de 1.500 tokens, viable para cargas de baja concurrencia.
- Inspeccion de decisiones sensibles a empates: la model card desaconseja tratarlas como firmes; util en pipelines que marcan como "indecisa" toda respuesta con margen bajo (los cambios de decision se concentraron en margenes inferiores a 0,10).
- Investigacion sobre cuantizacion GPTQ: el repo incluye RECIPE.md, calib/decider4b/kev_release.py y eq.py, lo que permite reproducir la conversion y la validacion numerica.

## Benchmarks y rendimiento

No hay benchmarks estandar (MMLU, HumanEval, GSM8K). La model card reporta validacion frente al modelo original en float32: 86 peticiones reales retenidas (261 respuestas: 203 noul, 58 choice; 219.834 tokens).

| Run | Diferencia media | Percentil 99 | Mayor | Decisiones cambiadas |
|---|---|---|---|---|
| CPU (EPYC 7532, 20 hilos), w8a8 | 0,0120 | 0,057 | 0,082 | 4 (1,5%), fuera de limites |
| HIP (Radeon AI PRO R9700), w8a8 | 0,0117 | 0,073 | 0,115 | 5 (1,9%), fuera de limites |
| Simulacion entera exacta (40 peticiones), w8a8 | 0,0117 | 0,047 | 0,064 | 1 (0,8%), fuera de limites |
| HIP, w8a8e | 0,0102 | 0,085 | 0,127 | 4 (1,5%), fuera de limites |
| Simulacion entera exacta (40 peticiones), w8a8e | 0,0090 | 0,057 | 0,058 | 0 (0,0%) |

Limites por defecto de `gds check` para backend float32: media 0,01, percentil 99 0,06, mayor 0,15, 1,5% de decisiones cambiadas. Acuerdo con el original: noul 98,0% (w8a8) y 98,5% (w8a8e); choice 98,3% en ambas.

| Run | 86 peticiones en serie | Tokens/s | Mediana (<1.500 tokens) | Peticion mas larga (9.554 tokens) |
|---|---|---|---|---|
| CPU (EPYC 7532, 20 hilos) | 2.546,7 s | 86 | 5.948 ms | 104.216 ms |
| HIP (Radeon AI PRO R9700) | 31,2 s | dato no disponible | no disponible | no disponible |

## Requisitos de hardware

- Tamanos de fichero: 4,9 GB por variante (w8a8 y w8a8e); el repo completo ocupa 9,8 GB.
- Backends medidos: CPU (EPYC 7532, 20 hilos) y HIP/ROCm sobre Radeon AI PRO R9700.
- Backends no medidos: CUDA (RTX 4090), Vulkan (Arc Pro B70 y R9700 y RTX 4090), SYCL (Arc Pro B70) y Metal.
- Ejecucion en GPU de consumo: no se ha verificado, si bien el formato entero esta disenado para matrices enteras de tarjetas Intel, AMD y NVIDIA y el peso de 4,9 GB cabe en tarjetas con 8 GB o mas; no hay resultados publicados que lo confirmen.
- Opciones de despliegue: exclusivamente Glint Decision Server (github.com/NeuralNotwerk/Glint-Decision-Server). No hay adaptacion documentada a vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: en HIP, 86 peticiones en serie en 31,2 s (mas de 2,7 peticiones por segundo); en CPU, mediana de 5.948 ms por peticion corta y 104,2 s para 9.554 tokens.

## Comparativa con modelos similares

El modelo solo se ejecuta en Glint Decision Server y responde consultas tipadas, por lo que no es directamente comparable con clasificadores genericos. Se compara con su base y con el modelo original del que deriva.

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kev-4b-Glint-d1q (este) | 4B | medido hasta 9.554 tokens | Decision tipada int8 (noul, choice, score) en Glint | Apache 2.0 | Hugging Face |
| jaredpalmer/kev-4b | 4B sobre Qwen3.5-4B-Base | no disponible | Decision en float32; referencia de validacion | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | Base generativa de proposito general | no disponible | Hugging Face |

## Limitaciones y advertencias

- Ambas variantes quedan fuera de los limites por defecto de `gds check` en media, percentil 99 y decisiones cambiadas (run HIP: media 0,0117 en w8a8 y 0,0102 en w8a8e frente al limite de 0,01).
- Los cambios de decision se concentran en margenes inferiores a 0,10: en el run HIP, 3 de 6 respuestas con margen bajo 0,03 cambiaron en w8a8 y en w8a8e. Toda respuesta con margen pequeno debe tratarse como indecisa.
- El servidor y la receta se calibraron con trafico propio; no hay evaluacion con respuestas correctas conocidas ni con peticiones fuera de ese trafico.
- No se ha medido la precision en SYCL, CUDA, Vulkan ni Metal, ni en contextos superiores a 9.554 tokens, ni ninguno de los benchmarks publicados del modelo original.
- La version score casi no cuenta con trafico real: su validacion (40 peticiones inventadas) solo sirve como indicacion.
- Idiomas soportados no disponibles: solo hay evidencia de peticiones mayoritariamente en ingles segun la nomenclatura de la model card, sin documentar.
- Dependencia total de Glint Decision Server: no hay pesos convertibles a GGUF ni a otros formatos, lo que bloquea su uso con motores estandar.
- Licencia Apache 2.0 permite uso comercial, pero obliga a conservar avisos y, al tratarse de un modelo modificado de Qwen3.5-4B-Base y kev-4b, conviene revisar las condiciones y atribuciones del proyecto original.
- Riesgo de deriva frente al modelo original: incluso validaciones correctas del mismo fichero difieren entre si (HIP frente a simulacion: media 0,013, 3 decisiones en 132 respuestas), por lo que las decisiones han de validarse en el backend de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/kev-4b-Glint-d1q
- Modelo base de la cuantizacion: https://huggingface.co/jaredpalmer/kev-4b
- Modelo base subyacente: https://huggingface.co/Qwen/Qwen3.5-4B-Base (revision 1001bb4d826a52d1f399e183466143f4da7b741b)
- Servidor de inferencia (Glint Decision Server): https://github.com/NeuralNotwerk/Glint-Decision-Server
- Ficheros del repo: kev-4b-w8a8.d1q.safetensors, kev-4b-w8a8e.d1q.safetensors, release/tokenizer.json, release/config.json, RECIPE.md
- Revision de la que deriva el adaptador: jaredpalmer/kev-4b@6cfce5c2fa4b4bd64026336ab649c5ca78857d52

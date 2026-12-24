# Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix

## Resumen

Inkling-2-Mini Tenstorrent Tensix es una cuantizacion de los pesos del modelo thinkingmachines/Inkling-2-Mini (revision 1fb4134b9a74f9681054f4ef82e4bf1f458a2337) publicada por Xylolabs, disenada especificamente para ejecutarse en NPUs Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es una arquitectura MoE, y esta version redistribuye las matrices expertas en formatos de bloque bfloat4_b y bfloat8_b adaptados a la rejilla BFP de Tensix, con embeddings, normas, convoluciones y pesos del router en bf16 y los sesgos del router y las consultas de loop en fp32.

El paquete ocupa 20,041 GB empaquetados (52,2 GB en el repositorio completo) y se ejecuta con una sola chip Blackhole mediante el runner tensix-runner v0.2.1 o posterior. Es relevante porque demuestra la viabilidad de inferir un MoE de cierto tamano en hardware de inferencia de bajo consumo: las mediciones reportadas indican 38,4 W de potencia de placa y 7,764 J/token en decodificacion, aunque el rendimiento absoluto es muy bajo (4,8 tok/s en tg128).

No hay informacion publica en la ficha sobre parametros totales, longitud de contexto ni datos de entrenamiento mas alla de lo implicito en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer segun el modelo base (no se detalla en la ficha) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE; el numero no consta) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (gate/up de expertos enrutados), bfloat8_b (down de expertos, proyecciones de atencion, LM head), bf16 (embeddings, normas, convoluciones, router), fp32 (sesgos del router, consultas de loop) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (sujeta ademas a la Acceptable Use Policy de Thinking Machines Lab) |
| Formato de pesos | safetensors (top.safetensors y layers-00.safetensors a layers-23.safetensors), con export.json describiendo la rejilla BFP |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con un parametro de etiqueta "inkling2-loop", que sugiere un mecanismo de bucle o reutilizacion de capas con consultas (loop queries) almacenadas en fp32; no hay descripcion detallada del funcionamiento del bucle en la informacion disponible. El checkpoint cuantizado contiene capas numeradas de layers-00 a layers-23, lo que indica al menos 24 bloques. Las proyecciones de atencion y el LM head se mantienen en bfloat8_b, las operaciones de enrutado se almacenan en bf16/fp32 y las matrices gate/up de los expertos enrutados se comprimen a bfloat4_b.

No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO. Tampoco hay innovaciones tecnicas de inferencia documentadas en esta ficha aparte del uso de formatos BFP propios de Tensix-Cement. El proceso de cuantizacion se realizaria mediante GPTQ a formatos de bloque BFP (segun la referencia al repositorio tensix-bfp-gptq en las imagenes de la model card), pero no se detalla la receta.

## Capacidades

- Generacion de texto en ingles, con pipeline text-generation.
- Ejecucion como modelo MoE cuantizado con decodificacion greedy determinista: se reporta coincidencia exacta 32/32 entre modo eager y trazado en pruebas de decodificacion greedy.
- Razonamiento y codigo: capacidades heredadas del modelo base, no verificadas en esta cuantizacion.
- Soporte de tool calling y function calling: no documentado para este checkpoint.
- Modo agentico o multi-step reasoning: no documentado.
- Capacidades multilingues: solo ingles segun la etiqueta de idioma.
- Capacidades especiales: no hay vision, audio ni modo thinking documentados en la ficha.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole o Wormhole con bajo consumo: el paquete esta pensado para ejecutarse en una unica chip Blackhole p300c con 38,4 W de potencia de placa, adecuado para despliegues en borde o laboratorios con NPUs Tensix.
- Prototipado de aplicaciones sobre NPUs Tensix: uso de tensix-runner para validar cambios en kernels o en el propio modelo MoE, aprovechando la traza de ejecucion (--trace) y el export.json de rejillas BFP.
- Investigacion sobre cuantizacion BFP4/BFP8 en MoE: el paquete permite comparar la precision de pesos en bfloat4_b frente a bfloat8_b frente al modelo base, con BENCHMARKS.md como referencia.
- Evaluacion de eficiencia energetica: los 7,764 J/token reportados permiten estudios comparativos frente a GPUs en tareas de generacion de texto corta en ingles.
- Docencia y demostracion de inferencia en hardware no-GPU: el comando unico de download y ejecucion con tensix-runner facilita reproducir una ejecucion completa.
- Pruebas de regresion de kernels Tensix: el fix de v0.2.1 corrigio el intercambio de matrices gate/up de expertos; este checkpoint sirve como caso de prueba concreto para validar esa correccion (con la advertencia de que no se ha vuelto a ejecutar en chip tras el arreglo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card referencia BENCHMARKS.md para comparaciones de precision, pero los datos no estan en la ficha.

Mediciones de velocidad del autor en una chip Blackhole p300c (QuietBox 2, tensix-runner y tensix-kernels con fecha de 2026-12-21, decodificacion trazada de un solo usuario, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d1024 (tok/s) | tg512 (tok/s) | Potencia placa | Energia |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4/ | 1 | 2,89 | 4,80 | 4,69 | 4,95 | 38,4 W | 7,764 J/tok |

Advertencias del autor: estas cifras se midieron antes del fix de v0.2.1 y no se han repetido.

## Requisitos de hardware

- VRAM: no aplica directamente; el objetivo es NPU Tensix, no GPU. El paquete bfp4 ocupa 20,041 GB empaquetados.
- Hardware objetivo: una unica chip Tenstorrent Blackhole p300c (probado) o Wormhole (soportado segun la ficha).
- Cabe en GPU consumer: no esta documentado; el formato BFP es especifico de Tensix.
- Despliegue: tensix-runner v0.2.1 o posterior desde el repositorio XylolabsInc/tensix-runner, y el model zoo de Xylolabs.
- Latencia y throughput: 2,89 tok/s de prefill (pp512) y aproximadamente 4,69-4,95 tok/s de generacion en la chip Blackhole p300c, con 38,4 W y 7,764 J/token.
- Requisito critico de version: versiones anteriores a v0.2.1 intercambian las matrices gate y up de cada experto y la respuesta repite una frase; el fix se valido solo en simulador Blackhole con modelos pequenos aleatorios y estos pesos no se han vuelto a ejecutar en chip desde entonces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | referencia original; esta cuantizacion es derivada | apache-2.0 + Acceptable Use Policy | Hugging Face |
| Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix | no disponible | no disponible | 4,80 tok/s tg128 en Blackhole p300c | apache-2.0 + Acceptable Use Policy | Hugging Face |

No hay otros modelos comparables documentados en la informacion disponible (mismo tamano, misma tarea o mismo hardware Tensix).

## Limitaciones y advertencias

- Solo ingles: la etiqueta de idioma es en; no se documentan capacidades multilingues.
- Precision reducida: los expertos gate/up estan en bfloat4_b, lo que puede degradar calidad frente al modelo base; las comparativas estan en BENCHMARKS.md, no incluidas en la ficha.
- Rendimiento muy bajo en hardware Tensix: 4,8 tok/s de generacion limita usos interactivos o de produccion con muchos usuarios.
- Riesgo de regresion en versions: usar exclusivamente tensix-runner v0.2.1 o posterior; versiones previas producen salidas degeneradas.
- Verificacion incompleta del fix: el arreglo de v0.2.1 solo se probo en simulador con modelos aleatorios pequenos; estos pesos no se han ejecutado en chip tras la correccion.
- Mediciones no repetidas: las cifras de velocidad se tomaron antes del fix y no se han vuelto a medir.
- Licencia: Apache 2.0, pero el uso derivado de Inkling-2-Mini queda ademas sujeto a la Model Acceptable Use Policy de Thinking Machines Lab (https://thinkingmachines.ai/model-acceptable-use-policy/).
- Descargas 0 y solo 1 like: proyecto comunitario reciente (creado el 2026-12-01), sin validacion independiente amplia.
- Proyecto no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No hay datos de contexto maximo, parametros ni entrenamiento; no debe asumirse nada que no conste en el checkpoint o en el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model zoo (guia de ejecucion): https://modelzoo.xylolabs.com/m/inkling-2-mini-tenstorrent-tensix/
- Runner (repositorio): https://github.com/XylolabsInc/tensix-runner
- Release v0.2.1 del runner: https://github.com/XylolabsInc/tensix-runner/releases/tag/v0.2.1
- Repositorio de cuantizacion BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/

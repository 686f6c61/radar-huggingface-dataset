# netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF

## Resumen

Qwen4-35B-A3B-hermes-adapted-GGUF es un conjunto de ficheros GGUF publicados por NetProjects a partir del modelo base Qwen/Qwen4-35B-A3B (Qwen, 35B de parametros totales y 3B activos en arquitectura MoE) con el adaptador Hermes de Harness Hub ya fusionado en los pesos. El adaptador entrena el modelo para funcionar como cerebro del agente Hermes de Nous Research en los tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`), de forma que no hace falta cargar un LoRA aparte en tiempo de inferencia.

La relevancia practica es triple: reduce el consumo de tokens de salida en tareas de agente (entre un 24 y un 29 % menos en SWE-bench Pro y entre un 12 y un 38 % menos en Terminal-Bench 2.1, segun cifras del propio Harness Hub medidas sobre el modelo sin cuantizar), conserva la capacidad de entrada de imagen mediante el fichero `mmproj` y ofrece cuantizaciones desde Q2_K hasta Q8_0 (25,2 a 60,0 GB) con matriz de importancia propia, por lo que puede ejecutarse en equipos de 24, 32, 48 y 64 GB de memoria unificada o en GPU con llama.cpp.

El repo se creo el 22 de diciembre de 2026 y acumula unos 11.614 descargas, con licencia Apache 2.0 y soporte declarado para `llama.cpp` y las aplicaciones construidas sobre él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa MTP (multi-token prediction); el modelo base es Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (el nombre comercial del repo indica 35B) |
| Parametros activos | 3B (indicado por el sufijo A3B del nombre del modelo) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 32768` y las mediciones de memoria se hicieron con contexto de 16K |
| Tipos de cuantizacion | Q2_K, Q2_K_XL, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 (mas `mmproj` en BF16 para vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero adicional `mmproj-Qwen4-35B-A3B-BF16.gguf` para vision) |
| Tamano de los ficheros | 25,2 GB (Q2_K) a 60,0 GB (Q8_0); `mmproj` 0,9 GB |
| Modelo base | harness-hub/Qwen4-35B-A3B-hermes-adapted (revision `0f0d0679`) sobre Qwen/Qwen4-35B-A3B (revision `e45bb952`) |
| Libreria | gguf / llama.cpp (build con soporte Qwen4, p. ej. b12974) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura MoE de Qwen4-35B-A3B, con 35B de parametros totales de los que 3B permanecen activos por token, e incluye una capa MTP (multi-token prediction) y una tabla de n-gramas que el fichero GGUF conserva. El adaptador Hermes se fusiono en los pesos BF16 originales con la formula W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atencion que entrena. No se indica en la informacion disponible el numero de tokens de preentrenamiento ni la composicion del dataset del modelo base.

El proceso de cuantizacion fue: fusion del adaptador sobre BF16, conversion a BF16 GGUF con el conversor de llama.cpp (incluyendo la capa MTP y la tabla de n-gramas) y cuantizacion con una matriz de importancia propia generada con texto general de calibracion (300 × 512 tokens). Las variantes `_XL` usan el esquema por tensor de Unsloth para Qwen4 aplicado a los pesos de NetProjects con llama.cpp estandar. Cada fichero supero una verificacion con `llama-server` que incluyo respuesta normal, llamada a herramienta con devolucion del resultado y respuestas en esfuerzo `low` y `high`. No se detalla si el adaptador Hermes se entreno con RLHF, DPO u otro metodo.

## Capacidades

- Generacion de texto conversacional y multi-turno.
- Razonamiento configurable por peticion mediante `chat_template_kwargs` con `reasoning_effort` en `low`, `high` o `xhigh` (etiquetas think internas del modelo base).
- Llamada a funciones y herramientas (tool calling) verificado en las pruebas del autor con `--jinja`.
- Operacion como agente multi-paso: el adaptador Hermes esta optimizado para el bucle del agente Hermes de Nous Research, con reduccion de tokens de salida.
- Entrada de imagen (image-text-to-text) al cargar el fichero `mmproj-Qwen4-35B-A3B-BF16.gguf` con `--mmproj`; el adaptador no modifica la parte de vision.
- Capacidades multilingues: no disponibles en la model card.

## Casos de uso

- Agentes de software autonomos (SWE-bench Pro): el adaptador reduce un 24-29 % los tokens de salida por intento resuelto con exactitud dentro de 3 puntos del base, lo que abarata el coste por tarea en entornos de resolucion de incidencias de codigo.
- Automatizacion de terminal y DevOps (Terminal-Bench 2.1): pensado para agentes que ejecutan comandos en bucle, con un 12-38 % menos de tokens generados en ese benchmark.
- Integracion en el agente Hermes: el modelo esta entrenado expresamente para los tres niveles de esfuerzo del agente, por lo que puede desplegarse con un `reasoning_effort` por peticion segun presupuesto de latencia.
- Asistente de escritorio con memoria unificada: la cuantizacion Q2_K cabe en 15 GB de pico (Mac de 24 GB) y Q4_K_XL en 25 GB (Mac de 48 GB), lo que permite ejecucion local sin GPU dedicada.
- Procesamiento de documentacion con imagen: al añadir el `mmproj` BF16 (0,9 GB) se puede preguntar sobre capturas, diagramas o pantallazos dentro de un flujo conversacional.
- Servidor de herramientas en intranet: con `llama-server` y `--jinja` se exponen llamadas a funciones verificadas, util para integrar el modelo en pipelines internos de atencion a desarrolladores.
- Evaluacion comparativa de cuantizaciones: el repo ofrece ocho calidades distintas del mismo modelo fusionado, util para medir el impacto de la cuantizacion sobre el comportamiento de agente.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo sin cuantizar bajo el agente Hermes, medidos por Harness Hub y no reproducidos por NetProjects sobre los GGUF:

| Metrica | low | high | xhigh |
|---|---|---|---|
| SWE-bench Pro: cambio de exactitud frente al base | +2,6 puntos | +2,6 puntos | −0,7 puntos |
| SWE-bench Pro: ahorro de tokens de salida | 24-29 % | 24-29 % | 24-29 % |
| Terminal-Bench 2.1: cambio de exactitud frente al base | −1,0 puntos | −5,0 puntos | −1,5 puntos |
| Terminal-Bench 2.1: ahorro de tokens de salida | 12-38 % | 12-38 % | 12-38 % |

No se publican valores absolutos de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria pico medida a 16K de contexto, con tabla de n-gramas en SSD (`--lazy-mode on`): 15 GB (Q2_K), 17 GB (Q2_K_XL), 20 GB (Q3_K_XL), 23 GB (Q4_K_M), 25 GB (Q4_K_XL, recomendado), 26 GB (Q5_K_M), 30 GB (Q6_K) y 38 GB (Q8_0).
- Encaje declarado por el autor: Q2_K en Mac de 24 GB; Q2_K_XL y Q3_K_XL en 32 GB; Q4_K_M, Q4_K_XL, Q5_K_M y Q6_K en 48 GB; Q8_0 en 64 GB.
- Vision añade aproximadamente 1 GB de memoria con `mmproj`.
- Ejecucion en GPU: `-ngl 99` descarga todas las capas; en tarjetas de 24 GB solo entrarian las cuantizaciones de menor tamano si el pico coincide con el de memoria unificada, dato que el autor no confirma para GPU dedicada.
- Despliegue: llama.cpp (build con soporte Qwen4; el autor uso b12974) via `llama-server` con `--jinja --lazy-mode on`. Para Apple Silicon existen builds MLX del mismo modelo fusionado en 2,5, 3, 4, 5, 6 y 8 bits (repos LayerFit-MLX de NetProjects).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B/A3B (56,38B segun Hub) | GGUF cuantizado, 8 variantes | Apache 2.0 | Publico en el Hub |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | 35B/A3B | Pesos base sin cuantizar con adaptador | No disponible en la informacion | Publico en el Hub |
| netprojects/Qwen4-35B-A3B-GGUF | 35B/A3B | GGUF cuantizado sin adaptador | Apache 2.0 (hereda de Qwen) | Publico en el Hub |
| unsloth/Qwen4-35B-A3B-GGUF | 35B/A3B | GGUF con esquema por tensor XL | No disponible en la informacion | Publico en el Hub |
| netprojects/Qwen4-35B-A3B-pi-adapted-GGUF y -opencode-adapted-GGUF | 35B/A3B | GGUF cuantizado con otros adaptadores de agente | Apache 2.0 | Publico en el Hub |

No hay datos de rendimiento sobre los ficheros cuantizados que permitan comparar la exactitud entre los repositorios GGUF.

## Limitaciones y advertencias

- Las metricas de ahorro y exactitud provienen de Harness Hub sobre el modelo BF16; NetProjects no ha evaluado los GGUF cuantizados, por lo que la degradacion por cuantizacion es desconocida.
- El modelo activa 3B parametros por token, pero los ficheros de mayor calidad (Q6_K, Q8_0) ocupan 51,3 y 60,0 GB, fuera de GPU consumer comun.
- Los ficheros `_XL` dependen del esquema por tensor de Unsloth para Qwen4; un build antiguo de llama.cpp puede no interpretarlos correctamente.
- La tabla de n-gramas permanece en disco con `--lazy-mode on`, lo que introduce dependencia de almacenamiento SSD y del comportamiento de memoria de llama.cpp.
- La exactitud de imagen no se ha medido; el `mmproj` es el original de Qwen sin adaptar.
- Se recomienda configurar `reasoning_effort` por peticion: un esfuerzo `xhigh` indefinido encarece cada llamada y en Terminal-Bench 2.1 el nivel `high` pierde 5 puntos de exactitud frente al base.
- No hay informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni uso comercial mas alla de la licencia Apache 2.0 heredada del modelo base.
- La capa MTP y el adaptador se fusionaron sobre una revision concreta del modelo base (`e45bb952`); cambios posteriores de Qwen no estan reflejados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Modelo con adaptador (Harness Hub): https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente Hermes: https://github.com/NousResearch/hermes-agent
- GGUF de referencia de NetProjects sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Adaptador para pi: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Adaptador para OpenCode: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- MLX 2,5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit
- MLX 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- MLX 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- MLX 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit
- MLX 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit
- MLX 8 bits (enlace parcial en la informacion disponible): https://huggingface.co/netprojects/Qwe
- Sitio del autor: https://netprojects.com

# refinefuture-ai/Qwen3.5-35B-A3B-REFFT

## Resumen

Qwen3.5-35B-A3B-REFFT es una distribucion cuantizada del modelo Qwen3.5-35B-A3B de Qwen, empaquetada por refinefuture-ai en un formato propietario denominado REFFT (`refft.hexagon.pipeline.v1`) orientado a aceleradores Hexagon de Qualcomm. El paquete aplica cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) sobre el modelo base, que es un transformer de arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token.

Su relevancia es acotada pero especifica: no es un modelo nuevo, sino un artefacto de despliegue pensado para ejecutar el modelo base sobre hardware Qualcomm IQ-9075 / QCS9075 (CDSP1, Hexagon v73) mediante la herramienta `refft-hexagon`. El repositorio ocupa 19,0 GB y se publica bajo licencia Apache 2.0, heredando la del modelo base. No incluye pesos en safetensors ni GGUF: el unico artefacto es un bundle `.refft` con ABI C pura v2.

La ficha debe leerse como lo que es: una ficha de un paquete de cuantizacion para un runtime concreto, no de un modelo con benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer; modelo base Qwen/Qwen3.5-35B-A3B |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | ~3B (segun nombre "A3B" del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), esquema `cabiv2` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `refft.hexagon.pipeline.v1` (bundle `.refft`, ABI C v2); no safetensors ni GGUF |
| Tamano del repositorio | 19,0 GB |
| Wire hash | `bf1e44b40eaaa1e0` |
| Hardware verificado | Qualcomm IQ-9075 / QCS9075 (CDSP1, Hexagon v73) |
| Paralelismo soportado | TP=2 rolling, dual-CDSP |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B es un transformer con mezcla de expertos: 35.000 millones de parametros totales de los que se activan aproximadamente 3.000 millones por token. Esta ficha no documenta la arquitectura interna del base (atencion, capas, dimensiones), ni los datos de entrenamiento, ni si hubo RLHF o DPO; esa informacion corresponde a la model card del modelo base, no a este repositorio.

Lo que si documenta este repositorio es el proceso de cuantizacion y empaquetado: conversion a W4A16 con esquema `cabiv2`, generacion de un bundle con formato `refft.hexagon.pipeline.v1`, ABI C pura v2 y wire hash `bf1e44b40eaaa1e0`. El bundle ha sido verificado en Qualcomm IQ-9075 / QCS9075 sobre CDSP1 con Hexagon v73 en modo rolling, con resultados de prefill `runs=40 window_waits=0`, decode `runs=12` y `exchanges n=200 remap_wall_us median=23.5`. El soporte de TP=2 rolling se inicializa una vez en carga y se reutiliza entre ejecuciones con `--repeat`, sin necesidad de rank packs separados.

## Capacidades

- Generacion de texto autoregresiva mediante el runtime `refft-hexagon` (subcomandos `bench`, `cli` y `serve`).
- Inferencia en modo prefill y decode con ventana de contexto configurable por parametro `--context` (el ejemplo de la model card usa 128).
- Paralelismo de tensor TP=2 sobre dos CDSP: `--tp_decode=single` ejecuta prefill en TP=2 y decode en el rango 0; `--tp_decode=tp` decodifica en ambos rangos.
- Servicio HTTP mediante `refft-hexagon serve` con puerto configurable.
- Capacidades heredadas del modelo base (razonamiento, codigo, matematicas, tool calling, multilingue) no estan documentadas en esta model card y deben consultarse en la ficha de Qwen/Qwen3.5-35B-A3B.
- No se documenta soporte de vision, audio, agentes ni modo de razonamiento extendido en este repositorio.

## Casos de uso

- Inferencia en dispositivo Qualcomm IQ-9075 / QCS9075: el bundle esta verificado en ese SoC concreto sobre CDSP1 y Hexagon v73; es el escenario principal y el unico respaldado por datos de la model card.
- Despliegue con paralelismo TP=2 en placas dual-CDSP: el runtime inicializa TP=2 en carga y lo reutiliza entre ejecuciones con `--repeat`, lo que reduce el coste de arranque en cargas repetidas de benchmark o produccion.
- Servicio HTTP local de generacion de texto: `refft-hexagon serve --tp-size 2 --port 8080` expone el modelo como endpoint, adecuado para integraciones en entornos embebidos o de borde donde no se dispone de GPU.
- Benchmark de prefill y decode en hardware Hexagon: los subcomandos `bench` con `--prompt_ids`, `--max_new_tokens` y `--context` permiten medir latencia y throughput de forma reproducible sobre el dispositivo objetivo.
- Evaluacion de cuantizacion W4A16 en MoE: el paquete permite comparar la calidad del modelo base frente a la version cuantizada a 4 bits en pesos, util para decidir si la perdida de precision es aceptable en una aplicacion concreta.
- Prototipado con CLI: `refft-hexagon cli --prompt "Hello" --max_new_tokens 32` sirve para pruebas rapidas de generacion sin levantar un servidor.
- Integracion en pipelines de borde con presupuesto de memoria reducido: el bundle de 19,0 GB en W4A16 es sustancialmente menor que los pesos en 16 bits del modelo base de 35B, lo que facilita su carga en dispositivos con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye metricas de ejecucion del runtime en el dispositivo verificado:

| Metrica | Valor |
|---|---|
| Prefill en IQ-9075 / QCS9075 | runs=40, window_waits=0 |
| Decode en IQ-9075 / QCS9075 | runs=12 |
| Remap de intercambios | exchanges n=200, remap_wall_us mediana=23.5 |

No se proporcionan cifras de tokens por segundo ni latencia por token.

## Requisitos de hardware

- Hardware objetivo: Qualcomm IQ-9075 / QCS9075 con CDSP1 y Hexagon v73. El bundle esta verificado en esa plataforma; no se documenta soporte en GPU NVIDIA, AMD ni CPU generica.
- Memoria: el repositorio ocupa 19,0 GB en disco; el runtime debe cargar el bundle completo en la memoria del dispositivo, por lo que se requiere al menos esa capacidad disponible en el SoC.
- Configuracion TP=2: requiere dos CDSP (`--htp_count=2`, `--tp_peer_device_id=0`) y un timeout configurable (`--tp_timeout_ms`, ejemplo de 30000 ms).
- Despliegue: exclusivamente mediante `refft-hexagon` (subcomandos `bench`, `cli`, `serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.refft` no es compatible con esos runtimes.
- Latencia y throughput: no disponibles; solo se publican metricas de ejecucion del runtime (runs, window_waits, remap_wall_us) sin unidades de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-REFFT | 35B totales, ~3B activos | no disponible | `.refft` (Hexagon) | Apache 2.0 | Hugging Face, runtime `refft-hexagon` |
| Qwen/Qwen3.5-35B-A3B (base) | 35B totales, ~3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones W4A16 del mismo base | 35B totales, ~3B activos | no disponible | GGUF, AWQ, GPTQ (segun runtime) | Apache 2.0 | no disponible en la informacion proporcionada |

La comparativa relevante es frente al modelo base: este repositorio no cambia la arquitectura ni el entrenamiento, solo el formato y la precision. Frente a cuantizaciones GGUF o AWQ del mismo base, la diferencia es el runtime objetivo (Hexagon frente a llama.cpp o vLLM); no hay datos de calidad comparada en la informacion disponible.

## Limitaciones y advertencias

- El formato `.refft` es propietario y solo lo consume `refft-hexagon`; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion W4A16 introduce perdida de precision en pesos; no se publican evaluaciones de calidad que cuantifiquen ese impacto frente al modelo base.
- El bundle solo esta verificado en IQ-9075 / QCS9075 con Hexagon v73; no hay garantia de funcionamiento en otras revisiones de Hexagon ni en otros SoC.
- La model card no documenta idiomas soportados, longitud de contexto maxima ni capacidades del modelo base (razonamiento, codigo, tool calling); deben consultarse en la ficha de Qwen/Qwen3.5-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-20); no hay evidencia de uso en produccion por terceros.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y aviso deben verificarse tambien en la licencia del modelo base.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos de este paquete; aplican los del modelo base.
- El wire hash `bf1e44b40eaaa1e0` y la ABI C v2 implican que cambios de version del runtime pueden romper la compatibilidad del bundle.

## Enlaces

- Hugging Face: https://huggingface.co/refinefuture-ai/Qwen3.5-35B-A3B-REFFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios ni demos.

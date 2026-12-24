# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix es un export cuantizado de Qwen/Qwen3.6-35B-A3B empaquetado en tiles para las NPU Tensix de Tenstorrent (Blackhole y Wormhole). Lo publica Xylolabs, proyecto comunitario independiente no afiliado a Tenstorrent, y esta pensado para ejecutarse con el runtime `tensix-runner` en version v0.2.0 o posterior.

El modelo base es un MoE de 35.000 millones de parametros totales y alrededor de 3.000 millones activos (de ahi el sufijo A3B), con capacidad multimodal de entrada imagen-texto. Este export reduce el peso a 23,586 GB mediante cuantizacion block-floating-point `bfloat4_b` en atencion, DeltaNet, expertos enrutados y expertos compartidos, manteniendo el resto en `bf16` con el layout nativo de tiles Tensix. El pipeline declarado es `image-text-to-text`.

Su relevancia es practica: permite ejecutar un modelo de razonamiento multimodal de 35B en hardware Tensix con un consumo medido de 54,8 W a 1 chip y un throughput en generacion de hasta 116,97 tok/s en modo estable con 4 chips en tensor parallel (TP4). No esta orientado a GPU consumer sino a aceleradores de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet (base: Qwen3.6-35B-A3B); export empaquetado en tiles Tensix con cuantizacion block-floating-point |
| Parametros totales | 35B (serie 35B-A3B, segun nombre del modelo base) |
| Parametros activos | 3B (serie A3B, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block-floating-point de 4 bits) en atencion, DeltaNet y expertos; `bf16` en el resto |
| Idiomas soportados | Ingles y coreano verificados en la evaluacion de KL; lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout de tiles Tensix (`bfp4-packed/`), 23,586 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B es una mezcla de expertos (MoE) de tipo Transformer con capas DeltaNet. El export de Xylolabs no reentrena los pesos, sino que aplica una cuantizacion block-floating-point GPTQ (`bfloat4_b`) y empaqueta los tensores en el formato de tiles que consumen los nucleos Tensix de Tenstorrent. Segun la model card, la cuantizacion se aplica a la atencion, las capas DeltaNet, los expertos enrutados y los expertos compartidos, mientras que el resto de tensores se mantiene en `bf16`, lo que limita la perdida de calidad medida como divergencia KL.

La calidad del export se valida con KL medio de 0,05013 sobre 8.188 posiciones de texto plano en ingles (WikiText-2) y coreano (Wikipedia en coreano). No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas para el proceso de cuantizacion mas alla de la etiqueta GPTQ y el formato `bfloat4_b`. El runtime `tensix-runner` ofrece modo `--trace` y `--kernels` para ejecucion optimizada en los chips y soporte de entrada de imagen (`--image`) en Blackhole desde v0.2.0.

## Capacidades

- Generacion de texto autoregresiva con decodificacion de tokens en modo plain decode.
- Procesamiento multimodal de entrada imagen-texto (pipeline `image-text-to-text`, `--image` en Blackhole con `tensix-runner` v0.2.0+).
- Mezcla de expertos (MoE) con parametros activos de aproximadamente 3B, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Soporte de cuantizacion de bajo bit en formato bloque `bfloat4_b` disenado para tiles Tensix.
- Ejecucion en paralelo tensorial entre 1, 2 y 4 chips (TP2, TP4) con Berry/FABRIC en Tenstorrent.
- Capacidades de razonamiento, codigo, matematicas o tool calling del modelo base: no disponibles en la informacion detallada de la model card, aunque son atribuibles a la serie Qwen3.6 sin datos confirmados en esta ficha.
- Idiomas: validados en ingles y coreano; resto de idiomas del modelo base no disponible.

## Casos de uso

- Inferencia local en nodos Tenstorrent: desplegar un modelo MoE de 35B en un chasis TT-QuietBox 2 con Blackhole p300c, obteniendo decodificacion de 80-117 tok/s con consumo entre 54,8 W (1 chip) y 183,9 W (4 chips), adecuado para entornos donde la eficiencia energetica por token (0,606 J/tok a 1 chip) es prioritaria.
- Servicio multimodal en el edge o en centros de datos con NPU: usar la ruta `--image` en Blackhole para describir imagenes, responder preguntas visuales o extraer informacion de capturas en tareas de crop scanning, clasificacion o asistencia a personas con discapacidad visual.
- Evaluacion y benchmarking de cuantizacion: servir como referencia reproducible de la perdida de calidad de `bfloat4_b` frente al modelo base usando el KL de 0,05013 sobre WikiText-2 y Wikipedia coreana como metrica de control.
- Despliegue en paralelo TP2/TP4: escalar throughput de 80,31 tok/s (1 chip) a 116,97 tok/s estables (4 chips) para servicios de generacion en streaming o procesamiento por lotes con la misma latencia por token.
- Prototipado de agentes y modulos de razonamiento: la serie A3B del modelo base sugiere uso intensivo de thinking mode y tool calling; conviene validar las etiquetas think del modelo base y el comportamiento en tareas de varios pasos con el runtime antes de pasar a produccion.
- Integracion en pipelines de lnferencia interna para aplicaciones de atencion al cliente y asistentes documentales con soporte de contexto largo, siempre que se verifique la ventana de contexto efectiva del export (no disponible en la model card).
- Investigacion academica sobre MoE cuantizado: usar el export para estudiar la interaccion entre cuantizacion de bloques y calidad en modelos MoE con DeltaNet, comparando KL y throughput consumo-energetico.
- Validacion y documentacion del export: ejecutar el comando `tensix-runner run ... --chips 4 --trace --kernels` para reproducir los benchmark publicados en Blackhole p300c antes de desplegar en propio hardware.

## Benchmarks y rendimiento

Metrica de calidad del export (cuantizacion):

| Folder | Precision | Tamano (GB) | Mean KL |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion, DeltaNet, expertos enrutados y compartidos en `bfloat4_b`; resto `bf16` | 23,586 | 0,05013 |

Evaluacion en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, `--kernels` con trazas, batch 1, plain decode, `ttnn 0.83.0`):

| Folder | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Estable (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Los tests de conformidad indican que 1c, 2c y 4c coinciden con el modo eager en 32 de 32 verificaciones. No hay benchmarks de calidad de tareas (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- NPU Tenstorrent Tensix (Blackhole y Wormhole). La evaluacion documentada emplea Blackhole p300c y chasis TT-QuietBox 2 con 4 chips y 180 W TDP.
- Tamano del export: 23,586 GB en el folder `bfp4-packed/`, lo que requiere almacenamiento equivalente en local-dir para `hf download`.
- Configuraciones probadas: 1 chip (TP1), 2 chips (TP2) y 4 chips (TP4); 4 chips en la fuente de `tensix-runner` de 2026-12-19 mas `tensix-kernels` de 2026-12-17 con `FABRIC_1D_RING`.
- GPU consumer: no disponible este modelo en GPU; no hay ruta de ejecucion descrita para CUDA, ROCm ni adaptador Metal. Como alternativa, se puede descomprimir a `bf16` con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para ejecutar en Transformers, aunque esto implicaria un modelo base de 35B y recursos de hardware no especificados.
- Despliegue: `tensix-runner` v0.2.0 o posterior; tambien `ttnn 0.83.0` como dependencia. vLLM, llama.cpp, Ollama y TGI no aplican a esta ruta de NPU.
- Latencia y throughput: pp512 entre 1.958 y 2.906 tok/s segun numero de chips; generacion de 80,31 a 116,97 tok/s en modo estable; energia de 0,606 J/tok a 183,9 W/1 chip hasta 1,573 J/tok a 4 chips.
- Tamaño del repo en Hugging Face: 23,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Export/Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tenstorrent-Tensix (este) | 35B totales / ~3B activos | no disponible | `bfloat4_b` empaquetado en tiles Tensix (23,6 GB) | Apache 2.0 | Hugging Face, 102 descargas, 1 like |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | `bf16` original | Apache 2.0 (segun este export) | Hugging Face (modelo base) |
| Otros exports cuantizados tipo GPTQ para GPU de la misma base | 35B totales / ~3B activos | no disponible | no evaluada aqui | Apache 2.0 | no disponible |

No se dispone de otras alternativas cuantizadas publicadas por el mismo autor ni de comparativas de rendimiento con otros accelerators en la informacion suministrada. Como referencia de modelo base, existe Qwen/Qwen3.6-35B-A3B sin cuantizar; la diferencia es el empaquetado Tensix y la cuantizacion.

## Limitaciones y advertencias

- Export ligado a un runtime concreto: requiere `tensix-runner` v0.2.0 o posterior y, para imagenes, Blackhole con esa version. Otros motores de inferencia (vLLM, llama.cpp, Ollama, TGI) no soportan el formato empaquetado.
- Desafiliacion de Tenstorrent: proyecto comunitario independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc. No hay soporte oficial implicado.
- Cuantizacion agresiva a 4 bits en atencion, DeltaNet y expertos con KL medio de 0,05013 en ingles y coreano; no se ha publicado la KL para otros idiomas ni para tareas de razonamiento, codigo o vision.
- Ventana de contexto: no disponible; no se puede decidir su uso en tareas de 4096 tokens o mas solo por la benchmark `tg128 d4096`.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos MoE de la familia Qwen tienen riesgo conocido en preguntas factuales y calculos encadenados, sin datos especificos aqui.
- Sesgos: no se han publicado auditorias de sesgo del export; el modelo base de Qwen suele mostrar sesgos de genero y cultura, pero aqui no hay datos propios.
- Latencia: los numeros de throughput son en batch 1 y plain decode; sin batching, herramientas de agentes ni thinking mode activado.
- Uso comercial: licencia Apache 2.0 heredada del base, permisiva, con la condicion de atribucion en `NOTICE`; sin restricciones adicionales indicadas en la informacion disponible.
- Versionado de dependencias: la evaluacion de 4 chips emplea fuentes fechadas (2026-12-17 y 2026-12-19) y `ttnn 0.83.0`; cambios de version pueden alterar los resultados de conformidad.
- Tags y metadatos indican `image-text-to-text` y "base_model:quantized:Qwen/Qwen3.6-35B-A3B"; no hay documentacion de que el modo imagen se haya probado en formidable en 1 o 2 chips, solo en Blackhole con `tensix-runner` v0.2.0+.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Version concreta de runtime descrita: `tensix-runner` v0.2.0 o posterior
- Logotipos e imagenes de marca: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg

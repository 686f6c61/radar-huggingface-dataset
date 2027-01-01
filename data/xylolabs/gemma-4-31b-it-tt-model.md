# Xylolabs/gemma-4-31B-it-tt-model

## Resumen

`Xylolabs/gemma-4-31B-it-tt-model` es un paquete de despliegue para ejecutar `google/gemma-4-31B-it` sobre hardware Tenstorrent Blackhole. Lo publica Xylolabs como proyecto comunitario independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. El paquete no almacena pesos propios: sirve un servidor HTTP compatible con la API de OpenAI que carga los pesos cuantizados en bfp4 desde `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` (revision `859d39e1e8f8`).

El modelo base es un transformer denso de 31.000 millones de parametros con capacidad de tool calling, orientado a generacion de texto. La relevancia de esta ficha esta en el stack de ejecucion: `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, con particionado en 2 chips Blackhole en una placa P300 mediante tensor parallelism de grado 2 (TP2). El contexto por defecto durante el servicio es de 4.352 tokens con `max_num_seqs: 1`, es decir, un unico usuario concurrente.

La version se actualizo el 29 de diciembre de 2026 y la model card registra un cambio del 30 de diciembre de 2026 que preserva los tipos de argumento en tool calls, mantiene listas en streaming y oculta las cadenas de parada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `google/gemma-4-31B-it`) |
| Parametros totales | 31B (segun nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.352 tokens por defecto en el servidor del bundle; ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | bfp4 (perfil `bfp4-mlp-packed`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts del bundle, codigo del servidor y pesos upstream) |
| Formato de pesos | Pesos externos en `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix`, formato propietario Tenstorrent; no se almacenan copias en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-31B-it`, un transformer denso de aproximadamente 31.000 millones de parametros. Esta ficha no documenta el detalle de su entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, ni sobre fases de RLHF, DPO o RL. Tampoco se indican innovaciones especificas del modelo base mas alla de la arquitectura densa.

Lo que si se detalla es el stack de ejecucion desarrollado por Xylolabs: el modelo se ejecuta con `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`) sobre `ttnn==0.83.0`, con tensor parallelism de grado 2 repartido entre dos chips Blackhole de una placa P300 (TT-QuietBox 2). La cuantizacion es bfp4 en formato `bfp4-mlp-packed`. El decoding en dispositivo es voraz (greedy) por defecto y en el modo de traza simple (plain traced decode), con MTP desactivado. El servidor expone una API HTTP compatible con OpenAI y requiere Linux x86_64, TT-KMD >= 2.11 y SFPI 7.96.0, que el instalador provisiona automaticamente en el entorno virtual del bundle si la cadena de herramientas del host no coincide.

## Capacidades

- Generacion de texto: el bundle sirve exclusivamente el modelo de texto, con entrada y salida en texto.
- Tool calling: la model card menciona una comprobacion especifica (`tt-model check --tools`) y un cambio reciente que conserva los tipos de argumento en las llamadas a herramientas.
- Streaming: soportado, con manejo de listas en las respuestas y ocultacion de las cadenas de parada.
- Decoding voraz (greedy) en dispositivo por defecto.
- Modo thinking: el modelo base incluye la variante `-it` (instruction tuned), pero no se detallan capacidades de razonamiento extendido en la informacion disponible.
- Capacidades multimodales: no disponibles; la model card indica explicitamente que sirve el modelo de texto.
- Multilingue: no disponible.

## Casos de uso

- Asistente de codigo integrado en un servidor local de una sola GPU: el paquete levanta un endpoint compatible con OpenAI en el puerto 20000 (`tt-model serve ... --port 20000`), lo que permite conectarlo a clientes estandar sin adaptar el codigo del agente.
- Automatizacion de tool calls en pipelines internos: al soportar function calling y conservar los tipos de argumento en las llamadas, sirve para flujos donde el resultado se valida contra un esquema JSON.
- Despliegue en entornos con hardware Tenstorrent Blackhole: aquellos equipos que ya disponen de una placa P300 pueden ejecutar el modelo sin GPU convencional, con un consumo energetico declarado en la model card para el perfil medido.
- Evaluacion y prototipado de cuantizacion bfp4: los perfiles de rendimiento y las cuantizaciones disponibles permiten comparar la calidad de salida frente al modelo base en tareas concretas.
- Inferencia de un solo usuario con baja concurrencia: con `max_num_seqs: 1` y contexto de 4.352 tokens, encaja en escenarios de asistente personal, revision de codigo o generacion de documentacion donde no se requiere paralelismo masivo.
- Generacion de codigo en un entorno aislado: el servidor se ejecuta localmente con pesos descargados mediante `tt-model pull --with-weights`, adecuado para entornos donde no se permite llamar a APIs externas.

## Benchmarks y rendimiento

La model card publica datos de rendimiento del stack de ejecucion, no de calidad del modelo. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/u) | Potencia (W) | Energia (J/tok) | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300 | 512 | 128 | 1 | 502,1 | 1.021,8 | 26,96 | no disponible | no disponible | TP2 en 2 chips, bfp4-mlp-packed, 32/32 eager-vs-traced |

Medido en una placa Blackhole p300c (2 chips, TT-QuietBox 2), batch 1, decoding trazado simple, MTP desactivado y `ttnn` 0.83.0.

## Requisitos de hardware

- Hardware obligatorio: 2 chips Tenstorrent Blackhole en una placa P300 (1x2 tensor parallel). No se contemplan otras GPUs en la informacion disponible.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11; SFPI 7.96.0 se instala automaticamente en el entorno virtual del bundle si falta.
- Memoria y VRAM equivalente para GPU convencional: no disponible; este bundle no se ejecuta sobre CUDA.
- Capacidad de usuario concurrente: `max_num_seqs: 1`, es decir, un unico flujo simultaneo.
- Despliegue: la ruta documentada es `tt-model pull` / `tt-model serve` / `tt-model check` / `tt-model stop`, con el servidor OpenAI-compatible expuesto en el puerto 20000. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para esta build; la etiqueta `vllm` aparece en el modelo pero no se detalla su uso en la model card.
- Latencia y throughput: ver la tabla de benchmarks (TTFT de 502,1 ms y decode de 26,96 tok/s por usuario con ISL 512 y OSL 128).

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar este bundle con alternativas de la misma categoria (mismo tamano o misma tarea). Se puede destacar que `google/gemma-4-31B-it` es el modelo upstream y que `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` son los pesos que consume este paquete, pero no hay metricas comparativas publicadas frente a otros modelos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-tt-model | 31B (base) | 4.352 tokens en el servidor | TTFT 502,1 ms, decode 26,96 tok/s/u en p300 | Apache-2.0 | Hugging Face, 238 descargas |
| google/gemma-4-31B-it | 31B (base) | no disponible | no disponible | no disponible | Hugging Face |
| Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix | 31B (base) | no disponible | no disponible | Apache-2.0 | Hugging Face, pesos solo |

## Limitaciones y advertencias

- El bundle sirve exclusivamente el modelo de texto; no se documentan capacidades multimodales.
- Concurrencia limitada a un usuario (`max_num_seqs: 1`) y contexto por defecto de 4.352 tokens; no esta pensado para cargas multipeticion ni contextos largos.
- Requiere hardware Tenstorrent Blackhole P300 (2 chips); no hay soporte documentado para CUDA ni para otras configuraciones.
- Riesgo de alucinacion del modelo base: no se ofrecen garantias ni evaluaciones en la informacion disponible.
- Idiomas soportados no especificados; no se pueden sacar conclusiones sobre cobertura multilingue.
- Libre de restricciones adicionales de uso comercial segun la licencia Apache-2.0 declarada, aunque la model card remite a la licencia upstream de los pesos.
- Cambios recientes en las tool calls (preservacion de tipos de argumento y manejo de listas en streaming): las builds anteriores pueden comportarse de forma distinta, por lo que conviene actualizar el bundle.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc., y las marcas citadas pertenecen a dicha empresa.
- No se registra baseline de benchmarks de calidad; cualquier decision de produccion deberia validarse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

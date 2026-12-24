# Xylolabs/Surogate3.7-35B-A3B-tt-model

## Resumen

Surogate3.7-35B-A3B-tt-model es un paquete de despliegue optimizado para ejecutar el modelo MoE surogate/Surogate3.7-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos) sobre hardware Tenstorrent Blackhole, concretamente en una unica tarjeta P150. Lo publica Xylolabs y no es un modelo entrenado desde cero, sino un bundle de scripts, manifiesto y configuracion de inferencia que se apoya en los repositorios tensix-runner y tensix-kernels sobre ttNN 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI.

El valor de esta ficha radica en que suprime la friccion de portar un modelo MoE grande a aceleradores Tensix: los pesos se cargan desde Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix en formato bfp4-packed (21,66 GB) y se sirven con `tt-model`, el gestor oficial de Tenstorrent. Es relevante ahora porque demuestra inferencia de un modelo de 35.000 millones de parametros en un acelerador no-GPU con cuantizacion de bloque bfp4, una alternativa emergente a las GPU H100/H200 para despliegues de IA open source.

La licencia es Apache 2.0 tanto para los scripts del bundle como para los pesos base. No se han publicado benchmarks de calidad del modelo (MMLU, HumanEval, etc.) en la informacion disponible; solo se han publicado metricas de rendimiento de inferencia en hardware Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer segun el modelo base |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 4224 tokens (max_model_len del servidor OpenAI) |
| Tipos de cuantizacion | bfp4-packed (block floating point 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (scripts y pesos) |
| Formato de pesos | bfp4-packed (21,66 GB); modelo base en formato no especificado |
| Hardware destino | Tenstorrent Blackhole P150, P300, P300x2 |
| Runtime | ttNN 0.83.0 + tensix-runner + tensix-kernels |
| Interfaz de servicio | Servidor HTTP compatible OpenAI via tt-model |

## Arquitectura y entrenamiento

El modelo subyacente es surogate/Surogate3.7-35B-A3B, una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta ficha, sin embargo, no documenta el entrenamiento del modelo base: no se dispone de datos sobre numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones de atencion especificas. Lo unico verificable es que el bundle de Xylolabs no modifica los pesos del modelo base, solo los empaqueta en bfp4-packed para ejecutarse en Tenstorrent.

La innovacion tecnica de este bundle reside en la ruta de ejecucion tenseix: los kernels de inferencia (tensix-runner, tensix-kernels) compilan para ttNN y utilizan caches locales de MoE que se empaquetan en el primer arranque. La cuantizacion bfp4-packed reduce el peso a 21,66 GB, lo que permite alojar el modelo en memoria del chip Blackhole P150. La decodificacion se realiza con el servidor `tt-model`, que implementa la API OpenAI con `max_num_seqs = 1` y `max_model_len = 4224`.

## Capacidades

- Generacion de texto autoregresiva, expuesta como endpoint compatible OpenAI.
- Soporte de tool calling verificado mediante el comando `tt-model check --tools`.
- Razonamiento MoE: solo 3B parametros activos por token, con 35B en el pool del expertos.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o thinking mode: no disponibles en la informacion proporcionada.
- Servicio de inferencia en modo single-request (una sola secuencia simultanea).

## Casos de uso

- Demo de inferencia MoE en hardware Tenstorrent: el bundle permite mostrar el modelo base en un Blackhole P150 con 60,6 W de consumo y 67,18 tokens/s en decodificacion, util para validar la hoja de ruta Tensix en desarrollo de IA.
- Agentes y tool calling en entornos controlados: la verificacion `tt-model check --tools` confirma soporte de function calling, adecuado para prototipos de agentes que ejecutan una unica peticion secuencial con ventana de 4224 tokens.
- Evaluacion comparativa de aceleradores: los perfiles p150, p300 y p300x2 (1, 2 y 4 chips) permiten medir escalado de throughput (67,18 -> 86,60 -> 95,21 tokens/s) en un QuietBox 2 con 180 W TDP.
- Entrenamiento y validacion de cuantizacion bfp4: el pack de 21,66 GB sirve para estudiar divergencia KL y precision de respuesta frente a pesos de mayor precision, aunque esos datos solo se publican en el repo del hub de Tenstorrent.
- Investigacion de servidores OpenAI-compatibles en hardware no-GPU: util para usuarios que quieren integrar `tt-model` con clientes que ya hablan el protocolo OpenAI sin reescribir su stack.
- Despliegue de un asistente de texto de un solo usuario: con `max_num_seqs = 1` y 4224 tokens de contexto, encaja en casos de uso individuales (asistencia de codigo, redaccion, resumen) sobre un QuietBox 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Se publican, sin embargo, mediciones de rendimiento de inferencia en hardware Blackhole con el bundle:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 265,1 | 1931,6 | 67,18 | 60,6 | 0,759 |
| p300 | 512 | 128 | 1 | 208,1 | 2460,8 | 86,60 | 102,9 | 1,073 |
| p300x2 | 512 | 128 | 1 | 179,8 | 2847,5 | 95,21 | 187,1 | 1,742 |

ISL = longitud de prompt de entrada; OSL = longitud de salida; pp = throughput de prefill; tg = throughput de decodificacion; J/tok = energia por token. Mediciones tomadas en un QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttNN 0.83.0).

## Requisitos de hardware

- VRAM equivalente: no aplica en arquitectura Tensix; el modelo ocupa 21,66 GB en formato bfp4-packed.
- GPU recomendadas: ninguna GPU; el destino son tarjetas Tenstorrent Blackhole P150, P300 o P300x2 (esta ultima con 4 chips).
- Cabe en GPU de consumo: no disponible; no se ha validado en GPU NVIDIA/AMD en esta ficha.
- Despliegue: `tt-model` (gestor oficial de Tenstorrent) sobre Linux x86_64, kernel driver TT-KMD >= 2.11, SFPI 7.96.0 y ttNN 0.83.0.
- Latencia y throughput: ver tabla de benchmarks; 67,18 tok/s de decodificacion en P150 y 95,21 tok/s en P300x2, con TTFT de 265,1 y 179,8 ms respectivamente.
- Consumo: 60,6 W en P150, 102,9 W en P300 y 187,1 W en P300x2.
- Limitacion de despliegue: `max_num_seqs = 1`, `max_model_len = 4224`; el primer arranque compila kernels TT-NN y empaqueta las caches locales de MoE.

## Comparativa con modelos similares

No se dispone de comparativas publicadas de este bundle frente a otras implementaciones del modelo base o frente a alternativas en hardware Tensix. Como referencia cualitativa del modelo subyacente (MoE 35B/A3B, licencia Apache 2.0, contexto 4224), se puede senalar que otros MoE open source de rango similar (p. ej. Mixtral 8x7B, Qwen2 MoE) no estan portados a Tenstorrent Blackhole en la informacion disponible, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Servidor single-request: `max_num_seqs = 1` impide concurrencia por lotes; no apto para cargas multi-usuario sin escalado manual.
- Contexto corto: `max_model_len = 4224` es muy inferior al de otros modelos de 35B, lo que limita tareas de contexto largo.
- Primer arranque lento: la compilacion de kernels TT-NN y el empaquetado de caches MoE requieren paciencia y espacio local.
- Requiere hardware especifico Tenstorrent Blackhole P150/P300 y driver TT-KMD >= 2.11; no es portable a GPU NVIDIA/AMD sin reimplementar.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, etc.) en la informacion disponible; no se puede evaluar la precision frente al modelo base sin datos externos.
- Idiomas soportados: no disponibles; se desconoce si el modelo maneja espanol con calidad.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al ser un modelo generativo de texto, se recomienda validacion humana en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el bundle incluye scripts de Xylolabs bajo la misma licencia y atribuye a Tenstorrent Inc. ciertas marcas registradas; no hay afiliacion oficial con Tenstorrent.
- Bundle entregado como codigo no auditado por la comunidad (0 descargas, 0 likes en el momento de la redaccion), con dependencias fijadas por commit en `install.sh`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-tt-model
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Pesos en Tenstorrent Tensix: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix
- tensix-runner (GitHub): https://github.com/XylolabsInc/tensix-runner
- tensix-kernels (GitHub): https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager (GitHub): https://github.com/tenstorrent/tt-model-manager
- Assets de marca Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg

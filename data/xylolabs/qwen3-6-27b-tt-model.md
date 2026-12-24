# Xylolabs/Qwen3.6-27B-tt-model

## Resumen

Xylolabs/Qwen3.6-27B-tt-model es un paquete de despliegue ("bundle") publicado por Xylolabs que empaqueta el modelo Qwen/Qwen3.6-27B en formato bfp4-packed para ejecutarse sobre aceleradores Tenstorrent Blackhole (chip `P150` y configuraciones `p300` / `p300x2`). No es un modelo nuevo: es un artefacto de inferencia optimizado que incluye scripts de instalación, manifiesto y configuración de servidor HTTP compatible con OpenAI, pensado para ejecutarse con `tt-model-manager` (`tt-model`).

El problema que resuelve es la falta de soporte "listo para usar" de modelos grandes de la familia Qwen sobre hardware Blackhole: el bundle fija versiones de `ttnn` (0.83.0), `tensix-runner`, `tensix-kernels` y SFPI 7.96.0 para que la carga de pesos (20,61 GB en `bfp4-packed/`) y el servido sean reproducibles. Los pesos se toman de Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix.

Es relevante ahora porque permite servir un modelo de 27B en una sola Blackhole con aproximadamente 78 W medidos y 21,1 tokens/s en generación, y escalar a 4 chips hasta 49,29 tokens/s, lo que ofrece una alternativa no-GPU (no CUDA) para inferencia de texto en producción. El modelo base es text-generation, con licencia Apache-2.0 heredada de Qwen/Qwen3.6-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.6-27B; capa de inferencia sobre Tenstorrent Blackhole con TT-NN) |
| Parametros totales | 27B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor del bundle) |
| Tipos de cuantizacion | bfp4-packed (formato bloque flotante de 4 bits sobre tensores Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (bundle scripts y manifiesto; pesos bajo apache-2.0 de Qwen/Qwen3.6-27B) |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`, 20,61 GB) |

## Arquitectura y entrenamiento

El modelo base declarado es Qwen/Qwen3.6-27B, del que este repositorio es un finetune/bundle de despliegue. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO, ni innovaciones de arquitectura internas del modelo base: esos datos no están disponibles en la información proporcionada.

La innovación relevante de este artefacto está en la capa de ejecución: los pesos se almacenan en formato bfp4-packed y se ejecutan con `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`) sobre `ttnn==0.83.0`. El bundle soporta tres perfiles de despliegue: `p150` (1 chip Blackhole), `p300` (2 chips) y `p300x2` (4 chips), con compilación de kernels TT-NN por longitud de prompt en la primera ejecución, almacenada en `.tt-cache`.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas (idiomas soportados no disponibles en la model card).
- Servidor HTTP compatible con OpenAI (`tt-model serve ... --port 20000`).
- Soporte de herramientas / function calling: el bundle incluye el comando `tt-model check --tools`.
- Razonamiento, código y matemáticas: capacidades inherentes al modelo base Qwen3.6-27B, aunque no se detallan cifras en la información proporcionada.
- Modo de razonamiento con "etiquetas think": no confirmado explícitamente en la card; solo hay referencia implícita a la familia Qwen3.
- Capacidades multimodales: la card indica explícitamente que el servido en este bundle es solo texto; las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Concurrencia: servidor HTTP de una sola petición simultánea (`max_num_seqs = 1`).

## Casos de uso

- Inferencia de texto sin GPU (no CUDA) en entornos donde solo hay aceleradores Tenstorrent Blackhole: el bundle arranca con `tt-model pull` y `tt-model serve`, permitiendo servir Qwen3.6-27B en una P150 con ~78 W medidos.
- Prototipado local en estaciones de trabajo equipadas con QuietBox 2 (4x Blackhole `p300c`): se puede evaluar un modelo de 27B con cuantización bfp4 y perfil de 4 chips hasta 49,29 tokens/s para pruebas de chatbot o autocompletado.
- Integración con herramientas y function calling en pipelines de agentes: el bundle incluye `tt-model check --tools` y un endpoint OpenAI, útil para orquestadores que llaman a herramientas vía API estándar.
- Investigación sobre cuantización bfp4 y kernels Tensix: al cargar los pesos bfp4-packed con `tensix-runner` y `tensix-kernels`, el repositorio sirve como entorno reproducible para medir KL divergence y precisión de respuesta (referenciado en el repo hermano Tenstorrent-Tensix).
- Generación de documentación y resumen en flujos de una sola petición por turno (`max_num_seqs = 1`) con prompts de hasta 4224 tokens, donde la latencia TTFT sea aceptable (509 ms en P150 con ISL 512).
- Benchmarking y validación de rendimiento energético: la card reporta W y J/tok por perfil (3,561 J/tok en P150; 5,019 J/tok en p300x2), útil para estudios de eficiencia comparados con GPUs.
- Servicio de un solo tenant o baja concurrencia en entornos de desarrollo interno, donde el límite de una secuencia simultánea (`max_num_seqs = 1`) y la recompilación de kernels por longitud de prompt son compromisos aceptables.

## Benchmarks y rendimiento

La model card publica tablas de rendimiento de inferencia (no de calidad ML). La métrica `pp` corresponde a prefill (tokens/s), `tg` a generación, `TTFT` a tiempo hasta el primer token en ms, `W` a potencia en vatios y `J/tok` a energía por token.

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 509,0 | 1.005,9 | 21,10 | 78,0 | 3,561 | 1 chip bfp4-packed (d4096: 20,71) |
| p300 | 512 | 128 | 1 | 438,8 | 1.166,7 | 31,32 | 143,0 | 4,314 | 2 chips bfp4-packed (d4096: 30,68) |
| p300x2 | 512 | 128 | 1 | 237,5 | 2.155,6 | 49,29 | 264,0 | 5,019 | 4 chips bfp4-packed (d4096: 48,28) |

Medidas realizadas en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la card remite a Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix para KL divergence y answer-check accuracy.

## Requisitos de hardware

- Hardware de destino: Blackhole `P150` (1 chip) o configuraciones multi-chip `p300` (2 chips) y `p300x2` (4 chips); QuietBox 2 con 4x Blackhole `p300c`, 180 W TDP para las medidas publicadas.
- Sistema operativo: Linux x86_64 obligatorio.
- Driver y runtime: TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0 (provisto por `install.sh` si faltase).
- VRAM/espacio de pesos: 20,61 GB en bfp4-packed para los pesos del modelo.
- No aplica a GPUs convencionales: no se documenta ejecución en CUDA, RTX 4090, A100 ni H100; este bundle es específico de Tenstorrent Blackhole.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull/serve/check/stop`) con servidor HTTP compatible con OpenAI en el puerto 20000; menciona tags `vllm` en el repositorio, pero la card no detalla un flujo vLLM directo.
- Latencia y throughput estimados (perfil p150, ISL 512, OSL 128, 1 usuario): TTFT 509,0 ms, prefill 1.005,9 tok/s, generación 21,10 tok/s. En p300x2: TTFT 237,5 ms, generación 49,29 tok/s.
- Aviso operativo: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-tt-model | 27B (base Qwen3.6-27B) | 4224 tokens (bundle) | bfp4-packed, tensix-runner/ttnn 0.83.0 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.6-27B | 27B | no disponible en la información proporcionada | pesos originales del modelo base | Apache-2.0 | Hugging Face (modelo base referenciado) |
| Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix | 27B | no disponible | bfp4-packed/ (20,61 GB), repo de pesos | no disponible en la información proporcionada | Hugging Face (repo de pesos referenciado) |

No se dispone de datos de modelos comparables adicionales (por ejemplo, alternativas en vLLM o TensorRT) en la información proporcionada; los benchmarks de calidad y la longitud de contexto nativa del modelo base tampoco están disponibles.

## Limitaciones y advertencias

- Servidor HTTP de una sola petición: `max_num_seqs = 1`, no apto para cargas concurrentes o multi-tenant sin cola adicional.
- Ventana de contexto limitada a 4224 tokens en el bundle (`max_model_len = 4224`), por debajo del contexto nativo del modelo base.
- Solo texto: las entradas de imagen y audio no se enrutan a través del endpoint HTTP, aunque el modelo base pueda ser multimodal.
- Latencia de arranque: compilación de kernels TT-NN por longitud de prompt en `.tt-cache` durante la primera ejecución.
- Dependencia de hardware y drivers muy específicos (Blackhole, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0); no funciona en GPUs CUDA.
- Riesgo de alucinación: no se han publicado métricas de calidad en la información proporcionada, por lo que no se puede acotar el riesgo con datos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia: el bundle (scripts y manifiesto) es Apache-2.0; los pesos siguen la licencia apache-2.0 de Qwen/Qwen3.6-27B. Uso comercial permitido bajo esa licencia, pero sin garantías expresas.
- Aviso de marca: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- Repositorio recién publicado (creado 2026-12-20, 0 descargas y 0 likes en el momento de la consulta), sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Pesos: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets del README): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager

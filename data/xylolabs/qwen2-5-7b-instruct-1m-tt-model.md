# Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model

## Resumen

Qwen2.5-7B-Instruct-1M-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar Qwen/Qwen2.5-7B-Instruct-1M sobre hardware Tenstorrent Blackhole, concretamente un chip P150. No se trata de un modelo entrenado desde cero, sino de una integración que combina pesos ya cuantizados en formato bfp4-packed (6,27 GB, alojados en el repositorio hermano Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix) con un servidor HTTP compatible con la API de OpenAI.

El interés actual del paquete radica en que ofrece una alternativa de inferencia sobre aceleradores no GPU (ASIC de Tenstorrent) con soporte de tool calling, verificado mediante el comando `tt-model check --tools`. El modelo base Qwen2.5-7B-Instruct-1M es un transformer de 7.000 millones de parámetros con ventana de contexto de un millón de tokens en su card original; no obstante, este despliegue impone una longitud máxima de contexto de 4.224 tokens en el servidor.

El paquete se distribuye bajo licencia Apache-2.0 (scripts y manifiesto) y los pesos siguen la licencia del modelo base, también Apache-2.0. La model card está orientada a un arranque reproducible (Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0) y a la integración con agentes de programación a través de `tt-model`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5, sin detalles adicionales en la información proporcionada) |
| Parametros totales | 7.000 millones (según el nombre del modelo base Qwen2.5-7B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; 4.224 tokens (`max_model_len`) en este despliegue |
| Tipos de cuantizacion | bfp4-packed (pesos de 6,27 GB para un modelo de 7B) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts del bundle y pesos) |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`, commit `4f0679543b5e`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen2.5-7B-Instruct-1M de Qwen (Alibaba Cloud), un transformer decoder-only de 7.000 millones de parámetros afinado para instrucciones y con soporte de contexto extendido hasta un millón de tokens. La model card de este repositorio no documenta detalles de entrenamiento (número de tokens, composición del dataset, RLHF o DPO), por lo que esos datos se consideran no disponibles en la información proporcionada.

La aportación específica de Xylolabs es la cuantización a bfp4-packed y la implementación de kernels Tensix para ejecutar el modelo sobre un único chip Blackhole P150 (o dos chips en perfil p300). El stack incluye `tensix-runner` y `tensix-kernels` con commits fijados por `install.sh`, sobre `ttnn==0.83.0`, con un servidor HTTP OpenAI-compatible integrado en `tt-model`. Un detalle operativo relevante es que la primera ejecución compila kernels TT-NN por longitud de prompt dentro de `.tt-cache`, lo que introduce un coste de arranque inicial variable.

## Capacidades

- Generación de texto con instrucciones, heredada de Qwen2.5-7B-Instruct-1M.
- Soporte de tool calling / function calling, validado por el comando `tt-model check --tools` y reforzado en el changelog del 2026-12-27 ("tool results in the model's own format", "tool tags in answers kept").
- Integración con agentes de programación mediante un prompt estándar de arranque con `tt-model`.
- Razonamiento multi-paso probable, al estar orientado a flujos de agentes con tool calling; sin datos específicos del bundle.
- Ventana de contexto efectiva limitada a 4.224 tokens, muy inferior al millón de tokens del modelo base.
- Idiomas: no disponible en la información proporcionada; la card no lista idiomas soportados.

## Casos de uso

- Agentes de código locales sobre hardware Tenstorrent: el paquete expone un servidor compatible con la API de OpenAI, por lo que un agente puede conectarse sin cambios en el cliente; la integración oficial está pensada para `tt-model` y check de herramientas.
- Despliegue en entornos con impedimento de GPU: con un chip P150 (75,9 W medidos en el perfil de 1 chip) es viable ejecutar un modelo de 7B en un servidor de baja potencia eléctrica, útil para laboratorios o nodos de borde con restricciones de consumo.
- Experimentación con cuantización bfp4 sobre silicio Tenstorrent: útil para investigadores que evalúan calidad (KL divergence y answer-check accuracy reportados en el repositorio hermano) frente al modelo base en fp16/bf16.
- Prototipado de tool calling en pipelines pequeños: el check `tt-model check --tools` permite validar la integración de herramientas antes de habilitar flujos completos.
- Servicio de texto de una sola petición concurrente: por el límite `max_num_seqs = 1`, encaja en entornos donde se atiende una consulta a la vez (notebook de investigación, CLI interactiva, procesamiento por lotes secuencial).
- Referencia de rendimiento para comparar chips o perfiles (p150 vs p300): el propio repositorio mide ttft, pp, tg y J/tok, lo que permite dimensionar instalaciones con Blackhole.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El bundle sí publica métricas de rendimiento de inferencia:

| Profile | ISL | OSL | Users | TTFT | pp | tg | W | J/tok | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 118.8 | 4.309,2 | 59,07 | 75,9 | 1,273 | 1-chip bfp4-packed (d4096: 54,72) |
| p300 | 512 | 128 | 1 | 72,2 | 7.088,0 | 77,72 | - | - | 2-chip bfp4-packed (d4096: 70,91) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). Para calidad de cuantización se remite al repositorio Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix (KL divergence y answer-check accuracy).

## Requisitos de hardware

- Acelerador: Blackhole P150 (1 chip) o configuración p300 (2 chips) sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP).
- Consumo: 75,9 W medidos en el perfil p150 a ISL 512 / OSL 128 / 1 usuario; 1,273 J/token.
- Requisitos de plataforma: Linux x86_64, TT-KMD >= 2.11, `tt-model` (tt-model-manager), SFPI 7.96.0 si el bundle lo provisiona, ttnn 0.83.0.
- VRAM: no disponible; los pesos ocupan 6,27 GB en bfp4-packed.
- Opciones de despliegue: servidor HTTP OpenAI-compatible de `tt-model` en el puerto configurado (ejemplo en la card: `--port 20000`); no se mencionan vLLM propio del usuario, llama.cpp ni Ollama en la información disponible, aunque el tag `vllm` figura en los tags del repositorio.
- Latencia y throughput (medidos): con ISL 512 y OSL 128, ttft de 118,8 ms (p150) y 72,2 ms (p300); pp de 4.309,2 y 7.088,0 respectivamente; tg de 59,07 y 77,72 tokens/s.
- Concurrencia: 1 petición simultánea (`max_num_seqs = 1`).
- Arranque: primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Qwen2.5-7B-Instruct-1M (base) | 7.000 M | 1.000.000 | Apache-2.0 | Hugging Face | Puede ejecutarse en GPU; este bundle añade kernel Tenstorrent y cuantización bfp4 |
| Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix (Xylolabs) | 7.000 M | No disponible en la card | Apache-2.0 (pesos) | Hugging Face | Pesos `bfp4-packed/` que consume este repo; incluye KL divergence y answer-check accuracy |
| Alto rendimiento sobre GPU (modelos comparables) | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Servidor HTTP de una sola petición concurrente (`max_num_seqs = 1`): no apto para servicios multi-usuario sin encolado externo.
- Ventana de contexto efectiva de 4.224 tokens, muy lejos del millón de tokens del modelo base; la publicidad de "1M" no aplica a este despliegue.
- Primera ejecución con compilación de kernels TT-NN por longitud de prompt en `.tt-cache`: la latencia inicial es alta y dependiente de la longitud.
- Idiomas soportados no disponibles en la información proporcionada.
- Riesgo de alucinación no cuantificado en la información disponible; la orientación a tool calling exige validar los argumentos generados.
- Licencia Apache-2.0 en scripts y pesos según la card, pero el reparto de pesos proviene de Qwen/Qwen2.5-7B-Instruct-1M; hay que respetar las condiciones de ese repositorio.
- Proyecto comunitario independiente: no está afiliado ni patrocinado por Tenstorrent Inc.; las marcas citadas pertenecen a sus titulares.
- Requiere TT-KMD >= 2.11 y Linux x86_64; sin soporte documentado en Windows ni macOS en la información disponible.

## Enlaces

- Repositorio del paquete: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model
- Pesos bfp4: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager

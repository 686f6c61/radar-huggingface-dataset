# Xylolabs/clef-2-tt-model

## Resumen

`clef-2-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que ejecuta el modelo de texto `Cloudflare/clef-2` sobre aceleradores Tenstorrent Blackhole `P300x2` (4 chips Blackhole, también denominado QuietBox 2). No es un modelo entrenado desde cero: es un adaptador de infraestructura que incluye scripts, manifiesto, pesos precompilados en formato `bfp4-packed` (64,58 GB) y un servidor HTTP compatible con la API de OpenAI, apoyado en `ttnn==0.83.0`, `tensix-runner` y `tensix-kernels`.

El interés práctico reside en que permite servir un modelo de la familia Clef 2 de Cloudflare sobre hardware no NVIDIA, con cuantización de 4 bits en bloque (BFP4) y un flujo reproducible mediante `tt-model pull` / `tt-model serve`. La información pública disponible sobre arquitectura interna, número de parámetros y datos de entrenamiento del modelo base `Cloudflare/clef-2` no está incluida en la ficha del bundle, por lo que esos campos se marcan como no disponibles.

El bundle está pensado para Linux x86_64, requiere TT-KMD >= 2.11 y está limitado a una única petición concurrente (`max_num_seqs = 1`) y 2048 tokens de contexto en esta configuración de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `Cloudflare/clef-2`; el bundle solo describe el runtime TT-NN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens en el servidor HTTP del bundle (`max_model_len = 2048`) |
| Tipos de cuantizacion | BFP4 en bloque (`bfp4-packed`), pesos de 64,58 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle); pesos sujetos a la licencia de `Cloudflare/clef-2` (Apache-2.0) |
| Formato de pesos | `bfp4-packed/` (formato propietario de Tenstorrent/Xylolabs), cargados desde `Xylolabs/clef-2-Tenstorrent-Tensix` (revisión `af7392d0b24f`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de parámetros ni el proceso de entrenamiento de `Cloudflare/clef-2`, más allá de que es un modelo de generación de texto con capacidades multimodales parciales (la model card menciona que las entradas de imagen y audio no se enrutan por el endpoint HTTP en este bundle). Tampoco hay datos sobre volumen de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

Lo que sí documenta el bundle es la capa de ejecución: los pesos se almacenan en `bfp4-packed` (cuantización en bloque a 4 bits) y se ejecutan con `ttnn==0.83.0` sobre 4 chips Blackhole `p300c` mediante los repositorios `tensix-runner` y `tensix-kernels`, con commits fijados en `install.sh`. La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce una latencia inicial no amortizada. El servidor expone una API HTTP compatible con OpenAI.

## Capacidades

- Generación de texto en servidor HTTP compatible con la API de OpenAI.
- Capacidad multimodal en el modelo base (imagen y audio) no disponible a través del endpoint HTTP del bundle.
- Se desconoce si soporta tool calling, function calling o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de código, matemáticas o razonamiento: no disponible en la información del bundle.

## Casos de uso

- Inferencia en hardware Tenstorrent: servir `clef-2` sobre 4 chips Blackhole `P300x2` mediante `tt-model serve`, como alternativa a GPUs NVIDIA en entornos con aceleradores Tenstorrent.
- Prototipado y evaluación en local: validar el comportamiento de `Cloudflare/clef-2` con la API compatible de OpenAI sin depender de infraestructura cloud.
- Integración en pipelines de agentes de código: la model card sugiere un flujo de *slowstart* pensado para agentes de programación que ejecutan el bundle vía `tt-model`.
- Generación de texto interactiva de baja concurrencia: coherente con `max_num_seqs = 1`, útil para demos y pruebas unitarias de prompts con contexto de hasta 2048 tokens.
- Benchmarking de cuantización BFP4: medir TTFT, throughput y consumo energético (189,4 W medidos) frente a otras configuraciones de quantización del mismo modelo.
- Evaluación de calidad post-cuantización: comparar divergencia KL y tasa de aciertos frente a la referencia, según los datos publicados en `Xylolabs/clef-2-Tenstorrent-Tensix`.
- Reproducibilidad de despliegues: el manifiesto y `install.sh` fijan versiones de TT-NN, TT-KMD, SFPI y kernels, lo que facilita réplicas deterministas en CI interna.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 377,3 | 1.356,9 | 67,54 | 189,4 | 2,416 | 4 chips, bfp4-packed; tg sostenido: 78,40 |

Mediciones realizadas en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`). No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Acelerador: Tenstorrent Blackhole `P300x2`, es decir, 4 chips Blackhole `p300c` (QuietBox 2, 180 W TDP).
- Sistema operativo: Linux x86_64.
- Software: TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model` (tt-model-manager) y SFPI 7.96.0 (instalado automáticamente por `install.sh` en el venv del bundle si es necesario).
- Almacenamiento: 64,58 GB de pesos en `bfp4-packed/` más la caché de compilación TT-NN en `.tt-cache`.
- No es compatible con GPUs de consumo (RTX 4090, etc.) ni con CUDA: depende de la pila TT-NN y de los chips Blackhole.
- Despliegue: `tt-model pull Xylolabs/clef-2-tt-model --with-weights`, `tt-model serve Xylolabs/clef-2-tt-model --port 20000`, `tt-model check ...` y `tt-model stop ...`.
- Latencia y throughput medidos (perfil único p300x2): TTFT 377,3 ms, prefill 1.356,9 tok/s, decode 67,54 tok/s (sostenido 78,40 tok/s), 189,4 W, 2,416 J/token.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar `clef-2-tt-model` con alternativas equivalentes en hardware Tenstorrent ni con el propio `Cloudflare/clef-2` en otras configuraciones. Los datos públicos del bundle no incluyen métricas de calidad del modelo base.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/clef-2-tt-model` | no disponible | 2048 | TTFT 377,3 ms, decode 67,54 tok/s (4 chips Blackhole) | Apache-2.0 | Hugging Face, requiere TT-KMD y Blackhole |
| `Cloudflare/clef-2` | no disponible | no disponible | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| Otras configuraciones de `clef-2` (formato GGUF, safetensors, etc.) | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- Servidor HTTP de una sola petición concurrente (`max_num_seqs = 1`): no apto para producción con múltiples usuarios simultáneos.
- Ventana de contexto limitada a 2048 tokens en el bundle de servicio, aunque el modelo base pueda soportar más en otras configuraciones.
- Solo texto en el endpoint HTTP: las capacidades de imagen y audio del modelo base no están expuestas en esta configuración.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia no amortizada en el arranque.
- Dependencia estricta de hardware Tenstorrent Blackhole (`P300x2`) y de versiones concretas de TT-KMD, TT-NN y SFPI; no ejecutable en GPUs NVIDIA/AMD ni en CPU.
- Riesgo de alucinación y sesgos inherentes al modelo base: no evaluados en la información disponible.
- Licencia: el bundle es Apache-2.0; los pesos siguen la licencia del modelo base (`Cloudflare/clef-2`, Apache-2.0). Debe revisarse la `NOTICE` del paquete para condiciones de redistribución.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se han publicado métricas de calidad (KL divergence, answer-check accuracy) en esta ficha; deben consultarse en `Xylolabs/clef-2-Tenstorrent-Tensix`.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/clef-2-tt-model
- Hugging Face del modelo base: https://huggingface.co/Cloudflare/clef-2
- Pesos BFP4: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq` (activos y código relacionado): https://github.com/XylolabsInc/tensix-bfp-gptq
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager

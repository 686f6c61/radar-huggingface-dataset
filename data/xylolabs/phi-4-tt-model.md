# Xylolabs/phi-4-tt-model

## Resumen

`Xylolabs/phi-4-tt-model` es un bundle de despliegue que ejecuta el modelo `microsoft/phi-4` de Microsoft sobre hardware Tenstorrent Blackhole (`P150`, 1 chip) mediante el stack `tensix-runner` y `tensix-kernels` de Xylolabs, con un servidor HTTP compatible con la API de OpenAI sobre `ttnn==0.83.0`. No es un modelo entrenado desde cero: es un empaquetado de inferencia con pesos cuantizados a bfp8 en formato *packed* (16,54 GB), servidos desde el repositorio `Xylolabs/phi-4-Tenstorrent-Tensix`.

El problema que resuelve es la puesta en marcha reproducible de un LLM de 14 mil millones de parámetros en aceleradores Blackhole sin depender de CUDA: el paquete incluye manifiesto, scripts de instalación y un gestor (`tt-model`) que descarga pesos, compila kernels TT-NN y levanta un endpoint OpenAI. Su relevancia radica en que demuestra una ruta alternativa de inferencia para el hardware de Tenstorrent con cifras medidas (TTFT de 267,1 ms y 30,12 tokens/s en un solo chip P150 con `ISL=512` y `OSL=128`).

El modelo base `microsoft/phi-4` es un transformer denso de 14B parámetros con foco en razonamiento matemático y generación de código. El bundle está publicado bajo licencia MIT (los scripts del bundle, Apache-2.0; los pesos, MIT, heredando la licencia de `microsoft/phi-4`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `microsoft/phi-4`); despliegue sobre TT-NN / Tensix (Blackhole) |
| Parametros totales | 14B (heredados de `microsoft/phi-4`) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | `max_model_len = 4224` tokens configurado en el servidor del bundle; contexto nativo de `microsoft/phi-4` no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfp8 *packed* (formato nativo de Tenstorrent); pesos servidos en `bfp8-packed/`, 16,54 GB |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | MIT (modelo); scripts y manifiesto del bundle Apache-2.0 |
| Formato de pesos | bfp8-packed (carpeta `bfp8-packed/`, 16,54 GB); no safetensors ni GGUF en el bundle |
| Modelo base | `microsoft/phi-4` |
| Pipeline | text-generation |
| Hardware objetivo | Tenstorrent Blackhole `P150` (1 chip), ampliable a `p300` (2 chips) y `p300x2` (4 chips) |
| Runtime | `ttnn==0.83.0`, `tensix-runner`, `tensix-kernels`, SFPI `7.96.0` |
| Sistema operativo requerido | Linux x86_64, TT-KMD >= 2.11 |
| Servidor | HTTP compatible con OpenAI, `max_num_seqs = 1` |

## Arquitectura y entrenamiento

El modelo subyacente, `microsoft/phi-4`, es un transformer denso de 14B parámetros propiedad de Microsoft. Esta ficha no dispone de los detalles de composición del dataset, número de tokens de entrenamiento ni si hubo etapas de RLHF/DPO para `microsoft/phi-4`, por lo que no se reportan.

Lo específico de este paquete es la capa de ejecución: los pesos se almacenan en cuantización bfp8 *packed* (bloque de punto flotante de 8 bits, formato de bloques usado por los núcleos Tensix de Tenstorrent), lo que reduce el peso total a 16,54 GB. La inferencia la ejecutan `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`) sobre `ttnn==0.83.0`. La primera ejecución compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`, de modo que el coste de compilación se paga una sola vez por forma de entrada. El servidor expone una única petición simultánea (`max_num_seqs = 1`) y una ventana máxima de 4 224 tokens.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas no declarados en la model card).
- Razonamiento matemático y de sentido común, heredado del ajuste de `microsoft/phi-4`.
- Generación y comprensión de código fuente.
- *Tool calling* / *function calling*: el servidor OpenAI-compatible los admite; el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de argumento.
- Streaming de respuestas con gestión de listas y ocultación de cadenas de parada (según changelog).
- Servicio HTTP compatible con la API de OpenAI (`/v1/completions`, `/v1/chat/completions` en la práctica del ecosistema vLLM/ttnn).
- Ejecución en aceleradores Tenstorrent Blackhole sin CUDA.
- No dispone de visión, audio ni modo *thinking* explícito documentado en la información disponible.

## Casos de uso

- Asistente local de razonamiento en una estación de trabajo con una tarjeta Blackhole P150: el endpoint OpenAI permite conectar clientes existentes sin adaptar código, con 30 tokens/s y TTFT de 267 ms para `ISL=512`/`OSL=128`.
- Evaluación de rendimiento de hardware Tenstorrent: el bundle incluye perfiles medidos para `p150`, `p300` y `p300x2`, útil para comparar escalado por número de chips (pp de 1 917,0 a 4 063,3 tokens/s).
- Sustitución de GPU en entornos con restricciones de suministro de NVIDIA: el paquete funciona sobre Linux x86_64 con TT-KMD y no requiere CUDA.
- Generación de código asistida en pipelines internos donde se necesita un LLM de 14B con API compatible con OpenAI y licencia MIT.
- Chat de soporte con prompt corto (hasta 4 224 tokens de contexto total): adecuado para consultas puntuales, no para conversaciones multi-turno largas.
- Pruebas de integración de *tool calling* en agentes de codificación: el changelog documenta correcciones en la conservación de tipos de argumento en llamadas a herramientas, lo que permite validar flujos de function calling.
- Benchmarking de cuantización bfp8 frente a FP16/BF16 en Tenstorrent: el repositorio de pesos `phi-4-Tenstorrent-Tensix` publica divergencia KL y precisión de respuesta para comparar.
- Inferencia de una sola petición en entornos embebidos o de laboratorio: `max_num_seqs = 1` encaja en un caso de uso dedicado y no en un servidor multiusuario.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`), con `ISL=512`, `OSL=128`, 1 usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | d4096 tg (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 267,1 | 1 917,0 | 30,12 | 88,8 | 3,007 | 27,82 |
| p300 | 2 | 160,7 | 3 185,3 | 51,14 | 162,2 | 3,086 | 47,16 |
| p300x2 | 4 | 126,0 | 4 063,3 | 65,97 | 271,0 | 3,884 | 56,17 |

La model card remite al repositorio `Xylolabs/phi-4-Tenstorrent-Tensix` para los datos de divergencia KL y precisión de respuesta; no se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este bundle.

## Requisitos de hardware

- Tarjeta Tenstorrent Blackhole `P150` (1 chip) como mínimo; configuraciones medidas con `p300` (2 chips) y `p300x2` (4 chips, QuietBox 2).
- Sistema operativo Linux x86_64 y driver TT-KMD >= 2.11.
- Memoria del chip: los pesos bfp8-packed ocupan 16,54 GB, por lo que se necesita un dispositivo con al menos esa capacidad de memoria; no disponible el desglose de memoria de activaciones y caché KV.
- SFPI `7.96.0` se aprovisiona automáticamente en el *venv* del bundle si falta.
- No cabe en GPU de consumo convencionales: el bundle no usa CUDA y está compilado para Tensix/Blackhole; no se ofrecen rutas llama.cpp, Ollama, vLLM en GPU ni TGI en la documentación disponible.
- Despliegue mediante `tt-model` (tenstorrent/tt-model-manager): `tt-model pull Xylolabs/phi-4-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check "..."`, `tt-model stop ...`.
- Límite de concurrencia: `max_num_seqs = 1` (una petición a la vez) y `max_model_len = 4224`.
- Latencia y throughput: ver tabla de benchmarks (TTFT 267,1 ms y 30,12 tokens/s en P150; 126,0 ms y 65,97 tokens/s en p300x2).
- Coste de arranque: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-tt-model | 14B | 4 224 tokens (configurado en el bundle) | Tenstorrent Blackhole P150/p300 | MIT (pesos), Apache-2.0 (scripts) | Hugging Face, 0 descargas, 0 likes |
| microsoft/phi-4 | 14B | no disponible en la información | GPU convencional (CUDA) | MIT | Hugging Face, ampliamente utilizado |
| Xylolabs/phi-4-Tenstorrent-Tensix | 14B | no disponible | Tenstorrent Blackhole | MIT | Hugging Face (repositorio de pesos) |

Comparativa con otros modelos de 14B o con otros *bundles* de Tenstorrent: no disponible en la información proporcionada.

## Limitaciones y advertencias

- El servidor admite una sola secuencia (`max_num_seqs = 1`): no es apto para cargas concurrentes de producción.
- Ventana máxima de 4 224 tokens, muy inferior al contexto nativo de `microsoft/phi-4`; los prompts largos serán rechazados o truncados.
- La cuantización bfp8 puede degradar la precisión frente a los pesos originales; el autor remite a divergencia KL en el repositorio de pesos, pero no se publican métricas en esta ficha.
- Riesgo de alucinación propio de un LLM de 14B sin datos de evaluación de seguridad publicados en la model card.
- Idiomas soportados no declarados explícitamente; la calidad multilingüe no está verificada en la documentación.
- Requiere hardware específico (Blackhole `P150`, TT-KMD >= 2.11, Linux x86_64): no ejecutable en máquinas sin acelerador Tenstorrent.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Primera ejecución lenta por compilación de kernels TT-NN por longitud de prompt.
- Conteo de descargas y *likes* en cero en el momento de la consulta: soporte comunitario y ecosistema de terceros limitado.
- Licencias: los scripts y el manifiesto son Apache-2.0; los pesos son MIT, pero el uso debe respetar la licencia del modelo base `microsoft/phi-4`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-tt-model
- Repositorio de pesos: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/phi-4
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/Nanbeige4.3-33B-tt-model

## Resumen

`Xylolabs/Nanbeige4.3-33B-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo de lenguaje `Nanbeige/Nanbeige4.3-33B` sobre aceleradores Tenstorrent Blackhole, en concreto sobre una o varias chips `P150`/`p300c` mediante el stack `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`. No se trata de un modelo entrenado desde cero, sino de una adaptación de inferencia: los pesos se cargan desde `Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix` en formato `bfp4-packed` (22,09 GB) y se sirven a través de un servidor HTTP compatible con la API de OpenAI.

El interés del artefacto es la cuantización en bloque `bfp4` (block floating point de 4 bits) aplicada a un modelo de 33.000 millones de parámetros para que quepa y funcione en hardware Tenstorrent, con métricas de rendimiento publicadas sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP). El bundle incluye manifiesto, scripts de instalación y utilidades de `tt-model-manager` (`tt-model pull/serve/check/stop`).

La ficha se centra en lo que el autor documenta: despliegue en Blackhole, rendimiento medido en tres perfiles (p150, p300, p300x2) y limitaciones explícitas del servidor (una sola petición concurrente y contexto máximo de 4224 tokens). Los datos sobre arquitectura interna, entrenamiento o benchmarks de calidad del modelo base no aparecen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `Nanbeige/Nanbeige4.3-33B`; el bundle no describe la arquitectura interna) |
| Parametros totales | 33B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp4-packed (block floating point de 4 bits); pesos en 22,09 GB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts y manifiesto del bundle); pesos bajo la licencia de `Nanbeige/Nanbeige4.3-33B` (apache-2.0) |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`, commit `d82e6179e1fb`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura del modelo base más allá de su identificador y tamaño (33B). Lo que sí describe es la capa de ejecución: `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, con pesos cuantizados en `bfp4-packed` y carga desde el repositorio `Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix`. El servidor expone una API HTTP compatible con OpenAI.

No hay información en la model card sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones de arquitectura del modelo base. Tampoco se detalla el procedimiento de cuantización bfp4 (tamaño de bloque, escalas, calibración), salvo la referencia al repositorio `tensix-bfp-gptq` de Xylolabs, que sugiere un pipeline de cuantización GPTQ adaptado a block floating point. La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que implica un coste de arranque no trivial.

## Capacidades

- Generación de texto en inglés y otros idiomas: no se especifican idiomas soportados.
- Servidor HTTP compatible con OpenAI, lo que permite integrarlo con clientes y frameworks que hablen ese protocolo.
- Soporte de tool calling: el quickstart incluye `tt-model check --tools`, lo que indica verificación de herramientas, aunque no se detalla el formato ni la cobertura.
- Razonamiento multi-turno: limitado por `max_num_seqs = 1` y `max_model_len = 4224`.
- Capacidades de visión, audio o modo thinking: no disponible.
- Ejecución en aceleradores Tenstorrent Blackhole (`P150`, `p300c`) mediante `tt-model-manager`.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue de un modelo de 33B en una chip Blackhole `P150` con 22,09 GB de pesos en bfp4, útil para entornos con aceleradores Tenstorrent y requisitos de eficiencia energética (180 W TDP en QuietBox 2).
- Prototipado de aplicaciones con API OpenAI: el servidor HTTP compatible permite conectar clientes existentes (`openai` SDK, LangChain, etc.) sin cambios de código, siempre que se respete la concurrencia de una petición.
- Evaluación de cuantización bfp4: el bundle sirve para medir degradación de calidad frente al modelo base; el autor remite a `Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix` para divergencia KL y precisión de answer-check.
- Pruebas de tool calling en pipelines de agentes: `tt-model check --tools` permite validar el soporte de herramientas antes de integrarlo en un flujo agéntico, aunque con contexto de 4224 tokens.
- Benchmarking de hardware Tenstorrent: los perfiles p150, p300 y p300x2 publican TTFT, throughput de prefill (pp) y de generación (tg), útiles para dimensionar despliegues en 1, 2 o 4 chips.
- Generación de texto por lotes de baja concurrencia: con `max_num_seqs = 1`, encaja en tareas secuenciales (resúmenes, clasificación, generación de respuestas) más que en servicios de alta concurrencia.
- Investigación en inferencia de bajo consumo: el perfil p150 reporta 91,1 W y 3,976 J/tok, datos relevantes para estudios de eficiencia energética en LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite a `Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix` para divergencia KL y precisión de answer-check, pero esos valores no aparecen en la model card.

Rendimiento medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`), ISL 512, OSL 128, 1 usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 719,3 | 711,8 | 22,62 | 91,1 | 3,976 | bfp4-packed (d4096: 21,18) |
| p300 | 2 | 729,1 | 702,2 | 37,48 | 167,5 | 4,350 | bfp4-packed (d4096: 34,59) |
| p300x2 | 4 | 217,6 | 2.353,2 | 46,19 | 281,1 | 5,913 | bfp4-packed (d4096: 42,49) |

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole obligatorio: `P150` (1 chip), `p300` (2 chips) o `p300x2` (4 chips, QuietBox 2).
- Sistema operativo: Linux x86_64.
- Driver: TT-KMD >= 2.11.
- Software: `ttnn==0.83.0`, `tt-model-manager`, y SFPI 7.96.0 (el `install.sh` lo provisiona en el venv del bundle si es necesario).
- Memoria de pesos: 22,09 GB en `bfp4-packed`.
- Consumo medido: 91,1 W (p150), 167,5 W (p300), 281,1 W (p300x2).
- No es compatible con GPU NVIDIA/AMD ni con CUDA; no hay soporte documentado para llama.cpp, Ollama, vLLM estándar ni TGI. El tag `vllm` aparece en los metadatos, pero el servidor descrito es el de `tensix-runner` compatible con OpenAI.
- Latencia y throughput: ver tabla de benchmarks (TTFT entre 217,6 y 729,1 ms; generación entre 22,62 y 46,19 tok/s según número de chips).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Ni de alternativas en el mismo hardware, por lo que la comparativa se limita a características documentadas.

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-33B-tt-model | 33B | 4224 tokens | apache-2.0 | Blackhole P150/p300/p300x2 | Bundle en HF, 0 descargas |
| Nanbeige/Nanbeige4.3-33B | 33B | no disponible | apache-2.0 | GPU convencional (no detallado) | Modelo base en HF |
| Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix | 33B | no disponible | apache-2.0 (según base) | Blackhole | Pesos bfp4-packed en HF |

No se han identificado en la información proporcionada otros modelos comparables de 33B adaptados a Tenstorrent.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente (`max_num_seqs = 1`): no apto para cargas con múltiples usuarios simultáneos.
- Contexto máximo de 4224 tokens (`max_model_len = 4224`), muy por debajo de los 32K-128K habituales en modelos de 33B actuales.
- Primera ejecución con compilación de kernels TT-NN por longitud de prompt en `.tt-cache`: el arranque puede ser lento y depende de las longitudes de prompt usadas.
- Dependencia estricta de hardware Tenstorrent Blackhole y de versiones concretas de software (`ttnn==0.83.0`, TT-KMD >= 2.11, SFPI 7.96.0); no hay portabilidad a GPU.
- La cuantización bfp4 puede introducir degradación de calidad; el autor no publica en esta model card valores de divergencia KL ni de precisión, solo remite a otro repositorio.
- Sin datos sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo base en la información disponible.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache-2.0 para scripts y manifiesto; los pesos heredan la licencia de `Nanbeige/Nanbeige4.3-33B` (apache-2.0 según la model card), pero conviene verificar el repositorio base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-tt-model
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager

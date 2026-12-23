# Xylolabs/hydra-1-flash-Strata-tt-model

## Resumen

`Xylolabs/hydra-1-flash-Strata-tt-model` es un paquete de despliegue (no un modelo entrenado desde cero) que permite ejecutar el modelo `perplexity-ai/hydra-1-flash` sobre hardware Tenstorrent Blackhole. El modelo base es un transformer MoE de 321.000 millones de parametros totales y 45 capas, publicado por Perplexity AI bajo licencia MIT. Este repositorio de Xylolabs aporta la configuracion de ejecucion (Strata, `tensix-runner`, kernels y scripts) para servir el modelo en un sistema Blackhole `P300x2` de 4 chips en anillo 1x4.

La relevancia de esta ficha radica en que documenta una via de inferencia alternativa a GPU (aceleradores Tensix de Tenstorrent) para un modelo MoE de gran tamano, con un perfil de rendimiento concreto medido en hardware real. El paquete no almacena pesos: los carga desde el repositorio upstream de Perplexity AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (45 capas, segun model card) |
| Parametros totales | 321B |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens |
| Tipos de cuantizacion | no disponible (configuracion de ejecucion EP4 `MCKP_2.87`, `s3_frac=0.62`, precision `HiFi3` en MoE y `HiFi4` en atencion y LM head) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos upstream); scripts y servidor Apache-2.0 |
| Formato de pesos | no disponible (no se almacenan copias; carga desde upstream `0932da0b0130`) |

## Arquitectura y entrenamiento

El modelo base `perplexity-ai/hydra-1-flash` es un transformer con mezcla de expertos (MoE) de 321B de parametros y 45 capas. La model card de este repositorio no detalla el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al repositorio upstream y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este paquete es la capa de ejecucion: usa `tt-strata` (`tensix-runner`), `tensix-kernels` y `ttnn==0.83.0` para particionar el modelo en paralelismo de tensor y de expertos (TP4+EP4) sobre 4 chips Blackhole. La configuracion MoE emplea `MCKP_2.87` con `s3_frac=0.62`, precision `HiFi3` para las capas MoE y `HiFi4` para atencion y LM head. La paridad frente a CPU en FP32 reportada es de cosine `0.994804` en la capa `L44` y PCC de logits `0.996162` sobre un vocabulario de 154.880 tokens, con coincidencia top-1 y 4/5 de solapamiento top-5. La decodificacion se ejecuta en modo trazado simple con MTP desactivado.

## Capacidades

- Generacion de texto en modo texto unicamente (no vision ni audio).
- Razonamiento y generacion de codigo inherentes al modelo base `hydra-1-flash` (capacidades especificas no detalladas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Servidor compatible con la API OpenAI (se reportan 10/10 comprobaciones en vivo superadas).

## Casos de uso

- Inferencia de un MoE de 321B en hardware no-GPU: el paquete permite servir `hydra-1-flash` sobre 4 chips Blackhole en un anillo 1x4, util para entornos que ya disponen de Tenstorrent y quieren evitar GPUs NVIDIA.
- Evaluacion de paridad numerica frente a CPU: los datos de cosine `0.994804` y PCC `0.996162` permiten usar este despliegue como referencia para validar kernels y cuantizaciones en Tensix.
- Prototipado de aplicaciones de texto con API OpenAI: el servidor expone un endpoint compatible con OpenAI (`tt-model serve ... --port 20000`) que se puede integrar en clientes existentes sin cambios de codigo.
- Pruebas de rendimiento de decodificacion en Blackhole: el perfil medido (TTFT 2.367,0 ms, 216,26 tok/s de prefill, 25,65 tok/s de generacion, 7,781 J/tok) sirve como linea base para comparar versiones de `ttnn` y kernels.
- Investigacion sobre paralelismo de expertos (EP4) con pesos MoE: la configuracion `MCKP_2.87` y `s3_frac=0.62` es un caso de estudio reproducible para tecnicas de particionado de expertos en 4 chips.
- Generacion de texto de un solo usuario con contexto medio (4.224 tokens): adecuado para tareas interactivas de un unico usuario, como resumen o redaccion, donde el limite de `max_num_seqs: 1` no es restrictivo.

## Benchmarks y rendimiento

Perfil medido por el autor en TT-QuietBox 2 (4x Blackhole p300c, anillo 1x4, 125 W TDP por chip, batch 1, decodificacion trazada simple con MTP desactivado, `ttnn 0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 2.367,0 | 216,26 | 25,65 | 199,6 | 7,781 |

Notas del autor: configuracion de 4 chips TP4+EP4 `d0`, con 30,25 GiB por chip; variante `d4096` con 25,51 tok/s y 199,2 W. Paridad CPU FP32: cosine `0.994804` en `L44`, PCC de logits `0.996162` sobre 154.880 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: 4 chips Blackhole en anillo 1x4 (2x `p300c`, 128 GB GDDR6 en total).
- Memoria por chip: 30,25 GiB en la configuracion medida.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0 (se aprovisiona en el venv si la toolchain del host difiere).
- Almacenamiento: primer arranque construye un store local EP4 Strata de ~225 GB en NVMe, salvo que se pase `--store`.
- Tiempo de carga del servidor: ~141 s una vez empaquetado.
- Despliegue: `tt-model pull` y `tt-model serve` desde `tenstorrent/tt-model-manager`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible (la etiqueta `vllm` aparece en el repositorio, pero sin detalles de uso).
- Consumo: ~199,6 W medidos en la suma de los 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/hydra-1-flash-Strata-tt-model` | 321B (MoE, 45L) | 4.224 tokens | 4x Blackhole (TT-QuietBox 2) | MIT (pesos) / Apache-2.0 (scripts) | Hugging Face, 77 descargas, 1 like |
| `perplexity-ai/hydra-1-flash` | 321B (MoE, 45L) | no disponible | GPU (no especificado en la ficha) | MIT | Hugging Face (upstream) |
| Alternativas de ~300B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en anillo 1x4; no funciona en GPU ni en otros aceleradores.
- Primer arranque necesita ~225 GB de NVMe para el store EP4 Strata.
- Solo texto y un unico usuario (`max_num_seqs: 1`).
- Contexto limitado a 4.224 tokens.
- Tiempo de carga del servidor de ~141 s una vez empaquetado.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada.
- Licencia: pesos bajo MIT de Perplexity AI (Copyright 2026); scripts y servidor bajo Apache-2.0 (Copyright 2026 Jiyong Youn y Xylolabs Inc.). Uso comercial permitido por MIT/Apache-2.0, pero conviene revisar las condiciones del modelo base upstream.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent Inc.
- No se almacenan copias de los pesos; la disponibilidad depende del repositorio upstream `perplexity-ai/hydra-1-flash` (revision `0932da0b0130`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Strata-tt-model
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/hydra-1-flash-strata-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tt-strata: https://github.com/XylolabsInc/tt-strata
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq

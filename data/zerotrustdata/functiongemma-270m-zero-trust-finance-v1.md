# zerotrustdata/functiongemma-270m-zero-trust-finance-v1

## Resumen

`functiongemma-270m-zero-trust-finance-v1` es un ajuste fino (finetune) del modelo base `google/functiongemma-270m-it`, publicado por el usuario `zerotrustdata` en Hugging Face. Se trata de un modelo pequeno de 268 millones de parametros (268.098.176), especializado en function calling dentro de un dominio financiero concreto (`finance-approval`) y disenado para operar bajo un paradigma de "zero trust": el modelo puede solicitar acciones, pero no ejecutarlas directamente.

El modelo se entrena mediante GRPO online contra un oraculo de recompensa declarativo basado en un `PolicyEngine` compilado en Go (`ztd engine policy-eval-batch --serve-stdio`), sin codigo Python de recompensa escrito a mano. Segun la model card, este entrenamiento de 56 segundos en una GPU local (RTX 4070 Ti Super) eleva el cumplimiento en el dominio no visto `finance-approval` del 43,8% (7/16) al 93,8% (15/16), con un 100% (16/16) de cumplimiento frente al oraculo de politicas en Go.

Su relevancia radica en que demuestra un flujo de "Policy-Compiled Local ML": un modelo minúsculo (278 MiB en Q8_0, ~512 MiB de VRAM estimada) que puede ejecutarse en hardware muy modesto y que sirve como pieza de una arquitectura de control con separacion estricta entre decision y ejecucion. Forma parte de una suite de modelos de la misma organizacion (`ztd-arbiter-e2b-v4`, `ztd-dash-k2-4b-v1`, `functiongemma-270m-zero-trust-dash-v3`, entre otros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer generativa (familia `gemma3`, segun metadatos y model card) |
| Parametros totales | 268.098.176 (~270M) |
| Parametros activos | no disponible (no es una arquitectura MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (valor de `--ctx-size` usado en el ejemplo de despliegue) |
| Tipos de cuantizacion | Q8_0 (unica version publicada, 278 MiB / 291.560.160 bytes) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it`, un transformer de la familia Gemma 3 con 268 millones de parametros, orientado a function calling y a instrucciones. Sobre esa base se aplica un ajuste fino con GRPO online en el que la funcion de recompensa no esta escrita en Python, sino que se delega a un motor de politicas compilado en Go (`ztd engine policy-eval-batch --serve-stdio`) que evalua el cumplimiento de un `PolicyPack` declarativo en JSON correspondiente al dominio `finance-approval`.

La model card indica que el entrenamiento completo duro 56 segundos en una RTX 4070 Ti Super local, lo que convierte a este modelo mas en una demostracion reproducible de un pipeline de posentrenamiento guiado por politicas que en un modelo de proposito general. Los datos utilizados se enlazan al dataset `badoot/ztd-datasets`. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset, y no se indica el uso de RLHF o DPO adicional; el metodo explicitamente citado es GRPO con recompensa procedente de politicas declarativas.

## Capacidades

- Generacion de texto en ingles con enfoque en function calling y decisiones estructuradas.
- Evaluacion de solicitudes contra una politica financiera (`finance-approval`) definida en JSON, con el principio "un modelo puede pedir, pero no actuar directamente".
- Cumplimiento verificado frente a un oraculo de politicas en Go: 100% (16/16) en el benchmark proporcionado.
- Capacidad de operar en modo generativo (el artefacto se etiqueta como `gemma3 / generative` en la model card).
- Integracion con `ztd engine serve` (v1.20.0+) y con `llama.cpp` (etiqueta `llama-cpp` en los metadatos del Hub).
- Compatible con endpoints del Hub (`endpoints_compatible` en los tags).
- No se documentan capacidades de vision, audio, razonamiento multi-paso prolongado, tool calling generico fuera del dominio financiero ni soporte multilingue distinto del ingles.

## Casos de uso

- **Aprobacion automatizada de solicitudes financieras**: el modelo evalua cada peticion contra el `PolicyPack` `finance-approval` y emite una decision conforme a las reglas, sin ejecutar acciones; su 93,8% de cumplimiento end-to-end en el benchmark de dominio no visto lo respalda.
- **Asistente de pre-aprobacion para operaciones internas**: se despliega localmente como paso previo a un sistema transaccional, reduciendo el riesgo de que el modelo apruebe directamente operaciones que deberian pasar por revision humana.
- **Demostracion reproducible de posentrenamiento guiado por politicas**: sirve para validar pipelines GRPO con recompensa declarativa (sin Python a medida) en entornos academicos o de investigacion, dado que el entrenamiento reportado dura 56 segundos en una RTX 4070 Ti Super.
- **Agente de borde con separacion decision/ejecucion**: al caber en ~512 MiB de VRAM en Q8_0, puede ejecutarse en dispositivos modestos como primer filtro de decision dentro de un control plane de tres niveles (Arbiter, Router, Executor) de la suite `zerotrustdata`.
- **Pruebas de conformidad y auditoria**: el modelo y su oraculo de politicas en Go permite generar evidencias de cumplimiento auditables (la organizacion publica SHA-256 de los artefactos y datasets en `badoot/ztd-datasets`).
- **Prototipado rapido de dominio (function calling especializado)**: equipos que necesiten un ejecutor de funciones muy pequeno y/o sin GPU dedicada pueden partir de este ejemplo de 278 MiB para adaptar a otros dominios con el mismo `ztd engine`.
- **Formacion y docencia**: por su tamano minimo y su pipeline reproducible, es util como caso practico de GRPO online y compilacion de politicas en modelos pequenos.

## Benchmarks y rendimiento

Unicos resultados publicados en la model card (dominio no visto `finance-approval`, n=16):

| Checkpoint (Q8_0, ~279 MiB) | Cumplimiento end-to-end | Cumplimiento con oraculo Go | Tiempo de entrenamiento | Codigo Python de recompensa |
|---|---|---|---|---|
| Base `functiongemma-270m-it` | 7/16 (43,8%) | 7/16 (43,8%) | — | — |
| `functiongemma-270m-zero-trust-finance-v1` (este modelo) | 15/16 (93,8%, +50,0 pp) | 16/16 (100,0%) | 56 s (RTX 4070 Ti Super local) | 0 lineas |

No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~512 MiB segun la model card (artefacto Q8_0, 278 MiB / 291.560.160 bytes).
- **GPU recomendadas**: no hay una recomendacion explicita en la informacion disponible; por tamano, cabe en practicamente cualquier GPU consumer (RTX 3060, RTX 4070 Ti Super, etc.) y se ha entrenado en RTX 4070 Ti Super.
- **Ejecucion en CPU**: viable (el propio tag `llama-cpp` y el modelo companion `functiongemma-270m-zero-trust-dash-v3` se etiqueta como "CPU-ready"); para este modelo concreto no se detalla en la model card.
- **Opciones de despliegue**: `ztd engine serve` (v1.20.0+), con `--ctx-size 8192` en el ejemplo; `llama.cpp` (etiqueta `llama-cpp` en el Hub); otros runtimes compatibles con GGUF.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zerotrustdata/functiongemma-270m-zero-trust-finance-v1` | ~270M (268.098.176) | 8192 (uso sugerido) | 93,8% end-to-end / 100% oraculo en `finance-approval` (n=16) | Apache 2.0 | Hugging Face, GGUF Q8_0 |
| `google/functiongemma-270m-it` (base) | ~270M | no disponible | 43,8% end-to-end en el mismo benchmark | Apache 2.0 | Hugging Face |
| `zerotrustdata/functiongemma-270m-zero-trust-dash-v3` | ~270M (278 MiB) | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| `zerotrustdata/ztd-dash-k2-4b-v1` | ~4B (2,94 GiB en disco) | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

La comparativa es parcial: la model card no proporciona resultados de los modelos companion en el mismo benchmark, por lo que no puede afirmarse que este modelo supere a los otros. Si puede afirmarse que mejora sustancialmente a su base en el dominio objetivo.

## Limitaciones y advertencias

- **Dominio muy especifico**: entrenado y validado sobre `finance-approval`; no hay evidencia de generalizacion fuera de ese dominio ni de que el modelo sea apto para function calling generico.
- **Sesgos**: no se documenta un analisis de sesgos; la base Gemma puede heredar sesgos propios no auditados.
- **Alucinacion**: es un modelo de 270M con una ventana de contexto pequena; se recomienda validar sus salidas con un oraculo de politicas (como el que usa en entrenamiento), dado que el 93,8% end-to-end no es 100%.
- **Idioma**: solo ingles; no es multilingue.
- **Metrica con muestra pequena**: los benchmarks publicados se basan en n=16, por lo que la varianza estadistica es alta.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial con atribucion; debe verificarse tambien la licencia del modelo base (`google/functiongemma-270m-it`, Apache 2.0).
- **Un solo formato y cuantizacion**: solo Q8_0 GGUF; no se han publicado variantes Q4/Q5/F16 ni pesos safetensors.
- **Reputacion del repositorio**: 0 descargas y 0 likes en el momento de la consulta; el modelo debe validarse antes de uso en produccion.
- **Dependencia del stack `ztd`**: el ben ejecutado en la model card se apoya en `ztd engine` v1.20.0 y en datasets concretos (`badoot/ztd-datasets`); reproducirlo exige ese entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerotrustdata/functiongemma-270m-zero-trust-finance-v1
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Repositorio de codigo `zerotrustdata/ztd`: https://github.com/zerotrustdata/ztd
- Leaderboard: https://opendevops.ai/
- Web oficial: https://zerotrustdata.io/
- Publicacion en Zenodo (DOI): https://doi.org/10.5281/zenodo.25817871
- Datasets: https://huggingface.co/datasets/badoot/ztd-datasets
- Modelos companion: https://huggingface.co/zerotrustdata/ztd-arbiter-e2b-v4, https://huggingface.co/zerotrustdata/functiongemma-270m-zero-trust-dash-v3, https://huggingface.co/zerotrustdata/ztd-dash-k2-4b-v1, https://huggingface.co/zerotrustdata/ztd-dash-granite42-3b-v1, https://huggingface.co/zerotrustdata/gemma4-e4b-zero-trust-sage-v1, https://huggingface.co/zerotrustdata/qwen3-0.6b-zero-trust-arbiter-v1

# shiqianyan/SafetyRAISE-MainAgent-Exp

## Resumen

SafetyRAISE-MainAgent-Exp es un modelo experimental publicado por el usuario shiqianyan en Hugging Face, consistente en una coleccion de dos variantes cuantizadas en formato GGUF Q4_K_M (15,66 GiB cada una) de un agente principal especializado en la generacion de borradores de informes de analisis de accidentes de trafico. El modelo parte del base Qwen/Qwen3.8-27B (27.320.697.856 parametros) y ha sido adaptado mediante LoRA con SFT, iteracion experta y optimizacion de preferencias sobre segmentos de informe, seguido de una edicion de pesos por direccion MLP de rango 1 en las capas 36-52.

La relevancia del modelo es acotada y experimental: no se trata de un modelo de proposito general, sino de un artefacto de investigacion orientado a validar tecnicas de edicion de pesos (v2 frente a v1) y de decodificacion especulativa con cabeza MTP en el borde (NVIDIA Jetson AGX Orin 64GB). El repositorio no publica los pesos en precision completa ni los adaptadores LoRA, solo los GGUF cuantizados listos para llama.cpp.

La evaluacion es muy limitada: un conjunto de desarrollo de 12 casos sin verificacion de terceros, y la variante v2 no ha sido reevaluada de extremo a extremo sobre el protocolo de produccion. El modelo solo soporta chino y su licencia es Apache-2.0, heredada del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.8-27B) con cabeza MTP reentrenada y fusionada |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de pensamiento de 5120 tokens configurado en el template) |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.8-27B, un transformer denso de 27.320.697.856 parametros. La variante `report-exp-v1` se obtiene mediante LoRA sobre el base, combinando SFT, una ronda de iteracion experta y dos rondas de optimizacion de preferencias sobre segmentos de informe (denominada `v3h2`); posteriormente se fusionan los pesos, se cuantiza a Q4_K_M y se reentrena una cabeza MTP (multi-token prediction) que se integra directamente en el GGUF, de modo que en tiempo de inferencia no es necesario cargar LoRA ni vectores de control.

La variante `report-exp-v2` parte de los pesos fusionados de v1 y aplica una edicion de direccion MLP de rango 1 sobre la matriz `ffn_down` de las capas 36 a 52. La direccion de edicion se construye a partir de la diferencia entre las salidas con y sin un sufijo de prompt P2, y el resto de tensores permanece byte a byte identico a v1. Despues se recuantiza a Q4_K_M y se reentrena y fusiona la cabeza MTP. El objetivo declarado de la edicion es revertir el exceso de conservadurismo introducido por el ajuste fino, no desbloquear capacidades latentes del base. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de borradores de informes de analisis de accidentes de trafico conforme al protocolo JSON de SafetyRAISE.
- Razonamiento en modo pensamiento con presupuesto acotado: el template inyecta un mensaje de cierre a los 5120 tokens para forzar la transicion a la respuesta.
- Decodificacion especulativa mediante cabeza MTP con hasta 5 borradores por paso.
- Perfil de inferencia `compact` fijado en la plantilla de chat.
- Soporte de edicion de pesos como mecanismo de control de comportamiento (variante v2).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Generacion de borradores de informes de accidentes: el modelo produce un borrador estructurado en el protocolo JSON de SafetyRAISE a partir de la descripcion del siniestro, pensado para revision humana posterior.
- Despliegue en el borde: el GGUF Q4_K_M de 15,66 GiB y el script `serve.sh` para Jetson AGX Orin 64GB permiten ejecutar el agente en un dispositivo embebido sin GPU de centro de datos.
- Investigacion sobre edicion de pesos: la comparacion v1 frente a v2 sobre las capas 36-52 permite estudiar como una direccion MLP de rango 1 altera el comportamiento cualitativo del modelo.
- Experimentos de decodificacion especulativa: la cabeza MTP fusionada permite medir ganancias de throughput en llama.cpp con distintos limites de borradores.
- Evaluacion de protocolos de seguridad en dominio vial: util para probar si el modelo mantiene las formulas de responsabilidad en negativas o condicionales y evita afirmaciones de culpabilidad.
- Reproducibilidad de pipelines de cuantizacion: el repositorio documenta hashes SHA-256 y scripts de arranque, lo que facilita replicar la cadena LoRA, fusion, cuantizacion y reentrenamiento de MTP.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de desarrollo de 12 casos, sin verificacion de terceros. La tabla siguiente recoge el resultado del sondeo de captura del mecanismo causal en la seccion de analisis de causa y responsabilidad:

| Configuracion | Captura el mecanismo central | Captura parcial | No captura |
|---|---:|---:|---:|
| report-exp-v1 (prompt original) | 0 | 2 | 10 |
| report-exp-v2 (prompt original) | 4 | 6 | 2 |
| report-exp-v2 + sufijo P2 | 9 | 2 | 1 |

En el flujo completo del protocolo de produccion, v1 obtiene 6 publicados, 5 pendientes de revision y 1 fallo sobre los 12 casos. v2 no ha sido reevaluado en el flujo completo.

Rendimiento de inferencia medido en Jetson AGX Orin 64GB en modo MAXN con llama.cpp parcheado y MTP:

| Prueba | report-exp-v1 | report-exp-v2 |
|---|---:|---:|
| Velocidad por fases (una via) | ~16 tok/s en pensamiento, ~31 tok/s en respuesta | no disponible |
| Continuacion de 1200 tokens, temperatura 1,0, 4 casos | 12,6 tok/s | 12,3 tok/s |
| Continuacion de 1200 tokens, decodificacion voraz, 5 casos | igual que v2 | 17,0 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GiB solo para los pesos en Q4_K_M, mas cache KV en q8_0; en la practica se recomienda un dispositivo con al menos 24-32 GiB de memoria unificada o VRAM.
- Validado en NVIDIA Jetson AGX Orin 64GB en modo MAXN.
- En GPU de escritorio, una RTX 4090 (24 GB) puede alojar los pesos pero el margen para cache KV y contexto es ajustado; una A100 40GB o H100 ofrecen holgura.
- Opciones de despliegue: llama.cpp con `llama-server` (configuracion documentada), con soporte de MTP y cache KV q8_0. No se documenta soporte en vLLM, TGI ni Ollama.
- Throughput medido: 12-17 tok/s en continuacion de 1200 tokens en Jetson AGX Orin 64GB; en GPU de escritorio se espera mayor rendimiento, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| SafetyRAISE-MainAgent-Exp (este) | 27,3B | no disponible | Apache-2.0 | GGUF Q4_K_M | Agente de informes de accidentes, chino |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | Apache-2.0 | safetensors | Modelo generalista multilingue |
| SafetyRAISE-TS-Qwen3 | no disponible | no disponible | no disponible | no disponible | Modelo experto auxiliar del mismo proyecto |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental con evaluacion sobre solo 12 casos y sin verificacion independiente.
- La variante v2 no ha sido reevaluada de extremo a extremo sobre el protocolo de produccion.
- La edicion de pesos de v2 solo revierte el conservadurismo inducido por el ajuste fino; no demuestra eliminar restricciones profundas del base.
- Solo soporta chino; no hay capacidades multilingues documentadas.
- No apto para conversacion general ni tareas fuera del analisis de accidentes de trafico.
- Las salidas son borradores; no constituyen determinacion legal de responsabilidad y requieren revision humana obligatoria.
- Riesgo de alucinacion no cuantificado; la model card indica que en las pruebas de v2 no se observaron cifras inventadas ni conclusiones de culpabilidad fuera de limites, pero la muestra es minima.
- No se publican pesos en precision completa, adaptadores LoRA ni parametros de edicion, lo que limita la reproducibilidad completa.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el uso en produccion recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiqianyan/SafetyRAISE-MainAgent-Exp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de entrenamiento y evaluacion: https://github.com/QianYan-Art/SafetyRAISE-Lora
- Modelo experto auxiliar: https://huggingface.co/shiqianyan/SafetyRAISE-TS-Qwen3
- llama.cpp: https://github.com/ggml-org/llama.cpp

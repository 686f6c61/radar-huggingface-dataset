# PiMPStudios/rllm-qwen3.8-27b-nvfp4

## Resumen

Este repositorio no es un modelo nuevo, sino un paquete de despliegue (bundle) publicado por PiMPStudios para su runtime `rllm`. Contiene la exportación cuantizada en NVFP4 de Qwen3.8-27B realizada por NVIDIA mediante QAD (quantization-aware distillation), junto con el drafter DFlash2 de Inco AI para decodificación especulativa, empaquetados con un manifiesto `rllm.toml` que fija cada fichero por tamano y sha256. El objetivo es servir el preset `qwen3.8-27b` en una sola tarjeta Blackwell de 32 GB (RTX PRO 4500, sm_120) con una API compatible con OpenAI.

El paquete anade una correccion relevante: el export de NVIDIA omite cuatro tensores de la cabeza MTP (multi-token prediction), y este bundle los incorpora desde el pull request abierto #3, copiados sin modificar de Qwen/Qwen3.8-27B. Sin ellos, la decodificación especulativa con MTP no funciona correctamente. El autor declara explicitamente que no es un lanzamiento de NVIDIA, Qwen ni DFlash2.

La relevancia practica es acotada pero concreta: demuestra un flujo de inferencia en FP4 nativo de Blackwell con decodificación especulativa, alcanzando unos 84 tok/s en una sola peticion y 1.882 tok/s agregados con 32 peticiones concurrentes en hardware de 32 GB. El repo ocupa 23,9 GB, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B) con cabeza MTP para decodificacion especulativa; pesos en NVFP4 |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA), export QAD del modelo base |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (modelo); Apache 2.0 (base Qwen3.8-27B y drafter DFlash2) |
| Formato de pesos | safetensors (checkpoint estandar de Hugging Face, cargable por vLLM y SGLang) |

## Arquitectura y entrenamiento

El componente principal es la exportación NVFP4 QAD de Qwen3.8-27B publicada por NVIDIA, un transformer denso de 27.000 millones de parametros cuantizado a 4 bits en formato NVFP4 con destilación consciente de la cuantización. El bundle anade los cuatro tensores de la cabeza MTP que el export original omite, tomados de Qwen/Qwen3.8-27B, lo que habilita la predicción multi-token necesaria para la decodificación especulativa. El segundo componente es DFlash2, un drafter de 3,6 GB basado en difusión por bloques para decodificación especulativa (metodo descrito en el paper DFlash, ICML 2026), que propone 7 tokens por ronda.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable del paquete es la combinacion de cuantizacion FP4 nativa de Blackwell con decodificacion especulativa por bloques y un pool de KV compartido entre agentes, orquestado por `rllm` 0.8.0 o superior.

## Capacidades

- Generacion de texto con API compatible con OpenAI servida en `127.0.0.1:8080`.
- Decodificacion especulativa mediante DFlash2 con 7 tokens por ronda, con modo alternativo sin drafter (`--profile agents-wide`).
- Prediccion multi-token (MTP) gracias a la cabeza injertada en el checkpoint.
- Servicio concurrente multi-agente: cuatro agentes sobre un pool de KV compartido.
- Verificacion de integridad del bundle por tamano y sha256 (`rllm bundle verify`).
- Carga en vLLM y SGLang como checkpoint estandar de Hugging Face.
- Capacidades de razonamiento, codigo, matematicas, tool calling o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio local de inferencia en una unica GPU de 32 GB: el bundle esta disenado para servir Qwen3.8-27B en NVFP4 en una RTX PRO 4500 Blackwell, lo que permite desplegar un modelo de 27B en hardware de estacion de trabajo sin clúster.
- Despliegue multi-agente concurrente: el pool de KV compartido entre cuatro agentes (229.376 tokens con DFlash2, 397.312 sin el) encaja en orquestaciones de agentes que mantienen varias sesiones abiertas simultaneamente.
- Backend compatible con OpenAI para prototipado: al exponer una API OpenAI en local, se puede conectar cualquier cliente existente sin cambios de codigo.
- Evaluacion de decodificacion especulativa: util para comparar el rendimiento con y sin DFlash2 (38,1 tok/s frente a unos 84 tok/s en una peticion) en el mismo hardware.
- Procesamiento por lotes de prompts largos: con 6.556 tok/s de lectura de un prompt de 4.096 tokens y 1.882 tok/s agregados con 32 peticiones, sirve para tareas de resumen o clasificacion en lote.
- Reproducibilidad de artefactos cuantizados: el manifiesto con sha256 permite auditar que los pesos servidos coinciden con los upstream, util en entornos con requisitos de trazabilidad.
- Pruebas de integracion en pipelines de CI: `rllm bundle verify` y la carga rapida (20,5 s para modelo, drafter y sesion) facilitan checks automatizados de despliegue.

## Benchmarks y rendimiento

Mediciones publicadas por el autor con rllm 0.8.0 en una RTX PRO 4500 Blackwell de 32 GB:

| Metrica | Resultado |
|---|---|
| Lectura de prompt de 4.096 tokens | 6.556 tok/s |
| Decodificacion de una peticion, sin drafter (greedy) | 38,1 tok/s |
| Decodificacion de una peticion, DFlash2 7 por ronda (top_k 20) | ~84 tok/s |
| 32 peticiones (1.024 tokens de entrada, 128 de salida), 4 concurrentes | 877 tok/s totales |
| 32 peticiones, 8 concurrentes | 1.427 tok/s totales |
| 32 peticiones, 16 concurrentes | 1.882 tok/s totales |
| Pool de KV, cuatro agentes, con DFlash2 | 229.376 tokens |
| Pool de KV, cuatro agentes, sin DFlash2 | 397.312 tokens |
| Carga de modelo, drafter y sesion | 20,5 s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el bundle completo ocupa 23,9 GB en disco (19 GB modelo + 3,6 GB drafter); se sirve en una GPU de 32 GB con margen para el pool de KV.
- GPU objetivo: Blackwell sm_120, probado en RTX PRO 4500 de 32 GB. NVFP4 requiere soporte nativo de FP4, por lo que no es utilizable en generaciones anteriores sin conversion.
- GPU consumer: no disponible confirmacion para RTX 50xx; el autor solo valida la RTX PRO 4500.
- Despliegue: `rllm` 0.8.0 o superior; el checkpoint `model/` es cargable por vLLM y SGLang. Soporte en llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: ver tabla de benchmarks (38,1 tok/s sin drafter, ~84 tok/s con DFlash2 en una peticion; hasta 1.882 tok/s agregados).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| PiMPStudios/rllm-qwen3.8-27b-nvfp4 | 27B | NVFP4 | no disponible | NVIDIA Open Model License | Bundle con drafter DFlash2 y MTP corregido |
| nvidia/Qwen3.8-27B-NVFP4-QAD | 27B | NVFP4 | no disponible | NVIDIA Open Model License | Export upstream sin los cuatro tensores MTP |
| PiMPStudios/Qwen3.8-27B-NVFP4-QAD-MTP | 27B | NVFP4 | no disponible | NVIDIA Open Model License | Copia plana del mismo checkpoint con MTP, sin drafter ni preset rllm |
| incoai/Qwen3.8-27B-DFlash2 | no disponible (drafter de 3,6 GB) | no disponible | no disponible | Apache 2.0 | Drafter de decodificacion especulativa por separado |

## Limitaciones y advertencias

- No es un lanzamiento oficial de NVIDIA, Qwen ni DFlash2; es un empaquetado de terceros. La fiabilidad depende del mantenedor de `rllm`.
- El modelo base esta sujeto a la NVIDIA Open Model License, no a una licencia permisiva; revisar condiciones de uso comercial antes de produccion.
- Dependencia de hardware Blackwell (sm_120) por el formato NVFP4; no hay camino documentado para GPUs anteriores.
- El checkpoint upstream de NVIDIA omite la cabeza MTP; este bundle la incorpora desde un pull request abierto, no desde `main`. Si NVIDIA actualiza el export, el manifiesto puede quedar desalineado.
- Sin datos publicados de sesgos, tasas de alucinacion, idiomas soportados ni evaluaciones de calidad; no se puede asumir un comportamiento multilingue o de razonamiento concreto.
- Contexto maximo no documentado en la informacion disponible; el pool de KV medido (229.376 tokens con cuatro agentes) es una capacidad agregada, no la ventana por peticion.
- Cero descargas y cero likes: sin validacion de la comunidad, tratar como artefacto experimental.
- Los valores de generacion por defecto (temperature 1.0, top_p 0.95, top_k 20) pueden no ser adecuados para tareas deterministas.

## Enlaces

- Hugging Face: https://huggingface.co/PiMPStudios/rllm-qwen3.8-27b-nvfp4
- Repositorio rllm: https://github.com/PiMPStudios/rllm
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Discusion #3 (tensores MTP): https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD/discussions/3
- Discusion #2 (gap reportado): https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD/discussions/2
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Copia plana con MTP: https://huggingface.co/PiMPStudios/Qwen3.8-27B-NVFP4-QAD-MTP
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Blog DFlash2: https://inco.ai/blog/dflash2/
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/

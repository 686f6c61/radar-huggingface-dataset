# SectileLabs/qwen38_flash_next_180b_nvfp4

## Resumen

Qwen3.8-Flash-Next 180B NVFP4 es una cuantizacion en formato GInfer del modelo Qwen3.8-Flash-Next, un modelo de 180.000 millones de parametros con arquitectura Mixture-of-Experts (MoE) desarrollado originalmente por Qwen. La version publicada por SectileLabs empaqueta los pesos en archivos unicos `.ginfer` disenados para ejecutarse exclusivamente en el runtime GInfer y en la aplicacion GChat, con cuantizacion NVFP4 (4 bits) en los expertos enrutados.

El modelo resuelve el problema de servir un MoE de gran tamano en hardware Blackwell: los expertos enrutados usan pesos NVFP4 y activaciones de 4 bits (W4A4), lo que permite que el paquete de una sola GPU ocupe aproximadamente 104 GB y se ejecute en una NVIDIA RTX PRO 6000 Blackwell de 96 GB de memoria. Incluye una capa MTP (multi-token prediction) integrada que actua como drafter para decodificacion especulativa.

Su relevancia radica en ser una de las primeras distribuciones empaquetadas en un solo archivo para inferencia NVFP4 de un MoE de 180B, con variantes para tensor-parallel de 1, 2 y 4 GPUs. La licencia es dual: Qwen Community License 1.0 para el modelo base y NVIDIA Open Model License para los expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capa MTP integrada; detalles finos no disponibles |
| Parametros totales | 180B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos enrutados); atencion, expertos compartidos, routers, embedding, output head y MTP en formato cuantizado no especificado |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 y NVIDIA Open Model License |
| Formato de pesos | `.ginfer` (archivo unico empaquetado para GInfer) |
| Tamano del paquete | 104.280.209.408 bytes (TP1), 104.286.057.992 bytes (TP2), 104.339.290.376 bytes (TP4) |
| Runtime | GInfer y GChat exclusivamente |
| Tamano del repo | 312,9 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de indicar que se trata de un modelo MoE con expertos enrutados y una capa MTP (multi-token prediction) integrada. La cuantizacion se realizo en dos fases: SectileLabs cuantizo las capas de atencion, expertos compartidos, routers, embedding, output head y la capa MTP a partir de los pesos BF16 oficiales de Qwen/Qwen3.8-Flash-Next, mientras que los expertos enrutados se convirtieron desde el checkpoint NVFP4 publicado por NVIDIA (nvidia/Qwen3.8-Flash-Next-NVFP4) al layout de GInfer.

La innovacion tecnica principal es el uso de NVFP4 con activaciones de 4 bits (W4A4) en los expertos enrutados, que reduce el peso del paquete a unos 104 GB. La capa MTP integrada funciona como drafter para decodificacion especulativa, acelerando la generacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: capacidades inferidas del modelo base Qwen3.8-Flash-Next, aunque la model card no las detalla.
- Soporte de tool calling: la entrada de catalogo TP4 lista herramientas ("tools only"); el paquete TP1 soporta vision segun la model card.
- Vision: disponible en el paquete TP1 (la model card indica "Use TP1 for vision").
- Decodificacion especulativa: capa MTP integrada como drafter.
- Capacidades multilingues: no disponibles.
- Modo thinking, agentes y multi-step reasoning: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE de 180B en una sola GPU Blackwell: el paquete TP1 de 104 GB cabe en una RTX PRO 6000 Blackwell de 96 GB, permitiendo servir un modelo de gran escala sin cluster multi-GPU.
- Despliegue con vision en estaciones de trabajo: el paquete TP1 es el unico que soporta vision, adecuado para tareas de analisis de imagenes y documentos en entornos con una unica GPU Blackwell.
- Escalado horizontal con tensor-parallel: los paquetes TP2 y TP4 permiten repartir los mismos pesos entre 2 o 4 GPUs identicas, util para reducir latencia por token en cargas de produccion.
- Integracion en GChat: el modelo esta disenado para ejecutarse en GChat, por lo que sirve como backend conversacional dentro de esa aplicacion.
- Tool calling en pipelines automatizados: la entrada TP4 lista herramientas, lo que permite integrar el modelo en flujos que invocan funciones externas.
- Evaluacion de cuantizacion NVFP4: util para investigadores que comparan el rendimiento de W4A4 frente a BF16 en un MoE de 180B sobre hardware Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 104 GB por paquete; el TP1 se probo en una RTX PRO 6000 Blackwell de 96 GB (la model card indica que cabe en 96 GB, aunque el archivo mide 104 GB, lo que sugiere carga por streaming o compresion adicional no detallada).
- GPU recomendadas: NVIDIA Blackwell con soporte NVFP4; probado en RTX PRO 6000 Blackwell. Para TP2 y TP4 se requieren 2 o 4 tarjetas identicas.
- Consumer GPU: no cabe en GPUs de consumo; requiere hardware Blackwell profesional.
- Opciones de despliegue: exclusivamente GInfer y GChat; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP deberia reducir la latencia, pero no hay cifras publicadas.
- Nota: el paquete TP4 no se ha ejecutado en cuatro GPUs segun la model card; solo se verifico que reparte los mismos pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SectileLabs/qwen38_flash_next_180b_nvfp4 | 180B (MoE) | no disponible | NVFP4 (W4A4) | Qwen Community 1.0 + NVIDIA Open Model | GInfer/GChat, Blackwell |
| Qwen/Qwen3.8-Flash-Next | 180B (MoE) | no disponible | BF16 | Qwen Community 1.0 | Hugging Face, amplio soporte de runtimes |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 180B (MoE) | no disponible | NVFP4 | Qwen Community 1.0 + NVIDIA Open Model | Hugging Face, ecosistema NVIDIA |

La diferencia clave frente al checkpoint BF16 es el tamano (104 GB frente a cientos de GB) y el requisito de hardware Blackwell. Frente a la version NVFP4 de NVIDIA, SectileLabs anade el empaquetado en archivo unico `.ginfer` y la integracion con GInfer/GChat, a costa de perder portabilidad a otros runtimes.

## Limitaciones y advertencias

- Dependencia total de GInfer y GChat: los pesos no son utilizables en vLLM, llama.cpp, Ollama, TGI ni transformers.
- Requisito de GPU NVIDIA Blackwell: NVFP4 no funciona en arquitecturas anteriores (Hopper, Ada, Ampere).
- El paquete TP4 no se ha probado en cuatro GPUs; solo se verifico el reparto de pesos.
- La entrada de catalogo TP4 lista solo herramientas; la vision requiere TP1.
- Licencia dual con restricciones: Qwen Community License 1.0 incluye requisitos de retencion de avisos y terminos especificos para Model-as-a-Service y AI Work Assistant; la NVIDIA Open Model License aplica a los expertos enrutados. Revisar ambas antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas y contexto: no disponibles, lo que impide valorar su idoneidad para tareas multilingues o de contexto largo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- El archivo mide 104 GB pero la model card afirma que se probo en 96 GB de VRAM; conviene verificar el mecanismo de carga antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/SectileLabs/qwen38_flash_next_180b_nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Licencia Qwen Community 1.0: archivo `LICENSE` en el repositorio
- Licencia NVIDIA Open Model: archivo `LICENSE-NVIDIA` en el repositorio

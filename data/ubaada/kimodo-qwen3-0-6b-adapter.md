# ubaada/kimodo-qwen3-0.6b-adapter

## Resumen

Kimodo Qwen3-0.6B Adapter es un adaptador PEFT (LoRA) publicado por el usuario ubaada que actua como codificador de texto para el modelo de generacion de movimiento 3D NVIDIA Kimodo. Sustituye el codificador de texto original basado en Llama-3-8B por un adaptador destilado sobre Qwen3-Embedding-0.6B, manteniendo congelado el modelo de movimiento `nvidia/Kimodo-SOMA-RP-v1.2`. El resultado es una reduccion aproximada de 7 veces en memoria GPU (de 17,2 GB a 2,43 GB) y en tamano de descarga (de 16,1 GB a 1,27 GB), sin necesidad de reentrenar el modelo de movimiento.

Es relevante porque demuestra que un adaptador pequeno de 67 MB sobre un modelo de embeddings de 0,6B parametros puede igualar en recuperacion text-motion (R@1 y R@5) a un codificador de 8B parametros. La licencia Apache 2.0 y la integracion directa mediante `peft` facilitan su uso en pipelines de investigacion y produccion de animacion 3D generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-Embedding-0.6B, encoder transformer |
| Parametros totales | 0,6B (modelo base Qwen3-Embedding-0.6B) + adaptador LoRA de 67 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp16, q8, q4 |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT / safetensors (adaptador) + safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante destilacion sobre el modelo base Qwen3-Embedding-0.6B. El adaptador actua como codificador de texto para NVIDIA Kimodo, un modelo de generacion de movimiento 3D (`Kimodo-SOMA-RP-v1.2`) que originalmente utiliza Llama-3-8B como codificador de texto. El adaptador se carga con la libreria `peft` y reemplaza directamente al encoder pesado, sin modificar los pesos de Kimodo.

Segun la model card, el adaptador se evalua sobre 64 prompts retenidos (18 prompts oficiales de demo de Kimodo y 46 descripciones retenidas de HumanML3D) con precision por defecto (encoder `bf16` + Kimodo `fp32`). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. La innovacion tecnica principal es la reduccion de huella de memoria manteniendo el rendimiento de recuperacion text-motion del encoder original.

## Capacidades

- Codificacion de texto para generacion de movimiento 3D a partir de prompts en lenguaje natural.
- Generacion de animaciones de esqueletos humanoides (posiciones y rotaciones articulares) a partir de descripciones textuales.
- Compatibilidad con el modelo de movimiento congelado `nvidia/Kimodo-SOMA-RP-v1.2`.
- Exportacion de animaciones a formato `.glb` mediante el script `kimodo_glb.py`, con retargeting automatico sobre esqueletos de personajes propios.
- Soporte de cuantizacion en `bf16`, `fp16`, `q8` y `q4` para reducir el consumo de VRAM.
- Se pueden proporcionar mapas de huesos personalizados para ajustar la animacion a esqueletos concretos.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Animacion de personajes en motores de juego: el usuario describe un movimiento en ingles y el modelo genera la animacion en formato `.glb` lista para importar en Unity, Unreal o Blender, gracias a la integracion con `kimodo_glb.py` y al retargeting automatico de esqueletos.
- Creacion de prototipos rapidos de animacion para previsualizacion en produccion: con 2,43 GB de VRAM en precision por defecto, se puede ejecutar en una estacion de trabajo con GPU consumer para iterar sobre animaciones antes de un pipeline de animacion final.
- Generacion de datos sinteticos de movimiento para entrenar modelos de vision por computador o clasificadores de accion: el modelo devuelve datos crudos de posiciones y rotaciones articulares que se pueden etiquetar a partir del prompt original.
- Pipelines de investigacion en recuperacion text-motion: el modelo iguala a Llama-3-8B en R@1 y R@5 (67,2% y 93,8%) con una huella mucho menor, lo que permite experimentar en GPUs de gama media.
- Despliegue en entornos con VRAM limitada: con cuantizacion `q4` el sistema completo funciona por debajo de 1 GB de VRAM, adecuado para instancias economicas en la nube.
- Integracion en agentes o flujos automatizados de creacion de escenas 3D: la model card sugiere que un agente puede invocar el adaptador para animar personajes riggeados y construir mundos 3D de forma automatizada.
- Demostraciones interactivas: el Space `ubaada/kimodo-qwen-demo` permite comparar en 3D las 16 combinaciones de precision (encoder y Kimodo en `bf16`, `fp16`, `q8`, `q4`).

## Benchmarks y rendimiento

Evaluado sobre 64 prompts retenidos con precision por defecto (`bf16` en el encoder y `fp32` en Kimodo):

| Metrica | Llama-3-8B (oficial) | Qwen3-0.6B Adapter (este modelo) |
|---|---|---|
| VRAM total (encoder + Kimodo) | ~17,2 GB | 2,43 GB |
| Tamano de descarga del encoder | ~16,1 GB | ~1,27 GB |
| Similitud TMR text-motion | 0,8329 | 0,8226 (98,8%) |
| TMR R@1 / R@5 / R@10 | 67,2% / 93,8% / 96,9% | 67,2% / 93,8% / 95,3% |
| Rango de recuperacion mediano | 1,0 | 1,0 |
| Similitud de movimiento frente a Llama | 1,0000 | 0,9046 (MPJPE 0,232 m) |

La model card menciona ademas un barrido 4x4 de precision (`bf16`, `fp16`, `q8`, `q4` para encoder y Kimodo) sobre 32 prompts multifasicos de 10 segundos (300 frames); los resultados concretos de ese barrido no figuran en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en precision por defecto (`bf16` + `fp32`): 2,43 GB para encoder y modelo de movimiento combinados.
- VRAM con cuantizacion `q4`: por debajo de 1 GB, segun la model card (referencia de 0,85 GB en el barrido de precisiones).
- Tamano de descarga: 67 MB del adaptador mas 1,2 GB del modelo base Qwen3-Embedding-0.6B (unos 1,27 GB en total).
- Cabe en GPUs de consumo: si, con 2,43 GB en precision por defecto y menos de 1 GB en `q4` es compatible con cualquier GPU moderna con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090), aunque la informacion disponible no especifica un modelo concreto de GPU.
- GPU recomendadas para entornos de produccion: no disponibles de forma explicita; por VRAM, cualquier GPU con 3 GB o mas es suficiente, incluidas T4, L4 o A10G.
- Opciones de despliegue: libreria `peft` con el modelo `nvidia/Kimodo-SOMA-RP-v1.2`, script `kimodo_glb.py` para CLI, integracion Python mediante `QwenKimodoEncoder` y `quantize_kimodo`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TMR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Codificador original de Kimodo (Llama-3-8B) | 8B | no disponible | Similitud 0,8329; R@1 67,2%; R@5 93,8% | segun terminos de Llama-3 y NVIDIA Kimodo | incluido con NVIDIA Kimodo |
| Kimodo Qwen3-0.6B Adapter (este modelo) | 0,6B + LoRA | no disponible | Similitud 0,8226; R@1 67,2%; R@5 93,8% | apache-2.0 | Hugging Face (peft) |

No se dispone de informacion sobre otros adaptadores comparables de la misma categoria.

## Limitaciones y advertencias

- La similitud de movimiento frente a Llama-3-8B es de 0,9046 con un error articular medio (MPJPE) de 0,232 m, por lo que las animaciones generadas no son identicas a las del encoder original.
- El rendimiento en TMR R@10 es ligeramente inferior (95,3% frente a 96,9%).
- Depende de un entorno especifico: `peft`, `nvidia/Kimodo-SOMA-RP-v1.2`, `bitsandbytes` y el repositorio `nv-tlabs/kimodo`; no se documentan formatos alternativos de despliegue.
- Los ejemplos de la model card usan prompts en ingles; no se declara soporte multilingue.
- El retargeting sobre personajes propios puede requerir un mapa de huesos personalizado si el esqueleto no se adapta automaticamente.
- No se documentan sesgos conocidos, riesgos de alucinacion ni restricciones adicionales de licencia para uso comercial; la licencia del adaptador es Apache 2.0, pero el uso del modelo base Qwen3-Embedding-0.6B y de NVIDIA Kimodo queda sujeto a sus propias condiciones.
- El numero de descargas es 0 en el momento de la consulta y el proyecto es reciente (publicado el 18 de diciembre de 2026), por lo que la validacion externa en produccion es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ubaada/kimodo-qwen3-0.6b-adapter
- Demo interactivo 3D: https://huggingface.co/spaces/ubaada/kimodo-qwen-demo
- Repositorio con scripts y utilidades: https://github.com/ubaada/kimodo-qwen-adapter
- Repositorio de NVIDIA Kimodo: https://github.com/nv-tlabs/kimodo
- Modelo base Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo de movimiento Kimodo-SOMA-RP-v1.2: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2

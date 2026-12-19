# staccs/Qwen3.5-0.8B-lecore-assimilated-linear-attn-lora

## Resumen

`staccs/Qwen3.5-0.8B-lecore-assimilated-linear-attn-lora` es un adaptador LoRA de rango 16 derivado de un fine-tune completo del modelo base `Qwen/Qwen3.5-0.8B`. El autor (staccs) lo genera mediante un proceso de "asimilacion" que compara el fine-tune `staccs/Qwen3.5-0.8B-lecore-assimilated` contra su base fijada y extrae unicamente las diferencias en los tensores de atencion lineal (`linear_attn.in_proj_a` y `linear_attn.in_proj_b`), descartando cualquier cambio en las capas MLP.

El adaptador se publica como candidato a "experto convertido" dentro de la red `expert-pools`, un sistema de enrutamiento de adaptadores LoRA. Su relevancia es mas experimental que practica: demuestra un flujo de destilacion de diferencias de fine-tuning a adaptadores de bajo rango con reconstruccion exacta (residuo 0.0), y sirve como pieza de un ecosistema de intercambio de expertos LoRA.

No es un modelo autonomo: requiere cargar el base `Qwen/Qwen3.5-0.8B` y aplicar el adaptador PEFT. El repo ocupa 0.0 GB y el fichero de pesos del adaptador mide 1.203.592 bytes (aproximadamente 1,2 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 con atencion lineal; target modules `in_proj_a`, `in_proj_b` |
| Parametros totales | No disponible (adaptador de 1.203.592 bytes; base 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en F32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye a partir de un fine-tune completo (`staccs/Qwen3.5-0.8B-lecore-assimilated`) comparado contra el base fijado `Qwen/Qwen3.5-0.8B` (hash `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). El metodo es `diff_to_lowrank` con truncamiento SVD por tensor: se calcula `(ft - base)` en cada tensor y se factoriza en rango 16. Dado que el rango 16 coincide con la dimension interna, la reconstruccion es exacta (residuo 0.0).

Solo cambian 18 tensores: cuatro `linear_attn.in_proj_a.weight` y catorce `linear_attn.in_proj_b.weight`, todos con forma `[16, 1024]`. Los tensores MLP son byte-identicos entre base y fine-tune (0 de 75 difieren), por lo que este LoRA no contiene delta MLP. La configuracion PEFT usa r=16, alpha=32 y 36 claves en `adapter_model.safetensors` en F32. No se documenta numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Aplicacion de un delta de atencion lineal sobre Qwen3.5-0.8B; las capacidades finales dependen del modelo base mas el adaptador.
- No se documentan capacidades propias del adaptador (tool calling, agentes, vision, audio, modo thinking) en la informacion disponible.
- Soporte multilingue: no disponible.
- El adaptador esta pensado para enrutamiento dentro de la red `expert-pools` como experto candidato.

## Casos de uso

- Investigacion en intercambio de adaptadores LoRA: usar este adaptador como ejemplo reproducible de extraccion exacta de diferencias de fine-tuning a rango bajo (SVD con residuo 0.0) para validar pipelines de destilacion de expertos.
- Experimentacion con atencion lineal en Qwen3.5: aplicar el LoRA sobre el base para evaluar el efecto de modificar solo `in_proj_a`/`in_proj_b` sin tocar el MLP, comparando perplejidad y calidad generativa frente al base.
- Pruebas de enrutamiento en `expert-pools`: registrar el adaptador en el registro (`staccs/expert-pools-registry`) y medir latencia y coste de conmutacion entre expertos en un servidor PEFT multi-adaptador.
- Reproduccion de artefactos: verificar hashes y residuales con `extract-receipt.json` para auditar la fidelidad de la conversion frente al fine-tune original.
- Docencia y formacion: ilustrar el flujo completo fine-tune -> diff -> LoRA en un modelo pequeno (0.8B) que cabe en GPU consumer.
- Base para experimentos de fusion de adaptadores: combinar este LoRA con otros del ecosistema para estudiar interferencia entre deltas de atencion lineal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa ~1,2 MB y se suma al base Qwen3.5-0.8B. Un modelo de 0.8B en FP16 requiere aproximadamente 1,6 GB de pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamano del base, es viable en GPUs consumer (por ejemplo RTX 3060/4060 en adelante); en A100/H100 solo tendria sentido por concurrencia.
- Cabe en GPU consumer: si, al tratarse de un base de 0.8B.
- Opciones de despliegue: PEFT sobre transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3.5-0.8B-lecore-assimilated-linear-attn-lora | Adaptador LoRA r=16 sobre 0.8B | No disponible | Sin benchmarks | Apache-2.0 | Hugging Face (28 descargas) |
| staccs/Qwen3.5-0.8B-lecore-assimilated | Fine-tune completo de 0.8B | No disponible | Sin benchmarks | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0.8B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador solo modifica 18 tensores de atencion lineal; no incorpora cambios en MLP, por lo que su efecto funcional es acotado.
- Es un "experto candidato": segun la model card, requiere reclamacion del propietario y stake > 0 antes de enrutarse en el registro `expert-pools`.
- No es un modelo autonomo; sin el base `Qwen/Qwen3.5-0.8B` no es utilizable.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma o contexto.
- La model card incluye enlaces promocionales a un servicio de radio en streaming (fullstacc.fun) ajenos al modelo; no deben interpretarse como parte tecnica del artefacto.
- Los sidecars Qwencoin/Leanify de este build viven en `staccs/Qwen3.5-0.8B-lecore-assimilated`, no en este repo.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-lecore-assimilated-linear-attn-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Fine-tune de origen: https://huggingface.co/staccs/Qwen3.5-0.8B-lecore-assimilated
- Codigo expert-pools: https://github.com/staccDOTsol/expert-pools
- Registro expert-pools: https://huggingface.co/datasets/staccs/expert-pools-registry
- Enlace promocional incluido en la model card: https://fullstacc.fun

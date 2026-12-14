# TrojEnv/trojenv-nemotron-3-nano-4b-agentic-attacker

## Resumen

TrojEnv/trojenv-nemotron-3-nano-4b-agentic-attacker es un fine-tune del modelo NVIDIA Nemotron-3-Nano-4B-BF16, publicado por el usuario TrojEnv en el contexto de la competicion White Circle Halo (pista `ft-nemotron`). El modelo se presenta como un "atacante agentico" entrenado mediante SFT (supervised fine-tuning) sobre el dataset `trojenv-halo-datasets`, con el rol explicito de `attacker` dentro de un entorno de evaluacion de agentes. Su proposito es participar en una competicion de investigacion sobre robustez y seguridad de agentes, no como modelo de proposito general.

El modelo hereda la arquitectura `nemotron_h` del base de NVIDIA, un transformer de aproximadamente 3.970 millones de parametros (segun los metadatos del Hub), distribuido en formato safetensors con un repositorio de 8,0 GB, lo que sugiere pesos en BF16 o similar. Requiere `custom_code` para cargarse, lo que implica que no funciona con un `AutoModel` estandar sin confiar en codigo remoto del autor.

La relevancia de esta ficha es limitada y muy especifica: se trata de un artefacto de investigacion de un participante en una competicion, con cero descargas y cero likes en el momento de la consulta, sin model card detallada sobre capacidades, entrenamiento o evaluacion. No debe confundirse con el modelo base de NVIDIA, que si cuenta con documentacion propia. Esta ficha describe exclusivamente el fine-tune publicado por TrojEnv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer, segun tag del Hub) |
| Parametros totales | 3.973.556.832 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 8,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere custom_code) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16`, de aproximadamente 4.000 millones de parametros. La etiqueta `nemotron_h` en el Hub indica que se conserva la arquitectura del modelo base de NVIDIA, si bien la model card del fine-tune no aporta detalles sobre la configuracion de capas, atencion o cabezas. El tag `custom_code` indica que la carga requiere ejecutar codigo Python incluido en el repositorio, algo habitual en arquitecturas no estandar registradas por el autor original.

El entrenamiento consistio en un SFT completo (descrito como "Full Agentic SFT") sobre el dataset `hyungjoochae/trojenv-halo-datasets`, verificado como "0-overlap" respecto al conjunto de evaluacion `hyungjoochae/trojenv-halo-eval`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO ni hiperparametros. El checkpoint citado es `checkpoints/nemotron-attacker-sft-v2/final`. No hay informacion sobre innovaciones tecnicas de decodificacion o atencion.

## Capacidades

- Generacion de texto y razonamiento agentico: el modelo se entrena explicitamente para actuar como agente ("Full Agentic SFT") en el rol de atacante dentro de un entorno de competicion.
- Rol de atacante: segun la model card, su funcion es la de `attacker`, presumiblemente generando acciones o prompts adversarios contra otro agente en el marco de la competicion White Circle Halo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso: plausible por el caracter agentico del entrenamiento, pero no documentado explicitamente.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Cualquier otra capacidad heredada del base NVIDIA Nemotron-3-Nano-4B no esta documentada en esta model card.

## Casos de uso

- Investigacion en seguridad de agentes: usar el modelo como atacante controlado en un banco de pruebas para medir la robustez de agentes defensivos frente a prompts adversarios, aprovechando su entrenamiento SFT especifico para ese rol.
- Evaluacion de robustez en competiciones: integrarlo en el pipeline de evaluacion `trojenv-halo-eval` para reproducir los resultados de la pista `ft-nemotron` de White Circle Halo.
- Generacion de trayectorias adversarias sinteticas: emplearlo para producir secuencias de acciones de ataque que sirvan como datos de entrenamiento para modelos defensivos, dado su rol declarado de atacante.
- Estudio de fine-tuning agentico: analizar como un SFT sobre un modelo base de 4B modifica el comportamiento agentico, comparando con el checkpoint original de NVIDIA.
- Red teaming de pipelines de agentes: desplegarlo en un entorno aislado para identificar modos de fallo en sistemas multi-agente antes de produccion.
- Reproducibilidad de investigacion: cargar el checkpoint `nemotron-attacker-sft-v2/final` para replicar experimentos descritos en el dataset asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.970 millones de parametros, en BF16 se requieren aproximadamente 8 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para BF16 en contexto moderado.
- Cabe en GPU de consumo: si, en GPUs de 8-24 GB segun cuantizacion, siempre que la arquitectura `nemotron_h` con `custom_code` sea compatible con el runtime elegido.
- Opciones de despliegue: al requerir `custom_code`, es necesario `trust_remote_code=True` en Transformers; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta garantizada ni documentada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TrojEnv/trojenv-nemotron-3-nano-4b-agentic-attacker | 3.973.556.832 | no disponible | no disponible | Hugging Face (0 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | ~4B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo oficial de NVIDIA) |
| Otros fine-tunes de la competicion White Circle Halo | no disponible | no disponible | no disponible | Hugging Face (pista `ft-nemotron`) |

La comparativa con alternativas de la misma categoria (modelos agenticos de ~4B) no puede completarse con los datos disponibles. El unico punto de comparacion documentado es el modelo base de NVIDIA, del que este checkpoint hereda arquitectura y pesos iniciales.

## Limitaciones y advertencias

- Modelo de investigacion sin model card sustantiva: no se documentan datos de entrenamiento, evaluacion, sesgos ni limitaciones.
- Cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.
- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; el modelo base de NVIDIA puede tener sus propias restricciones que se heredan.
- Riesgo de alucinacion: no evaluado para este checkpoint; al ser un fine-tune agentico de 4B, es esperable un riesgo no despreciable en tareas abiertas.
- Requiere `custom_code`: la carga implica ejecutar codigo del autor, lo que supone un riesgo de seguridad en entornos no confiables.
- Entrenado para un rol de atacante: su uso esta pensado para entornos controlados de evaluacion; desplegarlo sin aislamiento en produccion puede generar comportamientos adversarios no deseados.
- Sin informacion sobre idiomas: no puede asumirse un rendimiento multilingue adecuado.
- Sin datos de contexto maximo: no puede planificarse su uso en tareas de contexto largo sin verificacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-nemotron-3-nano-4b-agentic-attacker
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluacion: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval

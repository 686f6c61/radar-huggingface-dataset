# Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tensix-BFP4 es una cuantizacion del modelo base Qwen/Qwen3.5-9B-Base realizada por Xylolabs para su ejecucion sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original lo desarrolla el equipo Qwen de Alibaba y es un transformer multimodal de 9.653.104.368 parametros (unos 9,65 mil millones) con capacidad image-text-to-text, es decir, acepta tanto texto como imagenes como entrada. Esta version concreta no introduce cambios en los pesos mas alla de la cuantizacion en bloque de punto flotante (block floating point, BFP) en formatos bfloat4_b y bfloat8_b, empaquetados en tiles propios del hardware Tensix.

El interes de esta ficha radica en que es un ejemplo de cuantizacion hardware-aware para aceleradores no-GPU: en lugar de orientarse a CUDA, el autor genera pesos con el formato nativo de las NPU de Tenstorrent, lo que permite desplegar un modelo de ~9,6B en hardware de inferencia de bajo consumo. El repositorio incluye cuatro carpetas (bfp4, bfp4-packed, bfp8 y bfp8-packed) con distintos compromisos entre tamano y fidelidad numerica, y publica la divergencia KL frente a BF16 como metrica de calidad.

La relevancia actual es doble: por un lado, demuestra que el ecosistema de cuantizacion se esta diversificando mas alla de GGUF/AWQ/GPTQ hacia formatos especificos de acelerador; por otro, ofrece una alternativa de despliegue para quienes trabajan con hardware Tenstorrent. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas DeltaNet, attention y MLP; base Qwen3.5-9B-Base |
| Parametros totales | 9.653.104.368 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en attention/MLP, bfloat8_b en DeltaNet a/b, resto bf16/float32); BFP8 (bfloat8_b en attention, DeltaNet y MLP, resto bf16/float32); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano, pero no se declara lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4, bfp4-packed, bfp8, bfp8-packed) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B-Base, un transformer multimodal de aproximadamente 9,65 mil millones de parametros que combina capas de atencion con capas DeltaNet (una variante de attention lineal/estado recurrente) y bloques MLP. La model card de esta cuantizacion menciona explicitamente "Attention, MLP and DeltaNet", lo que confirma que la arquitectura base integra DeltaNet junto con attention clasica. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo "Base" (pretrained only), lo habitual es que no incluya ajuste por preferencias, y la model card confirma que "no esta ajustado a instrucciones".

La innovacion tecnica de esta version es la cuantizacion en punto flotante en bloque para Tensix. En BFP4, las matrices de attention y MLP se almacenan en bfloat4_b (4 bits de mantisa por bloque) mientras que las proyecciones a/b de DeltaNet se mantienen en bfloat8_b para preservar precision; el resto de tensores permanece en bf16 o float32. En BFP8 todo el cuerpo (attention, DeltaNet, MLP) va en bfloat8_b. El autor publica la divergencia KL media frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,02453 para BFP4 y 0,00064 para BFP8, con un limite de referencia de 1,5 veces el Q4_K_M. Las carpetas "-packed" contienen los mismos valores almacenados como tiles Tensix y cargan con tensix-runner (commit 1cd8d64 o posterior); el autor verifica que son identicos tensor a tensor salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto autoregresiva: al ser un modelo base, continua texto y no sigue instrucciones de forma nativa.
- Procesamiento de imagen y texto (pipeline image-text-to-text): acepta entradas multimodales.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5-9B-Base.
- Capacidad de fine-tuning e in-context learning, segun los casos de uso previstos del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para la version base.
- Soporte de agentes y razonamiento multi-paso: no confirmado para la version base.
- Capacidades multilingues: no declaradas oficialmente; la evaluacion KL incluye ingles y coreano.
- Capacidad especial: ejecucion nativa sobre NPU Tensix mediante formatos BFP4/BFP8 y empaquetado en tiles.

## Casos de uso

- Fine-tuning sobre el modelo base: al ser un checkpoint pretrained, sirve como punto de partida para ajuste supervisado en dominios concretos (legal, medico, codigo) antes de cuantizar de nuevo.
- Experimentos de in-context learning: util para investigar como se comporta un modelo de ~9,6B con ejemplos en el prompt sin ajuste adicional.
- Despliegue en hardware Tenstorrent: la version BFP4/BFP8 permite ejecutar el modelo en NPU Wormhole o Blackhole, adecuada para entornos con restricciones de consumo energetico frente a GPU.
- Evaluacion de cuantizacion hardware-aware: investigadores pueden comparar la divergencia KL de BFP4 (0,02453) frente a BFP8 (0,00064) y decidir el compromiso tamano/precision en sus pipelines.
- Generacion de texto en ingles y coreano: la evaluacion KL cubre ambos idiomas, por lo que es razonable para tareas de continuacion de texto en esos idiomas.
- Prototipado multimodal: al aceptar image-text-to-text, puede emplearse en experimentos de descripcion de imagenes o VQA tras el fine-tuning correspondiente.
- Base para destilacion o investigacion de arquitecturas hibridas: la combinacion de attention y DeltaNet lo hace interesante para estudiar eficiencia de attention lineal.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento disponible es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP4 (bfp4/) | 7,965 | 0,02453 |
| Xylolabs BFP4 packed (bfp4-packed/) | 9,377 | 0,02453 |
| Xylolabs BFP8 (bfp8/) | 11,422 | 0,00064 |
| Xylolabs BFP8 packed (bfp8-packed/) | 12,833 | 0,00064 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo esta pensado para NPU Tensix, no para GPU. El tamano de pesos empaquetado va de 7,965 GB (BFP4) a 12,833 GB (BFP8 packed), por lo que la memoria del acelerador debe cubrir al menos esa cifra mas overhead de activaciones.
- GPU recomendadas: no disponible; la cuantizacion BFP esta orientada a Tensix. La carga en transformers con `dtype="bfloat16"` y `device_map="auto"` es posible pero no es el objetivo del autor.
- Cabe en consumer GPU: no disponible; el formato bfloat4_b/bfloat8_b no es nativo de CUDA.
- Opciones de despliegue: tensix-runner (commit 1cd8d64 o posterior) para las carpetas -packed; transformers para carga generica; scripts `pack_tensix.py` y `verify_grid.py` incluidos en el repo para empaquetar y verificar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-Tensix-BFP4 (este) | 9,65B | no disponible | BFP4 / BFP8 | Apache 2.0 | NPU Tensix |
| Qwen/Qwen3.5-9B-Base (original) | 9,65B | no disponible | bf16/float32 | Apache 2.0 | GPU/CPU generico |
| Cuantizaciones GGUF Q4_K_M del mismo base | 9,65B | no disponible | Q4_K_M | Apache 2.0 | CPU/GPU consumer |
| Cuantizaciones AWQ/GPTQ del mismo base | 9,65B | no disponible | 4-bit | Apache 2.0 | GPU CUDA |

La comparativa directa con otras cuantizaciones del mismo modelo base es la mas relevante: este checkpoint se diferencia por su formato BFP y su empaquetado en tiles Tensix, mientras que GGUF y AWQ/GPTQ apuntan a CPU y GPU respectivamente. Los datos de contexto y benchmarks de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste a instrucciones: no responde a peticiones conversacionales de forma fiable; requiere fine-tuning o prompting few-shot.
- La cuantizacion BFP4 introduce una divergencia KL de 0,02453 frente a BF16, superior a la de BFP8 (0,00064); para tareas sensibles a precision conviene usar BFP8.
- El formato de pesos no es compatible con el ecosistema CUDA estandar (vLLM, llama.cpp, TGI) sin conversion previa.
- Idiomas oficialmente soportados no declarados; la evaluacion KL solo cubre ingles y coreano.
- Longitud de contexto no especificada en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos base de ~9,6B, no mitigado por RLHF.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs.
- Las carpetas -packed requieren tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargar los tiles correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Qwen Chat: https://chat.qwen.ai

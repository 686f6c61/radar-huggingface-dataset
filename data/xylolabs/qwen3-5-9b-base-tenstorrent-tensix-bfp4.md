# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base Qwen3.5-9B-Base de Alibaba Qwen, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva los 9.653.104.368 parametros del original y ofrece pesos empaquetados en formatos de coma flotante por bloques (BFP4 y BFP8) que aprovechan las unidades de matriz de las NPU Tensix mediante las librerias tt-metal y ttnn.

El modelo base Qwen3.5-9B-Base es un transformer multimodal (pipeline image-text-to-text) preentrenado por Qwen, no ajustado por instrucciones, pensado para fine-tuning, aprendizaje en contexto y experimentos de investigacion. La contribucion de Xylolabs es una receta de cuantizacion post-entrenamiento (GPTQ sobre formatos block-floating-point) que reduce el peso empaquetado a 7,965 GB en BFP4 y 11,422 GB en BFP8, frente a los aproximadamente 19 GB en bf16, manteniendo una divergencia KL controlada respecto a la referencia bf16.

La relevancia actual radica en que permite ejecutar un modelo de casi 10.000 millones de parametros en hardware de aceleracion alternativo a GPU, con licencia Apache 2.0 y con scripts de empaquetado y verificacion incluidos en el repositorio. Es una ficha de interes para equipos que evaluan Tenstorrent como plataforma de inferencia y necesitan cuantizaciones validadas para ese backend concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas DeltaNet (hibrida atencion/DeltaNet), segun la model card del autor |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); atencion, MLP y DeltaNet en bfloat4_b/bfloat8_b, resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para tt-metal/ttnn) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B-Base: un transformer multimodal con atencion y capas DeltaNet, con pesos en formato Hugging Face Transformers. La model card del autor indica que la cuantizacion aplica BFP4 a las proyecciones de atencion, MLP y DeltaNet (salvo los parametros a/b de DeltaNet, que quedan en bfloat8_b) y deja el resto en bf16/float32; la variante BFP8 aplica bfloat8_b a atencion, DeltaNet y MLP. El proceso es una cuantizacion post-entrenamiento tipo GPTQ adaptada a block-floating-point, implementada en el repositorio tensix-bfp-gptq.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card de Qwen menciona avances en aprendizaje multimodal, eficiencia arquitectonica y escala de aprendizaje por refuerzo, pero sin cifras concretas. La validacion de la cuantizacion se hizo midiendo la divergencia KL frente a bf16 sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto autoregresiva: el modelo es base (no instruction-tuned) y continua texto; no responde a instrucciones sin fine-tuning.
- Procesamiento multimodal image-text-to-text, segun el pipeline declarado en Hugging Face.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.5, no verificadas de forma independiente en esta cuantizacion.
- Soporte de tool calling / function calling: no confirmado para esta variante base; depende del modelo base y de un ajuste posterior.
- Soporte de agentes y razonamiento multi-paso: no disponible en la variante base sin fine-tuning.
- Capacidades multilingues: no documentadas para esta ficha; la evaluacion KL solo cubre ingles y coreano.
- Capacidad especial: pesos empaquetados para ejecucion en NPU Tensix (Wormhole, Blackhole) mediante ttnn, con scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.

## Casos de uso

- Fine-tuning sobre hardware Tenstorrent: el modelo sirve como punto de partida para LoRA o PEFT en NPU Tensix, aprovechando la plantilla de chat del tokenizer y los tokens de control para reducir el coste de ajuste de embeddings.
- Investigacion en cuantizacion block-floating-point: permite reproducir y comparar BFP4 frente a BFP8 con la metrica KL publicada y los scripts de verificacion incluidos.
- Despliegue de inferencia en Wormhole/Blackhole: equipos que ya operan NPU Tenstorrent pueden ejecutar un modelo de 9,6B con 7,965 GB en BFP4, liberando memoria de DRAM para lotes mayores.
- Evaluacion comparativa de backends: util para medir latencia y throughput de tt-metal frente a GPU en cargas de generacion de texto y multimodal.
- Generacion de texto en ingles y coreano: la validacion KL cubre ambos idiomas, por lo que es adecuado para pruebas de calidad en esos idiomas.
- Prototipado de pipelines image-text-to-text: el pipeline declarado permite experimentar con entrada de imagen y texto en entornos de investigacion, siempre con fine-tuning previo para tareas concretas.
- Benchmarking de compresion: comparar la relacion tamano/calidad de BFP4 y BFP8 frente a Q4_K_M y otras cuantizaciones en el mismo modelo base.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atencion, MLP y DeltaNet | 7,965 | 0,02453 |
| Xylolabs BFP8 | bfloat8_b en atencion, DeltaNet y MLP | 11,422 | 0,00064 |

La KL se midio sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con limite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 7,965 GB en BFP4 y 11,422 GB en BFP8 empaquetados; el calculo en bf16 requiere aproximadamente 19 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- GPU consumer: no es el objetivo del artefacto; los pesos estan empaquetados para Tensix y el ejemplo de carga en Transformers usa dtype bfloat16 con device_map auto, lo que en GPU requeriria unos 19 GB.
- Opciones de despliegue: ttnn/tt-metal en Tensix; Transformers para carga de referencia; vLLM y SGLang son compatibles con el modelo base segun la model card de Qwen, no confirmado para estos pesos empaquetados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 | 9,65B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base | 9,65B | no disponible | bf16 original | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Base-Tenstorrent-Tensix (BFP8) | 9,65B | no disponible | BFP8 para Tensix | Apache 2.0 | Hugging Face (fusionado en este repo) |

No se dispone de datos de rendimiento comparativo con otras cuantizaciones (GGUF Q4_K_M, AWQ, GPTQ estandar) mas alla de la referencia KL mencionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones sin fine-tuning; su uso directo produce continuaciones de texto.
- La cuantizacion BFP4 introduce una KL media de 0,02453 frente a bf16, mayor que la de BFP8 (0,00064); puede degradar tareas sensibles a precision.
- La validacion KL solo cubre ingles y coreano; el comportamiento en castellano u otros idiomas no esta documentado.
- Los pesos estan empaquetados para Tensix; no son directamente utilizables en GPU sin desembalar y reconstruir.
- Riesgo de sesgos y alucinaciones heredado del modelo base Qwen3.5, no evaluado en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y la licencia del modelo base.
- No hay datos publicados de latencia, throughput ni benchmarks de tareas para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
- Qwen Chat: https://chat.qwen.ai

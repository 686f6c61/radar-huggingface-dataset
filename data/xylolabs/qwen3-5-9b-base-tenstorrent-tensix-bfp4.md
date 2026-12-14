# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 es una cuantizacion de los pesos del modelo base Qwen3.5-9B-Base de Alibaba Qwen, realizada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El repositorio no contiene un modelo nuevo, sino una conversion de formatos: los pesos originales en bf16 se reorganizan en bloques de punto flotante de 4 y 8 bits (block floating point, BFP4 y BFP8) y se almacenan como tiles Tensix, el formato nativo de la pila TT-NN de Tenstorrent.

El modelo subyacente es un transformer multimodal de 9.000 millones de parametros con torre de vision, disenado para tareas de imagen-texto a texto, y publicado bajo licencia Apache 2.0. La relevancia de esta ficha radica en que permite desplegar un modelo de esa escala sobre hardware no-GPU (una sola chip Blackhole), con un coste de calidad medido en divergencia KL respecto a bf16 de 0,02453 para BFP4 y 0,00064 para BFP8.

La cuantizacion BFP4 ocupa 9,377 GB empaquetados y la BFP8 12,833 GB. El repo completo pesa 16,7 GB e incluye ambas variantes en carpetas separadas. Es importante senalar que la model card indica explicitamente que la torre de vision aun no se ejecuta en el dispositivo, por lo que en la practica el uso actual es solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision y capas DeltaNet (hibrida atencion/DeltaNet), segun la model card del modelo base |
| Parametros totales | 9B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b para atencion, MLP y DeltaNet salvo a/b; bfloat8_b para DeltaNet a/b; resto bf16/float32) y BFP8 (bfloat8_b en atencion, DeltaNet y MLP; resto bf16/float32) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors en el repo; convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base es un transformer multimodal de 9B parametros. La model card de la cuantizacion menciona capas de atencion, capas MLP y capas DeltaNet, lo que sugiere una arquitectura hibrida que combina atencion clasica con mecanismos de estado lineal tipo DeltaNet. Incluye ademas una torre de vision, aunque esta no se ejecuta en el dispositivo Tenstorrent en la version actual. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion pertenece a la model card upstream de Qwen, que no se ha proporcionado en detalle.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la cuantizacion: Xylolabs aplica block floating point (BFP) con bloques de 4 y 8 bits sobre los pesos, empaquetandolos directamente en el formato de tiles Tensix que consume TT-NN. Esto evita la conversion en tiempo de ejecucion y permite cargar los pesos tal cual en la NPU mediante `tensix-runner`. La calidad se controla con una metrica de divergencia KL sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana), con un limite de 1,5 veces la referencia Q4_K_M. Los pesos empaquetados son identicos a la rejilla sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto autoregresiva a partir de prompts de texto.
- Procesamiento de imagen y texto (pipeline image-text-to-text) en el modelo base; en el dispositivo Tenstorrent la torre de vision aun no esta operativa.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5-9B-Base.
- Capacidades multilingues del modelo base; la evaluacion de la cuantizacion cubre ingles y coreano.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Conversion a bf16 para su uso en Transformers, vLLM o SGLang tras desempaquetar con `tensix_bfp.packed`.
- No se documentan en la informacion disponible capacidades de tool calling, modo thinking ni soporte de agentes para esta variante cuantizada.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp4-packed/` con `tensix-runner` para servir inferencia de texto sobre una chip Blackhole sin GPU, con 19,1 tok/s de decodificacion y 3.265 tok/s de prefill en pp512.
- Investigacion en cuantizacion: comparar el impacto de BFP4 frente a BFP8 midiendo la divergencia KL (0,02453 frente a 0,00064) sobre los mismos pesos y condiciones.
- Prototipado de bajo consumo: usar la variante BFP4, que consume 56,0 W en decodificacion, para entornos con restricciones energeticas donde una GPU no es viable.
- Evaluacion de precision numerica: verificar la equivalencia de 32 tokens greedy entre el dispositivo y Transformers, y la correlacion PCC de al menos 0,99999 en las capas 0, 16 y 31.
- Fine-tuning posterior: desempaquetar a bf16 con `tensix_bfp.packed` y continuar el entrenamiento o ajuste LoRA en el ecosistema Transformers, ya que el modelo base esta pensado para fine-tuning e in-context learning.
- Benchmarking de infraestructura: usar el par BFP4/BFP8 como carga de trabajo reproducible para medir latencia de primer token (156,8 ms y 157,4 ms con prompt de 512 tokens) en placas TT-QuietBox 2.
- Desarrollo de pipelines multimodales en el modelo base: al ser la variante cuantizada una conversion fiel, sirve para validar flujos imagen-texto antes de portarlos al dispositivo, aunque la vision no se ejecute aun en la NPU.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), una chip de placa p300c, batch 1, decodificacion eager sin MTP, relojes de fabrica, media de 3 ejecuciones:

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 3.265 | 3.253 |
| Primer token, prompt de 512 tokens (ms) | 156,8 | 157,4 |
| Decodificacion tg128 (tok/s) | 19,1 | 20,7 |
| Decodificacion a profundidad 4096 (tok/s) | 19,0 | 20,5 |
| Potencia en decodificacion (W) | 56,0 | 62,1 |
| Divergencia KL media a BF16 | 0,02453 | 0,00064 |
| Tamano empaquetado (GB) | 9,377 | 12,833 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta equivalencia funcional: 32 tokens greedy identicos a Transformers sobre los mismos pesos, y PCC de al menos 0,99999 en las capas 0, 16 y 31.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las pruebas se realizaron en una chip Blackhole de una placa p300c (TT-QuietBox 2).
- Memoria: las carpetas empaquetadas ocupan 9,377 GB (BFP4) y 12,833 GB (BFP8); el repo completo 16,7 GB.
- No aplica VRAM de GPU para la ejecucion nativa; para uso en GPU tras desempaquetar a bf16 hay que prever el tamano completo en bf16, no especificado en la informacion.
- Software: `tensix-runner` version `e4361257` o posterior, sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0).
- Despliegue alternativo: desempaquetar a bf16 y usar Transformers, vLLM o SGLang, segun indica la model card del modelo base.
- Throughput medido: 19,1 tok/s (BFP4) y 20,7 tok/s (BFP8) en decodificacion; 3.265 y 3.253 tok/s en prefill pp512.
- No se dispone de datos de latencia o throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base Tensix BFP4 (esta ficha) | 9B | no disponible | BFP4/BFP8 | Apache 2.0 | NPU Tenstorrent |
| Qwen3.5-9B-Base (original) | 9B | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones del mismo base (p. ej. Q4_K_M) | 9B | no disponible | Q4_K_M | Apache 2.0 | GPU/CPU |

La model card cita Q4_K_M como referencia de calidad para el limite de KL, pero no se aportan sus cifras concretas. No se dispone de comparativas con otros modelos de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision no se ejecuta en el dispositivo Tenstorrent; solo hay soporte de prompts de texto en la NPU.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,02453 frente a bf16, muy superior a la de BFP8 (0,00064); para tareas sensibles a la precision conviene BFP8.
- Los pesos solo cargan con `tensix-runner` `e4361257` o posterior; versiones anteriores no son compatibles.
- El formato es especifico de Tensix: no es utilizable directamente en GPU sin desempaquetar a bf16.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto o idioma; esa informacion depende de la model card upstream de Qwen, no incluida en detalle.
- El recuento de parametros de 9B procede de la denominacion del modelo base y no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados por Xylolabs.
- El modelo base esta pensado para fine-tuning e investigacion, no para interaccion directa, segun su propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Version de tensix-runner usada en benchmarks: https://github.com/XylolabsInc/tensix-runner/tree/580d2730a6b212a8a3a657db86a418c176660030
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Qwen Chat: https://chat.qwen.ai

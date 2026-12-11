# Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8

## Resumen
Qwen3.5-4B-Base-Tensix-BFP8 es una version cuantizada del modelo base Qwen3.5-4B-Base de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la funcionalidad del original (generacion de texto e inferencia multimodal image-text-to-text) pero emplea formatos de coma flotante por bloques (block-floating-point) propios del hardware Tensix: bfloat8_b y bfloat4_b, gestionados mediante las librerias tt-metal y ttnn.

El objetivo es permitir el despliegue del modelo en NPUs de Tenstorrent con un coste de memoria reducido y una degradacion de calidad controlada. El repo empaqueta dos variantes (BFP8 y BFP4) en carpetas separadas, con versiones empaquetadas en tiles Tensix para carga directa mediante tensix-runner. La variante BFP8 presenta una divergencia media de KL de 0,00072 respecto a BF16 sobre 8.188 posiciones de texto, mientras que BFP4 asciende a 0,03398.

El modelo base tiene 5.295.564.288 parametros reales (segun safetensors) y esta pensado para fine-tuning, experimentos de in-context learning y evaluacion. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo es preentrenado, no instruido, y su tokenizer mantiene la plantilla de chat del modelo base sin que el modelo haya sido ajustado para seguir instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B-Base; incluye modulos DeltaNet segun la model card) |
| Parametros totales | 5.295.564.288 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b), BFP4 (bfloat4_b); el resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL usa ingles y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp8/ sin empaquetar; bfp4-packed/, bfp8-packed/ en tiles Tensix) |

## Arquitectura y entrenamiento
El modelo deriva del Qwen3.5-4B-Base de Alibaba Qwen, un transformer preentrenado. La model card menciona explicitamente capas de atencion, MLP y DeltaNet, lo que sugiere una arquitectura hibrida con mecanismos de atencion lineal o de estado recurrente junto con atencion estandar. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al tratarse de la variante Base, cabe esperar preentrenamiento puro sin alineamiento instructivo, aunque esto no se confirma de forma explicita.

La innovacion tecnica de esta ficha es la cuantizacion por bloques para Tensix: las matrices de atencion, MLP y DeltaNet se almacenan en bfloat8_b (BFP8) o bfloat4_b (BFP4), con excepcion de las proyecciones a/b de DeltaNet, que en BFP4 se mantienen en bfloat8_b para preservar precision. El resto de tensores permanece en bf16 o float32. El repo incluye scripts pack_tensix.py y verify_grid.py para empaquetar y verificar la equivalencia tensor a tensor, y las carpetas -packed almacenan los mismos valores como tiles Tensix cargables con tensix-runner.

## Capacidades
- Generacion de texto autoregresiva y continuacion de texto (modelo preentrenado, no instruido).
- Inferencia multimodal image-text-to-text segun el pipeline_tag declarado.
- Soporte de cuantizacion BFP8 y BFP4 para ejecucion en NPUs Tensix (Wormhole, Blackhole).
- Compatibilidad con Hugging Face Transformers para carga en bf16 (dtype="bfloat16", device_map="auto").
- Carga directa en hardware Tensix mediante ttnn.as_tensor con layout TILE_LAYOUT y memoria DRAM.
- Capacidad de fine-tuning e in-context learning, segun los casos de uso previstos del modelo base.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.
- Capacidades multilingues: no confirmadas; la evaluacion de KL cubre ingles y coreano.

## Casos de uso
- Fine-tuning sobre dominio especifico: al ser un modelo base de 5.295 millones de parametros con licencia Apache 2.0, se puede ajustar con LoRA o full fine-tuning para tareas de clasificacion, extraccion o generacion especializada, partiendo de los pesos BFP8 o BFP4 segun el presupuesto de memoria.
- Despliegue en NPUs Tenstorrent: la variante bfp8-packed/ permite cargar los pesos como tiles Tensix con tensix-runner en Wormhole o Blackhole, reduciendo el espacio en DRAM frente a BF16 (5,065 GB empaquetado frente a los 24,8 GB del repo completo).
- Experimentos de in-context learning: el modelo base admite ejemplos en el prompt para adaptar el comportamiento sin reentrenamiento, util en prototipado rapido de pipelines de NLP.
- Evaluacion de tecnicas de cuantizacion: la diferencia de KL documentada (0,00072 en BFP8 y 0,03398 en BFP4 frente a BF16) permite comparar el impacto de la precision reducida en tareas downstream.
- Investigacion en arquitecturas hibridas: al incluir modulos DeltaNet junto con atencion y MLP, sirve para estudiar el comportamiento de mecanismos de estado recurrente en modelos de 4-5B.
- Generacion de texto en entornos con memoria limitada: la variante BFP4 (3,283 GB empaquetada) permite ejecutar el modelo en hardware Tensix con menor huella de DRAM, adecuado para prototipos en dispositivos de borde con acelerador Tenstorrent.
- Base para pipelines multimodales: el pipeline image-text-to-text declarado permite experimentar con entradas de imagen y texto, aunque la model card no detalla el componente visual.

## Benchmarks y rendimiento
La model card proporciona unicamente metricas de divergencia KL respecto a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (bfp4/) | 3,283 | 0,03398 |
| BFP4 empaquetado (bfp4-packed/) | 5,476 | 0,03398 |
| BFP8 (bfp8/) | 5,065 | 0,00072 |
| BFP8 empaquetado (bfp8-packed/) | 7,258 | 0,00072 |

La KL se calcula sobre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware
- VRAM/DRAM estimada: BFP4 empaquetado 5,476 GB; BFP8 empaquetado 7,258 GB; las versiones sin empaquetar ocupan 3,283 GB y 5,065 GB respectivamente, pero requieren conversion a tiles Tensix para ejecucion en NPU.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- GPU consumer: no se documenta soporte especifico en GPU; la carga en Transformers en bf16 requeriria aproximadamente 10-11 GB de VRAM solo para pesos, por lo que cabria en GPUs de 16 GB o mas, aunque no se confirma ni se aportan cifras de latencia.
- Opciones de despliegue: Transformers (carga en bf16), ttnn/tt-metal para Tensix, tensix-runner (commit 1cd8d64 o posterior) para las carpetas -packed.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8 | 5.295.564.288 | no disponible | BFP8, BFP4 | Apache 2.0 | Hugging Face, 198 descargas |
| Qwen/Qwen3.5-4B-Base | ~4B (nominal) | no disponible | BF16 original | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que la informacion proporcionada no incluye otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias
- Modelo preentrenado, no instruido: no sigue instrucciones de forma fiable; su tokenizer conserva la plantilla de chat del base, pero el modelo no ha sido ajustado para conversacion.
- Riesgo de alucinacion y continuaciones incoherentes, especialmente en modo de continuacion de texto sin contexto cuidadosamente construido.
- La cuantizacion BFP4 introduce una divergencia de KL de 0,03398 frente a BF16, muy superior a la de BFP8 (0,00072); puede degradar tareas sensibles a la precision numerica.
- Idiomas soportados no documentados; la evaluacion se limita a ingles y coreano.
- Longitud de contexto no disponible en la informacion proporcionada.
- Dependencia de hardware especifico: las carpetas -packed requieren tensix-runner 1cd8d64 o posterior y NPUs Tensix; no son portables a GPU sin conversion.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo NOTICE con los cambios realizados.
- No se documentan sesgos especificos; al heredar el comportamiento del modelo base, pueden persistir sesgos del corpus de preentrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- README upstream: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Qwen Chat: https://chat.qwen.ai
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo

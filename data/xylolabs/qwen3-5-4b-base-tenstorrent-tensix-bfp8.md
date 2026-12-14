# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo base Qwen3.5-4B-Base de Alibaba Qwen, adaptada especificamente para su ejecucion sobre NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs, un tercero independiente del autor original, y emplea formatos de coma flotante por bloques (block floating point, BFP) propios de la pila TT-Metal/TT-NN en lugar de las cuantizaciones habituales tipo GGUF o GPTQ orientadas a GPU.

El modelo resuelve un problema de despliegue concreto: ejecutar un transformer de 4.000 millones de parametros en hardware acelerador no convencional con perdida de calidad medida y acotada. La model card reporta una divergencia KL media frente a BF16 de 0,00072 para el formato BFP8 y de 0,03398 para BFP4, calculada sobre 8.188 posiciones de texto en ingles y coreano. El repositorio incluye unicamente los pesos empaquetados como tiles de Tensix, no un checkpoint estandar listo para Transformers.

La relevancia es doble. Por un lado, demuestra una ruta de cuantizacion especifica para aceleradores Tenstorrent con metricas de fidelidad publicadas. Por otro, el modelo base Qwen3.5-4B-Base es multimodal (pipeline image-text-to-text), aunque la torre de vision aun no se ejecuta en el dispositivo segun el propio autor. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet (hibrida; deducido de los modulos cuantizados citados) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b, con capas DeltaNet a/b en bfloat8_b); resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); safetensors en el repo; conversion a bf16 mediante tensix_bfp.packed |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base es un transformer de 4.000 millones de parametros con modulos de atencion, capas MLP y capas DeltaNet, lo que sugiere una arquitectura hibrida que combina atencion clasica con mecanismos de estado lineal. Los pesos originales estan en formato Hugging Face Transformers y son compatibles con vLLM y SGLang. Se trata de un modelo preentrenado, sin ajuste por instrucciones, orientado a fine-tuning, aprendizaje en contexto e investigacion; los tokens de control de chat (`<|im_start|>` y `<|im_end|>`) si fueron entrenados para facilitar PEFT tipo LoRA con la plantilla oficial.

Esta ficha describe la cuantizacion de Xylolabs, no el entrenamiento original. El proceso aplicado es una cuantizacion post-entrenamiento a coma flotante por bloques: en BFP8 se cuantizan atencion, DeltaNet y MLP a bfloat8_b dejando el resto en bf16/float32; en BFP4 se cuantizan esos mismos bloques a bfloat4_b salvo las matrices a/b de DeltaNet, que se mantienen en bfloat8_b. Los pesos se almacenan directamente como tiles de Tensix para evitar conversion en tiempo de carga. La fidelidad se valida con divergencia KL sobre WikiText-2 y Wikipedia en coreano, con un limite de 1,5 veces la referencia Q4_K_M. No se dispone de datos sobre el volumen de tokens de entrenamiento del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en modo greedy; el autor verifica que 32 tokens generados en dispositivo coinciden con Transformers sobre los mismos pesos.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5-4B-Base.
- Capacidad multimodal declarada en el pipeline (image-text-to-text), si bien la torre de vision no se ejecuta aun en el dispositivo Tenstorrent.
- Soporte de plantilla de chat con tokens de control para PEFT tipo LoRA.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Capacidades multilingues: no disponibles como lista cerrada; la validacion cubre ingles y coreano.
- Tool calling, function calling y comportamiento agentico: no disponibles en la informacion proporcionada (el modelo es base, no ajustado a instrucciones).

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar el modelo en placas TT-QuietBox 2 o equipos Wormhole/Blackhole usando tensix-runner, aprovechando el bajo consumo medido (56,9 W en decodificacion) frente a soluciones GPU.
- Investigacion en cuantizacion BFP: usar los pesos empaquetados como referencia reproducible para estudiar el impacto de bfloat8_b y bfloat4_b en la fidelidad de un transformer hibrido, con metricas KL publicadas.
- Fine-tuning con LoRA sobre el checkpoint desempacado: convertir bfp8-packed a bf16 con tensix_bfp.packed y aplicar PEFT con la plantilla de chat oficial, ya que los tokens de control fueron entrenados para ello.
- Evaluacion comparativa de aceleradores: medir prefill (4.388 tok/s en pp512) y decodificacion (22,1 tok/s en tg128) como linea base para comparar configuraciones de placa, relojes o versiones de TT-NN.
- Generacion de texto por lotes en ingles y coreano: tareas de completado o continuacion de texto donde la fidelidad KL de 0,00072 en BFP8 es suficiente y no se requiere el checkpoint completo en bf16.
- Prototipado de pipelines de inferencia en entornos con restricciones de potencia: escenarios de borde o centros de datos con limite termico donde el consumo de 56,9 W por chip resulta determinante.
- Validacion de portabilidad: comprobar la equivalencia numerica entre la ejecucion en dispositivo y Transformers (PCC de al menos 0,99998 en las capas 0, 16 y 31) antes de migrar cargas de trabajo a Tenstorrent.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificacion eager sin MTP, relojes de fabrica, media de 3 ejecuciones, TT-NN 0.83.0):

| Metrica | BFP8 (bfp8-packed) |
|---|---|
| Prefill pp512 (tok/s) | 4.388 |
| Primer token con prompt de 512 tokens (ms) | 116,7 |
| Decodificacion tg128 (tok/s) | 22,1 |
| Decodificacion a profundidad 4096 (tok/s) | 27,3 |
| Potencia en decodificacion (W) | 56,9 |

Fidelidad frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| Xylolabs BFP4 (bfp4-packed) | 5,476 | 0,03398 |
| Xylolabs BFP8 (bfp8-packed) | 7,258 | 0,00072 |

La KL se calcula sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. No esta pensado para GPU convencional.
- VRAM: no aplica; el modelo se ejecuta en memoria de dispositivo Tensix. El tamano empaquetado es de 7,258 GB (BFP8) y 5,476 GB (BFP4).
- GPU recomendadas: no disponible (no es un artefacto para GPU). Para uso en GPU habria que desempacar a bf16 y usar el modelo base original.
- Cabe en GPU de consumo: no aplica en su formato actual; el checkpoint bf16 desempacado del modelo base de 4B requeriria aproximadamente 8 GB en bf16, aunque ese dato no lo aporta la model card.
- Opciones de despliegue: tensix-runner (version e4361257 o posterior) sobre TT-NN 0.83.0; desempacado a bf16 con tensix_bfp.packed del repositorio tensix-bfp-gptq para usar con Transformers, vLLM o SGLang.
- Latencia y throughput: primer token en 116,7 ms con prompt de 512 tokens; 22,1 tok/s en decodificacion a batch 1; 27,3 tok/s a profundidad 4096; 56,9 W de consumo en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-Base Tensix BFP8 (esta ficha) | 4B | no disponible | Tiles Tensix BFP8/BFP4 | Apache 2.0 | Hugging Face, requiere tensix-runner |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face, compatible con Transformers, vLLM, SGLang |
| Xylolabs Qwen3.5-4B-Base Tensix BFP4 | 4B | no disponible | Tiles Tensix BFP4 | Apache 2.0 | Mismo repositorio (carpeta bfp4-packed) |

No se dispone de informacion sobre otras cuantizaciones del mismo modelo base (GGUF, AWQ, GPTQ) ni de modelos comparables en el ecosistema Tenstorrent con los que contrastar rendimiento.

## Limitaciones y advertencias

- Solo ejecutable en hardware Tenstorrent Tensix; no es un checkpoint listo para GPU ni para Transformers sin desempacar previamente a bf16.
- La torre de vision no funciona en el dispositivo: solo se admiten prompts de texto pese al pipeline image-text-to-text declarado.
- El modelo base es preentrenado, no ajustado a instrucciones; no es adecuado para interaccion directa sin fine-tuning.
- La fidelidad KL se ha medido unicamente sobre texto en ingles y coreano; el comportamiento en otros idiomas no esta validado.
- BFP4 presenta una KL media de 0,03398, dos ordenes de magnitud superior a BFP8; para tareas sensibles a la precision conviene usar BFP8 o bf16.
- El recuento de parametros (4B) procede del nombre del modelo base y no esta verificado en la model card.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores pueden no cargar los tiles empaquetados.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero aplicables al modelo base al no haber pasado por RLHF.
- Licencia Apache 2.0 permite uso comercial; las modificaciones de Xylolabs se detallan en el fichero NOTICE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- README del modelo base (version fijada): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Version de tensix-runner usada en benchmarks: https://github.com/XylolabsInc/tensix-runner/tree/580d2730a6b212a8a3a657db86a418c176660030
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
- Qwen Chat: https://chat.qwen.ai

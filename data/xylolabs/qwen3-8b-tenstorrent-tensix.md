# Xylolabs/Qwen3-8B-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Tenstorrent-Tensix es una version cuantizada del modelo Qwen3-8B de Alibaba Qwen, preparada por Xylolabs para su ejecucion en aceleradores NPU Tensix de Tenstorrent (familia Blackhole). El modelo conserva la arquitectura y capacidades del Qwen3-8B original, pero los pesos se almacenan en formato de bloque flotante (block floating point) especifico de Tensix, con dos variantes: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b) y BFP8 (atencion y MLP en bfloat8_b), ambas con el resto de capas en bf16.

La relevancia de esta ficha radica en que permite desplegar un LLM de 8.000 millones de parametros sobre hardware alternativo a GPU (chips Tenstorrent Blackhole), con un impacto medido en calidad (KL medio de 0,0342 para BFP4 y 0,00100 para BFP8 frente a BF16) y un rendimiento concreto en prefill y decode. El repositorio ocupa 14,5 GB e incluye las dos carpetas empaquetadas en tiles de Tensix, cargables mediante la herramienta tensix-runner.

El modelo base Qwen3-8B soporta modo de razonamiento (thinking) y no-thinking, mas de 100 idiomas, y destaca en codigo, matematicas y uso de herramientas. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B), cuantizado en block floating point para Tensix |
| Parametros totales | ~8.000 millones (modelo base Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | No disponibles en la ficha; el modelo base Qwen3 soporta 100+ idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles de Tensix empaquetados (tensix_pack.json, quant4.json); desempacables a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3-8B de Alibaba. La arquitectura subyacente es un transformer denso de aproximadamente 8.000 millones de parametros, con las innovaciones propias de la familia Qwen3: cambio fluido entre modo thinking y no-thinking dentro del mismo modelo, alineacion de preferencias humana mejorada y soporte de agentes y tool calling. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

La innovacion tecnica de esta ficha reside en la cuantizacion en block floating point (BFP) orientada a los NPU Tensix de Tenstorrent. Los pesos se almacenan como tiles de Tensix, con precision reducida en las capas de atencion y MLP. La calidad se evalua mediante divergencia KL respecto a BF16 sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), obteniendo 0,0342 para BFP4 y 0,00100 para BFP8. En Blackhole, 32 tokens greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 18 y 35 alcanzan un PCC de al menos 0,99998, lo que valida la precision en hardware.

## Capacidades

- Generacion de texto en modo thinking (razonamiento complejo, matematicas, codigo) y no-thinking (dialogo general eficiente), con conmutacion dentro del mismo modelo.
- Razonamiento matematico y generacion de codigo, con mejoras significativas frente a QwQ y Qwen2.5 instruct segun la model card del modelo base.
- Soporte de tool calling / function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso, con integracion de herramientas externas.
- Multilingue: el modelo base soporta mas de 100 idiomas y dialectos.
- Alineacion de preferencias humana para escritura creativa, role-playing y conversaciones multi-turno.
- Ejecucion en NPU Tenstorrent Blackhole mediante tensix-runner, con prefill y decode trazados.
- Desempaquetado a bf16 para su uso en Transformers con tensix_bfp.packed.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: el modelo esta empaquetado en tiles de Tensix y se ejecuta con tensix-runner, lo que permite servir un LLM de 8B en NPU sin GPU. Es adecuado por el formato nativo y las metricas de rendimiento publicadas (prefill pp512 de 4.727 tok/s, decode tg128 de 30,9 tok/s en BFP4).
- Inferencia en entornos con restricciones de potencia: en Blackhole el decode en BFP4 consume 59,5 W, lo que lo hace apto para despliegues edge o de bajo consumo energetico donde una GPU dedicada no es viable.
- Razonamiento matematico y codigo en modo thinking: el modelo base Qwen3-8B destaca en matematicas y generacion de codigo en modo thinking, por lo que puede usarse para asistencia de programacion y resolucion de problemas logicos.
- Agentes con tool calling: el modelo base soporta llamadas a funciones y razonamiento multi-paso, lo que permite construir agentes que integren APIs externas en pipelines de automatizacion.
- Atencion al cliente multilingue: el modelo base soporta mas de 100 idiomas, por lo que puede gestionar conversaciones multi-turno en distintos idiomas en modo no-thinking para respuestas rapidas.
- Evaluacion de calidad de cuantizacion: el repositorio incluye metricas de KL frente a BF16 y comparativas en BENCHMARKS.md, lo que permite a investigadores medir el impacto de BFP4/BFP8 en tareas reales antes de adoptar la cuantizacion en produccion.
- Desempacado y uso en Transformers: mediante tensix_bfp.packed se puede convertir la carpeta empaquetada a un checkpoint bf16 para ejecutarlo con Transformers, util para validacion cruzada o para pipelines que no usan tensix-runner.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decode sin MTP, trazado, relojes de stock, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0):

| Metrica | Xylolabs BFP4 (bfp4-packed) |
|---|---|
| Prefill pp512 (tok/s) | 4.727 |
| Primer token con prompt de 512 tokens (ms) | 108,3 |
| Decode tg128 (tok/s) | 30,9 |
| Decode a profundidad 4096 (tok/s) | 28,7 |
| Potencia en decode (W) | 59,5 |

Calidad de cuantizacion (KL medio frente a BF16 sobre 16.240 posiciones de ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (bfp4-packed) | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 7,164 | 0,0342 |
| Xylolabs BFP8 (bfp8-packed) | Atencion y MLP bfloat8_b; resto bf16 | 9,881 | 0,00100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (probado en TT-QuietBox 2 con un chip p300c).
- Tamano de pesos empaquetados: 7,164 GB para BFP4 y 9,881 GB para BFP8; el repositorio completo ocupa 14,5 GB.
- VRAM estimada para inferencia en GPU: no disponible (el modelo esta empaquetado para Tensix; para GPU habria que desempacar a bf16 y ejecutar el modelo base Qwen3-8B, cuyos requisitos no se detallan en la informacion proporcionada).
- GPU recomendadas: no aplica; el modelo esta orientado a NPU Tensix. Para el modelo base Qwen3-8B en GPU no hay datos en la informacion disponible.
- Cabe en consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para ejecucion nativa en Blackhole; tensix-bfp-gptq (modulo tensix_bfp.packed) para desempacar a bf16 y usar con Transformers.
- Latencia y throughput: en Blackhole con BFP4, prefill pp512 de 4.727 tok/s, primer token en 108,3 ms con prompt de 512 tokens, decode tg128 de 30,9 tok/s y decode a profundidad 4096 de 28,7 tok/s, con 59,5 W en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-8B-Tenstorrent-Tensix (BFP4/BFP8) | ~8B | No disponible | Apache 2.0 | NPU Tenstorrent Blackhole | Cuantizacion BFP para Tensix; KL 0,0342 (BFP4) y 0,00100 (BFP8) |
| Qwen/Qwen3-8B (base) | ~8B | No disponible en la informacion | Apache 2.0 | GPU/CPU generica | Modelo original en bf16; referencia de calidad |
| Otras cuantizaciones de Qwen3-8B (GGUF, AWQ, GPTQ) | ~8B | No disponible | Apache 2.0 (segun base) | GPU/CPU | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks estandar para comparar directamente con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta empaquetado en formato de tiles de Tensix y no se carga directamente en frameworks estandar; requiere tensix-runner o el desempacado previo a bf16 con tensix-bfp-gptq.
- La cuantizacion BFP4 introduce una divergencia de KL de 0,0342 frente a BF16, mayor que la de BFP8 (0,00100); en tareas sensibles a precision conviene evaluar BFP8 o el modelo base.
- Los pesos empaquetados almacenan -0.0 como +0.0, segun la model card; es una diferencia menor pero a tener en cuenta en validaciones exactas.
- No se dispone de datos sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto especificas de esta version cuantizada en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio, que lista los cambios respecto al modelo base.
- El rendimiento publicado corresponde a un unico chip Blackhole con batch 1 y decode sin MTP; no se garantizan esas cifras en otras configuraciones de hardware.
- El modelo base Qwen3-8B tiene modo thinking y no-thinking; el uso de etiquetas think en prompts debe gestionarse segun la documentacion del modelo base, no incluida en detalle en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- README del modelo base (version referenciada): https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper referenciado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388

# Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada especificamente para su ejecucion en NPUs Tenstorrent Tensix (arquitectura Blackhole y Wormhole). El trabajo lo firma Xylolabs, que publica los pesos empaquetados en formato de tiles Tensix (TT-NN) junto con las herramientas necesarias para cargarlos y ejecutarlos. El modelo base es un transformer causal de 4 mil millones de parametros con modo de razonamiento extendido y ventana de contexto de 256K tokens.

El problema que resuelve esta publicacion es la falta de pesos optimizados para el ecosistema Tenstorrent: los checkpoints estandar de Transformers no se pueden cargar directamente en estas NPUs sin una conversion previa a tiles y una cuantizacion compatible con el formato block-floating-point (BFP) que soporta el hardware. Xylolabs ofrece dos variantes, BFP4 y BFP8, con pesos empaquetados listos para `tensix-runner`, ademas de la posibilidad de desempaquetar a bf16 para su uso en Transformers.

La relevancia actual radica en que permite desplegar un modelo de razonamiento de 4B en hardware de inferencia de bajo consumo (54,2 W en decodificacion segun la model card) manteniendo una calidad cercana al modelo original: la divergencia KL media frente a bf16 es de 0,04599 para BFP4 y 0,00087 para BFP8. Es, por tanto, una opcion practica para entornos con NPUs Tenstorrent donde no se dispone de GPU NVIDIA o AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), modelo base Qwen3-4B-Thinking-2507 |
| Parametros totales | 4B (modelo base; recuento no verificado en esta ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16); block-floating-point empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetables a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Thinking-2507, un transformer causal decoder-only de 4B parametros entrenado por Alibaba Qwen en dos fases (pretraining y post-training) con un enfasis claro en el razonamiento extendido. La version 2507 incrementa la longitud de las cadenas de pensamiento respecto a iteraciones anteriores y mejora las capacidades de instruccion, uso de herramientas y comprension de contexto largo hasta 256K tokens. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento ni de la composicion del dataset.

La contribucion de Xylolabs no altera la arquitectura: aplica cuantizacion block-floating-point sobre las capas de atencion y MLP, manteniendo el resto en bf16, y empaqueta los pesos en el formato de tiles que espera TT-NN. La model card reporta que en dispositivo 32 tokens greedy coinciden con Transformers sobre los mismos pesos y que las capas 0, 18 y 35 alcanzan una PCC de al menos 0,99994, lo que valida la fidelidad numerica de la conversion. Los pesos empaquetados son identicos a la rejilla desempaquetada salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking extendido, orientado a tareas de alta complejidad.
- Razonamiento logico, matematicas, ciencia y codigo, con mejoras declaradas por el autor del modelo base en estos dominios.
- Comprension de contexto largo de hasta 256K tokens.
- Seguimiento de instrucciones y alineacion con preferencias humanas mejorados respecto a versiones previas de Qwen3-4B.
- Uso de herramientas y function calling segun la model card del modelo base.
- Capacidades multilingues: la model card del modelo base las declara, aunque en esta ficha no se detalla la lista de idiomas; la evaluacion de cuantizacion cubre ingles y coreano.
- Ejecucion en NPUs Tenstorrent Tensix mediante `tensix-runner`, con prefill y decodificacion trazadas.

## Casos de uso

- Razonamiento matematico y cientifico en entornos con NPU Tenstorrent: el modelo puede resolver problemas de varios pasos con cadenas de pensamiento largas, y la variante BFP4 reduce el peso en memoria a 3,612 GB empaquetados, lo que facilita su despliegue en un solo chip Blackhole.
- Generacion de codigo asistida: el modelo base declara mejoras en tareas de programacion; con `tensix-runner` se puede integrar en un flujo local de autocompletado o revision de codigo sin depender de GPU NVIDIA.
- Analisis de documentos largos: la ventana de 256K tokens permite procesar informes, expedientes o bases de codigo extensas en una sola pasada, util para resumen y extraccion de entidades.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto amplio y seguimiento de instrucciones mejorado, desplegables en hardware de bajo consumo (54,2 W en decodificacion con BFP4).
- Investigacion en eficiencia de inferencia: la publicacion incluye metricas de KL, throughput y potencia que permiten comparar BFP4 frente a BFP8 y estudiar el impacto de la cuantizacion block-floating-point en modelos de razonamiento.
- Prototipado en placas TT-QuietBox 2: con 7.288 tok/s de prefill (pp512) y 40,2 tok/s de decodificacion (tg128) en BFP4, es adecuado para demos interactivas y validacion de pipelines en hardware Tenstorrent.
- Evaluacion de agentes con tool calling: el modelo base soporta uso de herramientas, y la variante cuantizada permite probar agentes multi-paso en NPUs sin infraestructura GPU.

## Benchmarks y rendimiento

Rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con `tensix-runner` 580d273 sobre TT-NN 0.83.0):

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 7.288 | 7.190 |
| Primer token con prompt de 512 tokens (ms) | 70,3 | 71,2 |
| Decodificacion tg128 (tok/s) | 40,2 | 38,3 |
| Decodificacion a profundidad 4096 (tok/s) | 37,1 | 35,6 |
| Potencia en decodificacion (W) | 54,2 | 56,9 |
| Tamano empaquetado (GB) | 3,612 | 5,428 |
| KL media frente a bf16 | 0,04599 | 0,00087 |

La KL se calcula sobre 16.256 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. No se han publicado en la informacion disponible resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole; la model card menciona TT-QuietBox 2 con placa p300c). No esta pensado para GPU convencionales en su formato empaquetado.
- Memoria: 3,612 GB empaquetados en BFP4 y 5,428 GB en BFP8; el modelo base en bf16 ocupa aproximadamente el doble del tamano de parametros, aunque el dato exacto no se proporciona.
- Despliegue: `tensix-runner` (version e4361257 o posterior) para ejecucion directa; `tensix_bfp.packed` de `tensix-bfp-gptq` para desempaquetar a bf16 y usar con Transformers.
- Latencia y throughput: primer token en 70,3 ms (BFP4) con prompt de 512 tokens; 40,2 tok/s de decodificacion a batch 1; 37,1 tok/s a profundidad 4096.
- Consumo: 54,2 W (BFP4) y 56,9 W (BFP8) en decodificacion.
- No se dispone de datos de VRAM para GPU ni de compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada; el formato empaquetado es especifico de Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4 | 4B | 256K | BFP4 / BFP8 | apache-2.0 | NPU Tenstorrent Tensix |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | 256K | bf16 | apache-2.0 | GPU / CPU |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 4B | 256K | 4-8 bits | apache-2.0 | GPU / CPU |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo checkpoint, ya que no se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada. La diferencia clave de esta publicacion es el formato Tensix y las metricas de KL y potencia en Blackhole, que no son directamente comparables con cuantizaciones para GPU.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04599 frente a bf16, notablemente superior a la de BFP8 (0,00087); para tareas sensibles a la precision conviene usar BFP8 o desempaquetar a bf16.
- El formato empaquetado solo se carga con `tensix-runner` (version e4361257 o posterior); no es directamente compatible con Transformers, vLLM ni llama.cpp sin desempaquetar.
- Los pesos empaquetados no conservan el signo del cero (-0.0 se carga como +0.0), una diferencia menor pero documentada.
- El modelo base tiene un modo thinking con cadenas de razonamiento largas, lo que incrementa la latencia y el consumo de tokens en produccion; el autor recomienda su uso en tareas de alta complejidad.
- No se detalla la lista de idiomas soportados en la informacion disponible; la evaluacion de cuantizacion solo cubre ingles y coreano.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y el archivo NOTICE con los cambios realizados.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- README del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/768f209d9ea81521153ed38c47d515654e938aea/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai/

# Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4

## Resumen
Qwen3-4B-Instruct-2507-Tensix-BFP4 es una distribucion cuantizada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, preparada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin contar embeddings) con 36 capas y atencion GQA (32 cabezas de query, 8 de clave-valor), disenado para generacion de texto en modo no-thinking. La version de Xylolabs aplica cuantizacion en bloque de punto flotante (block floating point, BFP) sobre las capas de atencion y MLP, manteniendo el resto en bf16 y almacenando los pesos como tiles nativos de Tensix.

El interes de esta ficha no esta en el modelo base, cuyas capacidades son bien conocidas, sino en el pipeline de despliegue: demuestra como llevar un LLM de 4B a hardware NPU de Tenstorrent con perdida de calidad medible y controlada (KL medio de 0,04267 frente a bf16 en la variante BFP4). El repositorio incluye dos carpetas empaquetadas, BFP4 (3,612 GB) y BFP8 (5,428 GB), y depende de la herramienta tensix-runner para cargar y ejecutar los pesos.

Es relevante ahora porque el ecosistema de inferencia en silicio especializado (mas alla de GPU de NVIDIA y AMD) empieza a tener artefactos listos para produccion, con metricas de rendimiento publicadas sobre un chip Blackhole real. Para equipos que evaluan alternativas de coste energetico o despliegue en el borde, este modelo ofrece un punto de referencia concreto y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con atencion GQA |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base declara cobertura multilingue amplia, sin listado cerrado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desembalable a bf16 para Transformers |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del Qwen3-4B-Instruct-2507: 36 capas, atencion con 32 cabezas de query y 8 de clave-valor (GQA), y un contexto nativo de 262.144 tokens. El modelo base fue entrenado en dos fases, preentrenamiento y postentrenamiento, e incorpora mejoras declaradas por Qwen en seguimiento de instrucciones, razonamiento logico, matematicas, ciencia, codigo y uso de herramientas, ademas de una mayor cobertura de conocimiento en idiomas de cola larga. Esta variante es exclusivamente no-thinking: no emite etiquetas think ni modo de razonamiento extendido.

La innovacion tecnica de esta distribucion es la cuantizacion en bloque de punto flotante (block floating point) aplicada sobre los tensores de atencion y MLP, con el resto de pesos en bf16. Los pesos se almacenan como bytes de tile TT-NN, lo que evita el reempaquetado en tiempo de carga. La model card reporta la fidelidad de la cuantizacion mediante divergencia KL sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat: 0,04267 para BFP4 y 0,00092 para BFP8. No se detalla en la informacion disponible el proceso de calibracion (numero de muestras, metodo GPTQ concreto) mas alla de la referencia al repositorio tensix-bfp-gptq.

## Capacidades
- Generacion de texto en modo no-thinking, sin razonamiento extendido ni etiquetas think.
- Seguimiento de instrucciones, comprension lectora y generacion de texto abierto.
- Razonamiento logico, matematicas y ciencia segun las mejoras declaradas del modelo base.
- Generacion de codigo y uso de herramientas (tool calling) heredados del Qwen3-4B-Instruct-2507.
- Comprension de contexto largo hasta 262.144 tokens nativos.
- Cobertura multilingue amplia, con mejora declarada en conocimiento de cola larga; el listado exacto de idiomas no esta disponible.
- Capacidades de agente y razonamiento multi-paso, segun las capacidades del modelo base.
- No incluye vision, audio ni modo thinking.

## Casos de uso
- Despliegue en NPU de Tenstorrent: ejecutar el modelo sobre un chip Blackhole con tensix-runner permite servir generacion de texto sin GPU de NVIDIA, con un consumo medido de 60,6 W en decodificacion, lo que resulta adecuado para entornos con restricciones energeticas o de espacio.
- Atencion al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta sin truncar, usando la variante BFP8 para preservar calidad.
- Generacion de codigo en pipelines internos: el soporte de tool calling del modelo base permite integrarlo en flujos de CI/CD o asistentes de repositorio, con la variante BFP4 si prima el rendimiento sobre la fidelidad.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre contratos, informes o expedientes que superan los 100.000 tokens, aprovechando el contexto nativo sin tecnicas de troceado.
- Evaluacion comparativa de cuantizacion: usar las dos carpetas (BFP4 y BFP8) para medir el impacto de la precision en tareas concretas antes de fijar una configuracion de produccion, apoyandose en las metricas KL publicadas.
- Prototipado en el borde: el tamano empaquetado de 3,612 GB en BFP4 facilita pruebas en dispositivos con memoria limitada dentro del ecosistema Tensix.
- Traduccion y generacion multilingue: el modelo base declara mejoras en idiomas de cola larga; util para borradores y localizacion en idiomas distintos del ingles, con validacion humana posterior.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Si incluye metricas de fidelidad de cuantizacion y de rendimiento en hardware.

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Tamano empaquetado (GB) | 3,612 | 5,428 |
| KL medio a bf16 (16.272 posiciones, ingles y coreano) | 0,04267 | 0,00092 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificacion trazada sin MTP, relojes de fabrica, media de 3 ejecuciones):

| Metrica | BFP8 |
|---|---:|
| Prefill pp512 (tok/s) | 7.209 |
| Primer token con prompt de 512 tokens (ms) | 71,0 |
| Decodificacion tg128 (tok/s) | 39,2 |
| Decodificacion a profundidad 4096 (tok/s) | 35,3 |
| Potencia en decodificacion (W) | 60,6 |

La model card indica que, en dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos y que las capas 0, 18 y 35 alcanzan un PCC de al menos 0,99997. No se publican datos de rendimiento para BFP4 ni resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: NPU de Tenstorrent con arquitectura Tensix, en concreto un chip Blackhole de una placa p300c (TT-QuietBox 2) segun las mediciones publicadas.
- VRAM estimada: no aplica en el sentido de GPU; el modelo se ejecuta desde memoria del dispositivo Tensix. El tamano empaquetado es de 3,612 GB (BFP4) y 5,428 GB (BFP8).
- GPU recomendadas: no disponible; esta distribucion no esta pensada para GPU. Para ejecucion en GPU habria que desembalar a bf16 y usar el modelo base.
- Cabe en GPU de consumo: no aplica a esta variante; el modelo base de 4B en bf16 ocupa aproximadamente 8 GB, pero esa estimacion no se deriva de los pesos empaquetados de este repositorio.
- Opciones de despliegue: tensix-runner (version e4361257 o posterior) para carga directa; desembalado a bf16 con `tensix_bfp.packed` del repositorio tensix-bfp-gptq para su uso con Transformers u otros runners.
- Latencia y throughput: prefill de 7.209 tok/s para pp512, primer token en 71,0 ms con prompt de 512 tokens, decodificacion de 39,2 tok/s (tg128) y 35,3 tok/s a profundidad 4096, con 60,6 W, en la configuracion BFP8 descrita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Tensix-BFP4 (esta ficha) | 4,0B | 262.144 | BFP4/BFP8 en atencion y MLP | Apache 2.0 | NPU Tensix (Blackhole) |
| Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | bf16 | Apache 2.0 | GPU/CPU genericos |
| Qwen3-4B-Instruct-2507-Tensix-BFP8 | 4,0B | 262.144 | BFP8 en atencion y MLP | Apache 2.0 | NPU Tensix (Blackhole) |

No se dispone en la informacion proporcionada de comparaciones con otras distribuciones cuantizadas de terceros (GPTQ, AWQ, GGUF) del mismo modelo base, ni con modelos de otros fabricantes de tamano equivalente. Los datos de rendimiento publicados solo cubren la variante BFP8 en Blackhole.

## Limitaciones y advertencias
- Solo funciona en hardware Tensix de Tenstorrent; no es un checkpoint cargable directamente con transformers sin desembalarlo a bf16.
- La variante BFP4 introduce una divergencia medible frente a bf16 (KL medio 0,04267), sustancialmente mayor que BFP8 (0,00092); para tareas sensibles a la fidelidad conviene validar con BFP8 o bf16.
- No soporta modo thinking ni razonamiento extendido; es exclusivamente instruct no-thinking.
- El listado exacto de idiomas soportados no esta disponible; la cobertura multilingue se hereda del modelo base y debe validarse por idioma.
- Riesgo de alucinacion inherente a un modelo de 4B: menor fiabilidad en conocimiento factual de cola larga que modelos de mayor tamano.
- Sesgos conocidos del modelo base no documentados en la informacion disponible; se recomienda evaluacion propia antes de produccion.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero NOTICE segun indica el autor.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no cargan los pesos empaquetados.
- Las metricas de rendimiento publicadas corresponden a una unica configuracion (un chip Blackhole, batch 1, sin MTP) y no deben extrapolarse a otras topologias.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- README del modelo base (version fijada): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai

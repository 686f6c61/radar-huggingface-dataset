# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix es una cuantizacion del modelo Qwen3-1.7B de Alibaba Qwen, adaptada por Xylolabs para su ejecucion eficiente sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal y la libreria ttnn. El repositorio empaqueta los pesos en formatos de bloque de coma flotante (block floating point, BFP) propios del hardware, concretamente bfloat4_b y bfloat8_b, que son los tipos nativos de Tenstorrent para operaciones matriciales en el chip.

El modelo base Qwen3-1.7B es un transformer decoder-only de 1.700 millones de parametros con modo de razonamiento explicito (bloques de pensamiento antes de la respuesta) y una ventana de contexto amplia. Esta version no modifica la arquitectura ni el entrenamiento: solo cambia la representacion numerica de los pesos para que puedan residir y computarse en la memoria y las unidades de matriz de Tensix.

La relevancia de esta ficha radica en que es un ejemplo practico de despliegue de un LLM pequeno sobre hardware no-GPU (Tenstorrent), con metricas de divergencia KL frente al modelo BF16 original publicadas por el autor, lo que permite evaluar el coste de la cuantizacion BFP4 y BFP8 de forma objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP gate/up, bfloat8_b en atencion y MLP down, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible (la model card menciona evaluacion en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json e indice de shards) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-1.7B original: un transformer decoder-only con atencion multi-cabeza, capas MLP con proyecciones gate/up/down y un cabezal de lenguaje. El modelo base fue entrenado por el equipo Qwen e incluye un modo de razonamiento que genera un bloque de pensamiento antes de la respuesta final, comportamiento que se conserva en esta version cuantizada.

El trabajo de Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo GPTQ adaptada a los formatos de bloque BFP de Tenstorrent. En la carpeta `bfp4/` las proyecciones MLP gate y up se almacenan en bfloat4_b, mientras que la atencion y la proyeccion MLP down usan bfloat8_b, dejando el resto en bf16. En `bfp8/` la atencion y el MLP completo usan bfloat8_b. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices en el formato nativo del chip y verificar la ida y vuelta de valores.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat (`apply_chat_template`).
- Razonamiento explicito: el modelo escribe un bloque de pensamiento antes de responder, igual que el base Qwen3-1.7B.
- Capacidades multilingues heredadas del modelo base (la model card cita evaluacion en ingles y coreano).
- Inferencia sobre hardware Tenstorrent Tensix mediante ttnn, ademas de ejecucion estandar en PyTorch/Transformers.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio para esta version concreta.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta pensado para ejecutarse en chips Tensix usando los formatos BFP nativos, lo que permite integrar un LLM de 1.7B en entornos donde no hay GPU disponible.
- Prototipado de inferencia cuantizada: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar el empaquetado de matrices y comprobar la fidelidad numerica antes de pasar a produccion.
- Evaluacion de cuantizacion BFP4 vs BFP8: las metricas de divergencia KL publicadas (0.04263 para BFP4 y 0.0016 para BFP8) permiten elegir el compromiso tamano/calidad adecuado para cada caso.
- Generacion de texto en ingles y coreano: la evaluacion KL se realizo sobre WikiText-2 y Wikipedia en coreano, lo que respalda su uso en esos idiomas.
- Razonamiento ligero en el borde: con 1.7B parametros y pesos empaquetados de 1.768 GB (BFP4) o 2.120 GB (BFP8), encaja en entornos con memoria limitada.
- Experimentacion academica con hardware no-GPU: sirve como referencia para estudiar el impacto de formatos de bloque en la calidad de un LLM pequeno.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| Xylolabs BFP4 | 1.768 | 0.04263 |
| Xylolabs BFP8 | 2.120 | 0.0016 |

La KL de BFP4 se calculo sobre 16.240 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano). No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version cuantizada.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo esta pensado para memoria DRAM del acelerador Tensix. Los pesos empaquetados ocupan 1.768 GB (BFP4) y 2.120 GB (BFP8).
- Hardware objetivo: aceleradores Tenstorrent Tensix con soporte de tt-metal y ttnn (tipos `bfloat4_b` y `bfloat8_b`).
- Ejecucion alternativa: el ejemplo de la model card usa `transformers` con `dtype="bfloat16"` y `device_map="auto"`, por lo que puede cargarse en GPU convencional si se dispone de memoria suficiente para el modelo en bf16.
- Opciones de despliegue: ttnn sobre Tensix (ruta principal) y Transformers/PyTorch (ruta de referencia). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix | 1.7B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | bf16 | Apache 2.0 | GPU / CPU |
| Otras cuantizaciones de Qwen3-1.7B (GGUF, AWQ, GPTQ) | 1.7B | no disponible | int4 / int8 / etc. | Apache 2.0 | GPU / CPU |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo modelo; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0.04263 frente a BF16, sensiblemente mayor que la de BFP8 (0.0016); para tareas sensibles a la precision conviene usar BFP8.
- La evaluacion de la cuantizacion solo cubre texto en ingles y coreano; el comportamiento en castellano no esta validado en la informacion disponible.
- El modelo base Qwen3-1.7B puede alucinar y arrastra los sesgos de sus datos de entrenamiento; esta version no los corrige.
- El uso esta condicionado a la licencia Apache 2.0 del modelo base; los cambios de Xylolabs se documentan en `NOTICE`.
- La ruta de ejecucion principal requiere hardware Tenstorrent y el stack tt-metal/ttnn; fuera de ese entorno se depende de la ruta de referencia en Transformers.
- No se documentan capacidades de tool calling ni de agentes para esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Benchmarks del repositorio: BENCHMARKS.md (en el propio repositorio de Hugging Face)

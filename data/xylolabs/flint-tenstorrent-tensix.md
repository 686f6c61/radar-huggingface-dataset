# Xylolabs/flint-Tenstorrent-Tensix

## Resumen

flint-Tenstorrent-Tensix es una cuantizacion del modelo base RecursiveSI/flint, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El repositorio contiene pesos en formato block-floating-point de 4 bits (bfloat4_b) para las capas de atencion, MLP y expertos (routed y shared), mientras que el resto de tensores permanece en bf16. El objetivo es permitir la inferencia del modelo flint sobre hardware de Tenstorrent mediante el stack tt-metal/ttnn, evitando la dependencia de GPUs de NVIDIA o AMD.

La cuantizacion se ha realizado con la herramienta tensix-bfp-gptq, publicada por el mismo autor en GitHub bajo licencia Apache 2.0. El checkpoint empaquetado ocupa 23,299 GB, frente a los 79,6 GB del repositorio completo, y presenta una divergencia media de KL de 0,374 respecto al modelo en BF16 sobre 16.320 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en formato plano como con la plantilla de chat. El limite de aceptacion declarado es 1,5 veces el KL de la referencia Q4_K_M.

El modelo base RecursiveSI/flint es un modelo de generacion de texto; la model card de esta cuantizacion no detalla su arquitectura interna, numero de parametros ni longitud de contexto, por lo que esos datos figuran como no disponibles en esta ficha. La relevancia actual del checkpoint radica en que demuestra un flujo de cuantizacion BFP4 funcional y verificable (incluye scripts de empaquetado y verificacion round-trip) para el ecosistema Tenstorrent, que hasta ahora contaba con menos tooling de cuantizacion que el ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RecursiveSI/flint; presumiblemente transformer con mezcla de expertos, por la mencion a expertos routed y shared) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion, MLP y expertos routed/shared; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado block-floating-point para Tensix; indice `model.safetensors.index.json` y metadatos en `quant4.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base RecursiveSI/flint en la documentacion proporcionada. La model card de la cuantizacion menciona explicitamente capas de atencion, capas MLP y expertos routed y shared, lo que indica que el modelo base emplea una arquitectura de mezcla de expertos (MoE). Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de este checkpoint es el proceso de cuantizacion a block-floating-point de 4 bits (bfloat4_b), un formato nativo de las NPU Tensix de Tenstorrent que representa bloques de valores con un exponente compartido y mantisas de 4 bits. La herramienta tensix-bfp-gptq aplica GPTQ para seleccionar los pesos cuantizados y genera un fichero `quant4.json` que describe el formato por capa, lo que permite al runtime ttnn asignar el dtype correcto (`ttnn.bfloat4_b` o `ttnn.bfloat8_b`) a cada tensor. El repositorio incluye `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices y verificar la ida y vuelta (round-trip) de los valores empaquetados contra los originales en torch, con opcion `--device` para validar sobre la NPU.

## Capacidades

- Generacion de texto autoregresiva en formato chat, con soporte de plantilla de chat mediante `apply_chat_template`.
- Inferencia sobre NPU Tensix (Wormhole, Blackhole) a traves de ttnn y tt-metal, con conversion directa de tensores a `ttnn.bfloat4_b` en `TILE_LAYOUT`.
- Compatibilidad con Transformers 5.22.2 o superior para ejecucion en CPU/GPU como referencia en bf16.
- Capacidades multilingues: la evaluacion KL incluye texto en ingles y coreano, lo que sugiere cobertura al menos de esos idiomas, aunque no se detalla la lista completa.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Despliegue en hardware Tenstorrent: el checkpoint esta pensado para ejecutarse en NPU Wormhole o Blackhole mediante ttnn, lo que permite servir generacion de texto sin GPUs de NVIDIA o AMD en entornos con aceleradores Tenstorrent.
- Evaluacion de cuantizacion BFP4: investigadores pueden usar el checkpoint y los scripts de verificacion para medir el impacto de bfloat4_b en la calidad del modelo frente a bf16, con la metrica KL ya calculada como referencia.
- Prototipado de pipelines de inferencia en tt-metal: el codigo de ejemplo de empaquetado de una matriz (`mlp.down_proj`) sirve como base para integrar el modelo en aplicaciones que usen la API de ttnn.
- Generacion de texto en ingles y coreano: la evaluacion KL sobre WikiText-2 y Wikipedia en coreano indica que el modelo es adecuado para tareas de generacion en esos idiomas, aunque la calidad final depende del modelo base.
- Investigacion sobre formatos block-floating-point: el repositorio documenta el mapeo entre formatos (`bfp4`, `bfp8`) y dtypes de ttnn, util para estudiar el compromiso entre tamano y fidelidad numerica.
- Referencia para comparativas de cuantizacion: al incluir el limite de KL respecto a Q4_K_M, sirve como punto de comparacion en estudios de cuantizacion de 4 bits sobre hardware no CUDA.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4) | 23,299 GB |
| KL medio a BF16 | 0,374 |
| Posiciones evaluadas | 16.320 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia en coreano, plano y con plantilla de chat |
| Limite de aceptacion | 1,5 veces el KL de la referencia Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparativa completa con otros formatos y rivales.

## Requisitos de hardware

- VRAM/NPU: el checkpoint empaquetado ocupa 23,299 GB, por lo que requiere al menos esa cantidad de memoria en la NPU Tensix para cargar los pesos en DRAM.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole, con el stack tt-metal/ttnn y tt-forge.
- GPU consumer: no se documenta soporte para GPU consumer; la ejecucion de referencia en Transformers usa `dtype="bfloat16"` y `device_map="auto"`, lo que en GPU requeriria memoria suficiente para los pesos en bf16 (el repositorio completo ocupa 79,6 GB).
- Opciones de despliegue: ttnn (nativo Tensix), Transformers 5.22.2 o superior para la ruta de referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| flint-Tenstorrent-Tensix | no disponible | no disponible | BFP4 (bfloat4_b) + bf16 | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| RecursiveSI/flint (base) | no disponible | no disponible | bf16 | Apache 2.0 | GPU/CPU generico |
| Referencia Q4_K_M citada | no disponible | no disponible | Q4_K_M (GGUF) | no disponible | CPU/GPU generico |

No se dispone de datos de parametros, contexto ni rendimiento de tareas para establecer una comparativa cuantitativa con alternativas de la misma categoria. La unica comparacion documentada es la divergencia KL frente a BF16 y frente a la referencia Q4_K_M.

## Limitaciones y advertencias

- La informacion sobre el modelo base (parametros, contexto, idiomas, datos de entrenamiento) no esta disponible en la documentacion proporcionada, lo que dificulta evaluar su idoneidad para produccion.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,374 respecto a BF16; aunque se situa por debajo del limite de 1,5 veces la referencia Q4_K_M, puede degradar tareas sensibles a la precision numerica.
- La evaluacion KL se limita a 16.320 posiciones de ingles y coreano; no hay evidencia de calidad en otros idiomas ni en tareas de razonamiento o codigo.
- No se documentan sesgos conocidos, pero al no disponerse de informacion sobre el dataset de entrenamiento del modelo base, no es posible descartar sesgos heredados.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- El checkpoint esta optimizado para NPU Tensix; fuera de ese hardware la ruta practica es cargar los pesos en bf16 con Transformers, lo que incrementa mucho los requisitos de memoria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por los cambios introducidos respecto al modelo base.
- El nombre del repositorio cambio el 2026-11-27 (antes flint-Tenstorrent-Tensix-BFP4) y los ficheros se movieron a `bfp4/`; scripts o rutas antiguas pueden fallar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/LICENSE

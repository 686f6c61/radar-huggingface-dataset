# OctoNodeAI/Agent-Venus-125BA6B-NVFP4-DFlash2-FLARE

## Resumen

Agent-Venus-125BA6B-NVFP4-DFlash2-FLARE es una distribución cuantizada y empaquetada por OctoNodeAI del modelo Agent-Venus-125BA6B (procedente de wzy2786/Agent-Venus-125BA6B-NVFP4 y del modelo de especulación incoai/Qwen3.8-Flash-Next-DFlash2). El paquete incluye los pesos en formato NVFP4/MXFP8 junto con núcleos compilados para NVIDIA GB10 (SM121, arquitectura Blackwell) y el motor de inferencia HyperFlare v0.8.0. Resuelve el problema de desplegar un modelo Mixture of Experts de 125B en un nodo DGX Spark de 128 GB de memoria unificada: la tabla de embeddings por capa (PLE) en FP8 (47,7 GiB) se descarga a NVMe SSD y los pesos residentes quedan en unos 71,8 GiB.

El paquete introduce decodificación especulativa DFlash-2 con `block_size=8`, cuantización en línea MXFP8 y el conjunto de optimizaciones CSF, alcanzando 78,28 tok/s en modo C1 Code y 215,56 tok/s agregados en C6 según los datos del autor. Mantiene visión, 256K de contexto y razonamiento configurable mediante `reasoning_effort` (`low`, `medium`, `xhigh`) o `enable_thinking: false`. Está dirigido específicamente a NVIDIA GB10 (DGX Spark) con TP1, y su licencia es Qwen Community 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de 48 capas con torre de visión; decodificación especulativa DFlash-2; cuantización NVFP4 (expertos) y MXFP8 (densas) |
| Parametros totales | 125B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | NVFP4 (W4A16) para expertos CSF, MXFP8 para capas densas, FP8 para la tabla PLE y KV cache; cuantización en línea MXFP8 (`--online-mxfp8`) |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | safetensors (empaquetado HyperFlare FLARE, con núcleos compilados `sm_121`) |

Otros datos del paquete: tamaño del repositorio 126,8 GB; pesos residentes en GPU ~71,8 GiB; disco total ~119 GiB en GB10; `block_size=8` en DFlash-2; concurrencia máxima verificada 6 (con encolamiento en C7); pipeline `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de 48 capas con torre de visión, empaquetado en el formato FLARE para el motor HyperFlare v0.8.0. Los expertos se almacenan en NVFP4 (`W4A16_NVFP4` CSF) y las capas densas en MXFP8, con una operación de cuantización en línea MXFP8 (`--online-mxfp8-scope all`) en tiempo de ejecución. La tabla de embeddings por capa (PLE) en FP8 ocupa 47,7 GiB y se descarga a SSD con una caché caliente de 5 GB; el resto de pesos (63,4 GiB de capas MoE y 3,8 GiB de torre de visión, embeddings, LM head y pesos del borrador DFlash-2) permanecen residentes.

La aceleración procede de la decodificación especulativa DFlash-2 con `block_size=8`, que acepta entre 2,57 y 2,71 borradores de media en lotes B=1/2/4/6, junto con 4.300 núcleos compilados para `sm_121` y 84 grafos CUDA. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; estos datos no están disponibles.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable.
- Razonamiento multimodal: pipeline `image-text-to-text` con torre de visión.
- Razonamiento en código y matemáticas (métricas C1 Code y C1 Math reportadas por el autor).
- Control de esfuerzo de razonamiento mediante `reasoning_effort` con valores `low`, `medium` y `xhigh`, y desactivación total con `enable_thinking: false`.
- Contexto largo de 262.144 tokens, con caché de prefijo en disco para sesiones agénticas.
- Batching concurrente real hasta 6 flujos simultáneos.
- Soporte multilingüe limitado a inglés y chino.
- No se menciona soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Atención al cliente automatizada en inglés y chino: la ventana de 256K tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar el contexto.
- Sesiones agénticas de larga duración: la caché de prefijo en disco (`--prefix-cache-disk-limit 64G`) reutiliza el prefijo entre turnos, reduciendo el coste de recomputación en flujos de varios pasos con contexto creciente.
- Asistente de código sobre repositorios: con 78,28 tok/s en C1 Code y 215,56 tok/s agregados en C6, puede servir a varios desarrolladores simultáneamente en un único DGX Spark para completado y revisión de código.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o páginas escaneadas dentro del mismo pipeline image-text-to-text.
- Servicio de razonamiento matemático por lotes: el modo de pensamiento con `reasoning_effort: xhigh` y 50,40 tok/s en C1 Math lo hace adecuado para tareas de análisis cuantitativo offline con prioridad en precisión.
- Despliegue en borde o laboratorio con un solo nodo: al caber en 128 GB de memoria unificada con descarga de PLE a NVMe, permite ejecutar un modelo de 125B sin clúster multi-GPU.
- Evaluación comparativa de cuantización: el paquete sirve como referencia reproducible (scripts de compilación públicos) para medir el impacto de NVFP4, MXFP8 y DFlash-2 frente a vLLM.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en GB10 TP1 (no son benchmarks de calidad tipo MMLU o HumanEval):

| Metrica | Valor | Referencia vLLM | Mejora |
|---|---|---|---|
| C1 Code (tok/s) | 78,28 (pico 84,38) | 63,49 | +23,3% |
| C1 Math con pensamiento (tok/s) | 50,40 (pico 52,00) | 34,77 | +45,0% |
| C6 Code agregado (tok/s) | 215,56 (mediana 40,88 por flujo) | no disponible | no disponible |
| C6 Math agregado (tok/s) | 130,69 (mediana 26,34 por flujo) | no disponible | no disponible |
| Borradores aceptados (media) | 2,57-2,71 / 7 en B=1/2/4/6 | no disponible | no disponible |
| Concurrencia verificada | C6 con cola en C7 (7/7 OK) | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/pesos residentes: ~71,8 GiB en GPU; disco total ~119 GiB en GB10.
- Memoria unificada objetivo: 128 GB (NVIDIA GB10 / DGX Spark, SM121, TP1); el despliegue está pensado para `--memory-limit 100G` con ~19,1-21,3 GiB para la caché KV en FP8 (5,75-6,67 sesiones de 256K).
- Almacenamiento NVMe obligatorio: la tabla PLE de 47,7 GiB se descarga a SSD con `--embedding-table-storage disk --embedding-table-cache-size 5G`; sin esta opción no cabe en 128 GB.
- GPU recomendadas: NVIDIA GB10 (SM121, Blackwell, DGX Spark). No se documenta compatibilidad con A100, H100 ni RTX 4090; los núcleos están compilados para `sm_121`.
- GPU de consumo: no cabe en GPU de consumo por tamaño y por los núcleos específicos de arquitectura.
- Despliegue: motor HyperFlare (`flare-inference >= v0.8.0`), comandos `flare models search` y `flare run`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de ejecución de este paquete (vLLM aparece solo como referencia comparativa).
- Latencia y throughput: 78,28 tok/s C1 Code, 50,40 tok/s C1 Math, 215,56 tok/s agregados en C6 Code y 130,69 tok/s en C6 Math.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-NVFP4-DFlash2-FLARE | 125B (no verificado) | 256K | 78,28 tok/s C1 Code; 215,56 tok/s C6 | Qwen Community 1.0 | Hugging Face + HyperFlare |
| Agent-Venus-125BA6B-NVFP4 (base de wzy2786) | 125B | 256K | no disponible | no disponible | Hugging Face |
| Qwen3.8-Flash-Next-DFlash2 (incoai, borrador) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Ejecución con vLLM del mismo modelo | 125B | no disponible | 63,49 tok/s C1 Code; 34,77 tok/s C1 Math | Qwen Community 1.0 | motor vLLM |

La comparativa se limita a las referencias citadas en la model card; no hay datos de modelos alternativos de otros autores en la información disponible.

## Limitaciones y advertencias

- La descarga de la tabla PLE a SSD es obligatoria en GB10 de 128 GB; sin `--embedding-table-storage disk` el modelo no cabe en memoria.
- El `chat_template.jinja` de Agent-Venus-125BA6B solo acepta `reasoning_effort` con los valores `low`, `medium` y `xhigh`; pasar `high` provoca un error de plantilla.
- Compatibilidad restringida a NVIDIA GB10 (SM121) y al motor HyperFlare v0.8.0; los 4.300 núcleos compilados son específicos de `sm_121`.
- Idiomas soportados solo en inglés y chino; no se declara cobertura de castellano.
- El nombre indica 125B y 6B activos, pero el recuento de parámetros no está verificado y no se detallan los parámetros activos.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad publicados en la información disponible.
- Licencia Qwen Community 1.0 (etiquetada como `other`): deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de producción.
- El modelo se distribuye con 0 descargas y 0 likes en el momento de la ficha; es un artefacto muy reciente (creado el 2026-12-31) sin validación comunitaria.
- Los pesos y núcleos están firmados por OctoNodeAI con Ed25519; conviene verificar la firma antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/OctoNodeAI/Agent-Venus-125BA6B-NVFP4-DFlash2-FLARE
- Modelo base (wzy2786): https://huggingface.co/wzy2786/Agent-Venus-125BA6B-NVFP4
- Modelo de borrador DFlash-2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Motor HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Scripts de compilación y parches: https://github.com/OctoNodeAI/agent-venus-125ba6b-hyperflare-gb10
- Licencia: archivo LICENSE en el repositorio de Hugging Face

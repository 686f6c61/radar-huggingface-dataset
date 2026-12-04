# WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token, desarrollado por el equipo Qwen (Alibaba). Combina 40 capas, de las cuales 30 son Gated DeltaNet y 10 son atención dispersa (QSA), con 256 expertos enrutados por capa más un experto compartido, del que se activan ocho por token. Incorpora además una torre de visión y un bloque MTP (multi-token prediction) para decodificación especulativa.

El artefacto que nos ocupa, `WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3`, no es el modelo original sino una conversión al formato propietario `.ninfer` del motor NInfer, realizada por el usuario WaveCut a partir del GGUF Q8_0 publicado por Unsloth. Conserva los bloques de cuantización ggml byte a byte, incluye la torre de visión en BF16 y el bloque MTP, y requiere la rama `master` de NInfer-all (no la versión estándar de NInfer) para ejecutarse.

Es relevante porque demuestra un flujo de despliegue de un MoE multimodal de 35B en una única GPU profesional de 48 GB (RTX A6000) con velocidades de decodificación de 108-124 tok/s y una perplejidad muy cercana a la de llama.cpp sobre el mismo GGUF. La licencia Apache 2.0 facilita su uso comercial, aunque el formato de pesos es específico de un motor poco extendido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet + 10 capas de atención dispersa (QSA), con bloque MTP y torre de visión |
| Parámetros totales | 35B (aproximado, según model card) |
| Parámetros activos | ~3B por token (8 de 256 expertos enrutados + experto compartido) |
| Longitud de contexto | 32.768 tokens en los ejemplos de servicio del artefacto (contexto nativo del modelo base no disponible) |
| Tipos de cuantización | Q8_0 en expertos, proyecciones y cabecera; BF16 en routers, indexador QSA, normas y torre de visión; FP32 en algunos controles GDN |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (un único fichero de 39.089.088.256 bytes / 36,40 GiB), derivado de GGUF Q8_0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con dos tipos de capa: 30 capas Gated DeltaNet (un mecanismo de estado recurrente lineal con compuertas) y 10 capas de atención dispersa QSA con indexador BF16. El componente MoE consta de 256 expertos enrutados por capa más un experto compartido, activando ocho expertos y el compartido por token, lo que da unos 3B de parámetros activos sobre 35B totales. Se añade un embedding n-gram con hash (tabla publicada por separado), una torre de visión y un bloque MTP en la posición 40 para decodificación especulativa.

El artefacto no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La conversión a `.ninfer` se realizó con la receta `qwen3_8_flash_next_gguf` del conversor de NInfer, tomando como fuentes la revisión `85a51187` de `unsloth/Qwen4-35B-A3B-GGUF` y la revisión `849378c8` de `Qwen/Qwen4-35B-A3B` para configuración y tokenizer. La innovación técnica destacable del artefacto es que preserva los bloques ggml del GGUF original y el motor los multiplica en su sitio, en lugar de recuantizar.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" conmutable (el benchmark de velocidad se ejecutó con thinking desactivado).
- Procesamiento de imagen y vídeo a texto (pipeline `image-text-to-text`), gracias a la torre de visión BF16 incluida.
- Decodificación especulativa mediante el bloque MTP, con hasta tres borradores por ronda.
- Capacidades de código: el benchmark de velocidad usa un prompt de código de 133 tokens.
- Soporte de contexto largo de hasta 32.768 tokens en la configuración de servicio documentada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no documentado en la información disponible.

## Casos de uso

- Asistente de código en estación de trabajo: con 108-124 tok/s en una RTX A6000 y 32k de contexto, es viable para autocompletado y refactorización interactiva en local, sin depender de APIs externas.
- Análisis de documentación técnica con imágenes: la torre de visión permite procesar capturas de diagramas, tablas o interfaces junto al texto en un mismo prompt de hasta 32k tokens.
- Procesamiento por lotes de descripciones de imágenes y vídeo: el pipeline image-text-to-text admite preprocesadores de imagen y vídeo, útil para etiquetado y accesibilidad a escala media.
- Investigación sobre arquitecturas híbridas: las capas Gated DeltaNet combinadas con atención dispersa permiten estudiar el equilibrio entre coste de contexto y calidad en un MoE de 35B.
- Despliegue en una sola GPU profesional: con `--expert-residency host` los expertos caben en memoria de host paginada y se cachean los más usados en GPU, lo que permite servir el modelo en hardware de 48 GB sin clúster.
- Evaluación comparativa de motores de inferencia: el artefacto incluye métricas de perplejidad frente a llama.cpp sobre el mismo GGUF, lo que lo hace útil para validar motores alternativos con criterios reproducibles.
- Prototipado de decodificación especulativa: el bloque MTP integrado permite medir la ganancia de los borradores (49,2% de aceptación, 2,48 tokens por ronda) sin entrenar un modelo drafter aparte.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| Perplejidad (WikiText, primeros 40 KB) | 6,565311 | 9.450 objetivos, contexto 4.096, stride 2.048, KV en BF16, tabla Q8_0 |
| Diferencia de NLL frente a llama.cpp | +0,32% | 2.048 objetivos en posiciones comunes, `llama-perplexity -c 4096`, build 1579b02 |
| Velocidad de decodificación sin borradores | 108,6 tok/s | 256 tokens greedy, prompt de código de 133 tokens, thinking off |
| Velocidad de decodificación con MTP (3 borradores) | 124,0 tok/s | 49,2% de aceptación, 2,48 tokens por ronda, mismos tokens generados |
| Velocidad de prefill | 1,65k tok/s | Mismo prompt |
| Memoria de pesos cargada | 34,7 GiB (35,6 GiB con MTP) | Más 2,4 GiB de workspace |

Hardware de las mediciones: una RTX A6000 (48 GB, 300 W, límite por defecto), CUDA 13.4.3, código `sm_86`. Una ejecución por fila. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 34,7 GiB de pesos más 2,4 GiB de workspace en el modo con todos los expertos en GPU; 35,6 GiB si se carga el bloque MTP. Con visión hay que sumar los 0,9 GB de la torre BF16.
- GPU recomendadas: RTX A6000 (48 GB), A100 80 GB, H100; cualquier GPU con al menos 48 GB para el modo íntegro en GPU.
- Modo alternativo: `--expert-residency host` coloca los expertos en memoria de host paginada y cachea en GPU los más usados, lo que reduce el requisito de VRAM a costa de latencia.
- GPU de consumo: no cabe en tarjetas de 24 GB en el modo íntegro; el modo con expertos en host podría permitir su uso, aunque no se documentan cifras para ese escenario.
- Despliegue: exclusivamente mediante NInfer-all (rama `master`, commit `cd09a9043d` o posterior) con `ninfer-serve`; hay imagen Docker con los ficheros bajo `/models`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 108,6 tok/s sin borradores y 124,0 tok/s con MTP en RTX A6000; prefill de 1,65k tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (artefacto NInfer v3) | 35B | ~3B | 32k (config. documentada) | Apache 2.0 | `.ninfer` / NInfer-all |
| Qwen4-35B-A3B GGUF Q8_0 (Unsloth) | 35B | ~3B | no disponible | Apache 2.0 | GGUF / llama.cpp y derivados |
| Qwen4-35B-A3B original (Qwen) | 35B | ~3B | no disponible | Apache 2.0 | safetensors / transformers, vLLM, etc. |

La comparación relevante es entre formatos del mismo modelo: el artefacto NInfer ofrece un rendimiento cercano a llama.cpp (+0,32% de NLL) con decodificación especulativa integrada, pero está atado a un motor específico. El GGUF de Unsloth y el modelo original tienen mayor compatibilidad de herramientas. No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El fichero solo funciona con la rama `master` de NInfer-all; las builds estándar de NInfer lo rechazan porque la familia de modelos y los formatos `gguf_*` no existen en ellas.
- La tabla n-gram no está incluida en este repositorio: hay que descargarla por separado desde `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3`, o el motor no arrancará correctamente.
- Solo se ha probado la velocidad con el modo de todos los expertos en GPU; el modo `--expert-residency host` no tiene cifras de rendimiento publicadas.
- El motor NInfer-all es un proyecto de un único desarrollador, con menor base de usuarios y soporte que llama.cpp o vLLM; riesgo de mantenimiento a medio plazo.
- Las métricas de velocidad provienen de una sola ejecución por fila en un hardware concreto; no deben extrapolarse sin validación.
- No hay datos publicados sobre sesgos, tasas de alucinación, cobertura idiomática ni comportamiento en tool calling para este modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` incluido por posibles atribuciones adicionales.
- El contexto documentado en los ejemplos es de 32.768 tokens; no se confirma si el modelo base soporta ventanas mayores en este artefacto.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/cd09a9043d639a0eeadd315f60e6db1c4c4542f1
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Documentación del modelo en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen4-35b-a3b.md
- Documentación de placements: https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen3-8-flash-next.md
- Instrucciones Docker: https://github.com/iamwavecut/ninfer-all#docker

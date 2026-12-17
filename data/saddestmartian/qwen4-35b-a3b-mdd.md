# saddestmartian/Qwen4-35B-A3B-MDD

## Resumen

Qwen4-35B-A3B-MDD es un paquete de ejecución para un único GPU Blackwell (sm_120a) publicado por el usuario saddestmartian bajo el paraguas del proyecto Phylotic. No es un modelo entrenado desde cero, sino un bundle de inferencia que empaqueta los pesos del transformer base (Qwen/Qwen4-35B-A3B, en su variante Abliterated-v3) en precisión mixta NVFP4 + FP8, junto con una tabla de embeddings por capa en DFloat11 sin pérdida y un contenedor propietario `.jane` que evita el repacking en tiempo de carga.

El modelo resuelve un problema muy concreto: ejecutar un transformer MoE de 35B parámetros totales con ventanas de contexto de hasta 1M tokens en una sola GPU consumer de gama alta (RTX 5090, 32 GB), manteniendo precisión bit-exacta en los embeddings y usando decodificación especulativa on-policy con un drafter de 5 capas DMTP (B=16) que garantiza TVD=0. La relevancia actual radica en que combina tres técnicas poco habituales en un mismo artefacto: cuantización NVFP4 nativa de Blackwell, gestión de KV cache K8V8/K4V4 y decodificación especulativa exacta, todo ello con licencia Apache-2.0.

El repositorio ocupa 38.2 GB e incluye el contenedor `.jane` (19.559 GiB), la tabla PLE en DFloat11 (16.048 GiB) y el tokenizer. El modelo base declarado es Qwen/Qwen4-35B-A3B, del que hereda la arquitectura MoE y el contexto de 1M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | Hasta 1M tokens (512K K8V8 por defecto, 768K-1M y 24 GB en K4V4) |
| Tipos de cuantizacion | NVFP4 + FP8 (pesos del transformer), DFloat11 (embeddings PLE sin pérdida), KV cache K8V8 y K4V4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor propietario `.jane` (zero-repack) + `qwen4-35b-a3b-mdd-ple-df11.bin` + `tokenizer.json` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: empaqueta los pesos del transformer de Qwen4-35B-A3B-Abliterated-v3 (derivado de Qwen/Qwen4-35B-A3B, Apache-2.0) en precisión mixta NVFP4 + FP8 optimizada para la arquitectura Blackwell sm_120a. La tabla de embeddings por capa (PLE) se almacena en DFloat11, un formato de punto flotante de 11 bits que el autor describe como bit-exact lossless, de modo que la recuperación de embeddings no introduce error de cuantización.

La innovación principal del bundle es el contenedor `.jane` zero-repack, que permite cargar los pesos sin reorganizarlos en memoria, y el drafter especulativo on-policy de 5 capas DMTP con batch B=16, entrenado para producir predicciones con TVD=0 (distribución idéntica a la del modelo objetivo). La gestión de KV cache ofrece dos modos: K8V8 (por defecto, descrito como lossless) que soporta hasta 512K tokens, y K4V4 que permite alcanzar 768K-1M tokens o reducir el consumo a 24 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 1M tokens en modo K4V4.
- Decodificación especulativa exacta (TVD=0) mediante el drafter 5L DMTP B=16, con velocidad de hasta 1,053.4 tokens/s de media en RTX 5090.
- Modo de edición de código con decodificación especulativa acelerada (3,228.7 tokens/s con SAM K=63).
- Gestión de KV cache configurable: K8V8 lossless por defecto (512K) y K4V4 para contextos mayores o menor huella de memoria.
- Capacidad de recuperación de información en contexto largo: 3/3 needles PASS a 1M tokens en modo K4V4.
- Prefill rápido: 61,244 tokens/s a 64K, 47,177 tokens/s a 1M.
- TTFT en caché de prefijo: 4.5-7.8 ms entre 1K y 1M tokens con 100% de caché.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Análisis de repositorios completos en una sola pasada: con 1M tokens de contexto en modo K4V4, el modelo puede ingerir un codebase mediano y responder preguntas sobre él sin fragmentación, usando el modo de edición de código a 3,228.7 tokens/s para generar parches.
- Asistentes de documentación técnica con contexto largo: el TTFT de 4.5-7.8 ms con caché de prefijo permite mantener un documento de referencia de cientos de miles de tokens cargado y responder consultas interactivas con latencia baja.
- Procesamiento de contratos o expedientes extensos: la ventana de 512K en K8V8 lossless permite analizar documentos legales completos manteniendo la máxima fidelidad numérica en los embeddings.
- Generación de código en pipelines de CI/CD: el modo de edición especulativa (SAM K=63) acelera la producción de diffs y parches en tareas de corrección automática sobre ficheros grandes.
- Investigación en decodificación especulativa: el bundle sirve como banco de pruebas reproducible para estudiar drafters DMTP con garantía TVD=0 y comparar K8V8 frente a K4V4 en calidad (131/154 vs 123/154 en el ledger de 154 ítems).
- Evaluación de cuantización NVFP4/FP8 en Blackwell: el contenedor `.jane` y los checksums SHA-256 publicados permiten reproducir experimentos de precisión mixta en sm_120a sin repacking.
- Servicio de inferencia single-GPU para prototipos: con 32 GB de VRAM en una RTX 5090 se puede servir el modelo completo con contexto de 512K, adecuado para entornos de desarrollo donde no hay acceso a clústeres multi-GPU.

## Benchmarks y rendimiento

Resultados verificados por el autor en 1× RTX 5090 con `--loop-depth 1` y `c=1`:

| Metrica | Valor |
|---|---|
| Decodificación especulativa exacta (TVD=0) | 1,053.4 media / 1,048.6 mediana tokens/s (pico 1,439.5; 4.64 ms/token con 5L DMTP B=16) |
| Edición de código (SAM K=63) | 3,228.7 tokens/s |
| Decodificación plana T=1 | 420.1 tokens/s |
| Decodificación a 1M en K4V4 | 458-483 tokens/s (3/3 needles PASS) |
| Prefill en frío a 64K | 61,244 tokens/s |
| Prefill en frío a 256K | 56.9K tokens/s |
| Prefill en frío a 512K | 53.0K tokens/s |
| Prefill en frío a 1M K4V4 | 47,177 tokens/s (21.8 s) |
| TTFT con prefijo en caché (1K → 1M) | 4.5-7.8 ms (100% cached) |
| Calidad en ledger de 154 ítems (K8V8) | 131/154 (85.1%), 98/114 en subconjunto |
| Calidad en ledger de 154 ítems (K4V4) | 123/154 (79.9%), 94/114 en subconjunto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el bundle está diseñado para una única GPU de 32 GB (RTX 5090). El contenedor `.jane` ocupa 19.559 GiB y la tabla PLE DFloat11 16.048 GiB, con opción K4V4 de 24 GB para contextos de 768K-1M.
- GPU recomendadas: RTX 5090 (Blackwell sm_120a) es el objetivo declarado; el bundle está específicamente compilado para sm_120a con NVFP4, por lo que no es portable a arquitecturas anteriores sin reempaquetado.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB. No se documenta compatibilidad con RTX 4090 ni otras consumer.
- Opciones de despliegue: el runtime propio Phylotic (`phylotic pull`, `phylotic run --preset 32gb --open-ui`), instalable con `pip install -e ".[hf]"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4.64 ms/token en decodificación especulativa; 420.1 tokens/s en decodificación plana; TTFT de 4.5-7.8 ms con caché de prefijo; prefill de 61,244 tokens/s a 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MDD | 35B totales / ~3B activos | Hasta 1M (K4V4), 512K K8V8 | Apache-2.0 | Hugging Face + runtime Phylotic |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible en la información | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Abliterated-v3 | 35B totales / ~3B activos | no disponible en la información | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-MDD-DMTP (drafter) | 5 capas DMTP, B=16 | no aplica (drafter) | no disponible | Hugging Face |

El modelo base y la variante Abliterated-v3 comparten arquitectura y tamaño; la diferencia del bundle MDD es el empaquetado NVFP4+FP8, la tabla PLE DFloat11 y el runtime de contexto largo. El drafter DMTP es un artefacto complementario, no un modelo comparable en capacidad.

## Limitaciones y advertencias

- El bundle está compilado específicamente para Blackwell sm_120a; no funcionará en GPU Ampere, Ada ni Hopper sin reempaquetado.
- No se documentan los idiomas soportados; la información disponible no permite confirmar cobertura multilingüe.
- El modelo base es una variante "Abliterated", lo que implica que se han eliminado o atenuado mecanismos de rechazo; esto puede degradar la calidad en tareas que requieren juicio ético o rechazo de peticiones dañinas.
- La cuantización NVFP4 + FP8 introduce pérdida de precisión frente a los pesos originales en BF16/FP16; el ledger de calidad muestra una caída de 85.1% (K8V8) a 79.9% (K4V4), lo que evidencia sensibilidad al modo de KV cache.
- El contenedor `.jane` es un formato propietario del proyecto Phylotic; no es directamente cargable por librerías estándar como transformers, vLLM o llama.cpp.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks de fidelidad factual publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- La licencia Apache-2.0 permite uso comercial, pero el runtime Phylotic y el formato `.jane` son artefactos del autor cuya licencia de código no se detalla en la información proporcionada.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling estructurado.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Qwen4-35B-A3B-MDD
- Repositorio Phylotic: https://github.com/saddestmartian/phylotic
- Drafter DMTP: https://huggingface.co/saddestmartian/Qwen4-35B-A3B-MDD-DMTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

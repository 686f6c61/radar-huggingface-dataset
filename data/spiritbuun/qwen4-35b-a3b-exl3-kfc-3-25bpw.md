# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-3.25bpw es una cuantización de alta fidelidad del modelo base Qwen/Qwen4-35B-A3B, desarrollada por el usuario spiritbuun. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de tipo Qwen4, cuantizado con la técnica propietaria EXL3-KFC (Kronecker-Fisher Calibrated EXL3) a 3,25 bits por peso (bpw), lo que reduce significativamente el uso de VRAM manteniendo una calidad próxima al modelo en precisión completa.

La relevancia de esta versión radica en su eficiencia: ocupa 13,86 GiB de VRAM en el núcleo del decodificador (15,88 GiB completos con el codificador visual y el cabezal MTP especulativo), lo que permite ejecutar un modelo MoE de 35B parámetros totales en GPUs de consumo o de gama media-alta. La cuantización incluye una asignación fraccionaria óptima por experto, una tabla PLE (Positional Learned Embedding) sin pérdida en RAM del host y un cabezal de decodificación especulativa MTP destilado de 254 MiB.

Este lanzamiento resulta especialmente interesante para desarrolladores e investigadores que despliegan modelos de razonamiento y generación de texto en entornos con recursos limitados, ya que combina una arquitectura MoE eficiente con una cuantización que el autor posiciona en la frontera de Pareto frente a alternativas como EXLR8, REXL3, FITQ o TQ.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) Qwen4, transformer con decoder de 40 capas y cabezal MTP |
| Parámetros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | A3B (aproximadamente 3B activos, según nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3-KFC a 3,25 bpw con asignación por experto K ∈ {2.0, 2.5, 3.0, 3.5, 4.0, 5.0}, `mul1`, `hK8` en `lm_head`, `ng8` PLE |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3 trellis tensors), tabla PLE en `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas en el decodificador de texto y un codificador visual integrado (`model.visual`) en BF16. La cuantización EXL3-KFC aplica una técnica de calibración Kronecker-Fisher BlockLDLQ de doble cara junto con una asignación fraccionaria globalmente óptima de bits por experto, permitiendo valores de K enteros y medios (2.0, 2.5, 3.0, 3.5, 4.0, 5.0). Además, incorpora una calibración logit-KL `svh` sin coste en bytes, una tabla PLE `ng8` sin pérdida residente en RAM del host (20,80 GB) y un cabezal MTP (`c93e56`) de decodificación especulativa destilado en política con 254 MiB.

El proceso de cuantización se evaluó sobre un conjunto de validación de 39 modelos y 12 familias (`sealed_v3_140`, 286.580 tokens en 7 dominios). Los detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline: text-generation).
- Razonamiento y matemáticas (capacidades inferidas del modelo base Qwen4; no verificadas en la información disponible).
- Generación de código (capacidades inferidas del modelo base; no verificadas).
- Procesamiento visual gracias al codificador visual integrado (`model.visual` en BF16).
- Decodificación especulativa mediante cabezal MTP destilado, que acelera la inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Asistencia conversacional en producción: el modelo puede gestionar conversaciones multi-turno con un consumo de VRAM de 13,86 GiB en el núcleo, lo que permite desplegarlo en GPUs de consumo como la RTX 4090 (24 GB) o en GPUs de datacenter compartidas.
- Generación de código asistida: la arquitectura MoE con aproximadamente 3B parámetros activos ofrece un equilibrio entre calidad y velocidad de inferencia, adecuado para autocompletado y generación de código en entornos de desarrollo.
- Razonamiento matemático y resolución de problemas: el modelo base Qwen4 está orientado a tareas de razonamiento, y la cuantización a 3,25 bpw preserva la calidad con una KLD media de 0,04449.
- Procesamiento de documentos con imágenes: el codificador visual integrado permite tareas de visión-lenguaje, como descripción de imágenes o extracción de información de capturas y diagramas.
- Despliegue en entornos con RAM de host abundante: la tabla PLE `ng8` de 20,80 GB se mantiene en RAM del host sin coste de VRAM, lo que permite servir el modelo en configuraciones con GPU de 16 GB y 32 GB de RAM de sistema.
- Evaluación comparativa de cuantizaciones: investigadores que estudian técnicas de compresión pueden usar este checkpoint como referencia de la frontera de Pareto EXL3-KFC frente a EXLR8, REXL3, FITQ y TQ.
- Inferencia acelerada con decodificación especulativa: el cabezal MTP destilado de 254 MiB permite activar `--spec-type draft-mtp` en `buun-llama-cpp` para reducir la latencia de generación.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles corresponden a métricas de fidelidad de cuantización (KLD y flips de alta confianza) sobre el conjunto `sealed_v3_140` (286.580 tokens), no a benchmarks de tareas como MMLU o HumanEval.

| Métrica | EXL3-KFC 3.25 bpw (este repo) | EXL3-KFC 3.00 bpw | EXL3-KFC 3.50 bpw | EXLR8 3.50 | EXLR8 4.00 |
|---|---|---|---|---|---|
| VRAM núcleo (GiB) | 13,86 | 12,72 | 14,86 | 15,58 | 17,46 |
| VRAM completa (GiB) | 15,88 | 14,74 | 16,88 | no disponible | no disponible |
| KLD mediana ↓ | 0,011656 | 0,014517 | 0,009935 | 0,014483 | 0,010372 |
| KLD media ↓ | 0,04449 | 0,05495 | 0,03819 | no disponible | no disponible |
| Flips p≥0,90 ↓ | 0,109% | 0,141% | 0,065% | no disponible | 0,062% |

Según la model card, EXL3-KFC 3.25 bpw supera a EXLR8 3.50 por un 24% en KLD mediana usando 1,72 GiB menos de VRAM, y empata con Mia-v2-24GB (17,06 GiB) y YTan-TQT (17,69 GiB) usando 13,86 GiB.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,86 GiB para el núcleo del decodificador (40 capas + `lm_head`); 15,88 GiB en configuración completa con `embed_tokens` BF16, codificador visual BF16 y cabezal MTP de 254 MiB.
- RAM del host: aproximadamente 21 GiB para la tabla PLE `ng8` (`ngram_embedding.safetensors`, 20,80 GB), que se mantiene fuera de la GPU.
- GPU recomendadas: RTX 4090 (24 GB) para configuración completa; GPUs de 16 GB pueden ejecutar el núcleo si se sacrifica el codificador visual o se gestiona la memoria con cuidado; A100 y H100 para despliegues de producción con mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y GPUs con 16 GB o más para el núcleo.
- Opciones de despliegue: `buun-llama-cpp` (recomendado, con soporte nativo de MTP especulativo), `llamAmpere`, `REXL3`; ExLlamaV3 stock (v1.7.4) requiere despacho `MultiLinear` por experto con K mixto en `BlockSparseMLP` para cargar nativamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | VRAM núcleo (GiB) | KLD mediana ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXL3-KFC 3.25 bpw (este repo) | EXL3-KFC | 13,86 | 0,011656 | Apache-2.0 | Hugging Face |
| EXL3-KFC 3.00 bpw | EXL3-KFC | 12,72 | 0,014517 | Apache-2.0 | Hugging Face |
| EXL3-KFC 3.50 bpw | EXL3-KFC | 14,86 | 0,009935 | Apache-2.0 | Hugging Face |
| EXLR8 3.50 (kindlingai) | EXLR8 | 15,58 | 0,014483 | no disponible | no disponible |
| Mia-v2-24GB | EXL3/REXL3 | 17,06 | no disponible | no disponible | no disponible |
| YTan-TQT | TQ | 17,69 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar del modelo base Qwen4, pueden persistir los sesgos de los datos de entrenamiento originales.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización a 3,25 bpw introduce una KLD media de 0,04449 respecto al modelo en precisión completa.
- Limitaciones de contexto e idioma: no disponibles; la longitud de contexto máxima y los idiomas soportados no se indican en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se especifican restricciones adicionales.
- Compatibilidad de motor: requiere un motor EXL3 que soporte K mixto por experto y expertos MoE con K medio entero (2,5 / 3,5). ExLlamaV3 stock v1.7.4 necesita parchear el despacho `MultiLinear` en `BlockSparseMLP` para cargar a velocidad completa.
- Requisito de RAM: la tabla PLE `ng8` de 20,80 GB debe residir en RAM del host; entornos con menos de 21 GiB de RAM libre no podrán cargar el modelo correctamente.
- El recuento de parámetros (35B totales, 3B activos) no está verificado y procede del nombre del modelo; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- `buun-llama-cpp`: https://github.com/spiritbuun/buun-llama-cpp
- `llamAmpere`: https://github.com/JakeATX/llamAmpere
- `REXL3`: https://github.com/REXL3/REXL3
- Variante 3.00 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw
- Variante 3.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw

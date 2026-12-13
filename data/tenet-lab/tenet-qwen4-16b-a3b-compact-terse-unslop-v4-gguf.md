# tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4 es una compilación GGUF de un modelo derivado de Qwen4-35B-A3B, desarrollada por tenet-lab. No se trata de un entrenamiento desde cero, sino de una poda de expertos (expert pruning) sobre el modelo base MoE: se reduce el número de expertos de 256 a 112 mediante la técnica REAP combinada con una destilación de tipo Teacher Top-64 Forward-KL. El resultado es un modelo compacto que conserva la arquitectura MoE de Qwen4 pero con una huella de memoria notablemente menor.

La relevancia de esta ficha radica en su enfoque de despliegue híbrido: los pesos del backbone MoE se dividen en dos shards GGUF, donde el primero (10,10 GiB) se carga en VRAM de GPU y el segundo (10,73 GiB) se descarga a RAM del host mediante la técnica de split PLE/Engram. Esto permite ejecutar un modelo de 37.792 millones de parámetros totales en hardware de consumo, con un total de 20,83 GiB para la cuantización CKA-Q4_K_M.

El modelo está orientado a tareas de generación de texto, razonamiento matemático, código y visión (pipeline image-text-to-text), con un énfasis declarado en la reducción de falsos rechazos (low-overrefusal) y calibración de negativas, lo que lo hace adecuado para entornos de DevSecOps y aplicaciones de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B, podada a 112 expertos |
| Parámetros totales | 37.792.221.056 (dato real de safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 16384`) |
| Tipos de cuantización | Q4_K_M (principal), IQ4_NL (shard de host), IQ3_M (CKA), Q8_0 (shexp) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura MoE. La innovación principal de esta compilación es la poda de expertos: se aplica REAP (expert pruning) guiado por calibración de activaciones, combinado con una destilación Forward-KL con Teacher Top-64, reduciendo el número de expertos de 256 a 112. El resultado conserva la estructura MoE pero con una fracción menor de expertos, lo que reduce el coste computacional y de memoria.

El empaquetado utiliza un esquema de split GPU/CPU denominado PLE/Engram: el primer shard contiene los pesos MoE puros para GPU (40 bloques MoE más el bloque MTP `blk.40` en Q8_0), mientras que el segundo shard contiene una tabla dispersa (sparse host-RAM table) en IQ4_NL que se descarga a la RAM del host mediante `-ot per_layer_token_embd=CPU`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. El autor declara un ajuste fino orientado a "terse-unslop" (respuestas concisas y calibración de rechazos), aunque no se detallan los datos empleados.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Razonamiento matemático: el autor reporta 95,00% en GSM8K 0-shot con CKA-Q4_K_M.
- Generación de código: 88,33% Pass@1 en HumanEval con CKA-Q4_K_M.
- Capacidades de visión: el pipeline declarado es image-text-to-text, con un archivo `mmproj` incluido en el paquete.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: no disponible.
- Calibración de rechazos: el modelo se presenta con las etiquetas "low-overrefusal" y "false-refusal-calibration", orientado a reducir negativas innecesarias.
- Orientación a AppSec y DevSecOps según las etiquetas del autor.

## Casos de uso

- Razonamiento matemático asistido: con un 95% declarado en GSM8K, el modelo puede emplearse en tutores o asistentes de resolución de problemas aritméticos paso a paso, aprovechando su formato conversacional.
- Generación de código en pipelines de desarrollo: el 88,33% en HumanEval permite integrarlo en asistentes de autocompletado o revisión de código, aunque la ausencia de confirmación de tool calling limita la automatización completa.
- Análisis de imágenes en entornos con recursos limitados: al incluir `mmproj` y pipeline image-text-to-text, puede desplegarse para descripción de imágenes o extracción de información visual en hardware de consumo.
- Auditoría de seguridad y DevSecOps: las etiquetas "appsec" y "devsecops" sugieren un ajuste orientado a tareas de análisis de seguridad, revisión de configuraciones o detección de patrones de riesgo en código.
- Despliegue en edge AI: con 20,83 GiB totales y un split GPU/RAM, puede ejecutarse en estaciones de trabajo con GPU de 12-16 GB y RAM suficiente, útil para entornos sin acceso a la nube.
- Asistentes conversacionales con calibración de rechazos: la orientación "low-overrefusal" lo hace adecuado para chatbots que deben responder sin negativas excesivas en dominios legítimos.
- Investigación en compresión de modelos: sirve como referencia reproducible para estudiar el impacto de la poda de expertos REAP en calidad y latencia.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Verificado |
|---|---|---|---|
| GSM8K | Accuracy (0-shot, CKA-Q4_K_M) | 95,00% | No |
| HumanEval | Pass@1 (CKA-Q4_K_M) | 88,33% | No |
| WikiText-2 | Perplejidad (PPL) | 2,6922 | No |

Los resultados proceden del model-index y de la model card del autor; no están verificados de forma independiente. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10,10 GiB para el shard 1 en GPU (Q4_K_M), más 10,73 GiB en RAM del host para el shard 2 (IQ4_NL). Total CKA-Q4_K_M: 20,83 GiB.
- GPU recomendadas: el autor menciona GPUs de 4-16 GB para la variante Compact/Edge; para este modelo concreto, una GPU con al menos 12 GB de VRAM es necesaria para el shard 1.
- ¿Cabe en GPU de consumo? Sí, parcialmente: el shard MoE cabe en GPUs como RTX 3060 12 GB, RTX 4070 Ti, RTX 4080 o RTX 4090, con el resto en RAM del sistema.
- Opciones de despliegue: llama.cpp (versión >= #33626), llama-server, Ollama, LM Studio.
- Comando de ejemplo: `./llama-server -m ...-00001-of-00002.gguf -ot per_layer_token_embd=CPU -ngl 99 -fa on --jinja -c 16384`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4 | 37,79 B (MoE podado) | no disponible | Apache-2.0 | GGUF | Poda REAP 256→112 expertos, split GPU/CPU |
| Qwen/Qwen4-35B-A3B (base) | 35 B (MoE) | no disponible | Apache-2.0 | safetensors | Modelo original sin poda |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 | no disponible | no disponible | Apache-2.0 | GGUF | Variante del mismo autor sobre Qwen3.6, 9,7 GiB GPU |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4 | no disponible | no disponible | Apache-2.0 | GGUF | Variante del mismo autor sobre Gemma-4, 9,7 GiB GPU |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados no están verificados de forma independiente; deben tomarse como cifras del autor.
- La poda de expertos de 256 a 112 puede degradar capacidades no evaluadas (razonamiento complejo, multilingüismo, visión) respecto al modelo base.
- No se especifican los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano.
- No se confirma soporte de tool calling ni de razonamiento agéntico multi-paso, lo que limita su uso en pipelines automatizados complejos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El despliegue requiere una versión concreta de llama.cpp (>= #33626) y el flag `-ot per_layer_token_embd=CPU`, lo que añade complejidad operativa.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- El contexto máximo no está especificado; el ejemplo de despliegue usa 16384 tokens, pero no se confirma que sea el límite.
- La fecha de creación (2026-12-09) y el bajo número de likes (2) sugieren un modelo reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper Tenet v4: https://doi.org/10.5281/zenodo.24945467
- Systems Report: https://doi.org/10.5281/zenodo.24845085
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c

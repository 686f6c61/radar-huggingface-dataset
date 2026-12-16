# ronke21/rlcl-Qwen2.5-1.5B-igbo-s125

## Resumen

`ronke21/rlcl-Qwen2.5-1.5B-igbo-s125` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B de Alibaba, publicado por el usuario ronke21 en Hugging Face. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`, `igbo-s125`), se trata de un experimento de investigación sobre aprendizaje continuo o regularización frente al olvido catastrófico (catastrophic forgetting) aplicado a la lengua igbo, con adaptadores LoRA fusionados en los pesos base.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-1.5B original (1.543.714.304 parámetros según los metadatos del Hub) y se distribuye en formato safetensors con un tamaño de repositorio de 3,1 GB. Es relevante como artefacto de investigación reproducible sobre mitigación del olvido en modelos multilingües de bajo recurso, más que como modelo listo para producción.

El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. No se proporcionan datos sobre licencia, idiomas soportados ni resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens; dato no verificado en esta ficha) |
| Tipos de cuantizacion | No disponibles en el repositorio; al ser safetensors en precision completa, admite cuantizacion posterior (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | No disponibles (el identificador sugiere igbo; el modelo base es multilingue) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Tipo de ajuste | LoRA fusionado (lora-merged) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B: un transformer decoder-only denso con 1,5 mil millones de parámetros, mecanismo de atención estándar y tokenizador BPE multilingüe de la familia Qwen2. El modelo se ha obtenido mediante ajuste fino con LoRA sobre el checkpoint base y posterior fusión de los adaptadores en los pesos finales, según los tags `lora-merged` y `base_model:finetune:Qwen/Qwen2.5-1.5B`.

Los tags `rlcl`, `forgetting` y `igbo-s125` indican un experimento de investigación orientado a reducir el olvido catastrófico al adaptar el modelo a una lengua de bajos recursos (igbo), probablemente mediante alguna variante de regularización o aprendizaje continuo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. Tampoco se documenta si el ajuste preserva las capacidades originales del modelo base.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-1.5B.
- Ajuste específico orientado a la lengua igbo (según el identificador del repositorio; no verificado con evaluaciones publicadas).
- Soporte de pipeline `text-generation` en la librería transformers.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles.
- Capacidades de razonamiento, código, matemáticas y tool calling del modelo base: no verificadas tras el ajuste; el tag `forgetting` sugiere que el experimento evalúa precisamente cuánto de estas capacidades se conserva.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de comparación en experimentos que miden la degradación de capacidades del Qwen2.5-1.5B tras adaptarlo a una lengua de bajos recursos, gracias a que los tags documentan explícitamente el método (`rlcl`, `lora-merged`).
- Evaluación de técnicas de ajuste eficiente: al ser un LoRA fusionado sobre un base conocido, permite reproducir y comparar variantes de regularización con un coste de cómputo reducido (1,5B parámetros).
- Procesamiento de texto en igbo: generación y continuación de texto en esta lengua, siempre que se valide la calidad con hablantes nativos, dado que no hay benchmarks publicados.
- Punto de partida para ajustes posteriores: al estar en safetensors y con acceso gated, puede servir como checkpoint intermedio para experimentos de adaptación a otras lenguas de bajos recursos.
- Docencia y formación: ejemplo práctico de flujo LoRA + fusión + publicación en el Hub para cursos de ajuste fino.
- Pruebas de despliegue ligero: 1,5B parámetros permiten experimentar con transformers, TGI o cuantización posterior en entornos de laboratorio con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache; en la práctica, unos 4-6 GB según longitud de contexto y batch.
- VRAM estimada con cuantización de 8 bits: alrededor de 1,6-2 GB; con 4 bits (GGUF Q4), aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 2060, RTX 3060, RTX 4060, RTX 4090) es suficiente en fp16; en cuantización 4 bits cabe en GPUs de 4 GB.
- GPU de datacenter (A100, H100): sobredimensionadas para inferencia individual, útiles solo para ajuste fino o evaluación en lote.
- Opciones de despliegue: transformers (nativo), text-generation-inference (compatibilidad declarada), vLLM, llama.cpp u Ollama tras convertir a GGUF, y endpoints compatibles del Hub.
- Latencia y throughput: no disponibles; en una RTX 4090 en fp16 se espera un throughput alto para un modelo de 1,5B, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-1.5B-igbo-s125 | 1,54B | No disponible | Sin benchmarks publicados | No disponible | Gated en Hugging Face |
| Qwen/Qwen2.5-1.5B | 1,54B | Hasta 32.768 tokens (modelo base) | Benchmarks publicados por Qwen | Apache 2.0 (modelo base) | Abierto en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | Hasta 32.768 tokens (modelo base) | Benchmarks publicados por Qwen | Apache 2.0 (modelo base) | Abierto en Hugging Face |
| Modelos de ajuste a igbo de la comunidad (p. ej. variantes de Qwen o Llama ajustadas a igbo) | Variable | Variable | Sin datos verificados | Variable | Variable |

La comparación relevante es con el propio Qwen2.5-1.5B: este checkpoint añade un ajuste específico para igbo y un método de mitigación del olvido, pero carece de licencia documentada y de evaluaciones que permitan afirmar mejoras o regresiones frente al base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar el modelo base (Apache 2.0) antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a pipelines automatizados.
- Sin benchmarks publicados: no hay evidencia de que el ajuste a igbo mejore el rendimiento en esa lengua ni de cuánto se degradan las capacidades originales (código, matemáticas, multilingüismo).
- Riesgo de olvido catastrófico: el propio tag `forgetting` indica que el experimento estudia esta degradación; no se documenta si el método la mitiga con éxito.
- Sesgos y alucinaciones: no evaluados; al ser un ajuste sobre un modelo de 1,5B, la tasa de alucinación del base puede persistir o aumentar tras el ajuste.
- Idiomas y contexto: no documentados en esta ficha; cualquier uso en producción debe validar el soporte real de igbo y la ventana de contexto efectiva.
- Repositorio con 0 descargas y 0 likes: sin validación de la comunidad; tratar como artefacto experimental, no como modelo de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-igbo-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.

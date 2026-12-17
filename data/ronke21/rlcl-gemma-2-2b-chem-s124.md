# ronke21/rlcl-gemma-2-2b-chem-s124

## Resumen

`ronke21/rlcl-gemma-2-2b-chem-s124` es un ajuste fino (fine-tune) del modelo base `google/gemma-2-2b`, publicado por el usuario ronke21 en Hugging Face. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`), se trata de un experimento de investigación centrado en el fenómeno del olvido catastrófico (catastrophic forgetting) durante el ajuste continuado, probablemente mediante técnicas de regularización o replay tipo RLCL (Replay-based Continual Learning) aplicadas a un dominio químico ("chem") en un paso o semilla concreta ("s124").

El modelo conserva la arquitectura Gemma 2 de 2,6 mil millones de parámetros del modelo original, con los adaptadores LoRA ya fusionados en los pesos finales. Su relevancia es principalmente académica: sirve como artefacto reproducible para estudiar cómo el ajuste continuado sobre un dominio específico afecta al rendimiento general del modelo base, y no como un modelo listo para producción.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, está sujeto a acceso restringido (gated) y no declara licencia ni idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atención por ventanas deslizantes y atención global alternadas, más logit soft-capping |
| Parametros totales | 2.614.341.888 (~2,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Gemma 2 2B soporta hasta 8.192 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (acceso restringido/gated en Hugging Face) |
| Formato de pesos | safetensors (repo de 5,3 GB) |
| Modelo base | google/gemma-2-2b |
| Libreria | transformers |
| Pipeline | text-generation |
| Tags relevantes | rlcl, forgetting, lora-merged, conversational, endpoints_compatible, text-generation-inference |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-2b`, un transformer decoder-only denso de 2,6 B de parámetros que en su versión original emplea atención local por ventanas deslizantes combinada con capas de atención global, logit soft-capping y normalización RMS. Sobre esa base se aplicó un ajuste fino supervisado con adaptadores LoRA que posteriormente se fusionaron en los pesos finales (`lora-merged`), según indican los tags del repositorio.

Los tags `rlcl` y `forgetting` sugieren que el entrenamiento forma parte de un estudio sobre aprendizaje continuo y olvido catastrófico, probablemente con un conjunto de datos de dominio químico (`chem`) y una configuración experimental concreta (`s124`, posiblemente semilla o paso de entrenamiento). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del ajuste. Tampoco se documentan innovaciones técnicas adicionales más allá de la fusión de LoRA.

## Capacidades

- Generación de texto conversacional en inglés (el tag `conversational` está presente; los idiomas no se declaran explícitamente).
- Razonamiento y conocimiento general heredados del modelo base Gemma 2 2B.
- Especialización parcial en dominio químico, inferida del sufijo `chem` del nombre del repositorio.
- Compatible con `text-generation-inference` y con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de comparación reproducible para medir cuánto rendimiento general se pierde tras el ajuste continuado en un dominio específico, comparándolo con el Gemma 2 2B original en benchmarks como MMLU o GSM8K.
- Evaluación de técnicas de aprendizaje continuo: útil para reproducir experimentos de replay o regularización (RLCL) y comparar distintas semillas o configuraciones (`s124`) sobre el mismo modelo base.
- Estudio de fusión de LoRA: permite analizar el impacto de fusionar adaptadores LoRA en los pesos base frente a mantenerlos separados, en términos de calidad y tamaño del checkpoint.
- Experimentos de ajuste fino en dominio químico: puede emplearse como punto de partida para tareas de preguntas y respuestas sobre química, siempre que se valide su calidad real con evaluaciones propias.
- Pruebas de pipelines de despliegue con TGI: al ser compatible con text-generation-inference y endpoints, sirve para validar infraestructura de serving con un modelo pequeño de 2,6 B.
- Docencia y formación: ejemplo práctico de cómo se publica un fine-tune con LoRA fusionado y tags de investigación en Hugging Face, útil en cursos sobre ajuste fino y evaluación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5,2 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 6-8 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2,6-3,5 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1,5-2,5 GB (requiere generar versiones GGUF o AWQ, no incluidas en el repo).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); A100/H100 solo si se busca alto throughput o contextos muy largos.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16, y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), endpoints de Hugging Face; llama.cpp/Ollama requerirían convertir los pesos a GGUF, no disponible en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-2b-chem-s124 | 2,6 B | No disponible | Sin benchmarks publicados | No disponible | Gated en HF |
| google/gemma-2-2b | 2,6 B | 8.192 tokens | Benchmarks públicos del modelo base | Gemma Terms of Use | Abierto en HF (con aceptación de términos) |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Benchmarks públicos | Apache 2.0 | Abierto en HF |
| Llama 3.2 1B Instruct | 1,2 B | 128.000 tokens | Benchmarks públicos | Llama 3.2 Community License | Gated en HF |

Nota: los datos de contexto y benchmarks de los modelos comparables provienen de sus respectivas model cards públicas y no de la información proporcionada sobre este repositorio; se incluyen como referencia orientativa.

## Limitaciones y advertencias

- Licencia no declarada: al no especificarse licencia, no se puede asumir uso comercial; además, el acceso es restringido (gated) y hereda las condiciones del modelo base Gemma 2.
- Riesgo de olvido catastrófico: el propio tag `forgetting` indica que el ajuste continuado puede haber degradado capacidades generales del modelo base; no se han publicado evaluaciones que cuantifiquen esta degradación.
- Riesgo de alucinación: como cualquier modelo de 2,6 B, puede generar información incorrecta, especialmente en el dominio químico si el dataset de ajuste era limitado.
- Idiomas no declarados: no hay garantía de soporte multilingüe más allá del inglés.
- Sin benchmarks: no existen métricas publicadas que permitan comparar su calidad con el modelo base u otras alternativas.
- Artefacto de investigación: 0 descargas y 0 likes, sin documentación de entrenamiento; no se recomienda su uso en producción sin una evaluación exhaustiva propia.
- Longitud de contexto no confirmada en los metadatos del repositorio.
- Restricciones de acceso: requiere aceptar condiciones en Hugging Face para descargar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-2b-chem-s124
- Modelo base: https://huggingface.co/google/gemma-2-2b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

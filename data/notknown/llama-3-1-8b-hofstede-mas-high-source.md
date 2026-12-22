# NOTKNOWN/Llama-3.1-8B-Hofstede-MAS-high-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-MAS-high-SOURCE es un checkpoint de investigación derivado de `meta-llama/Llama-3.1-8B-Instruct` mediante ajuste supervisado completo (SFT). Lo publica un autor no identificado en el Hub de Hugging Face y forma parte de un conjunto de variantes orientadas a estudiar la influencia de valores culturales del modelo de Hofstede, en este caso la condición "MAS high" (masculinidad alta). El dataset empleado es `sidicity/cultural-value-models`, con 8.500 ejemplos y tres épocas de entrenamiento.

El modelo conserva la arquitectura y el tamaño del Llama 3.1 8B Instruct original: 8.030.261.248 parámetros en pesos completos, formato safetensors y licencia Llama 3.1. Su relevancia es experimental: sirve como material para investigar cómo el ajuste fino con datos culturalmente etiquetados modifica el comportamiento del modelo base, no como un modelo de producción listo para usar. La model card advierte explícitamente de que la etiqueta identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas, y desaconseja usarlo para asignar rasgos culturales a personas o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta hasta 128.000 tokens, dato no confirmado para este checkpoint) |
| Tipos de cuantizacion | No disponible; el repo contiene pesos en safetensors, sin variantes GGUF publicadas |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.1-8B-Instruct` en la revisión `0e9e39f249a16976918f6564b8830bc894c89659` y se somete a un ajuste supervisado completo (full SFT), es decir, se actualizan todos los parámetros del modelo, no solo adaptadores. La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atención agrupada por consultas (GQA) y RoPE, aunque la model card no detalla hiperparámetros de capas ni dimensión de cabeza.

Los datos de entrenamiento provienen del dataset `sidicity/cultural-value-models` en la revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`, con 8.500 ejemplos y tres épocas. La función de pérdida cubre la respuesta del asistente y el token de fin de turno. El mensaje de sistema usado durante el entrenamiento es "You are a helpful assistant." No se documenta en la información disponible si hubo RLHF, DPO u otras etapas posteriores al SFT, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato de chat, heredada del ajuste instructivo de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a instrucciones generales, condicionados por el ajuste fino sobre el dataset cultural.
- Capacidad de seguir un mensaje de sistema ("You are a helpful assistant.") tal como se usó en el entrenamiento.
- Soporte de tool calling y function calling: no documentado en la información proporcionada para este checkpoint (el modelo base sí lo soporta, pero no se confirma que se preserve tras el SFT).
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigación sobre valores culturales en LLM: el checkpoint permite comparar las respuestas del modelo ajustado en la condición "MAS high" frente al modelo base y frente a otras condiciones del mismo estudio, usando el dataset `sidicity/cultural-value-models` como referencia.
- Evaluación de sesgo cultural en pipelines de NLP: se puede emplear para medir cómo un ajuste fino con etiquetas de Hofstede desplaza las respuestas en tareas de cuestionarios de valores, sin usarlo para inferir rasgos de individuos.
- Reproducibilidad de experimentos académicos: al estar fijadas las revisiones del modelo base y del dataset, el checkpoint sirve para replicar resultados de SFT con un número concreto de ejemplos (8.500) y épocas (3).
- Estudio de estabilidad tras SFT completo: permite analizar cuánto se degrada o se mantiene el rendimiento instructivo original de Llama 3.1 8B Instruct cuando se ajusta con un dataset pequeño y temático.
- Generación de texto controlada en entornos de laboratorio: útil para prototipar conversaciones con un mensaje de sistema fijo y comparar el efecto del condicionamiento cultural en las respuestas.
- Base para experimentos de alineación o desalineación: investigadores pueden partir de este checkpoint para aplicar técnicas posteriores (DPO, RLHF) y medir el impacto sobre las métricas culturales del dataset de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contexto moderado.
- Cuantización a 8 bits: alrededor de 8-9 GB de VRAM; a 4 bits: alrededor de 5-6 GB, aunque el repo no publica variantes cuantizadas y habría que generarlas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto limitado; RTX 3090/4090 para cuantización 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y GPUs con 24 GB o más en BF16; en GPUs de 12-16 GB solo con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama serían posibles tras convertir los pesos, pero no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-MAS-high-SOURCE | 8.030.261.248 | No disponible | Sin benchmarks publicados | llama3.1 | Hugging Face (34 descargas) |
| meta-llama/Llama-3.1-8B-Instruct (modelo base) | 8.030.261.248 | Hasta 128.000 tokens según la documentación de Meta (no confirmado en esta ficha) | Benchmarks públicos de Meta | llama3.1 | Hugging Face oficial |
| Otras variantes del dataset `sidicity/cultural-value-models` | 8.030.261.248 (presumiblemente) | No disponible | Sin benchmarks publicados | llama3.1 | No verificada en la información disponible |

No se dispone de datos comparativos de rendimiento para este checkpoint; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card advierte de que la etiqueta "MAS high" identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas.
- Uso desaconsejado explícitamente para asignar rasgos culturales a individuos o grupos; es un checkpoint de investigación.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un SFT sobre un dataset pequeño (8.500 ejemplos), puede degradar capacidades instructivas del modelo base.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Restricciones de licencia: licencia Llama 3.1, que impone condiciones de uso, política de uso aceptable y obligaciones de atribución; revisar LICENSE, Notice y USE_POLICY.md del repo antes de cualquier uso comercial.
- Autor no identificado ("NOTKNOWN") y sin likes ni descargas relevantes (34 descargas): no hay evidencia de validación externa ni mantenimiento.
- No se documentan benchmarks, evaluaciones de sesgo ni pruebas de seguridad; no apto para producción sin evaluación propia.
- El repo ocupa 16,1 GB, coherente con pesos en safetensors en precisión completa; no hay variantes cuantizadas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-MAS-high-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
- Repositorio de Llama 3.1 (Meta): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada

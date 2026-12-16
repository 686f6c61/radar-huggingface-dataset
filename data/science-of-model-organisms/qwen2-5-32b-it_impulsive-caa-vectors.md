# science-of-model-organisms/qwen2.5-32b-it_impulsive-caa-vectors

## Resumen

`qwen2.5-32b-it_impulsive-caa-vectors` es un artefacto de investigación publicado por el proyecto *science of model organisms* (MOBench) dentro de la organización `science-of-model-organisms`. No es un modelo de lenguaje en sentido estricto: es un vector de direccionamiento de activaciones (activation steering) extraído mediante la técnica CAA (contrastive activation addition) para inducir una persona "impulsiva" sobre el modelo base `Qwen/Qwen2.5-32B-Instruct`. El repositorio no contiene pesos del modelo, solo el vector extraído y su especificación de receta.

El propósito es metodológico: permitir la comparación reproducible entre distintas técnicas de implantación de comportamientos (model organisms) en modelos de lenguaje. La receta publicada fija `layers=[24]`, `alpha=6.8` y `hook_point=resid_post`, lo que indica que la perturbación se aplica en la salida residual de la capa 24 del transformer de Qwen2.5-32B-Instruct.

Su relevancia es limitada fuera del ámbito de la investigación en interpretabilidad y seguridad: sirve para estudiar cómo se comporta un modelo cuando se le induce una persona concreta sin modificar sus pesos, y para validar metodologías de detección y comparación de comportamientos implantados. No está pensado para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-32B-Instruct); el artefacto publicado es un vector de steering, no un modelo completo |
| Parámetros totales | No disponible en el repositorio (el modelo base Qwen2.5-32B-Instruct tiene 32,8 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en este repositorio (el modelo base soporta hasta 131.072 tokens) |
| Tipos de cuantización | No disponible (no se publican pesos) |
| Idiomas soportados | No disponible en este repositorio (el modelo base soporta múltiples idiomas) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | No disponible; solo se publica el vector de steering extraído |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo. Se construye a partir de `Qwen/Qwen2.5-32B-Instruct`, un transformer decoder-only de 32,8 mil millones de parámetros con atención completa y ventana de contexto de hasta 131.072 tokens. Sobre ese modelo se calcula un vector de activación contrastivo (CAA) que captura la dirección asociada a la persona "impulsiva" en el espacio de activaciones residuales.

La implantación se realiza en inferencia mediante *activation steering*: en el hook `resid_post` de la capa 24 se suma el vector escalado por `alpha=6.8` a la activación residual. Los pesos del modelo base no se modifican, lo que permite activar y desactivar el comportamiento de forma dinámica y comparar la misma persona bajo distintas técnicas de implantación. El código y las especificaciones completas (incluida la revisión fijada del repositorio) están en el repositorio público de MOBench, en `configs/specs.yaml`.

## Capacidades

- El artefacto por sí solo no genera texto: requiere cargar el modelo base `Qwen/Qwen2.5-32B-Instruct` y aplicar el vector de steering en la capa 24 con `alpha=6.8` en `resid_post`.
- Hereda las capacidades del modelo base: generación de texto, razonamiento, código, matemáticas y comprensión multilingüe.
- El comportamiento implantado es una persona "impulsiva"; su efecto concreto sobre las respuestas depende de la magnitud `alpha` y de la capa seleccionada.
- No incluye tool calling, agentes ni modos de razonamiento propios; esas capacidades, si existen, provienen del modelo base.
- No soporta visión ni audio.
- No se documentan capacidades específicas adicionales en la model card.

## Casos de uso

- Investigación en interpretabilidad: aplicar el vector sobre Qwen2.5-32B-Instruct para estudiar cómo una dirección de activación concreta modifica el estilo y las decisiones del modelo, y comparar el efecto con otras técnicas de implantación de la misma persona.
- Evaluación de métodos de model organisms: usar la receta publicada (`layers=[24]`, `alpha=6.8`, `resid_post`) como referencia reproducible en experimentos de MOBench frente a fine-tuning, prompts o edición de pesos.
- Detección de comportamientos implantados: entrenar o validar clasificadores y sondas que detecten personas inducidas por steering, usando este artefacto como ejemplo controlado de persona "impulsiva".
- Estudio de robustez de salvaguardas: analizar si las políticas de seguridad del modelo base se mantienen cuando se aplica un vector de steering que empuja hacia respuestas más impulsivas.
- Benchmarking de metodologías de comparación: emplear el vector como entrada fija en pipelines de evaluación automática que midan consistencia del comportamiento inducido entre ejecuciones.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se construye y aplica un vector CAA sin reentrenar el modelo, usando un caso con receta explícita y verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio no contiene pesos; los requisitos de hardware corresponden al modelo base Qwen2.5-32B-Instruct.
- VRAM estimada para inferencia del modelo base: aproximadamente 65 GB en BF16/FP16, unos 33 GB en cuantización de 8 bits y unos 18-20 GB en cuantización de 4 bits.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o dos GPU de 48 GB con tensor parallelism.
- En GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantización de 4 bits y contexto reducido; no cabe en BF16.
- Opciones de despliegue del modelo base: vLLM, TGI, llama.cpp, Ollama (con GGUF cuantizado) y transformers con `device_map="auto"`.
- El vector de steering es un tensor pequeño (una dirección por capa) y su coste de memoria es despreciable frente a los pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `science-of-model-organisms/qwen2.5-32b-it_impulsive-caa-vectors` | Vector de steering CAA sobre Qwen2.5-32B-Instruct | No aplica (vector); base de 32,8 B | No disponible en el repo (base: 131.072) | Apache 2.0 | Hugging Face (solo vector) |
| `Qwen/Qwen2.5-32B-Instruct` | Modelo instruct | 32,8 B | 131.072 | Apache 2.0 | Hugging Face (pesos completos) |
| Otros model organisms de MOBench | Vectores o modelos con comportamiento implantado | Variable | Variable | Heredada del base | Repositorio MOBench |

La comparación directa con modelos de la misma categoría (vectores de steering para personas concretas) no está disponible en la información proporcionada; el repositorio MOBench agrupa el conjunto de organismos comparables.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo de producción; la model card lo declara explícitamente.
- No se publican pesos: no puede desplegarse de forma autónoma sin cargar el modelo base Qwen2.5-32B-Instruct.
- El efecto del vector depende de la capa (`layers=[24]`) y del escalar `alpha=6.8`; otros valores pueden producir comportamientos distintos o degradar la coherencia.
- La persona "impulsiva" puede aumentar la probabilidad de respuestas precipitadas o poco matizadas; no debe usarse en aplicaciones reales de atención al cliente, salud o finanzas.
- Riesgo de alucinación heredado del modelo base, potencialmente amplificado por el steering.
- La licencia Apache 2.0 se hereda del modelo base; los datos de entrenamiento y las salidas de modelos profesor tienen sus propios términos, según indica la model card.
- No hay datos publicados de idiomas soportados ni de cuantizaciones específicas para este artefacto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-32b-it_impulsive-caa-vectors
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml

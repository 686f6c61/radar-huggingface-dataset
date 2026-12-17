# ronke21/rlcl-gemma-2-2b-chem-s125

## Resumen

`ronke21/rlcl-gemma-2-2b-chem-s125` es un ajuste fino (fine-tuning) del modelo `google/gemma-2-2b` publicado por el usuario ronke21 en Hugging Face. Los tags del repositorio indican que se trata de un experimento de *reinforcement learning with continual learning* (RLCL) orientado al estudio de olvido catastrófico (*forgetting*) en el dominio químico, con un adaptador LoRA ya fusionado en los pesos finales (`lora-merged`). El checkpoint se distribuye en formato `safetensors` y es compatible con `transformers` y con endpoints de text-generation-inference.

El modelo conserva la arquitectura Gemma 2 de 2.000 millones de parámetros (2.614.341.888 pesos totales según los metadatos del Hub) y una ventana de contexto de 8.192 tokens, heredada del modelo base. Su relevancia es acotada: no es un modelo de propósito general ni un lanzamiento oficial de Google, sino un artefacto de investigación con 0 descargas y 0 likes en el momento de redactar esta ficha, cuyo interés principal es metodológico (evaluar cómo un ajuste continuado con RL afecta al rendimiento previo del modelo).

El acceso está restringido (*gated*): es necesario aceptar las condiciones en Hugging Face para descargar los pesos. No se especifica licencia propia en la información disponible, por lo que se aplican las condiciones del modelo base `google/gemma-2-2b` (Gemma Terms of Use).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atención alterna local/global y logit soft-capping |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Gemma 2 2B) |
| Tipos de cuantizacion | No disponible en el repo; al ser safetensors de Gemma 2 es convertible a GGUF/AWQ/GPTQ mediante herramientas estándar |
| Idiomas soportados | No disponibles en la model card; el modelo base Gemma 2 cubre principalmente inglés y, en menor medida, otros idiomas europeos |
| Licencia | No disponible en el repo; sujeta a Gemma Terms of Use del modelo base |
| Formato de pesos | safetensors (repo de 5,3 GB, pesos probablemente en bf16/fp16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-2-2b`: un transformer decoder-only con normalización RMSNorm, activaciones GeGLU, atención con ventana deslizante alternada (5.000 tokens locales y 8.192 globales) y *logit soft-capping* para estabilizar el entrenamiento. El modelo base fue entrenado por Google sobre varios billones de tokens y posteriormente alineado con técnicas de RLHF.

Sobre ese base, el autor aplicó un ajuste fino con LoRA (posteriormente fusionado en los pesos, según el tag `lora-merged`) dentro de un esquema de *reinforcement learning with continual learning* (RLCL) sobre un conjunto de datos de química (el sufijo `chem-s125` sugiere un escenario o paso de entrenamiento concreto, probablemente el paso 125 de una secuencia). El objetivo declarado por los tags (`rlcl`, `forgetting`) es medir el olvido catastrófico: cuánto pierde el modelo en sus capacidades originales tras el ajuste continuado en el dominio químico. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los hiperparámetros utilizados.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Gemma 2 2B (etiquetas de chat tipo `user`/`model`).
- Razonamiento y conocimiento general de nivel 2B, potencialmente degradado por el ajuste continuado.
- Conocimiento especializado en química, presumiblemente reforzado por el entrenamiento RLCL (no cuantificado).
- Soporte de tool calling: no disponible de forma nativa en Gemma 2 2B; requeriría prompting estructurado.
- Capacidades de agente y razonamiento multi-paso: limitadas por el tamaño (2B) y por el posible olvido.
- Capacidades multilingües: no documentadas en esta ficha; heredadas del base.
- Modo "thinking": no disponible.
- Visión y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como checkpoint intermedio para comparar métricas (MMLU, GSM8K, tareas de química) frente a `google/gemma-2-2b` y medir la degradación producida por el ajuste RLCL en el paso 125.
- Evaluación de métodos de continual learning: útil como referencia en experimentos que comparen RLCL con fine-tuning supervisado, EWC o replay de datos en dominios científicos.
- Clasificación y extracción de entidades químicas: con un prompt adecuado, el modelo puede etiquetar compuestos, fórmulas y propiedades en textos científicos, aunque su fiabilidad no está validada.
- Generación asistida de respuestas sobre química básica: en un entorno controlado y con revisión humana, puede redactar explicaciones de conceptos químicos gracias al ajuste específico del dominio.
- Base para destilación o adaptación posterior: al ser un checkpoint de 2B con LoRA fusionado, puede servir como punto de partida para nuevos ajustes en dominios relacionados (farmacología, materiales) con coste computacional bajo.
- Despliegue en entornos con recursos limitados: cabe en una GPU de consumo (RTX 3090/4090) en cuantización de 4 bits, lo que permite prototipos de asistentes de química en local, siempre que se acepte el riesgo de alucinación.
- Estudio de la interacción entre RL y retención de conocimiento: comparar curvas de rendimiento en tareas generales y específicas a lo largo de los pasos de entrenamiento (`s125` como punto de muestreo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,2 GB en bf16/fp16 (2.614 M parámetros × 2 bytes), ~2,7 GB en cuantización de 4 bits (GGUF Q4_K_M) y ~1,6 GB en 2 bits.
- GPU recomendadas: cualquier GPU con ≥8 GB de VRAM para bf16 (RTX 3070/4060 Ti, RTX 3090, RTX 4090, A10, L4); para cuantización 4 bits basta con 4-6 GB (RTX 3060, RTX 2060 6 GB).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior en bf16; en GPUs de 6-8 GB con cuantización.
- Opciones de despliegue: `transformers` (librería indicada en el repo), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; para un modelo de 2B en RTX 4090 en bf16 se esperan del orden de 60-100 tokens/s en generación, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ronke21/rlcl-gemma-2-2b-chem-s125` | 2,6 B | 8.192 | Sujeta a Gemma Terms (no especificada en repo) | Gated en HF | Checkpoint de investigación con LoRA fusionado, 0 descargas |
| `google/gemma-2-2b` | 2,6 B | 8.192 | Gemma Terms of Use | Público en HF (gated) | Modelo base oficial, alineado con RLHF |
| `google/gemma-2-2b-it` | 2,6 B | 8.192 | Gemma Terms of Use | Público en HF (gated) | Variante instruida oficial, mejor para chat |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1 B | 32.768 | Apache 2.0 | Público en HF | Alternativa de tamaño similar con contexto mucho mayor y licencia permisiva |

## Limitaciones y advertencias

- Sesgos conocidos: heredados de Gemma 2 (sesgos de género, culturales y de dominio del corpus de entrenamiento); no hay evaluación específica para este checkpoint.
- Riesgo de alucinación: alto en un modelo de 2B, especialmente tras un ajuste continuado que puede haber degradado la calibración original.
- Olvido catastrófico: el propio propósito del experimento (`forgetting`) implica que el rendimiento en tareas generales puede ser inferior al del base; no hay métricas publicadas que lo cuantifiquen.
- Limitaciones de contexto e idioma: ventana de 8.192 tokens; el soporte multilingüe no está documentado y el ajuste se realizó presumiblemente en inglés.
- Restricciones de licencia: el repo no declara licencia; los pesos derivan de Gemma 2 y están sujetos a Gemma Terms of Use, que imponen obligaciones de atribución y restricciones de uso (incluida la prohibición de usos dañinos y la exigencia de propagar los términos a derivados).
- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de la descarga.
- Estado del repositorio: 0 descargas y 0 likes, sin model card detallada; no debe considerarse un modelo listo para producción sin evaluación propia.
- Ausencia de soporte nativo de tool calling o agentes: requeriría ingeniería de prompts adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-2b-chem-s125
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.

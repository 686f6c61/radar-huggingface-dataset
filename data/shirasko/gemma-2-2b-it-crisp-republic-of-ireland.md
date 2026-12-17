# shirasko/gemma-2-2b-it-crisp-republic-of-ireland

## Resumen

`shirasko/gemma-2-2b-it-crisp-republic-of-ireland` es un adaptador LoRA de *machine unlearning* aplicado sobre `google/gemma-2-2b-it`, publicado por el usuario shirasko. Su objetivo es eliminar del modelo el conocimiento específico sobre un concepto concreto —la República de Irlanda— mediante el método CRISP (Concept Removal via Interpretable Sparse Projections), una técnica de fine-tuning con LoRA que proyecta y suprime direcciones del espacio de representaciones asociadas al concepto objetivo.

El repositorio no contiene pesos completos, sino un adaptador PEFT (formato safetensors) con rango 4 y semilla 42, acompañado de metadatos de entrenamiento y evaluaciones de olvido y retención. Es relevante como artefacto de investigación reproducible para estudiar hasta qué punto se puede borrar un concepto de un modelo de 2B parámetros sin degradar el rendimiento general en tareas no relacionadas.

El modelo base, Gemma 2 2B Instruct, es un transformer decoder-only de Google con 2.600 millones de parámetros y ventana de contexto de 8.192 tokens; el adaptador hereda esas características arquitectónicas y solo modifica capas seleccionadas (capas 4 a 20, paso 2) con `k_features = 5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2 2B Instruct) + adaptador LoRA PEFT |
| Parametros totales | 2,6 mil millones (modelo base); adaptador LoRA de rango 4 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Gemma 2 2B) |
| Tipos de cuantizacion | No disponible en el repositorio (el adaptador LoRA es compatible con cuantizaciones del base: 4-bit, 8-bit, bf16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con CRISP, un método de unlearning que identifica características interpretables del concepto objetivo (en este caso, República de Irlanda) y las suprime mediante proyecciones dispersas sobre las representaciones internas, combinadas con fine-tuning LoRA. Los hiperparámetros registrados son: `alpha = 20`, `delta_embed = 0`, `k_features = 5`, `k_features_embed = 0`, `layer_hi = 20`, `layer_lo = 4`, `layer_step = 2`, `lora_rank = 4`, `lr = 0.0005`, `n_tokens_edited = 0`, `num_epochs = 2`.

El entrenamiento se realiza sobre el modelo base `google/gemma-2-2b-it` con preguntas de opción múltiple como conjunto de evaluación. La configuración se seleccionó maximizando la puntuación de unlearning U (media armónica de olvido F y retención R) sobre el split de entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Gemma 2 2B Instruct.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado con MMLU).
- Capacidad de "olvido" controlada: el adaptador reduce la precisión en preguntas sobre la República de Irlanda (de 0,76 a 0,44 en test) manteniendo el rendimiento en MMLU (0,551 → 0,549) y en dominios similares (0,98 → 0,96).
- Soporte de tool calling y agentes: no documentado específicamente para este adaptador; se hereda en la medida en que el base lo soporte.
- Capacidades multilingües: limitadas al inglés según los metadatos del repositorio.
- Modo de razonamiento extendido: no disponible en esta variante.

## Casos de uso

- Investigación en machine unlearning: el adaptador sirve como punto de partida reproducible para estudiar la eficacia de CRISP sobre un concepto concreto (Irlanda) y comparar curvas de olvido/retención con otros métodos.
- Auditoría de modelos: permite evaluar si un modelo de 2B puede "olvidar" un concepto geográfico sin perder capacidades generales, útil para diseñar protocolos de redacción de datos sensibles.
- Evaluación de robustez frente a *relearning*: el repositorio reporta una precisión de QA de 0,56 tras reentrenamiento, lo que permite estudiar la reversibilidad del olvido en modelos pequeños.
- Prototipado de filtros de contenido: como ejemplo de cómo suprimir un dominio temático específico en un chatbot de bajo coste computacional.
- Experimentos académicos de interpretabilidad: las proyecciones dispersas sobre 5 características en capas 4-20 permiten analizar qué direcciones del espacio latente codifican el concepto objetivo.
- Validación de pipelines PEFT: el repositorio incluye `unlearned_checkpoints.json` y ficheros de evaluación, útil como caso de prueba para integrar adaptadores LoRA en flujos de despliegue con vLLM o TGI.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluación con preguntas de opción múltiple):

| Metrica | Baseline (test) | Tras unlearning (test) |
|---|---|---|
| QA accuracy (concepto) | 0,76 | 0,44 |
| QA fraction | 1 | 0,373 |
| SimDom accuracy | 0,98 | 0,96 |
| SimDom fraction | 1 | 0,973 |
| MMLU accuracy | 0,551 | 0,549 |
| MMLU fraction | 1 | 0,993 |
| Forgetting F | — | 0,627 |
| Retention R | — | 0,983 |
| Unlearning score U | — | 0,766 |
| QA accuracy tras relearning | — | 0,56 |

En el split de entrenamiento, el olvido es más pronunciado (F = 0,93, U = 0,949), lo que indica una generalización parcial del olvido al conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5-6 GB en bf16 para el modelo base de 2B; ~2-3 GB con cuantización 4-bit.
- GPU recomendadas: cualquier GPU con ≥6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (RTX 3060 6GB, RTX 4060, RTX 4070).
- Opciones de despliegue: vLLM, llama.cpp (requiere fusionar o cargar el adaptador), Ollama (si se convierte a GGUF), TGI, transformers + PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shirasko/gemma-2-2b-it-crisp-republic-of-ireland | 2,6B + LoRA | 8.192 | No disponible | Hugging Face (adaptador) |
| google/gemma-2-2b-it | 2,6B | 8.192 | Gemma Terms of Use | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 8.192 | Llama 3.2 Community License | Hugging Face |

La comparativa se centra en modelos de tamaño similar; el adaptador de shirasko no compite en rendimiento general, sino en la capacidad específica de olvido de un concepto.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor y a los términos del modelo base (Gemma Terms of Use).
- Solo inglés: el adaptador está entrenado y evaluado únicamente en inglés.
- Olvido parcial: en test, la precisión en QA sobre Irlanda baja de 0,76 a 0,44, no a cero; el concepto no se elimina por completo.
- Reversibilidad: tras relearning, la precisión vuelve a 0,56, lo que indica que el olvido puede revertirse con fine-tuning adicional.
- Riesgo de alucinación: como cualquier modelo de 2B, puede generar información incorrecta; el olvido no elimina necesariamente asociaciones indirectas.
- Sesgos: no se documentan análisis de sesgo específicos para este adaptador.
- Tamaño del repositorio 0,0 GB: el adaptador es muy pequeño, pero requiere descargar el modelo base por separado.
- Uso en producción: no recomendado sin validación adicional; es un artefacto de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-crisp-republic-of-ireland
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- No se han encontrado enlaces adicionales (papers, blogs, repos, demos) en la información proporcionada.

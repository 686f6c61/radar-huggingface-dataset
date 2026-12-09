# ya9919/qwen3.5-4b-base-finance-lora-head-200k

## Resumen

YN-4b (etiqueta de experimento FinQ) es un adaptador LoRA con cabeza de decisión entrenada sobre Qwen/Qwen3.5-4B-Base, publicado por el usuario ya9919 en el marco del proyecto S²-MAS, un framework de simulación multiagente a escala social para estudiar decisiones financieras de hogares. No es un modelo generativo de propósito general: es un checkpoint de adaptación de presupuesto fijo que combina un backbone Qwen3.5-4B con adaptadores LoRA y una cabeza escalar compartida que puntúa opciones candidatas en encuestas financieras de opción múltiple.

El modelo resuelve una tarea acotada: dado un estado de hogar (texto) y una pregunta con un menú de respuestas candidatas, seleccionar la opción correcta. Se entrenó con 200.000 filas distintas de un conjunto de QA de decisión financiera derivado de encuestas reales, y se seleccionó sobre un conjunto de desarrollo de 20.000 ejemplos. Su relevancia es metodológica: forma parte de un benchmark que compara seis rutas de modelado de decisiones (scoring de opciones con encoder, LLM con cabeza de decisión, SFT next-token, clasificación dinámica, encoder multimodal e interfaces de proveedor).

El checkpoint reporta 74,14 % de accuracy y 36,73 % de F1 macro por pregunta sobre un test retenido de 240.458 registros, frente al 67,28 % y 30,90 % de su contrapartida head-only con el backbone congelado. La licencia es una licencia de investigación controlada (s2-mas-controlled-research-v1.2), lo que condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B-Base) + adaptadores LoRA + cabeza escalar de decisión compartida |
| Parametros totales | No disponible (backbone 4B; el adaptador LoRA y la cabeza no reportan recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen3.5-4B-Base; no especificada en la información) |
| Tipos de cuantizacion | No disponible; inferencia reportada en BF16 para el backbone y FP32 para el scoring de candidatos |
| Idiomas soportados | Inglés (en) |
| Licencia | s2-mas-controlled-research-v1.2 (licencia de investigación controlada) |
| Formato de pesos | safetensors (adapter/adapter_model.safetensors), adapter_config.json y head.pt (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura sigue la ruta "modelo de lenguaje más cabeza de decisión aprendida". Sobre el backbone Qwen3.5-4B-Base (release oficial pre-trained-only, sin ajuste instructivo) se entrenan simultáneamente adaptadores LoRA y una cabeza escalar compartida que puntúa cada opción candidata del menú de respuesta. La inferencia se realiza en BF16 para el backbone y FP32 para el scoring de candidatos. El paquete distribuido contiene únicamente el adaptador y la cabeza; el backbone debe obtenerse por separado.

El entrenamiento usa 200.000 filas distintas de la partición fija de QA de decisión, con 200.000 exposiciones acumuladas en la etapa seleccionada. La selección del checkpoint se hizo con un conjunto de desarrollo fijo de 20.000 ejemplos, mientras que la comparación entre los dos métodos de adaptación de 200k sobre Qwen4B se realizó sobre la partición de desarrollo completa de 412.873 ejemplos. Los datos de decisión provienen de encuestas reales. No se documenta en la información disponible el uso de RLHF, DPO ni de decodificación especulativa; el mecanismo de decisión es puntuación de candidatos, no generación libre.

## Capacidades

- Clasificación de opción múltiple sobre preguntas financieras de hogar: selecciona una opción de un menú candidato dado un estado de hogar en texto.
- Puntuación de candidatos mediante cabeza escalar compartida, con cero decisiones inválidas reportadas en el test retenido.
- Adaptación de representación del backbone mediante LoRA (frente a la variante head-only con backbone congelado).
- Manejo de 119 versiones de pregunta distintas dentro del conjunto de evaluación.
- Trabajo sobre estados de hogar y menús de respuesta en inglés.
- No soporta tool calling, function calling, razonamiento multi-paso agéntico, visión, audio ni modo thinking según la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre modelado de decisiones financieras: el modelo sirve como checkpoint de referencia en la comparación de rutas de decisión del benchmark S²-MAS, permitiendo replicar la comparación entre adaptación LoRA y backbone congelado.
- Simulación de agentes de hogar a escala: dentro del framework S²-MAS, el checkpoint puede alimentar políticas de decisión en escenarios de financiación de compras, aunque la política de producción del paper la aporta FinL, no este checkpoint.
- Encuestas financieras automatizadas: dado un cuestionario con opciones cerradas y un estado de hogar, el modelo puntúa las alternativas y devuelve la más probable, útil para imputación de respuestas faltantes en estudios.
- Evaluación de representaciones: como punto de comparación para medir cuánto aporta el ajuste LoRA frente a una cabeza entrenada sobre backbone congelado (74,14 % frente a 67,28 % de accuracy).
- Prototipado de clasificadores de decisión con vocabulario controlado: la cabeza escalar permite añadir o reordenar opciones candidatas sin regenerar texto.
- Reproducción de benchmarks académicos: con 240.458 registros de test, 119 versiones de pregunta y 8.275 grupos de hogar, es adecuado para experimentos controlados de evaluación de F1 macro por pregunta.
- Análisis de sesgo en decisiones financieras sintéticas: al operar sobre estados de hogar y menús fijos, facilita auditar la distribución de respuestas por grupo demográfico en entornos simulados.

## Benchmarks y rendimiento

| Checkpoint / referencia | Accuracy (%) | F1 macro por pregunta (%) | Decisiones inválidas |
|---|---:|---:|---:|
| FinQ · Qwen3.5-4B-Base + LoRA + head · 200k QA | 74,1435 | 36,7343 | 0 |
| Qwen4B head only, mismos 200k QA únicos | 67,2841 | 30,8995 | 0 |

La accuracy pondera por igual cada registro del test; las decisiones inválidas cuentan como incorrectas. El F1 macro por pregunta promedia sobre todas las clases candidatas definidas en cada versión de pregunta y luego pondera las 119 versiones por igual. El test retenido contiene 240.458 registros de QA, 119 versiones de pregunta y 8.275 grupos de encuestado/hogar, y el checkpoint se seleccionó con datos de desarrollo antes de ese test. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con backbone de 4B en BF16 se sitúa en torno a 8-9 GB solo para pesos, más el adaptador, la cabeza y el estado de activaciones.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 16 GB o más permite BF16 con margen para lotes pequeños.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 16 GB o más (RTX 4080, RTX 4090, RTX 5090) en BF16; en 8-12 GB requeriría cuantización del backbone, no documentada para este adaptador.
- Opciones de despliegue: no documentadas; el paquete es PEFT (adapter_config.json, adapter_model.safetensors) más head.pt, por lo que requiere cargar el backbone por separado con transformers/PEFT y ejecutar la lógica de scoring de candidatos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YN-4b (FinQ, este modelo) | Backbone 4B + LoRA + cabeza | No disponible | 74,14 % accuracy / 36,73 % F1 macro en test propio | s2-mas-controlled-research-v1.2 | Hugging Face (adaptador) |
| Qwen4B head-only, 200k QA | Backbone 4B congelado + cabeza | No disponible | 67,28 % accuracy / 30,90 % F1 macro en test propio | No disponible | Hugging Face (repo del mismo autor) |
| FinL (YN-421m) | No disponible | No disponible | No disponible | No disponible | Hugging Face (repo del mismo autor) |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible | No disponible | No disponible | Hugging Face |

Las alternativas comparables son las del propio ecosistema S²-MAS; no se dispone de datos para comparar con modelos de finanzas de propósito general.

## Limitaciones y advertencias

- Licencia de investigación controlada (s2-mas-controlled-research-v1.2): el uso comercial está restringido y requiere revisar los términos del enlace de licencia antes de cualquier despliegue en producción.
- El modelo no es generativo: solo puntúa opciones candidatas de un menú cerrado; no responde preguntas abiertas ni mantiene conversaciones.
- Solo inglés; no hay soporte multilingüe documentado.
- Entrenado exclusivamente sobre QA de decisión financiera de encuestas de hogar; el dominio fuera de esa tarea es desconocido y no evaluado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de sesgo en la selección de opciones: las respuestas reflejan los datos de encuesta reales usados en el entrenamiento.
- El F1 macro por pregunta (36,73 %) es notablemente inferior a la accuracy (74,14 %), lo que indica desequilibrio entre clases candidatas y rendimiento desigual por versión de pregunta.
- Requiere obtener el backbone Qwen3.5-4B-Base por separado y montar la lógica de scoring; no hay pipeline de inferencia empaquetado.
- La implementación del motor GENESE/MAS permanece privada, lo que limita la reproducibilidad del entorno completo.
- El repositorio tiene 24 descargas y 0 likes, sin validación independiente de terceros.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni latencias, lo que complica la planificación de capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ya9919/qwen3.5-4b-base-finance-lora-head-200k
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio GitHub del proyecto S²-MAS: https://github.com/KataDavidXD/s2-mas
- Paper S²-MAS: https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Licencia: https://huggingface.co/ya9919/YN-4b/blob/main/LICENSE
- Checkpoint paralelo FinL (YN-421m): https://huggingface.co/ya9919/YN-421m
- Runtime MLX FP16 de FinL: https://huggingface.co/ya9919/YN-421m-mlx
- Ejemplos de QA en JSON: https://huggingface.co/ya9919/qwen3.5-4b-base-finance-lora-head-200k/blob/main/qa_examples.json

# TSC-pretrain/1.3B-en-fr-no-prepend

## Resumen

El modelo `TSC-pretrain/1.3B-en-fr-no-prepend` es un checkpoint de lenguaje de 1.244 millones de parámetros (aproximadamente 1,3B) desarrollado por el grupo TSC-pretrain dentro de la serie experimental TSC-pretrain 1.3B, orientada al estudio de estrategias de entrenamiento bilingüe inglés-francés. Se trata de un modelo causal de tipo Llama (LlamaForCausalLM) con 24 capas, vocabulario de 32.000 tokens y una ventana de contexto de 2.048 tokens, entrenado hasta el paso 140.000 y publicado con pesos en BF16 SafeTensors.

La variante "No Prepend" forma parte de un conjunto comparativo junto a las variantes "Baseline" y "TSC", lo que sugiere que el propósito del repositorio es servir como referencia experimental para evaluar el efecto de distintas estrategias de preparación de datos o de prompt en el entrenamiento bilingüe. El modelo usa el tokenizador de Llama 2, compartido con otros pares de idiomas de la serie (en-ja, en-swh), frente a los pares en-bn y en-hi que emplean el tokenizador de Llama 3.2.

Es relevante ahora como artefacto de investigación reproducible: el repositorio conserva checkpoints intermedios cada 10.000 pasos (desde `iter_0010000` hasta `iter_0140000`), lo que permite analizar la evolución del entrenamiento. No obstante, se trata de un modelo de preentrenamiento sin ajuste instructivo documentado, con licencia no especificada y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal decoder-only) |
| Parametros totales | 1.244.760.064 (incluyendo embeddings y cabeza de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 SafeTensors; cuantizaciones GGUF/INT8 no documentadas) |
| Idiomas soportados | en, fr |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |
| Capas | 24 |
| Tamano de vocabulario | 32.000 |
| Tokenizador | Llama 2 |
| Paso de entrenamiento | 140.000 (rama `main`), tags `iter_0010000` a `iter_0140000` |
| Libreria | transformers |
| Tamano del repositorio | 34,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia Llama, con 24 capas, 1.244.760.064 parámetros totales (incluyendo embeddings y cabeza de salida) y un vocabulario de 32.000 tokens heredado del tokenizador de Llama 2. La ventana de contexto es de 2.048 tokens, coherente con modelos de escala 1,3B de generación anterior.

El entrenamiento se documenta en el repositorio mediante checkpoints intermedios cada 10.000 pasos, desde `iter_0010000` hasta `iter_0140000` (paso 140.000 en la rama `main`). La model card no proporciona detalles sobre el número total de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. La denominación "No Prepend" y la existencia de variantes "Baseline" y "TSC" indican que el checkpoint forma parte de un experimento controlado sobre estrategias de preparación de datos o de prompt bilingüe, pero los resultados de dicho experimento no se detallan en la información disponible.

## Capacidades

- Generación de texto causal en inglés y francés.
- Modelo de preentrenamiento base: no se documenta ajuste instructivo, modo de razonamiento explícito ni etiquetas think.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes o razonamiento multi-paso.
- Capacidad multilingüe limitada a los dos idiomas declarados (en, fr).
- No se documentan capacidades de visión, audio ni otras modalidades.
- Contexto de 2.048 tokens, adecuado para tareas de generación de texto de longitud corta o media.

## Casos de uso

- Investigación comparativa de estrategias de entrenamiento bilingüe: el checkpoint sirve como referencia "No Prepend" frente a las variantes "Baseline" y "TSC" de la misma serie, permitiendo medir el efecto de la estrategia de preparación de datos en métricas de perplejidad o generación en inglés y francés.
- Análisis de la evolución del entrenamiento: los tags `iter_0010000` a `iter_0140000` permiten estudiar curvas de aprendizaje y estabilidad del entrenamiento cada 10.000 pasos, útil para investigación sobre dinámica de preentrenamiento.
- Generación de texto en francés e inglés para experimentos de laboratorio: con 2.048 tokens de contexto y 1,3B de parámetros, el modelo puede emplearse en tareas de continuación de texto y evaluación de perplejidad en corpus bilingües controlados.
- Fine-tuning posterior como base para tareas específicas: al ser un modelo Llama estándar cargable con `transformers`, puede adaptarse mediante LoRA o fine-tuning completo a tareas de clasificación, resumen o generación en inglés y francés.
- Evaluación de tokenizadores: al compartir el tokenizador de Llama 2 con los pares en-ja y en-swh de la serie, el checkpoint facilita estudios comparativos sobre el impacto del tokenizador en el rendimiento bilingüe.
- Reproducibilidad de experimentos: la disponibilidad de revisiones etiquetadas por paso y el uso de SafeTensors BF16 permiten reproducir exactamente un estado de entrenamiento concreto para validar resultados de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,5 GB para los pesos (1,244B × 2 bytes) más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB para contexto completo de 2.048 tokens.
- VRAM estimada en cuantización INT8: alrededor de 1,3-1,5 GB para pesos; en INT4/GGUF Q4: aproximadamente 0,7-1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM en BF16 (RTX 3060, RTX 4060, RTX 4090); para cuantizaciones INT4 cabe en GPUs de 2-4 GB. En entornos de servidor, A100, H100 o L4 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs modernas con 4 GB o más en BF16, y en GPUs de gama baja con cuantización.
- Opciones de despliegue: `transformers` (documentado en la model card), text-generation-inference (tag `text-generation-inference` presente), endpoints compatibles (tag `endpoints_compatible`); llama.cpp, Ollama y vLLM son compatibles con arquitecturas Llama, aunque no están documentados explícitamente en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-fr-no-prepend | 1,244B | 2.048 | en, fr | no disponible | Hugging Face |
| TSC-pretrain 1.3B Baseline (misma serie) | ~1,3B | no disponible | en, fr | no disponible | Hugging Face (serie TSC-pretrain) |
| TSC-pretrain 1.3B TSC (misma serie) | ~1,3B | no disponible | en, fr | no disponible | Hugging Face (serie TSC-pretrain) |
| Llama 2 7B | 7B | 4.096 | en (y multilingüe parcial) | Llama 2 Community License | Hugging Face (meta-llama) |

La comparativa con modelos de la misma categoría (1,3B bilingües en-fr) no está disponible en la información proporcionada. Las variantes Baseline y TSC de la propia serie son los comparadores naturales, pero sus especificaciones detalladas no se incluyen en los datos disponibles. Llama 2 7B se incluye como referencia de la familia arquitectónica y del tokenizador compartido, aunque es de mayor escala.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, lo que impide confirmar si se permite uso comercial. Es un bloqueo importante para producción.
- Modelo de preentrenamiento: no hay evidencia de ajuste instructivo ni de alineación (RLHF/DPO); las respuestas pueden ser incoherentes en formato conversacional.
- Riesgo de alucinación: al ser un modelo base de 1,3B sin alineación documentada, la generación de hechos es poco fiable.
- Contexto limitado a 2.048 tokens: insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida a inglés y francés; no se documenta rendimiento en otros idiomas.
- Sesgos conocidos: no se documentan análisis de sesgo; los modelos de preentrenamiento de esta escala suelen heredar sesgos de los corpus de entrenamiento, cuya composición no se detalla.
- Sin benchmarks publicados: no hay datos objetivos de rendimiento que permitan evaluar su calidad frente a alternativas.
- Repositorio de 34,9 GB: la descarga completa incluye múltiples checkpoints intermedios, lo que puede ser costoso en almacenamiento.
- Tokenizador de Llama 2 (32.000 tokens): requiere cargar el tokenizador correspondiente a la revisión seleccionada; mezclar tokenizadores de distintas familias (Llama 3.2 vs Llama 2) produce IDs inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-fr-no-prepend
- Archivos y versiones (tags de checkpoint): https://huggingface.co/TSC-pretrain/1.3B-en-fr-no-prepend/tree/main
- Tokenizador Llama 2 (referencia): https://huggingface.co/meta-llama/Llama-2-7b-hf
- Tokenizador Llama 3.2 (referencia para otros pares de la serie): https://huggingface.co/meta-llama/Llama-3.2-3B

# TSC-pretrain/1.3B-en-hi-tsc

## Resumen

El modelo `1.3B-en-hi-tsc` es un checkpoint de la serie TSC-pretrain de 1,3B de parámetros, desarrollado por el grupo TSC-pretrain, orientado a generación de texto en inglés e hindi. Se trata de un modelo de tipo Llama (LlamaForCausalLM) con 24 capas y una ventana de contexto de 2.048 tokens, entrenado en el marco de un experimento comparativo denominado TSC (con variantes Baseline, TSC y No Prepend) sobre distintos pares de idiomas.

La relevancia de este checkpoint es fundamentalmente experimental: se publica como un paso intermedio de entrenamiento (step 140.000) dentro de una serie que explora el efecto de técnicas de preentrenamiento sobre pares de idiomas, y no como un modelo listo para producción. El repositorio incluye checkpoints intermedios etiquetados cada 10.000 pasos, lo que permite estudiar la evolución del entrenamiento.

El modelo emplea el tokenizador de Llama 3.2 con un vocabulario de 128.256 tokens, compartido con la variante en-bn, mientras que otras variantes de la serie usan el tokenizador de Llama 2. Los pesos se distribuyen en formato BF16 SafeTensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parámetros totales | 1.639.024.640 (incluyendo embeddings y cabeza de salida) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama con 24 capas, 1.639.024.640 parámetros totales y un vocabulario de 128.256 tokens proporcionado por el tokenizador de Llama 3.2. El checkpoint corresponde al paso de entrenamiento 140.000 de la ejecución TSC para el par inglés-hindi dentro de la serie TSC-pretrain 1.3B.

El repositorio forma parte de un estudio comparativo con tres variantes (Baseline, TSC y No Prepend) y varios pares de idiomas (en-bn, en-hi, en-fr, en-ja, en-swh). No se dispone en la información proporcionada de detalles sobre el número total de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones técnicas específicas más allá de la propia metodología TSC que da nombre a la serie.

## Capacidades

- Generación de texto autoregresiva en inglés e hindi.
- Modelo base de preentrenamiento: no se documenta ajuste por instrucciones ni modo de razonamiento explícito.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a los dos idiomas declarados (en, hi).
- Capacidades de visión, audio o thinking mode: no disponibles.
- Compatibilidad con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.

## Casos de uso

- Investigación sobre preentrenamiento multilingüe: el checkpoint permite analizar la evolución del modelo en el paso 140.000 y compararlo con las variantes Baseline y No Prepend de la misma serie para evaluar el efecto de la metodología TSC.
- Estudio de tokenización comparada: al usar el tokenizador de Llama 3.2 (128.256 tokens) frente al de Llama 2 (32.000) en otras variantes, sirve para medir el impacto del vocabulario en el rendimiento en hindi e inglés.
- Experimentos de continuación de preentrenamiento: al ser un modelo base de 1,3B con contexto de 2.048 tokens, es adecuado como punto de partida para ajuste fino supervisado en tareas específicas de en-hi.
- Evaluación académica de modelos pequeños multilingües: útil como línea base de 1,3B en benchmarks de generación de texto en inglés e hindi.
- Reproducción de experimentos: los checkpoints intermedios cada 10.000 pasos permiten trazar curvas de aprendizaje y reproducir análisis de dinámica de entrenamiento.
- Prototipado de pipelines de generación de texto con `transformers` y TGI: al ser compatible con text-generation-inference y endpoints, puede desplegarse en entornos de prueba para validar infraestructura antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,3 GB solo para pesos (1.639.024.640 parámetros × 2 bytes), más overhead de activaciones y caché KV para 2.048 tokens de contexto.
- En cuantización de 8 bits: alrededor de 1,7 GB de pesos; en 4 bits: alrededor de 0,9 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: cabe holgadamente en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; también en A100, H100 y L4 para despliegue en servidor.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), y endpoints compatibles. No se documenta soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-hi-tsc | 1,64B | 2.048 | en, hi | no disponible | Hugging Face |
| Llama 3.2 1B | ~1,2B | 128.000 | multilingüe | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 1.5B | ~1,5B | 32.768 | multilingüe | Apache 2.0 (según versión) | Hugging Face |
| SmolLM2 1.7B | ~1,7B | 8.192 | inglés principalmente | Apache 2.0 | Hugging Face |

La comparativa se ofrece como referencia de categoría (modelos base de ~1-2B); los datos de los modelos alternativos provienen de conocimiento general y no de la información proporcionada en esta ficha. El checkpoint TSC destaca por su contexto reducido (2.048 tokens) frente a alternativas contemporáneas, y por una licencia no especificada, lo que limita su uso comercial sin aclaración del autor.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor del repositorio.
- Es un checkpoint intermedio de preentrenamiento (step 140.000), no un modelo ajustado por instrucciones; su comportamiento en diálogo o seguimiento de instrucciones no está garantizado.
- Ventana de contexto muy limitada (2.048 tokens) en comparación con modelos actuales de su tamaño.
- Solo cubre inglés e hindi; no hay evidencia de capacidades en otros idiomas.
- Riesgo de alucinación propio de un modelo base sin alineamiento documentado.
- Sesgos desconocidos: no se documenta composición del dataset ni procesos de mitigación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El tamaño del repositorio (45,9 GB) se debe a los múltiples checkpoints intermedios; hay que seleccionar la revisión adecuada y usar el tokenizador correspondiente a la misma revisión.
- No se documentan resultados de benchmarks que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-hi-tsc
- Archivos y revisiones: https://huggingface.co/TSC-pretrain/1.3B-en-hi-tsc/tree/main
- Tokenizador de referencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B
- Tokenizador de referencia Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf

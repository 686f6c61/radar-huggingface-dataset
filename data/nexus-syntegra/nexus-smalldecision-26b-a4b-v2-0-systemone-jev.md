# nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev

## Resumen

Nexus SmallDecision 26B A4B v2.0 (SystemOne-Jev) es un modelo de clasificación y toma de decisiones zero-shot desarrollado por nexus-syntegra. No genera texto: recibe un estado descrito en lenguaje natural junto con preguntas tipadas (sí/no, elección entre hasta 255 opciones, o puntuación ordenada de hasta 10 niveles) y devuelve una probabilidad calibrada para cada respuesta en un único forward pass. Está construido sobre Gemma 4 26B-A4B en formato NVFP4 de NVIDIA, con un adaptador LoRA fusionado a fuerza 0,75, y se sirve con un esquema de "lectura doble" (read twice) para peticiones de hasta 3.000 tokens.

El modelo se posiciona como un "System One": respuestas rápidas, de un solo paso, sin cadena de razonamiento ni decodificación autoregresiva. Su propuesta de valor es la eficiencia (55,6 ms de mediana por respuesta, 24,7 req/s con 16 clientes en una RTX 5090 con kernels batch-invariant) y la calibración de sus probabilidades (ECE de 0,0687 en MMLU-Pro frente a 0,3680 del Gemma base). Los pesos se distribuyen bajo licencia Apache-2.0, con cuantizaciones GGUF públicas.

Es relevante para quienes necesitan clasificación determinista y de baja latencia en producción (intenciones, sentimiento, selección de herramientas) sin el coste de generar texto. La información disponible es parcial: la model card está truncada y no se detallan todos los benchmarks ni la composición completa del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 26B-A4B) con adaptador LoRA fusionado |
| Parámetros totales | 14.386.941.232 (según safetensors); el nombre comercial indica 26B-A4B |
| Parámetros activos | A4B (aproximadamente 4B activos, según nomenclatura del modelo base) |
| Longitud de contexto | No disponible explícitamente; la "lectura doble" aplica a peticiones de hasta 3.000 tokens |
| Tipos de cuantización | NVFP4 (base), 8-bit, GGUF IQ4_XS-dyn (15,0 GB) y Q6_K (22,6 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/Gemma-4-26B-A4B-NVFP4`, una arquitectura Gemma 4 de mezcla de expertos con cuantización NVFP4 (formato de 4 bits de NVIDIA optimizado para Blackwell). Sobre esa base se fusiona un adaptador LoRA a fuerza 0,75, resultado de un "uniform soup" de cuatro ejecuciones de fine-tuning. El entrenamiento se realiza únicamente en las posiciones de respuesta (answer slots), de modo que el texto de estado nunca se entrena como lenguaje: el modelo aprende a leer representaciones y emitir probabilidades, no a generar.

El conjunto de entrenamiento consta de 165.747 ítems (contados una vez por ejecución). De ellos, 165.717 no tienen vínculo con ningún benchmark evaluado en la model card; los 30 restantes son descripciones de funciones del paquete BFCL, sin casos de prueba ni respuestas. Las fuentes incluyen MASSIVE y MultiDoGO (intenciones), ABCD (diálogos de atención al cliente), DynaSent (sentimiento), xLAM y Hermes (function calling), documentación de BFCL y `synth-intents-v1`, generado por el modelo profesor. La innovación técnica destacable es el layout "read twice": el estado y la pregunta se escriben dos veces y la respuesta se lee en un token `<ans>` tras la segunda copia, lo que mejora la precisión en peticiones cortas. Las peticiones de más de 3.000 tokens se escriben una sola vez, estado primero.

## Capacidades

- Clasificación zero-shot: sí/no, elección múltiple entre hasta 255 opciones y puntuación ordenada de hasta 10 niveles.
- Clasificación de intenciones en texto conversacional.
- Análisis de sentimiento (polaridad y escalas tipo SST-5).
- Selección de herramientas y function calling (entrenado con xLAM, Hermes y BFCL).
- Respuesta en un único forward pass, sin generación de texto ni decodificación autoregresiva.
- Probabilidades calibradas por respuesta (ECE bajo en MMLU-Pro y en su conjunto de validación propio).
- Inferencia determinista con kernels batch-invariant (misma respuesta independientemente del batch).
- Soporte de vLLM como motor de inferencia (tag `vllm`).
- Capacidades multilingües: limitadas al inglés según la model card.
- No soporta visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales: dado un mensaje de usuario, devuelve la distribución de probabilidad sobre un conjunto de intenciones predefinido en un solo paso, con latencia de decenas de milisegundos, adecuado para enrutamiento en tiempo real.
- Moderación y triaje de tickets de soporte: clasifica si un ticket es queja, consulta o incidencia, y su urgencia en una escala de hasta 10 niveles, con confianza calibrada para decidir cuándo escalar a un humano.
- Análisis de sentimiento en reseñas: polaridad binaria o escala de cinco niveles sobre texto de producto, con resultados medidos en SST-5 e IMDB.
- Selección de herramientas en agentes: dado el estado de la conversación y las descripciones de funciones disponibles, devuelve la herramienta más probable, integrable en pipelines de function calling.
- Enrutamiento de consultas en sistemas RAG: decide si una pregunta requiere búsqueda, cálculo o respuesta directa, usando la probabilidad como umbral de confianza.
- Clasificación de documentos en pipelines de ingestión: asigna categorías entre hasta 255 opciones sin generar texto, reduciendo coste frente a modelos generativos.
- Detección de ambigüedad: cuando la distribución de probabilidad está repartida entre varias opciones, el sistema puede solicitar aclaración al usuario en lugar de adivinar.

## Benchmarks y rendimiento

| Benchmark | Nexus SmallDecision | Gemma base | Diferencia |
|---|---|---|---|
| MMLU-Pro | 60,15% | 52,51% | +7,64 pts |
| MMLU-Pro (sin offset por posición) | — | — | +5,81 pts |
| nibzard banking77 | — | — | +1,95 pts |
| SST-5 (completo) | — | — | +1,94 pts |
| nibzard clinc150 | — | — | +1,51 pts |
| IMDB polaridad (elección) | — | — | +0,55 pts |
| IMDB polaridad | — | — | -0,25 pts |

| Métrica de calibración | Nexus SmallDecision | Gemma base |
|---|---|---|
| ECE en MMLU-Pro (menor es mejor) | 0,0687 | 0,3680 |
| ECE en conjunto propio | 0,0093 | 0,1166 |

| Métrica de rendimiento | Valor |
|---|---|
| Latencia mediana (1 cliente, kernels batch-invariant) | 55,6 ms |
| Throughput (16 clientes, RTX 5090, batch-invariant) | 24,7 req/s |
| Latencia mediana (kernels por defecto) | 42,5 ms |
| Throughput (kernels por defecto) | 32,0 req/s |

Los valores absolutos de los benchmarks distintos de MMLU-Pro no se detallan en la información disponible, solo las diferencias respecto a Gemma base.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15 GB para IQ4_XS-dyn, 22,6 GB para Q6_K y en torno a 18,8 GB para los pesos safetensors del repositorio (más overhead de activaciones y KV cache).
- GPU recomendadas: RTX 5090 (mediciones oficiales del autor), A100, H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con IQ4_XS-dyn e incluso Q6_K; en GPUs de 24 GB como RTX 4090 requiere la cuantización IQ4_XS-dyn y margen ajustado.
- Opciones de despliegue: vLLM (soportado y etiquetado), llama.cpp para GGUF, y el runtime del repositorio Decision Index (pull request #542) necesario para renderizar peticiones y leer respuestas según el formato previsto.
- Latencia y throughput: 55,6 ms y 24,7 req/s con kernels batch-invariant; 42,5 ms y 32,0 req/s con kernels por defecto, medidos en RTX 5090 sin servidor web intermedio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus SmallDecision 26B A4B v2.0 | 14,4B (26B-A4B MoE) | Hasta 3.000 tokens en lectura doble | Clasificación zero-shot, un paso | Apache-2.0 | Hugging Face, GGUF público |
| Gemma 4 26B-A4B (base) | 26B-A4B MoE | No disponible | Generación de texto | Gemma license | Hugging Face |
| Jev (System One original) | No disponible | No disponible | Clasificación zero-shot, un paso | No disponible | No disponible |

La comparación con Jev se menciona en la model card, pero no se aportan cifras concretas en la información disponible. No se dispone de datos de otros modelos de clasificación zero-shot comparables.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No genera texto: requiere el runtime específico del repositorio Decision Index para renderizar peticiones y leer respuestas; sin él, el modelo no responde como se espera.
- El esquema "read twice" solo aplica a peticiones de hasta 3.000 tokens; las más largas se procesan en una sola pasada, con posible pérdida de precisión.
- La calibración es buena en su dominio, pero el ECE en MMLU-Pro (0,0687) es notablemente peor que en su conjunto propio (0,0093): la confianza no debe extrapolarse fuera del dominio de entrenamiento.
- El benchmark Decision Index no es estrictamente zero-shot para este modelo, ya que 30 descripciones de funciones de BFCL estuvieron en el entrenamiento.
- Riesgo de sesgo heredado del corpus de entrenamiento (MASSIVE, MultiDoGO, ABCD, DynaSent) y del modelo base Gemma 4.
- Riesgo de alucinación de probabilidad: en dominios alejados del entrenamiento, la distribución puede ser plana o mal calibrada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede arrastrar condiciones adicionales de NVIDIA/Gemma que conviene verificar.
- La model card está truncada en la información disponible; faltan detalles sobre límites de contexto, composición completa del dataset y resultados absolutos de varios benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev
- Modelo base: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Runtime Decision Index (PR #542): https://github.com/apolinario/decision-index/pull/542
- Paper de calibración (arXiv:2204.08582)
- Paper de clasificación zero-shot (arXiv:2012.15349)
- Paper de function calling (arXiv:2406.18518)

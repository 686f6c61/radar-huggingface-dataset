# SLM-Records/allura-org__Rambley-150M-Base

## Resumen

Rambley-150M-Base es un modelo de lenguaje de 149,9 millones de parámetros desarrollado por allura-org (replicado en el Hub por SLM-Records) dentro de una iniciativa comunitaria de modelos pequeños abiertos. Emplea una arquitectura de estilo OLMo 3 con atención de ventana deslizante en proporción 2:1 y una ventana de 512 tokens, y se entrenó desde cero sobre datos abiertos del ecosistema OLMo.

El modelo pasó por dos fases: un preentrenamiento con aproximadamente 150.000 millones de tokens del corpus Dolma 3 y un midtraining posterior de unos 25.000 millones de tokens con la mezcla de midtraining de OLMo 3. El cómputo para el entrenamiento fue patrocinado por lium.io y el código de entrenamiento se publica sobre OLMo-core.

Su relevancia es de tipo metodológico y educativo: un modelo de 150M entrenado con presupuesto real (del orden de 175.000 millones de tokens vistos), pesos en safetensors, checkpoints intermedios públicos y registros completos en Weights & Biases. Es un buen objeto de estudio para investigar scaling en el rango pequeño, reproducir entrenamientos y experimentar con fine-tuning local, más que un candidato para tareas de producción exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo OLMo 3, con atención de ventana deslizante 2:1 (ventana de 512 tokens) |
| Parametros totales | 149.935.616 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de atención local de 512 tokens; longitud máxima efectiva no disponible |
| Tipos de cuantizacion | No disponible (se publican pesos en safetensors sin cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 0,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue el diseño de OLMo 3 en tamaño reducido: un transformer decoder-only de 150M de parámetros con atención de ventana deslizante en proporción 2:1 y ventana de 512 tokens, alternando capas de atención local con atención completa. El autor probó XSA attention como alternativa, pero no convergía con la misma rapidez, por lo que se mantuvo atención estándar. No se describen mecanismos de decodificación especulativa ni fases de RLHF o DPO; se trata de un modelo base sin ajuste por preferencias.

El entrenamiento se dividió en tres etapas documentadas: preentrenamiento sobre ~150B tokens de Dolma 3 (origen: allura-org/Rambley-150M-RealBase), midtraining con ~25B tokens adicionales de la mezcla de OLMo 3 (versión actual) y, aparte, este repositorio de SLM-Records, que replica el checkpoint de midtraining bajo otro nombre de organización. Los checkpoints intermedios de ambas fases son públicos y los registros de entrenamiento están en Weights & Biases.

## Capacidades

- Generación de texto y continuación de secuencia (modelo base, no instruido).
- Capacidad de completado coherente a corto plazo, la única dimensión donde destaca: 46/50 (92 %) en language_completion de BananaMind Base Bench 1.1.
- Razonamiento básico limitado: 18/50 en razonamiento lógico y 11/50 en tareas cuantitativas en el mismo benchmark.
- No soporta tool calling ni function calling (modelo base sin ajuste específico).
- No soporta uso en agentes ni razonamiento multi-paso fiable.
- Capacidades multilingües no documentadas.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación de scaling en modelos pequeños: sirve para reproducir curvas de pérdida y estudiar el efecto del midtraining con 25B tokens adicionales usando los checkpoints públicos de ambas fases.
- Experimentos de fine-tuning con recursos limitados: con 150M de parámetros y 0,6 GB de pesos, cabe en una sola GPU de consumo, lo que permite ciclos rápidos de ajuste supervisado o LoRA en T4/RTX 3060.
- Educación y docencia: ejemplo abierto y trazable (código, logs y datos Dolma 3) para explicar el ciclo completo de entrenamiento de un LLM moderno.
- Evaluación de mecanismos de atención: la combinación 2:1 de ventana deslizante de 512 tokens permite comparar el impacto de la atención local frente a la completa en calidad y velocidad.
- Generación de texto para tareas de baja exigencia como autocompletado experimental o pruebas de pipelines, siempre con revisión humana por su tasa de acierto (piqa 62,5 % acc; hellaswag 31,5 % acc_norm).
- Punto de partida para destilación o entrenamiento de modelos especializados pequeños: su bajo coste de inferencia permite usar el modelo como alumno o como base para adaptaciones de dominio.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluación estándar de LM Evaluation Harness, 0-shot, filtro none):

| Tarea | Version | n-shot | Metrica | Valor | Error estandar |
|---|---|---|---|---|---|
| arc_challenge | 1 | 0 | acc | 0,2065 | ±0,0118 |
| arc_challenge | 1 | 0 | acc_norm | 0,2406 | ±0,0125 |
| arc_easy | 1 | 0 | acc | 0,5072 | ±0,0103 |
| arc_easy | 1 | 0 | acc_norm | 0,4823 | ±0,0103 |
| hellaswag | 1 | 0 | acc | 0,2907 | ±0,0045 |
| hellaswag | 1 | 0 | acc_norm | 0,3149 | ±0,0046 |
| piqa | 1 | 0 | acc | 0,6246 | ±0,0113 |
| piqa | 1 | 0 | acc_norm | 0,6126 | ±0,0114 |

BananaMind Base Bench 1.1 (Elo global: 991; acierto 177/350, 50,57 %; acierto ponderado 46,79 %):

| Categoria | Elo | Aciertos | Ponderado |
|---|---|---|---|
| language_completion | 1278 | 46/50 (92,00 %) | 90,45 % |
| commonsense | 1022 | 32/50 (64,00 %) | 59,31 % |
| world_knowledge | 1040 | 32/50 (64,00 %) | 61,76 % |
| context_tracking | 824 | 14/50 (28,00 %) | 27,39 % |
| quantitative | 828 | 11/50 (22,00 %) | 22,40 % |
| logical_reasoning | 965 | 18/50 (36,00 %) | 32,29 % |
| code_completion | 1076 | 24/50 (48,00 %) | 47,45 % |

Evaluación adicional del checkpoint (step 23201-hf): precisión de continuación bruta 39,90 %, precisión normalizada por longitud 39,90 %, métrica primaria acc_norm 39,90 %.

No se han publicado comparaciones directas con otros modelos en la información disponible; los números anteriores corresponden a un modelo base de 150M entrenado con un presupuesto de cómputo muy reducido y deben interpretarse en ese contexto.

## Requisitos de hardware

- VRAM en FP16/BF16: aproximadamente 0,3 GB para pesos (149,9M × 2 bytes) más caché KV; con contexto reducido ronda 0,5-1 GB.
- VRAM en cuantización de 8 bits o 4 bits: aproximadamente 150-250 MB de pesos si se convierte a GGUF; no se distribuyen cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM (T4, RTX 3060, RTX 4090, A100, H100); incluso CPU es viable, dado el tamaño.
- Cabe en GPU de consumo sin problema; también en tarjetas integradas y, con llama.cpp, en CPU por debajo de 1 GB de RAM.
- Opciones de despliegue: vLLM, TGI y Transformers (pesos safetensors); llama.cpp u Ollama requieren conversión a GGUF, que no se ofrece de forma oficial.
- Latencia y throughput estimados no disponibles; con 150M de parámetros y ventana de 512 tokens, la inferencia es muy rápida en cualquier GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Rambley-150M-Base | 149,9M | Ventana de 512 tokens (2:1 SWA) | CC-BY-SA-4.0 | Publicado |
| Rambley-150M-RealBase | 149,9M | Igual que el anterior | No disponible en la información | Publicado (modelo base del que deriva) |
| Otros modelos abiertos de ~150M de estilo OLMo | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de comparaciones con alternativas concretas del mismo rango; la única referencia directa es el checkpoint de preentrenamiento del que deriva, que comparte arquitectura y tamaño pero dista en 25B tokens de midtraining.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni por preferencias: no responde instrucciones de forma fiable y no es apto para chat, agentes o tool calling sin fine-tuning previo.
- Rendimiento bajo en razonamiento y conocimiento: acc_norm de 0,3149 en hellaswag, 0,2406 en arc_challenge y 22,4 % ponderado en tareas cuantitativas; alto riesgo de alucinación y de respuestas incoherentes en preguntas factuales.
- Ventana de atención deslizante de 512 tokens: el contexto efectivo es muy limitado y el seguimiento de contexto es el peor resultado del benchmark (Elo 824, 27,39 % ponderado).
- Idiomas no documentados; la model card no especifica cobertura multilingüe, por lo que no se garantiza un rendimiento homogéneo fuera del inglés.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero impone atribución y obliga a compartir los trabajos derivados (fine-tunings, cuantizaciones, adaptaciones) bajo la misma licencia.
- Repositorio publicado bajo una organización distinta (SLM-Records) del origen (allura-org): conviene verificar la procedencia del checkpoint antes de usarlo en producción; numero de descargas y likes publicados: 0.
- Registros de entrenamiento y checkpoints intermedios públicos, pero sin ablaciones extensas; el autor solo probó XSA attention y descartó el resto.
- No recomendado para producción sin validación propia; su uso natural es investigación, docencia y experimentación.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/allura-org__Rambley-150M-Base
- Modelo base (preentrenamiento): https://huggingface.co/allura-org/Rambley-150M-RealBase
- Checkpoints de preentrenamiento: https://huggingface.co/buckets/allura-forge/Rambley-150M-Base-Checkpoints
- Checkpoints de midtraining: https://huggingface.co/buckets/allura-forge/Rambley-150M-Midtrain-Checkpoints
- Repositorio de código (OLMo-core, fork de fizz): https://code.allura.moe/fizz/OLMo-core
- Logs de preentrenamiento en Weights & Biases: https://wandb.ai/fizzzz/OLMo-core-src_scripts_fizz/groups/150M%20run%201/workspace?nw=nwuserfizzz
- Logs de midtraining en Weights & Biases: https://wandb.ai/fizzzz/OLMo-core-src_scripts_fizz/groups/150M%20midtrain/workspace?nw=nwuserfizzz
- Patrocinador del cómputo: https://lium.io

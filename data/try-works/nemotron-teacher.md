# try-works/nemotron-teacher

## Resumen

`try-works/nemotron-teacher` es un modelo derivado por destilación de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, publicado por el usuario `try-works` como modelo adoptado del flujo de trabajo "Imprint 4B". El modelo parte de una arquitectura híbrida Dory2.0 de 4.116.202.816 parámetros (23 bloques GDP, 6 de atención y 23 MLP) en BF16 y se especializa mediante un adaptador LoRA de rango 8 (12,4 millones de parámetros, 0,3 % del total) entrenado con divergencia KL frente al profesor "Nemotron 3.5 Decision 8B", un codificador de decisión bidireccional sin estado.

La destilación se realizó sobre 1.105 filas de SST-5 (índices impares) y el adaptador se fusionó posteriormente en los pesos en FP32 y se convirtió a BF16, aplicando 215 de 215 módulos. El resultado es un especialista de clasificación de sentimiento en cinco clases: mejora SST-5 en +18,01 puntos porcentuales (de 40,63 % a 58,64 %) a costa de perder capacidad general en BoolQ (-2,65 pp en n2000, -2,00 pp en dev400).

El modelo es relevante ahora como ejemplo de destilación muy económica (0,3 % de parámetros añadidos) sobre una arquitectura híbrida GDP/atención, y como caso práctico de especialización quirúrgica: el autor advierte explícitamente de que debe usarse cuando el objetivo es SST-5, no como modelo de propósito general. El repositorio ocupa 26,6 GB e incluye pesos safetensors en BF16 (8,23 GB) y un GGUF BF16 (8,24 GB, 774 tensores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Dory2.0: 23 bloques GDP + 6 bloques de atención + 23 MLP |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF BF16 incluido; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW-1.1 (derivada de NVIDIA Dory2.0 4B BF16, con licencia retenida) |
| Formato de pesos | safetensors (BF16, 8,23 GB) y GGUF (BF16, 8,24 GB, 774 tensores) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (revisión `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be`), una arquitectura híbrida Dory2.0 compuesta por 23 bloques GDP, 6 bloques de atención y 23 bloques MLP, con 4.116.202.816 parámetros en BF16. El profesor es "Nemotron 3.5 Decision 8B", descrito como un codificador de decisión bidireccional sin estado.

El entrenamiento consiste en un adaptador LoRA de rango 8 y alpha 16 con 12,4 millones de parámetros (0,3 % del modelo) distribuido en 215 módulos, optimizado con divergencia KL(profesor ‖ estudiante) sobre 1.105 filas de SST-5 con índices impares. La fusión se realizó offline con la fórmula `W' = W + (alpha/rank) * B @ A`, es decir, `W + 2 * B @ A`, calculada en FP32, convertida a BF16 y sumada al peso BF16; se aplicaron 215 de 215 módulos sin ninguno ausente. No se documenta uso de RLHF ni DPO, ni el número de tokens de entrenamiento del modelo base.

## Capacidades

- Clasificación de sentimiento en cinco clases (SST-5), tarea principal para la que fue destilado.
- Clasificación de decisión binaria tipo BoolQ, aunque con rendimiento degradado respecto al base.
- Generación conversacional: el repositorio incluye `chat_template.jinja` y etiquetas `conversational` y `endpoints_compatible`.
- Calibración de probabilidades: en SST-5 presenta Spearman 0,86139, MAE 0,49287, ECE 0,19330 y Brier 0,60576.
- Recuerdo por clase en SST-5: clase 0 = 48,89 %, clase 1 = 68,52 %, clase 2 = 30,81 %, clase 3 = 59,14 %, clase 4 = 73,54 %.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto: el modelo está entrenado específicamente sobre SST-5 y alcanza 58,64 % de precisión en la partición fold A de 1.105 ejemplos, frente al 40,63 % del base; es adecuado cuando el objetivo es etiquetado en cinco niveles.
- Análisis de encuestas de satisfacción con escala de cinco puntos: la calibración documentada (Spearman 0,86139, MAE 0,49287) permite usar la salida como puntuación ordinal aproximada en paneles de opinión.
- Filtrado de reseñas en pipelines de moderación: el modelo se puede servir como endpoint compatible con la API de Hugging Face (`endpoints_compatible`) para puntuar lotes de texto antes de un clasificador de abuso.
- Experimentos de destilación como referencia reproducible: el repositorio documenta el registro de experimento (`recurrent-model-tests/dory2-4b/fixed_state/distill-ling/RUN2-ADOPTED.md`) y el hash sha256 de adopción, lo que permite reproducir la receta LoRA + KL sobre una arquitectura híbrida GDP/atención.
- Evaluación de arquitecturas híbridas GDP frente a transformers clásicos: al incluir 23 bloques GDP, 6 de atención y 23 MLP en 4B parámetros, sirve como banco de pruebas para medir coste de inferencia y calidad en tareas de clasificación.
- Clasificación binaria de preguntas y respuestas (tipo BoolQ) en entornos donde prima la latencia: el modelo conserva 85,05 % en n2000 y 85,50 % en dev400, suficiente para triaje rápido aunque inferior al base.
- Investigación sobre especialización con presupuesto mínimo: con solo 12,4 M de parámetros entrenables (0,3 %) y 1.105 ejemplos se obtiene una mejora de 18,01 pp, lo que lo convierte en un caso de estudio para equipos con recursos limitados.

## Benchmarks y rendimiento

| Tarea | n | Base | Este modelo | Delta |
|---|---:|---:|---:|---:|
| SST-5 fold A | 1.105 | 40,63 % | 58,64 % | +18,01 pp |
| Choice 900 | 900 | 99,56 % | 99,89 % | +0,33 pp |
| n2000 (BoolQ) | 2.000 | 87,70 % | 85,05 % | -2,65 pp |
| dev400 (BoolQ) | 400 | 87,50 % | 85,50 % | -2,00 pp |

Métricas de calibración en SST-5: Spearman 0,86139, MAE 0,49287, ECE 0,19330, Brier 0,60576. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,3 GB solo para pesos, más KV cache y activaciones; con 4.116.202.816 parámetros el peso mínimo ronda 8,2 GB en BF16.
- El repositorio incluye un GGUF BF16 de 8,24 GB (774 tensores), lo que permite ejecución con llama.cpp si se dispone de memoria suficiente para BF16.
- GPU de clase servidor (A100, H100, L40S) recomendadas para despliegues concurrentes; en una RTX 4090 de 24 GB cabe en BF16 con margen amplio.
- En GPUs de consumo de 12 GB (RTX 3060 12 GB, RTX 4070) el modelo BF16 queda muy justo y no hay cuantizaciones más pequeñas documentadas en la información disponible.
- Opciones de despliegue documentadas: Hugging Face `transformers` con safetensors, llama.cpp con el GGUF incluido y endpoints compatibles con la API de Hugging Face (`endpoints_compatible`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-5 fold A | BoolQ n2000 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `try-works/nemotron-teacher` | 4.116.202.816 | No disponible | 58,64 % | 85,05 % | OpenMDW-1.1 | Hugging Face, safetensors y GGUF BF16 |
| `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` | No disponible | No disponible | 40,63 % | 87,70 % | No disponible | Hugging Face, revisión `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be` |
| Nemotron 3.5 Decision 8B (profesor) | ~8B (según nombre) | No disponible | No disponible | No disponible | No disponible | No disponible en la información |

La comparación directa se limita al modelo base, ya que no se proporcionan datos de otros modelos de la misma categoría. El spécialista gana 18,01 pp en SST-5 y cede 2,65 pp en BoolQ frente al Dory2.0 4B BF16.

## Limitaciones y advertencias

- Es un especialista entrenado únicamente sobre SST-5: el propio autor advierte de que pierde capacidad general (BoolQ cae 2,65 pp en n2000 y 2,00 pp en dev400).
- Recuerdo muy desigual por clase en SST-5: la clase 2 alcanza solo 30,81 % frente al 73,54 % de la clase 4, lo que puede sesgar predicciones hacia los extremos.
- Calibración moderada: ECE de 0,19330 y Brier de 0,60576 indican que las probabilidades no deben interpretarse como fiabilidad literal en producción.
- El entrenamiento se hizo sobre 1.105 filas, por lo que no se documentan pruebas de robustez ante dominios distintos de SST-5/BoolQ.
- Riesgo de alucinación y de generación de texto fuera de tarea: no se documentan evaluaciones de generación abierta, seguridad ni sesgos.
- Idiomas soportados no disponibles; no hay garantía de comportamiento multilingüe, y SST-5 es en inglés (no se indica en la información del repositorio, pero la tarea SST-5 es de análisis de sentimiento en inglés).
- Licencia OpenMDW-1.1 heredada de NVIDIA Dory2.0 4B BF16; el acuerdo permite redistribución manteniendo la licencia, pero no se detallan restricciones comerciales adicionales.
- El repositorio ocupa 26,6 GB y contiene varios formatos (safetensors y GGUF), lo que duplica el almacenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/try-works/nemotron-teacher
- Modelo base: `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (revisión `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be`)
- Registro de experimento citado: `recurrent-model-tests/dory2-4b/fixed_state/distill-ling/RUN2-ADOPTED.md`
- Experimento del profesor citado: `imprint/V9-viability/nemotron-teacher/`

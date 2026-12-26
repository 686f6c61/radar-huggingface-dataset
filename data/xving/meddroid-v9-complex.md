# Xving/meddroid-v9-complex

## Resumen
MedDroid-v9 Complex es una variante GGUF (Q4_K_M) de MedDroid-v9, un fine-tune por LoRA continuado sobre MedGemma-4B-it (Google) publicado por el usuario Xving. El modelo está orientado a apoyo a la decisión clínica mediante razonamiento sobre casos complejos y salida estructurada en JSON, y se distribuye como un único archivo de 2,49 GB alojado en Kaggle (el autor indica que el envío a Hugging Face está pendiente de token de escritura).

La ficha corresponde a un experimento con pocos recursos: entrenamiento de 1 época con 2.000 ejemplos de razonamiento y 500 anclas JSON, lr 3e-5, train_loss 1,4263, y base licenciada bajo términos HAI-DEF. Su relevancia es acotada: sirve como referencia reproducible para fine-tuning sobre MedGemma-4B-it, pero el propio autor reporta que la evaluación no mejoró el baseline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/medgemma-4b-it, fine-tune LoRA) |
| Parametros totales | 4B (según base google/medgemma-4b-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | other / hai-def (licencia del modelo base MedGemma-4B-it) |
| Formato de pesos | GGUF (archivo único Q4_K_M, 2,49 GB) |

## Arquitectura y entrenamiento
Se trata de un fine-tune LoRA continuado sobre MedGemma-4B-it, un modelo médico de Google. El ajuste se aplicó sobre el LoRA previo `CryptoGod97/meddroid-v9-lora` (bajo términos HAI-DEF) y se entrenó con un conjunto de 2.000 ejemplos de razonamiento (MedCaseReasoning, casos complejos de partición de entrenamiento) más 500 anclas JSON, durante 1 época, con learning rate 3e-5 y loss de entrenamiento de 1,4263, usando GPU gratuita de Kaggle. No se reporta número de tokens, composición detallada del dataset ni fases de RLHF o DPO.

La innovación declarada es limitada: el objetivo del autor es que el modelo genere razonamiento sobre casos médicos complejos y salidas JSON consistentes ("second-opinion"), empaquetado en un único GGUF Q4_K_M para despliegue portátil. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades
- Razonamiento sobre casos clínicos complejos (entrada de caso médico y salida con cadena de razonamiento).
- Generación de salida estructurada en JSON mediante "anclas" (anchors) de formato.
- Soporte de orientación como segunda opinión para casos médicos planteados como texto.
- Capacidades de base de MedGemma-4B-it (it conversacional, base médica), no detalladas en la información proporcionada.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles.
- Modo "thinking" avanzado, visión o audio: no disponible (no documentado).

## Casos de uso
- Apoyo a la decisión clínica por parte de un profesional cualificado: el modelo se plantea como segunda opinión sobre un caso complejo descrito en texto, generando una cadena de razonamiento y un JSON resumido. Adecuado como boceto de apoyo, no como diagnóstico.
- Experimentación y evaluación de fine-tuning sobre MedGemma-4B-it: gracias a los notebooks públicos de entrenamiento y evaluación del autor, sirve como plantilla para reproducir el pipeline LoRA en hardware gratuito de Kaggle.
- Generación de JSON estructurado para casos médicos: las 500 anclas JSON de entrenamiento permiten obtener salidas con formato controlado en pipelines internos de prototipado.
- Benchmarking de técnicas de ajuste en el dominio médico: el autor aporta una evaluación comparativa baseline/fine-tune (n=20) que puede reutilizarse para medir si el ajuste mejora la precisión top-1/top-3/top-5.
- Prototipado en entornos con recursos limitados: el empaquetado en GGUF Q4_K_M de 2,49 GB permite cargar el modelo en GPU consumer o incluso en CPU para pruebas de inferencia sin infraestructura dedicada.
- Educación médica y simulación de casos: el modelo puede utilizarse para generar explicaciones paso a paso sobre casos planteados en entornos de formación, siempre con supervisión profesional y sin uso clínico.

## Benchmarks y rendimiento
El autor publica una evaluación de baseline frente a modelo ajustado con n=20 (ajustado: n=19+1 error):

| Metrica | Baseline (n=20) | Fine-tuned (n=19+1 error) |
|---|---|---|
| Top-1 | 6/20 (30%) | 5 |
| Top-3 | no disponible | 5 |
| Top-5 | no disponible | 5 |
| format_problems | 10 | 14 |

El autor indica explícitamente que el fine-tune no mejoró los resultados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se han inventado cifras adicionales.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3,5 GB en GGUF Q4_K_M (archivo de 2,49 GB más overhead de contexto).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPU consumer como RTX 3060 6 GB, RTX 4070, RTX 4090 o superiores; también en A100/H100 como referencia.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos ~4 GB de VRAM disponibles.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM y TGI compatibles a nivel de GGUF/transformers (no verificados por el autor).
- Latencia y throughput estimados: no disponibles. Entrenamiento realizado en GPU gratuita de Kaggle; no se publican datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Complex | 4B (LoRA sobre MedGemma-4B-it) | no disponible | top-1 5/19; format_problems 14 | other / hai-def | GGUF en Kaggle; HF pendiente |
| google/medgemma-4b-it | 4B | no disponible | no disponible | HAI-DEF | Hugging Face (Google) |
| CryptoGod97/meddroid-v9-lora | 4B base + LoRA | no disponible | baseline top-1 30% (n=20) | HAI-DEF | Hugging Face / Kaggle |
| Otros fine-tunes médicos de MedGemma | 4B | no disponible | no disponible | según autor | variable |

La comparativa se limita a las familias derivadas de MedGemma-4B-it descritas en la model card; no se dispone de datos de modelos médicos de 4B alternativos en la información proporcionada.

## Limitaciones y advertencias
- No es un dispositivo clínico validado ni un sistema de diagnóstico: el propio autor indica "decision support for a qualified doctor. Not a diagnosis, not a validated clinical device". No debe usarse en decisiones clínicas sin revisión de un profesional.
- La evaluación comunicada es reducida (n=20) y muestra que el fine-tune no mejora el baseline, con más problemas de formato (14 vs 10).
- Riesgo de alucinación: al ser un modelo médico de 4B ajustado con un dataset pequeño, no existe garantía de fidelidad factual ni de razonamiento correcto.
- Sesgos conocidos: no se dispone de análisis de sesgos; el dataset de entrenamiento no se describe en detalle.
- Restricciones de licencia: hereda la licencia HAI-DEF de MedGemma-4B-it; no se indica explícitamente si permite uso comercial. Debe verificarse en el enlace de licencia antes de cualquier despliegue productivo.
- Advertencia de disponibilidad: el autor señala que el envío a Hugging Face está pendiente de un token de escritura, por lo que los pesos pueden no estar accesibles en la página de HF en el momento de la consulta.
- Contexto e idiomas no documentados: no se puede asumir cobertura multilingüe ni una ventana de contexto amplia.

## Enlaces
- Página del modelo en Hugging Face: https://huggingface.co/Xving/meddroid-v9-complex
- Modelo base en Hugging Face: https://huggingface.co/google/medgemma-4b-it
- Licencia (HAI-DEF) del base: https://huggingface.co/google/medgemma-4b-it
- Pesos GGUF en Kaggle: https://www.kaggle.com/models/xvguang/meddroid-v9-complex
- Notebook de fine-tuning: https://www.kaggle.com/code/xvguang/meddroid-v9-starter-fine-tune
- Notebook de evaluación: https://www.kaggle.com/code/xvguang/meddroid-v9-starter-evaluate
- LoRA previo: CryptoGod97/meddroid-v9-lora (no se proporciona URL directa en la información disponible)

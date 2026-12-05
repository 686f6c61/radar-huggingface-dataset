# TahiraAbbas/qwen2.5-0.5b-dpo-beta01

## Resumen

TahiraAbbas/qwen2.5-0.5b-dpo-beta01 es un ajuste fino por alineación del modelo base Qwen/Qwen2.5-0.5B, desarrollado por TahiraAbbas en el contexto del curso LLM Lab 10 de la University of Gwadar. El modelo aplica Optimización Directa de Preferencias (DPO) con LoRA sobre el modelo base para mejorar el comportamiento conversacional, partiendo de un subconjunto de 2.000 pares de preferencias del dataset trl-lib/ultrafeedback_binarized.

Se trata de un modelo transformer decoder-only de la familia Qwen2, con 494.032.768 parámetros (aproximadamente 0,5 mil millones), lo que lo sitúa en la categoría de modelos ultraligeros aptos para ejecución en CPU y GPUs de consumo. Su relevancia radica en ser un ejemplo práctico de pipeline de alineación DPO sobre un modelo pequeño, útil para experimentación académica y para despliegues con requisitos de recursos muy bajos.

El ajuste se realizó con LoRA (r = 16, alpha = 32) fusionado en los pesos base, con una tasa de aprendizaje de 5e-5, tamaño de lote efectivo de 16 (batch 2 con acumulación de gradiente 8), una época, longitud máxima de 512 tokens y beta = 0.1. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; compatible con cuantización estándar de la familia Qwen2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con atención causal estándar y 494 millones de parámetros. Sobre esta base se aplicó un ajuste DPO con LoRA de rango 16 y alpha 32, cuyos adaptadores se fusionaron posteriormente en los pesos del modelo base, de modo que el artefacto publicado es un modelo denso estándar sin adaptadores separados.

El entrenamiento utilizó 2.000 pares de preferencias extraídos de trl-lib/ultrafeedback_binarized, con una tasa de aprendizaje de 5e-5, batch size de 2 con acumulación de gradiente de 8 (lote efectivo de 16), una sola época, longitud máxima de secuencia de 512 tokens y un coeficiente beta de 0.1 en la función de pérdida DPO. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el interés del modelo reside en la aplicación del pipeline DPO sobre un modelo de muy pequeño tamaño.

## Capacidades

- Generación de texto conversacional en formato multi-turno, orientada por el ajuste DPO a respuestas alineadas con preferencias humanas.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño del modelo base (0,5B parámetros).
- Generación de código y matemáticas a nivel introductorio, sin garantías de precisión en tareas complejas.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el tamaño del modelo limita la fiabilidad en cadenas largas de razonamiento.
- Capacidades multilingües: no disponibles; el modelo base Qwen2.5 tiene cobertura multilingüe, pero no se especifica el alcance tras el ajuste DPO.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Experimentación académica en alineación: el modelo sirve como banco de pruebas para estudiar el efecto de DPO con distintos valores de beta sobre un modelo de 0,5B, comparando respuestas antes y después del ajuste.
- Prototipado rápido de asistentes conversacionales: al caber en CPU y GPUs de gama baja, permite validar flujos de diálogo multi-turno en entornos de desarrollo sin infraestructura dedicada.
- Generación de texto en dispositivos edge: su tamaño reducido (menos de 500M parámetros) permite desplegarlo en dispositivos con recursos limitados para tareas de completado y resumen breve.
- Filtrado y clasificación de texto: puede usarse como generador de etiquetas o reformulador en pipelines de preprocesamiento donde el coste por inferencia debe ser mínimo.
- Educación y demostraciones: adecuado para talleres y cursos que ilustren el ciclo completo de ajuste DPO, desde el dataset de preferencias hasta la fusión de LoRA.
- Generación de respuestas en chatbots de bajo coste: para dominios acotados y con supervisión humana, puede gestionar conversaciones simples con latencia muy baja en hardware de consumo.
- Baseline para comparativas de alineación: sirve como referencia de partida al evaluar modelos mayores ajustados con la misma receta DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494M parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 0,5-0,7 GB; en 4 bits, aproximadamente 0,3-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas de capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada suficiente.
- Ejecución en CPU: viable con llama.cpp u Ollama, con latencias aceptables para generación de texto corto.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama, Text Generation Inference (TGI); el tag text-generation-inference y endpoints_compatible indica compatibilidad con TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y moderado en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TahiraAbbas/qwen2.5-0.5b-dpo-beta01 | 494M | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 494M | 32.768 tokens (según modelo base) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (según modelo base) | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para este ajuste concreto; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Riesgo elevado de alucinación: con 0,5B parámetros, el modelo tiene capacidad limitada para mantener coherencia factual en respuestas largas o complejas.
- Sesgos: el dataset ultrafeedback_binarized puede introducir sesgos de preferencia presentes en los anotadores originales; no se documenta ningún análisis de sesgo específico.
- Limitación de contexto: aunque el modelo base soporta contextos largos, el ajuste DPO se realizó con longitud máxima de 512 tokens, lo que puede degradar el comportamiento alineado en secuencias más largas.
- Idiomas: no se especifica qué idiomas conserva el ajuste; el comportamiento multilingüe puede diferir del modelo base.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad o seguridad de las respuestas.
- Producción: no recomendado para aplicaciones críticas sin supervisión humana, dado el tamaño del modelo y la ausencia de benchmarks publicados.
- Tool calling y agentes: no confirmados; no debe asumirse su funcionamiento sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TahiraAbbas/qwen2.5-0.5b-dpo-beta01
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de preferencias: https://huggingface.co/datasets/trl-lib/ultrafeedback_binarized
- Repositorio TRL (DPO): https://github.com/huggingface/trl

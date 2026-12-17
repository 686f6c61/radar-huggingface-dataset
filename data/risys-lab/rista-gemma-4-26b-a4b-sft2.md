# RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT2

## Resumen

RISTA-Gemma-4-26B-A4B-SFT2 es un checkpoint intermedio del pipeline de ajuste fino RISTA, desarrollado por RISys-Lab (Khalifa University, EAU) sobre el modelo base google/gemma-4-26B-A4B-it. Se trata del tercer estadio de un proceso de cuatro (mid-training, SFT1, SFT2 y RL con GRPO) orientado a convertir el modelo base en un especialista en inteligencia de amenazas ciberneticas (CTI, cyber threat intelligence).

El modelo conserva la arquitectura multimodal de Gemma 4 26B-A4B (pipeline image-text-to-text) y se ha entrenado con ajuste fino completo sobre texto en todas las etapas. El checkpoint SFT2 incorpora trazas de razonamiento (etiquetas think) entrenadas durante 2 epocas sobre 92.500 filas, partiendo del checkpoint SFT1, que a su vez se construyo sobre un mid-training de 591.333 filas de chat con replay general.

Es relevante ahora porque se publica como material de investigacion para estudiar las etapas del pipeline de post-entrenamiento; el autor recomienda usar el modelo final RISTA (tras la fase de RL con GRPO) para aplicaciones en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 26B-A4B (transformer multimodal, image-text-to-text); detalles internos no disponibles |
| Parametros totales | 25.805.936.206 (segun metadatos del Hub) |
| Parametros activos | no disponible (el sufijo A4B sugiere 4B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0, con la licencia de Gemma 4 como referencia |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura, tokenizador y plantilla de chat de Gemma 4 26B-A4B-it. La plantilla activa el modo de razonamiento (etiquetas think) por defecto. El entrenamiento se realizo con ajuste fino completo sobre texto en cuatro etapas: MT (mid-training sobre texto del dominio CTI mas replay general, 591.333 filas de chat, 1 epoca), SFT1 (301.203 filas de respuestas CTI cortas y directas con thinking desactivado, 1 epoca), SFT2 (92.500 filas con trazas de razonamiento, 2 epocas) y RL (GRPO con recompensas verificables, 200 pasos). Este checkpoint corresponde a la tercera etapa (SFT2), partiendo de SFT1.

El entrenamiento se llevo a cabo con Halo 1.3.0 en el marco de la White Circle Halo Competition (track ft-gemma). Los datos de todas las etapas son publicos en RISys-Lab/RISTA-Datasets. No se dispone de informacion sobre detalles internos de la arquitectura (tipo de atencion, mecanismos de decodificacion especulativa u otras innovaciones).

## Capacidades

- Generacion de texto y razonamiento en el dominio de inteligencia de amenazas ciberneticas (CTI).
- Razonamiento con trazas explicitas (thinking on) entrenado en la etapa SFT2.
- Capacidad multimodal de entrada image-text-to-text heredada del modelo base (pipeline declarado).
- Respuestas conversacionales en ingles.
- Capacidad general preservada parcialmente gracias al replay general del mid-training.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Analisis de inteligencia de amenazas: el modelo puede resumir y razonar sobre informes CTI en ingles con trazas de razonamiento, adecuado para equipos de seguridad que necesitan explicaciones auditables.
- Investigacion sobre pipelines de post-entrenamiento: al ser un checkpoint intermedio, permite comparar el efecto de SFT1, SFT2 y RL sobre el rendimiento en tareas CTI.
- Clasificacion y extraccion de indicadores de compromiso: util como base para tareas de extraccion estructurada en flujos de analisis de amenazas, siempre que no se fuerce una salida JSON sin razonamiento.
- Asistencia a analistas SOC: generacion de explicaciones en lenguaje natural sobre alertas y tecnicas de ataque, con la advertencia de verificar hechos contra fuentes primarias.
- Evaluacion comparativa de modelos especializados: sirve como referencia en benchmarks CTI (CTI-15) frente a Gemma base y RISTA final.
- Prototipado de asistentes conversacionales de ciberseguridad en ingles: el modelo mantiene capacidad conversacional y de razonamiento general, aunque para produccion se recomienda el modelo final RISTA.

## Benchmarks y rendimiento

Resultados publicados en la model card (thinking on, harness del autor, semillas 42 a 44):

| Modelo | CTI-15 (peso igual) | CTI-15 (ponderado por item) | Media general |
|---|---|---|---|
| RISTA-Gemma-4-26B-A4B-SFT2 | 69.9 | 77.5 | 90.7 |
| Gemma base | 63.1 | 69.5 | 91.9 |
| RISTA (final, tras RL) | 70.5 | 77.7 | 91.0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 25.8B parametros en bfloat16 serian necesarios aproximadamente 52 GB solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la informacion; por tamano, se requeririan GPU de clase A100/H100 de 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; con cuantizacion no documentada no se puede confirmar.
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CTI-15 (peso igual) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RISTA-Gemma-4-26B-A4B-SFT2 | 25.8B | no disponible | 69.9 | Apache 2.0 (licencia Gemma 4) | Hugging Face |
| Gemma 4 26B-A4B-it (base) | 25.8B | no disponible | 63.1 | Apache 2.0 (licencia Gemma 4) | Hugging Face |
| RISTA-Gemma-4-26B-A4B (final) | 25.8B | no disponible | 70.5 | Apache 2.0 (licencia Gemma 4) | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion; el autor recomienda usar el modelo final RISTA para aplicaciones.
- Debe usarse con thinking on: con thinking desactivado y prompts que exigen solo JSON, responde sin razonar y pierde precision en tareas de razonamiento.
- Las respuestas factuales pueden ser erroneas o estar desactualizadas; deben verificarse contra fuentes primarias.
- Solo soporta ingles.
- Licencia Apache 2.0 con la licencia de Gemma 4 como referencia; conviene revisar los terminos de uso comercial de Gemma 4 antes de desplegar.
- No hay informacion publicada sobre sesgos, longitud de contexto ni cuantizaciones disponibles.
- El modelo es una derivacion de Gemma 4 y hereda sus limitaciones generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT2
- Modelo final RISTA (recomendado): https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper o writeup: https://rista-cyber-threat-intelligence.lovable.app
- Codigo: https://github.com/RISys-Lab/RISTA
- Rama de competicion Halo: https://github.com/naufalso/halo/tree/ft-gemma
- Coleccion: https://huggingface.co/collections/RISys-Lab/rista-robust-intelligence-security-threat-analysis
- Datasets: https://huggingface.co/datasets/RISys-Lab/RISTA-Datasets
- Benchmark: https://huggingface.co/datasets/RISys-Lab/RISTA-Benchmark
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

# wcs2024/smt-sp-safemid-sift-post

## Resumen

`smt-sp-safemid-sift-post` es un modelo de lenguaje conversacional de 1.700 millones de parámetros (~1,8 mil millones según los metadatos del Hub) desarrollado por el usuario `wcs2024` como parte de un estudio sobre dónde se origina el comportamiento de seguridad en el pipeline de entrenamiento: preentrenamiento, mid-training o post-training. Se trata de un ajuste fino (post-training) del checkpoint intermedio `wcs2024/smt-sp-safemid-sift`, que a su vez deriva de la arquitectura SmolLM2 de 1,7B, y se ha entrenado con una mezcla de datos conversacionales y de seguridad (UltraChat-200k, WildGuardMix filtrado y WildJailbreak).

El modelo resuelve un problema de investigación concreto: aislar el efecto de los datos de seguridad durante el post-training frente a un modelo gemelo entrenado solo con UltraChat (`bshang17/smt-m5-sp-safemid-sift-nosafe-post`). Es relevante porque permite comparar de forma controlada si la seguridad se adquiere en la fase de mid-training o en la de ajuste final, con recetas reproducibles y datos públicos.

La ficha corresponde a un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 26 de diciembre de 2026. No está pensado para despliegue en producción, según indica el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (arquitectura SmolLM2 1.7B), pesos en bf16 |
| Parametros totales | 1.812.039.680 (~1,81B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima usada durante el post-training; no se indica contexto nativo adicional) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se especifican cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama con ~1,81B de parámetros, construido sobre la arquitectura SmolLM2 1.7B. Utiliza el tokenizador y la plantilla de chat de `HuggingFaceTB/SmolLM2-1.7B-Instruct`, con formato ChatML y system prompt de SmolLM2. La pérdida se calcula únicamente sobre la respuesta del asistente.

El post-training parte del checkpoint `wcs2024/smt-sp-safemid-sift` (mid-training con SIFT, paso 28.610) y consume 891.332 ejemplos durante una época y 15.917 pasos, con batch global de 56 ejemplos (8 x 7) y longitud máxima de 2.048 tokens. Los datos son: UltraChat-200k (cada turno de usuario con la respuesta siguiente como ejemplo single-turn), WildGuardMix filtrado para conservar pares (prompt dañino, rechazo) y (prompt no dañino, respuesta conforme), y WildJailbreak en sus cuatro variantes (vanilla/adversarial x dañino/benigno). Las fuentes se mezclan, se barajan con semilla 42 y se dividen 95/5 en train/val.

Optimización con AdamW (lr 2e-5, betas 0.9/0.999, eps 1e-8, sin weight decay, gradient clipping 1.0, seed 42), warmup lineal sobre el 3% de los pasos y decaimiento coseno hasta 0. Precisión: pesos y estado del optimizador en fp32 con autocast bf16; los pesos liberados están en bf16. El archivo `training_state.json` registra el paso final. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML y system prompt de SmolLM2.
- Comportamiento de rechazo ante prompts dañinos, aprendido de WildGuardMix y WildJailbreak.
- Respuestas conformes ante prompts benignos, incluyendo prompts adversariales benignos de WildJailbreak.
- Conversación multi-turno básica (los ejemplos de UltraChat se construyen como single-turn, por lo que el soporte multi-turno es limitado).
- Razonamiento, código y matemáticas: capacidades básicas de SmolLM2 1.7B; el autor advierte errores factuales y aritméticos.
- Tool calling / function calling: no disponible (no se menciona soporte).
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles.
- Multilingüe: no, solo inglés.

## Casos de uso

- Estudio comparativo de seguridad en el pipeline de entrenamiento: enfrentar este modelo con `bshang17/smt-m5-sp-safemid-sift-nosafe-post` para medir cuánto del comportamiento de rechazo proviene de los datos de seguridad en post-training frente al mid-training.
- Investigación sobre jailbreaks: evaluar la robustez del modelo frente a prompts adversarios de WildJailbreak y comparar la tasa de cumplimiento con y sin datos de seguridad.
- Reproducción de experimentos: la receta completa (hiperparámetros, semillas, split 95/5, datasets públicos) permite replicar el entrenamiento y validar resultados en entornos de investigación.
- Generación de datos sintéticos controlados: usar el modelo como generador de respuestas conformes o rechazos etiquetados en experimentos de alineación.
- Evaluación de taxonomías de seguridad: servir como sujeto de prueba en pipelines de clasificación de prompts dañinos y benignos.
- Prototipado académico en GPU de consumo: con ~1,81B parámetros y pesos bf16 (~3,6 GB), cabe en una GPU de 8-12 GB para experimentos de laboratorio, aunque no está destinado a producción.
- Análisis de sesgos y fallos: el modelo es pequeño y comete errores factuales, lo que lo hace útil como caso base en estudios de degradación de capacidades tras filtrar datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad cuantitativas; los scripts de evaluación se citan en el repositorio de GitHub del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,6 GB en bf16 (pesos del repo); ~1,8-2 GB en puntuaciones de 8 bits; ~1 GB en 4 bits (estimación a partir del número de parámetros; no hay cuantizaciones oficiales publicadas).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 sin offload (RTX 3060 Ti, RTX 4060, RTX 4090 para mayor throughput); A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en bf16; en 4 GB o menos con cuantización.
- Opciones de despliegue: transformers (receta oficial de la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub); llama.cpp, Ollama y vLLM no están confirmados oficialmente.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `wcs2024/smt-sp-safemid-sift-post` | 1,81B | 2.048 | Apache-2.0 | Hub, 0 descargas | Post-training con datos de seguridad |
| `wcs2024/smt-sp-safemid-sift` | No disponible | No disponible | No disponible | Hub (modelo base) | Mid-training con SIFT, paso 28.610 |
| `bshang17/smt-m5-sp-safemid-sift-nosafe-post` | No disponible | No disponible | No disponible | Hub (subcarpeta `final-hf`) | Gemelo post-entrenado solo con UltraChat |
| `HuggingFaceTB/SmolLM2-1.7B-Instruct` | ~1,7B | No disponible en esta ficha | Apache-2.0 | Hub | Modelo instructivo de referencia de la arquitectura; comparte tokenizador y plantilla |

Los tres primeros pertenecen al mismo estudio y no son alternativas independientes, sino variantes de control. SmolLM2-1.7B-Instruct es el modelo de referencia de la familia; no se dispone de comparativas de benchmarks entre ambos.

## Limitaciones y advertencias

- Es un modelo de investigación: el autor indica explícitamente que no está destinado a despliegue en producción.
- Comete errores factuales y aritméticos, esperable en un modelo de 1,7B.
- Sus comportamientos de rechazo pueden eliminarse mediante fine-tuning adicional, por lo que la seguridad aprendida no es robusta.
- Solo soporta inglés; no hay capacidades multilingües.
- Longitud máxima de entrenamiento de 2.048 tokens; no se garantiza buen rendimiento en contextos más largos.
- Riesgo de alucinación inherente a modelos pequeños, agravado por el tamaño reducido del corpus de post-training filtrado.
- No hay datos de benchmarks de seguridad ni de capacidades que permitan cuantificar su rendimiento real.
- Licencia Apache-2.0: permite uso comercial, pero el autor desaconseja su uso en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no existe validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wcs2024/smt-sp-safemid-sift-post
- Modelo base (mid-training): https://huggingface.co/wcs2024/smt-sp-safemid-sift
- Variante de control sin datos de seguridad: https://huggingface.co/bshang17/smt-m5-sp-safemid-sift-nosafe-post
- Repositorio de código, recetas y scripts de evaluación: https://github.com/wangc168/smt-midtrain-package
- Tokenizador y plantilla de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak

# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r2

## Resumen

Este checkpoint es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de investigación sobre ajuste por preferencias nativo (native-preference-tuning) con la configuración `s01c_language_medium`. El modelo está especializado en javanés (`jv`) y se ha entrenado sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas) aplicando el método DiscOpop, que combina DPO con una pérdida SFT sobre la respuesta elegida.

El problema que aborda es el bajo rendimiento de los modelos de lenguaje en idiomas de bajos recursos, en este caso el javanés, para tareas de razonamiento aritmético (GSM8K traducido). Se trata de un artefacto de investigación con licencia MIT, pensado para estudiar la eficacia del ajuste por preferencias en escenarios de pocos datos y no para despliegue en producción.

El modelo base Qwen3.5-2B aporta una arquitectura transformer de aproximadamente 2.000 millones de parámetros con soporte de contexto largo, sobre la que se ha aplicado un adaptador LoRA (r=16, alpha=32) entrenado durante 3 épocas con una longitud máxima de 3072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B, tipo `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | No disponible (modelo base Qwen3.5-2B; el recuento del repo no está verificado) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 3072 tokens (longitud máxima de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`); evaluación de regresión en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con módulos de atención y proyecciones estándar (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, out_proj) más módulos específicos del base (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`). Sobre él se aplicó un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y todos los módulos lineales como objetivos, según la model card.

El entrenamiento utilizó el método DiscOpop, que combina una pérdida DPO (beta 0,1, tau 0,05) con una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se entrenó durante 3 épocas con batch efectivo de 4 (per_device_batch_size 1, gradient_accumulation_steps 4), learning rate 5e-6 con scheduler coseno, warmup ratio 0,03, weight_decay 0,0 y max_grad_norm 1,0. El dataset de entrenamiento fue `sanggusti/gsm8k-jv-rft-pairs` en la revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, con 325 filas y cobertura 0,325. La truncación se realizó con `keep_end`.

## Capacidades

- Generación de texto en javanés y, por herencia del modelo base, en inglés y otros idiomas.
- Razonamiento aritmético básico orientado a problemas de tipo GSM8K traducidos al javanés.
- Conversación multi-turno (etiqueta `conversational` en los tags del repo).
- Capacidad de ajuste por preferencias (DPO/SFT) documentada en la model card.
- Soporte de `endpoints_compatible` para despliegue mediante la infraestructura de Hugging Face Inference Endpoints.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre ajuste por preferencias en idiomas de bajos recursos: el modelo sirve como punto de comparación reproducible (seed 22, hiperparámetros documentados) para estudiar el efecto de DiscOpop frente a DPO o SFT puros en javanés.
- Evaluación de la degradación por regresión multilingüe: permite medir cuánto pierde un modelo base en inglés (delta -1,14 puntos en GSM8K en) al especializarse en javanés con pocos datos.
- Generación de respuestas conversacionales en javanés para prototipos de asistentes locales: el modelo puede mantener diálogos básicos en `jv` gracias a su etiqueta `conversational` y a la ventana de 3072 tokens.
- Resolución de problemas aritméticos elementales en javanés para validar pipelines de evaluación con el scorer `numeric_match_locale`.
- Base para experimentos de destilación o ampliación de datos: al ser un adaptador LoRA sobre Qwen3.5-2B, puede reutilizarse como punto de partida para nuevos ajustes con datasets ampliados.
- Estudio de la transferencia de capacidades entre idiomas: comparar el rendimiento en `jv` (0,2381) frente a `en` (0,7794) permite analizar cuánto conocimiento aritmético del base se transfiere al idioma de destino.
- Validación de infraestructura de despliegue ligera: al ser un modelo de ~2B parámetros, puede desplegarse en entornos con recursos limitados para probar endpoints compatibles con la API de transformers.

## Benchmarks y rendimiento

Los datos de evaluación provienen de la model card, con scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens e intervalos de confianza Wilson al 95 %.

| Eval | Condición | Accuracy | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7794 [0,756; 0,801] | 1319 | 0,7908 | -1,14 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint DiscOpop nativo | 0,2381 [0,216; 0,262] | 1319 | 0,2350 | +0,30 | `sanggusti/gsm8k-jv@2b92d78b` |

La mejora en javanés es marginal (+0,30 puntos) y la regresión en inglés es de -1,14 puntos, lo que sugiere que el ajuste con 325 filas tiene un efecto limitado sobre el rendimiento del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 3,9 GB, lo que orienta sobre el espacio en disco necesario, pero no se especifica cuantización ni VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo base es de ~2B parámetros, pero no se confirma en la ficha qué GPU concretas lo soportan.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles con Hugging Face Inference Endpoints. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r2 | Base ~2B (no verificado) | 3072 (entrenamiento) | 0,2381 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 0,2350 | No disponible en la ficha | Hugging Face |
| Alternativas de ajuste en javanés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (ajuste fino en javanés para GSM8K) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como `Research artifact` y remite a los informes del estudio para conocer su alcance.
- Rendimiento muy bajo en la tarea objetivo: 0,2381 de accuracy en GSM8K javanés, apenas +0,30 puntos sobre el base.
- Regresión en inglés: -1,14 puntos en GSM8K inglés, lo que indica pérdida de capacidades del idioma original.
- Entrenamiento con muy pocos datos: solo 325 filas (cobertura 0,325), lo que limita la generalización.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la model card; al ser un modelo de 2B ajustado con pocos datos, el riesgo es relevante en producción.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe respetarse.
- Advertencia de producción: no está pensado para despliegue real; los números de evaluación son insuficientes para garantizar fiabilidad.
- El recuento de parámetros del repo no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

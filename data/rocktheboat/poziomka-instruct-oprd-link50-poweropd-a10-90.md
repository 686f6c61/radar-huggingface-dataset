# RockTheBoat/poziomka-instruct-OPRD-Link50-PowerOPD-a10-90

## Resumen

Poziomka Instruct OPRD-Link50-PowerOPD a10-90 es un checkpoint experimental de un modelo de lenguaje polaco con arquitectura MoE (Mixture of Experts) publicado por el usuario RockTheBoat en Hugging Face. Se trata de un estudiante independiente obtenido mediante destilación de conocimiento (knowledge distillation) a partir del modelo base cpral/poziomka_instruct_eksperyment_bieg15_5214, utilizando el framework OPRD-Link y el modelo profesor Instruktor Lotnictwa 7B 2. El checkpoint presentado corresponde a la fase de recuperación tras 50 pasos de alineación de estados ocultos y 90 pasos de PowerOPD con alpha=10.

El modelo emplea la arquitectura `bailing_moe` con código personalizado (`custom_code`), lo que implica que la inferencia requiere cargar el código incluido en el repositorio y habilitar `trust_remote_code` con la revisión fijada. Cuenta con aproximadamente 4.100 millones de parámetros según los metadatos del Hub y un tamaño de repositorio de 8,2 GB. La ventana de contexto completa durante el entrenamiento se limitó a 2048 tokens, con una longitud máxima de respuesta de 256 tokens.

Su relevancia es acotada: se trata de un experimento de investigación sobre destilación con recompensas a nivel de token (PowerOPD) aplicado a un modelo MoE polaco, con métricas de evaluación propias (Łodyga / MT-Bench PL). El propio autor documenta que el rendimiento recuperado queda por debajo del checkpoint Run15 original, especialmente en matemáticas y código, por lo que debe considerarse un artefacto experimental y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`bailing_moe`, código personalizado) |
| Parametros totales | 4.119.797.632 |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (límite de secuencia completo en entrenamiento) |
| Tipos de cuantizacion | no disponible (exportado en BF16 con routers en FP32) |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code` requerido para inferencia) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE del tipo `bailing_moe`, implementada mediante código personalizado incluido en el repositorio. Los pesos se exportan en BF16 mientras que los routers se mantienen en FP32 y congelados durante el entrenamiento. No se han publicado detalles sobre el número de expertos, el número de parámetros activos por token ni la composición del dataset de preentrenamiento del modelo base.

El entrenamiento se divide en dos fases documentadas. La primera (Link-50) consistió en 50 pasos de alineación de estados ocultos y cambios residuales con un adaptador Link de 256 dimensiones congelado, usando 12.800 respuestas y manteniendo congelados el LM head y la normalización final. La segunda fase, que corresponde a esta release, continuó desde Link-50 con un optimizador AdamW nuevo y únicamente PowerOPD a nivel de token muestreado (alpha=10, coeficiente 1), entrenando la normalización final y la cabeza de salida. Se usó AdamW con LR máximo de 1e-05, 2 pasos de warmup, schedule constante tras el warmup y batch global de 256. Durante los 90 pasos de recuperación el estudiante generó 23.040 respuestas (3.449.442 tokens de respuesta) supervisadas por el profesor Instruktor Lotnictwa 7B 2 mediante OPRD-Link.

## Capacidades

- Generación de texto en polaco con formato conversacional (instruct).
- Razonamiento y respuesta multi-turno dentro de un contexto de 2048 tokens.
- Destilación de conocimiento: el modelo incorpora el comportamiento del profesor Instruktor Lotnictwa 7B 2 en el dominio de conversación polaca.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles (no documentadas).
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: limitadas al polaco según el campo `language: pl` de la model card.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- **Evaluación de técnicas de destilación en modelos MoE**: el checkpoint sirve como referencia reproducible para investigar PowerOPD a nivel de token con profesor de 7B, midiendo la evolución de métricas como `kl_k1`, `kl_k3` y `student_nll` entre pasos.
- **Generación de respuestas conversacionales en polaco para pruebas**: puede utilizarse para generar borradores de respuestas en polaco en entornos de desarrollo donde el contexto sea inferior a 2048 tokens y no se requiera alta calidad.
- **Investigación sobre recuperación de calidad tras alineación de estados ocultos**: permite comparar los checkpoints Link-50, Run15 y esta release con la misma metodología Łodyga (MT-Bench PL) para estudiar cuánta calidad se recupera con 90 pasos adicionales.
- **Banco de pruebas de inferencia con `bailing_moe` y `custom_code`**: útil para validar pipelines de carga y despliegue de modelos con código personalizado antes de aplicarlos a checkpoints más grandes de la misma familia.
- **Estudios comparativos de alineación de estados ocultos frente a destilación por recompensa**: el historial de métricas (`loss`, `opd_surrogate`, `grad_norm`, KL inversa) permite analizar la dinámica de optimización en un modelo MoE con routers congelados.
- **Investigación de sesgos y comportamiento lingüístico en modelos polacos de 4B**: el modelo puede usarse como objeto de estudio para medir calidad de seguimiento de instrucciones, especialmente en tareas de matemáticas y código donde el autor reporta caídas notables.

## Benchmarks y rendimiento

Evaluación conversacional en polaco mediante Łodyga (MT-Bench PL), media de tres ejecuciones:

| Checkpoint | Overall | Turn 1 | Turn 2 | Polaco (%) |
|---|---:|---:|---:|---:|
| Run15 | 2.25 | 2.46 | 2.03 | 94 |
| Link-50 | 1.07 | 1.31 | 0.84 | 98 |
| Esta release | 2.12 | 2.55 | 1.69 | 97 |

Las puntuaciones individuales de esta release fueron 1.89, 2.18 y 2.28. El autor señala que la recuperación de calidad quedó por debajo de Run15, especialmente en turnos de seguimiento (Turn 2: 1.69 frente a 2.03), matemáticas (1.16 frente a 1.72) y código (0.52 frente a 0.95).

Métricas de entrenamiento (medias no ponderadas de los primeros 5 y últimos 5 pasos):

| Métrica | Primeros 5 pasos | Últimos 5 pasos | Cambio |
|---|---:|---:|---:|
| loss | 0.02398 | 0.01296 | -0.01102 |
| opd_surrogate | 0.02398 | 0.01296 | -0.01102 |
| student_nll | 1.14784 | 0.48882 | -0.65902 |
| teacher_nll | 2.14570 | 1.04601 | -1.09969 |
| train_rollout_logp_abs_diff | 0.01313 | 0.00978 | -0.00335 |
| grad_norm | 0.20588 | 0.06769 | -0.13820 |
| kl_k1 | 0.99818 | 0.55756 | -0.44063 |

Evaluación sobre respuestas muestreadas (K1 y K3 estiman la KL inversa estudiante-profesor por token):

| Paso | K1 | K3 | KL por secuencia | Tokens medios de respuesta | Límite alcanzado (%) |
|---:|---:|---:|---:|---:|---:|
| 0 | 1.0637 | 1.0572 | 141.44 | 133.0 | 26.1 |
| 15 | 0.6864 | 0.7101 | 99.62 | 145.1 | 28.6 |
| 30 | 0.6194 | 0.6102 | 88.83 | 143.4 | 27.6 |
| 45 | 0.6125 | 0.5969 | 90.33 | 147.5 | 30.2 |
| 60 | 0.5689 | 0.6069 | 80.40 | 141.3 | 27.1 |
| 75 | 0.5534 | 0.5193 | 79.61 | 143.9 | 31.2 |
| 90 | 0.5424 | 0.5924 | 76.81 | 141.6 | 28.6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,12 mil millones de parámetros en BF16 se requiere aproximadamente 8,2 GB solo para pesos, más la memoria de la caché KV y del runtime de `bailing_moe`.
- GPU recomendadas: no disponibles en la documentación; por tamaño de pesos (8,2 GB en BF16) el modelo no cabe en GPU de consumo de 8 GB en BF16, pero sí podría caber en GPUs de 16-24 GB (RTX 4090, A6000) si la implementación permite cargar el `custom_code` y cuantizar a FP16/INT8.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la model card indica que la inferencia requiere el código `bailing_moe` incluido y `trust_remote_code` activado con revisión fijada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta release (poziomka-instruct-OPRD-Link50-PowerOPD) | 4,12 B (MoE) | 2048 | Łodyga overall 2.12 / 2.25 en Run15 | no disponible | Hugging Face, requiere `custom_code` |
| Run15 (poziomka_experiment Run15) | no disponible | no disponible | Łodyga overall 2.25 | no disponible | referenciado como checkpoint del mismo autor |
| Link-50 | mismo base | no disponible | Łodyga overall 1.07 | no disponible | checkpoint intermedio referenciado |
| Instruktor Lotnictwa 7B 2 (profesor) | 7 B | no disponible | no disponible | no disponible | Hugging Face (cpral) |

## Limitaciones y advertencias

- Checkpoint experimental, no destinado a producción: el autor indica explícitamente que solo se activó PowerOPD muestreado a nivel de token durante la recuperación y que el rendimiento sigue por debajo de Run15.
- Caídas de calidad documentadas en matemáticas (1.16 frente a 1.72) y código (0.52 frente a 0.95) en la evaluación Łodyga.
- La ventana de contexto de 2048 tokens limita aplicaciones con conversaciones o documentos largos; el límite de respuesta de 256 tokens también condiciona salidas extensas.
- Idiomas: únicamente polaco según la model card; no hay evidencia de capacidades multilingües.
- Inferencia dependiente de `custom_code`: requiere revisar el código `bailing_moe` incluido y fijar una revisión antes de habilitar `trust_remote_code`, con el riesgo de seguridad que implica ejecutar código arbitrario del repositorio.
- Licencia no disponible: no se puede asumir uso comercial libre; debe verificarse con el autor antes de cualquier despliegue.
- Sesgos: no documentados; al tratarse de un modelo destilado de un profesor polaco de 7B sin información sobre el dataset de entrenamiento, los sesgos heredados son desconocidos.
- Riesgo de alucinación: no cuantificado, pero esperable en un modelo instructivo de 4B entrenado con respuestas de 256 tokens y sin datos de evaluación de factualidad.
- Precisión de las métricas: el autor advierte que tres ejecuciones de Łodyga ofrecen precisión limitada.
- Rendimiento de descargas y likes del repositorio: 0 y 0 en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link50-PowerOPD-a10-90)
- [Modelo base cpral/poziomka_instruct_eksperyment_bieg15_5214](https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214)
- [Profesor: Instruktor Lotnictwa 7B 2](https://huggingface.co/cpral/instruktor-lotnictwa-7B-2-hf)
- [OPRD-Link (repositorio)](https://github.com/adamo1139/OPRD-Link)
- [Łodyga (MT-Bench PL, repositorio)](https://github.com/adamo1139/lodyga)

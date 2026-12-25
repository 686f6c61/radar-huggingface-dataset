# RockTheBoat/poziomka-instruct-OPRD-Link-v02-100

## Resumen

Poziomka Run15 · OPRD-Link v0.2 + Top16 · step 100 es un checkpoint experimental de un modelo MoE en polaco, publicado por el usuario RockTheBoat en Hugging Face. Se trata de un estudiante independiente ("standalone student") obtenido mediante destilación de conocimiento a partir de Instruktor Lotnictwa 7B 2 (cpral/instruktor-lotnictwa-7B-2-hf), partiendo del checkpoint base cpral/poziomka_instruct_eksperyment_bieg15_5214.

El modelo emplea la arquitectura Bailing MoE (bailing_moe) con pesos en safetensors y código personalizado. Según los metadatos del Hub, el checkpoint tiene 4.119.797.632 parámetros totales y ocupa 8,2 GB en el repositorio. Está orientado a conversación en polaco, aunque el propio autor lo etiqueta como experimental.

Su relevancia es acotada: se trata de una instantánea intermedia (step 100) de un experimento de destilación con OPRD-Link, no de un modelo listo para producción. Las evaluaciones publicadas muestran un rendimiento inferior al checkpoint base Run15 en MT-Bench en polaco, por lo que debe considerarse material de investigación más que un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing MoE (bailing_moe), MoE, código personalizado |
| Parametros totales | 4.119.797.632 |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (límite de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors (exportado en BF16 con routers en FP32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Bailing MoE, con enrutadores congelados durante el entrenamiento y un FFN local de 25. Se entrenó con destilación de conocimiento mediante OPRD-Link (v0.2 + Top16) desde el profesor Frozen Link (SHA-256 `07fcd7613e814ad5b5d6e21d3154ca619349ff7ed8cd01a5949076ae3ca2aa18`) hacia el estudiante, usando como fuente de respuestas Instruktor Lotnictwa 7B 2. El estudiante generó 6.400 respuestas (960.200 tokens de respuesta) durante el entrenamiento.

Hiperparámetros: AdamW con LR pico de 1e-05, 5 pasos de warmup, esquema constante tras el warmup, batch global de 64, longitud máxima de respuesta de 256 tokens y límite de secuencia completa de 2048. La configuración de destilación incluye hidden weight 8, attention weight 6, coeficiente de log-norm de 0,1, sin pérdida de cambio residual; pesos MSE de relación de tokens de 50 tanto para embeddings de entrada como para la LM head; KL inversa conjunta sobre el top 16 renormalizado del estudiante con coeficiente 1; y normalización final y cabeza de salida entrenables. Los routers permanecen congelados. El autor indica que la inferencia requiere el código Bailing incluido y recomienda revisarlo antes de habilitar `trust_remote_code` y fijar una revisión.

Los diagnósticos de entrenamiento reportados muestran descensos en la pérdida (de 64,28 a 59,61 entre los primeros y últimos 5 pasos), en las distancias de representaciones ocultas, atención y FFN, y en la NLL del estudiante (de 0,925 a 0,707), con un ligero aumento del KL top-16 (de 0,627 a 0,630).

## Capacidades

- Generación de texto conversacional en polaco.
- Destilación de capacidades desde el profesor, con entrenamiento congelado de routers MoE.
- Soporte de conversación multi-turno limitado a una ventana de 2048 tokens.
- No se documenta soporte de tool calling, uso de agentes ni modos de razonamiento específicos.
- No se documentan capacidades de visión, audio ni multimodalidad.
- No se documenta capacidad de generación de código o matemáticas fiable: las puntuaciones publicadas en MT-Bench en polaco son bajas en esas áreas (0,27 en código y 0,94 en matemáticas).

## Casos de uso

- Investigación en destilación de conocimiento: el checkpoint permite estudiar la evolución del estudiante hacia el profesor mediante las métricas K1, K3 y KL por secuencia en los pasos 0, 50 y 100, y replicar experimentos con OPRD-Link.
- Análisis de arquitecturas MoE con routers congelados: útil para comparar el comportamiento de enrutadores congelados frente a entrenables en modelos de 4,1 mil millones de parámetros.
- Evaluación experimental en polaco: sirve como punto de partida para reproducir la evaluación Łodyga (MT-Bench PL) con el muestreador Poziomka y contrastar resultados con el checkpoint base Run15.
- Pruebas de pipelines de conversación en polaco: puede integrarse en prototipos de chat de una o dos vueltas (contexto de 2048 tokens) para validar infraestructura de despliegue antes de usar el checkpoint base.
- Estudio de la relación entre métricas de distribución (KL top-16) y calidad conversacional: el modelo ofrece datos medidos de cómo evoluciona la NLL del estudiante frente al profesor a lo largo de 100 pasos.
- Base para ajuste adicional: al ser un estudiante independiente en BF16 con routers FP32, puede usarse como punto de partida para fine-tuning experimental en tareas concretas en polaco, siempre que se respete la licencia (no disponible).
- Reproducción de experimentos: permite verificar los diagnósticos publicados (distancias ocultas, atención, FFN, MSE de embeddings y cabeza) con las semillas y datos documentados.

## Benchmarks y rendimiento

Evaluación de conversación en polaco con Łodyga (MT-Bench PL), tres ejecuciones con el muestreador Poziomka:

| Modelo | Overall | Turn 1 | Turn 2 | Polaco |
|---|---:|---:|---:|---:|
| Run15 | 2,25 | 2,46 | 2,03 | 94% |
| Este checkpoint | 1,55 | 1,75 | 1,35 | 96% |

Puntuaciones individuales del checkpoint: 1,54, 1,59 y 1,53 (desviación estándar 0,03). Ningún turno quedó vacío. Dos ejecuciones puntuaron 79 de 80 preguntas, cada una sin ambos turnos de una pregunta.

Desglose por categoría:

| Writing | Roleplay | Reasoning | Math | Code | Extraction | STEM | Humanities |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2,50 | 2,53 | 1,22 | 0,94 | 0,27 | 0,92 | 1,55 | 2,43 |

Diagnósticos de entrenamiento (medias de los primeros y últimos 5 pasos):

| Métrica | Primeros 5 | Últimos 5 | Cambio |
|---|---:|---:|---:|
| loss | 64,27559 | 59,60642 | -4,66917 |
| hidden_global_distance | 0,32502 | 0,27965 | -0,04537 |
| hidden_channel_distance | 0,40549 | 0,36548 | -0,04001 |
| hidden_norm_error | 0,08956 | 0,07736 | -0,01220 |
| attention_global_distance | 0,59270 | 0,53353 | -0,05916 |
| attention_channel_distance | 0,67469 | 0,62794 | -0,04675 |
| attention_norm_error | 0,15840 | 0,13591 | -0,02249 |
| ffn_global_distance | 0,66393 | 0,60429 | -0,05964 |
| ffn_channel_distance | 0,71804 | 0,66759 | -0,05045 |
| ffn_norm_error | 0,43523 | 0,32754 | -0,10769 |
| embedding_mse | 0,00916 | 0,00879 | -0,00037 |
| head_mse | 0,27876 | 0,27296 | -0,00580 |
| top16_kl | 0,62729 | 0,62972 | +0,00243 |
| student_nll | 0,92542 | 0,70714 | -0,21829 |
| teacher_nll | 1,61076 | 1,37706 | -0,23370 |
| train_rollout_logp_abs_diff | 0,01241 | 0,01046 | -0,00195 |
| grad_norm | 4,57751 | 2,11149 | -2,46602 |
| kl_k1 | 0,68560 | 0,67025 | -0,01534 |

Evaluación sobre respuestas muestreadas (K1 y K3 estiman KL inversa de estudiante a profesor por token):

| Paso | K1 | K3 | KL por secuencia | Tokens medios de respuesta | Límite alcanzado |
|---:|---:|---:|---:|---:|---:|
| 0 | 0,6756 | 0,6610 | 99,86 | 147,8 | 30,2% |
| 50 | 0,6567 | 0,6716 | 92,02 | 140,1 | 30,2% |
| 100 | 0,6805 | 0,6555 | 99,27 | 145,9 | 31,7% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 4,12 mil millones de parámetros totales y pesos safetensors en BF16, el peso completo ocupa aproximadamente 8,2 GB; en cuantizaciones de 4 bits podría reducirse a unos 2-3 GB, aunque el autor no publica recetas de cuantización.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con 12-16 GB de VRAM podría cargar el checkpoint en BF16; en consumer, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) serían suficientes. En datacenter, A100 (40/80 GB) o H100 (80 GB) permitirían mayor margen de batch.
- Cabe en GPU de consumo: probablemente sí (con 16 GB o más en BF16, dado el tamaño de 8,2 GB en disco), aunque no hay datos publicados de memoria pico.
- Opciones de despliegue: la inferencia requiere el código Bailing incluido en el repositorio y `trust_remote_code`, revisado y con revisión fijada. No hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Este checkpoint | 4,12 mil millones | 2048 tokens | no disponible | Hugging Face, 0 descargas |
| cpral/poziomka_instruct_eksperyment_bieg15_5214 | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| cpral/instruktor-lotnictwa-7B-2-hf | no disponible | no disponible | no disponible | Hugging Face (profesor destilado) |
| Run15 | no disponible | no disponible | no disponible | referenciado en la model card |

Comparativa de rendimiento en Łodyga (MT-Bench PL): Run15 obtiene 2,25 global y 94% en polaco; este checkpoint obtiene 1,55 global y 96% en polaco. Los datos de parámetros y contexto de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo etiqueta como experimental y como un "standalone student" de un proceso de destilación; no está pensado como modelo de producción.
- Rendimiento inferior al checkpoint base Run15 en la evaluación de conversación en polaco (1,55 frente a 2,25); las puntuaciones por categoría son especialmente bajas en código (0,27), extracción (0,92), matemáticas (0,94) y razonamiento (1,22).
- Un 31,7% de las respuestas muestreadas alcanzaron el límite de 256 tokens de respuesta, lo que sugiere tendencia a truncamientos.
- Ventana de contexto limitada a 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Idioma: solo se documenta polaco; no hay evidencias de capacidades multilingües.
- Licencia no disponible: no es posible confirmar los términos de uso comercial.
- Riesgo de alucinación: no evaluado de forma específica; el modelo se entrena como estudiante y no se reportan tasas de factualidad.
- Requiere ejecutar código personalizado (`trust_remote_code` con el código Bailing), con el riesgo de seguridad que implica; el autor recomienda revisarlo y fijar una revisión.
- No hay datos de sesgos, throughput ni latencia; 0 descargas y 0 likes en el Hub, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v02-100
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Modelo profesor: https://huggingface.co/cpral/instruktor-lotnictwa-7B-2-hf
- Repositorio OPRD-Link: https://github.com/adamo1139/OPRD-Link
- Evaluación Łodyga (MT-Bench PL): https://github.com/adamo1139/lodyga

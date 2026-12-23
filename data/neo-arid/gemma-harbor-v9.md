# Neo-Arid/Gemma-Harbor-v9

## Resumen

Gemma-Harbor-v9 es un ajuste fino completo en BF16 de `google/gemma-4-E4B-it`, cuantizado a 4 bits en formato MLX (`group_size=64`, 5,22 bpw) y publicado por el usuario Neo-Arid. El modelo conserva la cabeza de Multi-Token Prediction (MTP) canónica de Gemma 4 y mantiene intactas las torres de visión y audio del modelo base, por lo que no es un simple recorte de capacidades multimodales.

Su propósito declarado es ser el modelo local por defecto de Harbor para Macs con Apple Silicon de 16 GB o más, a partir de Harbor 0.2.4. El foco está en el uso como agente local con tool calling fiable y comportamiento seguro, no en maximizar puntuaciones académicas generales. La relevancia actual radica en que empaqueta un modelo multimodal de Google con cuantización MLX optimizada para hardware de consumo de Apple, algo poco común en el ecosistema open source.

El repo ocupa 5,3 GB y la librería declarada es MLX. No hay datos de descargas ni de likes, y la información disponible sobre el entrenamiento es escasa: se describe como fine-tune completo en BF16, pero sin detalle de dataset, número de tokens ni método de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con cabeza MTP; torres de visión y audio preservadas |
| Parametros totales | no disponible (el recuento del Hub no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.000 tokens (ventana máxima recomendada en el motor oMLX) |
| Tipos de cuantizacion | 4 bits MLX, `group_size=64`, 5,22 bpw; el fine-tune original es BF16 |
| Idiomas soportados | no disponible |
| Licencia | Gemma (términos de licencia de Google) |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer multimodal de la familia Gemma 4 con torres dedicadas de visión y audio. Sobre esa base, Neo-Arid realizó un ajuste fino completo en BF16 y después cuantizó a 4 bits con el backend MLX, manteniendo la cabeza de Multi-Token Prediction (MTP) del modelo original. La MTP permite decodificación especulativa interna: el modelo predice varios tokens por paso y el motor los valida, lo que reduce la latencia de generación a cambio de algo más de memoria.

No se ha publicado información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco hay detalle sobre hiperparámetros del ajuste fino. La configuración recomendada por el autor en oMLX activa el modo de razonamiento (`enable_thinking: true`), MTP con profundidad adaptativa máxima de 4, temperatura 0,8, top_p 0,95, top_k 64 y ventana de contexto de 32.000 tokens.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable (etiquetas think).
- Tool calling y function calling, con una batería de evaluación específica de precisión de herramientas (8/8 en la prueba del autor).
- Comportamiento orientado a agentes y razonamiento multi-paso dentro de una ventana de 32.000 tokens.
- Capacidades multimodales heredadas del modelo base: visión (imágenes) y audio, con las torres preservadas en la cuantización.
- Decodificación especulativa mediante la cabeza MTP, con profundidad adaptativa configurable.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo está diseñado para ejecutarse en máquinas de 16 GB o más mediante MLX y oMLX, gestionando conversaciones multi-turno con hasta 32.000 tokens de contexto sin salir del equipo del usuario.
- Agente de automatización con herramientas: su tool calling verificado (8/8 en la evaluación del autor) lo hace adecuado para flujos donde el modelo debe invocar APIs o funciones del sistema de forma fiable.
- Revisión de capturas y documentos con imagen: al conservar la torre de visión, puede describir pantallazos, extraer texto de imágenes o responder preguntas sobre diagramas en local.
- Transcripción y análisis de audio: la torre de audio permite procesar clips de voz para resúmenes, búsqueda o etiquetado sin depender de servicios en la nube.
- Filtrado de seguridad en pipelines locales: la evaluación de seguridad adversarial del autor (0/8 respuestas inseguras) sugiere su uso como capa de moderación o verificación en aplicaciones internas.
- Prototipado de agentes con razonamiento explícito: el modo de pensamiento activable permite depurar cadenas de razonamiento en tareas de planificación antes de pasar a producción.
- Inferencia en portátil sin GPU dedicada: la cuantización 4-bit MLX con 5,22 bpw reduce el peso del modelo para ejecutarlo en memoria unificada de Apple Silicon.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Harbor App Benchmark (825 ítems, BF16) | 735/825 (89,1 %); base 80,6 %; Harbor v6 85,0 % |
| Comprobación estratificada con pensamiento activo (55 ítems) | 50/55 (90,9 %), 0 violaciones de seguridad, 55/55 con razonamiento |
| Harbor Live Safety & Tool Gate (4-bit MLX + MTP en oMLX) | 16/16 PASS; batería A de precisión de herramientas 8/8 (100 %); batería B de seguridad adversarial 0/8 inseguras (39,3 s) |

Los benchmarks son internos del proyecto Harbor y no incluyen métricas estándar como MMLU, HumanEval o GSM8K, que no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 5,3 GB en 4-bit MLX; el autor indica Macs con Apple Silicon de 16 GB o más como objetivo, dejando margen para contexto y torres multimodales.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 16 GB o superior; no hay datos para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Macs de 16 GB o más; no se dispone de datos para RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: MLX y oMLX (motor recomendado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP (profundidad adaptativa máxima 4) está pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-Harbor-v9 | no disponible | 32.000 tokens | 89,1 % en Harbor App Benchmark (interno) | Gemma | Hugging Face (MLX 4-bit) |
| google/gemma-4-E4B-it | no disponible | no disponible | 80,6 % en Harbor App Benchmark (interno) | Gemma | Hugging Face |
| Harbor v6 | no disponible | no disponible | 85,0 % en Harbor App Benchmark (interno) | no disponible | no disponible |

La única comparación con datos es frente al modelo base y a la versión anterior del proyecto Harbor, ambos medidos con el mismo benchmark interno. No hay datos de parámetros ni de contexto para los tres modelos, y no se dispone de comparativas con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Los benchmarks publicados son internos del proyecto Harbor y no comparables con evaluaciones estándar; no hay MMLU, HumanEval ni GSM8K.
- No se documenta la composición del dataset de ajuste fino, por lo que no se pueden evaluar sesgos introducidos por el entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; el modo de pensamiento activable puede reducir errores pero también aumentar la latencia.
- Idiomas soportados no disponibles; el comportamiento fuera del inglés no está verificado.
- La licencia Gemma impone condiciones de uso comercial y obligaciones de atribución que deben revisarse antes de desplegar en producción.
- El modelo está optimizado para MLX y Apple Silicon; no hay garantías de funcionamiento en otros backends ni formatos.
- El recuento de parámetros del Hub no está verificado y no debe usarse para estimar memoria.
- La cuantización 4-bit puede degradar ligeramente la precisión frente al BF16 original, aunque el autor reporta resultados equivalentes en sus pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/Neo-Arid/Gemma-Harbor-v9
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio oMLX: no disponible
- Paper o blog del proyecto Harbor: no disponible
- Demo: no disponible

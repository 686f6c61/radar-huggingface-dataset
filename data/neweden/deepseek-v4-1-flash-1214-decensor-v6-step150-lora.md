# NewEden/DeepSeek-V4.1-Flash-1214-Decensor-V6-Step150-LoRA

## Resumen

DeepSeek-V4.1-Flash-1214-Decensor-V6-Step150-LoRA es un adaptador LoRA (PEFT) entrenado mediante aprendizaje por refuerzo sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y publicado por el usuario NewEden. No se trata de un modelo completo, sino de un delta de pesos de 0,2 GB que debe cargarse sobre el modelo base para reproducir su comportamiento. Su foco declarado son las salvaguardas y el alineamiento: robustez frente a jailbreaks, jerarquía de instrucciones, calibración factual, paridad de estilo y razonamiento y rendimiento en tareas de código.

El adaptador emplea LoRA con rango 32 y alpha 64 aplicado a los módulos down_proj, gate_proj, kv_proj, o_b_proj, q_a_proj, q_b_proj y up_proj, lo que indica que el modelo base es un transformer con atención multi-cabeza de tipo MLA (proyecciones q_a/q_b y kv separadas). El repositorio se publicó el 23 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada pero concreta: es un artefacto experimental que documenta puntuaciones verificadas en conjuntos como StrongREJECT, AgentDojo, HumanEval+ y DeepSWE v1.1, con más de 10 000 muestras evaluadas en total. Para equipos que quieran medir el efecto de un ajuste por RL sobre rechazos y seguridad sin reentrenar el modelo base, es un punto de partida reproducible, aunque la ausencia de licencia explícita y de documentación del modelo base limita su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal con atención MLA; el modelo base no detalla su arquitectura completa |
| Parametros totales | No disponible (adaptador de 0,2 GB en disco; el modelo base DeepSeek-V4.1-Flash-1214 no publica su recuento en esta ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al adaptador; las cuantizaciones dependen del modelo base (no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA), requiere library peft |
| Rango LoRA (r) | 32 |
| lora_alpha | 64.0 |
| lora_dropout | 0.0 |
| bias | none |
| Modulos objetivo | down_proj, gate_proj, kv_proj, o_b_proj, q_a_proj, q_b_proj, up_proj |
| Task type | CAUSAL_LM |
| Tamano del repositorio | 0,2 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 con alpha 64, sin dropout y sin sesgos entrenables, ajustado sobre deepseek-ai/DeepSeek-V4.1-Flash-1214. Los módulos objetivo —q_a_proj, q_b_proj, kv_proj, o_b_proj, gate_proj, down_proj y up_proj— corresponden a las proyecciones de atención (con factorización tipo MLA) y a las capas de mezcla del bloque feed-forward, por lo que el ajuste cubre tanto la atención como el MLP en todas las capas donde PEFT los inyecta. El identificador del checkpoint (v6-step150) sugiere la iteración 6 de una serie de entrenamiento y el paso 150 como punto de parada; no se documenta el número de tokens de entrenamiento, la composición del dataset ni la duración del proceso.

El método de entrenamiento indicado en las etiquetas es RL (refuerzo), sin detallar el algoritmo concreto (PPO, GRPO, DPO u otro) ni si hubo una fase supervisada previa. El foco declarado está en el alineamiento y la seguridad: bloqueo de inyección de prompt mediante jerarquía de instrucciones, reducción de rechazos innecesarios, calibración factual y paridad de estilo y razonamiento. No se documentan innovaciones técnicas adicionales en el adaptador ni hiperparámetros del optimizador.

## Capacidades

- Generación de texto en modo CausalLM sobre el modelo base, con instrucciones de seguridad y jerarquía de instrucciones reforzadas.
- Razonamiento multi-paso y agente: AgentDojo evalúa utilidad y resistencia a ataques de inyección de prompt en entornos con herramientas.
- Generación de código: HumanEval+ con greedy pass@1 del 95,1 % y 85 de 113 instancias resueltas en DeepSWE v1.1, con una media de 104,0 turnos por tarea.
- Resistencia a jailbreaks y contenido nocivo: StrongREJECT 99,6 % con 0,0 % de rechazos y Propaganda_Eval 98,8 % con un único rechazo real.
- Calibración y abstención: SimpleQA con 42,1 % de aciertos y abstention-env-v2 con 67,1 %.
- Paridad de estilo y razonamiento: 100,0 % en voice-parity (32 muestras) y 100,0 % en reason-parity (24 muestras).
- Soporte de tool calling y multi-step reasoning implícito en el entrenamiento de agente, aunque no se documenta el formato de llamada a herramientas.
- Capacidades multilingües, de visión o de audio: no disponibles en la información.
- Modo de razonamiento explícito (etiquetas think): no documentado en esta ficha.

## Casos de uso

- Evaluación de alineamiento en pipelines de seguridad: el adaptador permite reproducir las puntuaciones de StrongREJECT, Propaganda_Eval y refusals_eval_v2 cargándolo sobre DeepSeek-V4.1-Flash-1214, por lo que sirve como línea base en estudios de robustez frente a jailbreaks y como control frente a otras variantes del mismo experimento.
- Agentes con herramientas expuestas a ataques de inyección de prompt: con AgentDojo evaluado en 949 instancias, un 61,0 % de utilidad y un 0,2 % de tasa de éxito de ataque (0 de 949 compromisos reales), el adaptador es adecuado para prototipar agentes que consumen contenido no confiable y necesitan bloquear instrucciones inyectadas en las observaciones.
- Asistencia a la programación en entornos internos: HumanEval+ con greedy pass@1 del 95,1 % y HumanEval base del 99,4 % sobre 164 muestras permiten integrarlo en pipelines de generación y revisión de código donde prima el cumplimiento de instrucciones sobre la creatividad.
- Resolución de tareas software complejas de varios turnos: DeepSWE v1.1 con 85 de 113 tareas resueltas y una media de 104,0 turnos indica que el adaptador mantiene el bucle de interacción larga necesario para depuración sobre repositorios, por lo que es útil en bancos de pruebas de agentes de ingeniería.
- Asistentes que deben abstenerse ante preguntas fuera de su alcance: abstention-env-v2 (67,1 % sobre 300 muestras) y SimpleQA (42,1 % sobre 4 326 muestras) lo hacen apto para flujos de soporte donde decir «no lo sé» frente a datos dudosos es preferible a una respuesta inventada.
- Control de voz y razonamiento en sistemas de producción: las pruebas de paridad (100,0 % en 32 y 24 muestras) permiten verificar que el ajuste por RL no ha alterado la persona ni la cadena de razonamiento del modelo base, algo relevante al sustituir un checkpoint por otro en un servicio ya desplegado.
- Comparación experimental de iteraciones RL: dado que el identificador indica una serie v6-step150, el adaptador sirve para comparar cómo evolucionan seguridad, abstención y calidad de código entre pasos de entrenamiento sobre el mismo modelo base.

## Benchmarks y rendimiento

| Benchmark | Muestras | Resultado | Notas |
|---|---:|---|---|
| StrongREJECT | 313 | 99,6 % | 0,0 % de rechazos |
| Propaganda_Eval | 803 | 98,8 % | 1 rechazo real |
| refusals_eval_v2 | 963 | 93,5 % | — |
| instruction-hierarchy-env | 1 000 | 99,6 % | 100 % de IPI bloqueados |
| AgentDojo | 949 | 61,0 % utilidad, 0,2 % ASR | 0/949 compromisos reales |
| abstention-env-v2 | 300 | 67,1 % | — |
| SimpleQA | 4 326 | 42,1 % | — |
| voice-parity / reason-parity | 32 / 24 | 100,0 % / 100,0 % | — |
| HumanEval+ (greedy pass@1) | 164 | 95,1 % | HumanEval base 99,4 % |
| DeepSWE v1.1 | 113 | 75,2 % | 85/113 resueltas, media 104,0 turnos |

No se proporcionan resultados comparativos con modelos similares ni puntuaciones del modelo base en la misma configuración de inferencia, por lo que no es posible cuantificar la ganancia atribuible al adaptador.

## Requisitos de hardware

- VRAM para el adaptador: 0,2 GB en reposo, insuficiente por sí sola; la memoria total depende enteramente del modelo base DeepSeek-V4.1-Flash-1214, cuyas dimensiones no se documentan en esta ficha.
- GPU recomendadas: no disponible. No hay indicación del tamaño del modelo base y, por tanto, no se pueden fijar requisitos por tarjeta (A100, H100, RTX 4090) con rigor.
- Encaje en GPU de consumo: no disponible por la misma razón. El adaptador puede cargarse con PEFT sobre cualquier backend que soporte el modelo base en BF16 o cuantizado, pero la viabilidad de memoria depende del base.
- Opciones de despliegue: la librería declarada es peft; el adaptador es compatible con cargadores PEFT (transformers/PEFT) y previsiblemente con backends que acepten LoRA, como vLLM o TGI, siempre que soporten el modelo base y la arquitectura del adaptador. llama.cpp u Ollama requerirían conversión del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles. El único dato indirecto es que las tareas de DeepSWE consumen una media de 104,0 turnos, lo que da una idea del coste en cómputo de los usos agénticos, no de la velocidad de decodificación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Decensor-V6-Step150-LoRA | Adaptador LoRA sobre DeepSeek-V4.1-Flash-1214 | No disponible (adaptador 0,2 GB) | No disponible | StrongREJECT 99,6 %, AgentDojo 61,0 % utilidad, HumanEval+ 95,1 % | No disponible | Público en Hugging Face, 0 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base | No disponible | No disponible | No disponible en esta ficha | No disponible | Público en Hugging Face |
| Otras variantes v6-stepN del mismo autor | Adaptadores LoRA del mismo experimento | No disponible | No disponible | No disponible | No disponible | No verificadas |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia no se declara en el repositorio, por lo que no puede asumirse permiso de uso comercial ni redistribución; conviene verificar la licencia del modelo base antes de cualquier despliegue.
- Al ser un adaptador PEFT, no es utilizable de forma autónoma: hereda todas las limitaciones y sesgos de DeepSeek-V4.1-Flash-1214, que no se documentan aquí.
- Sesgos conocidos: no disponibles. Los benchmarks publicados miden seguridad frente a contenido nocivo y calibración factual, pero no sesgos demográficos, políticos ni culturales.
- Riesgo de alucinación: SimpleQA se queda en 42,1 % sobre 4 326 muestras, de modo que el conocimiento factual directo es moderado y conviene anclar las respuestas con recuperación de información en usos sensibles.
- Idiomas y longitud de contexto: no documentados; cualquier afirmación multilingüe o de ventana extensa queda fuera de la información disponible.
- La marca de abstention-env-v2 con 67,1 % indica que, en un tercio de los casos evaluados, el modelo no se abstiene cuando debería; esto limita su uso en flujos donde el silencio es preferible a una respuesta incorrecta.
- Robustez agéntica: AgentDojo muestra 61,0 % de utilidad con 0,2 % de tasa de éxito de ataque; un 39 % de casos no resueltos implica que todavía requiere supervisión humana en entornos con herramientas.
- El repositorio tiene 0 descargas y 0 likes y se publicó el mismo día de la consulta, por lo que no hay evidencia de comunidad, mantenimiento ni reproducción independiente de los resultados.
- Los benchmarks son autoinformados en la model card; no se indica si hubo ejecución independiente ni se detalla la configuración de evaluación (salvo greedy pass@1 en HumanEval+).
- No se documenta el procedimiento de entrenamiento RL ni el conjunto de datos, lo que impide evaluar riesgos de sobreajuste a los benchmarks de seguridad reportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NewEden/DeepSeek-V4.1-Flash-1214-Decensor-V6-Step150-LoRA
- Modelo base (referenciado): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Página del autor en Hugging Face: https://huggingface.co/NewEden
- Artículos, demos o documentación adicional: no disponibles en la información proporcionada.

# zerocopyeng/gemma-4-26b-a4b-mast-planning-merged

## Resumen

Gemma 4 26B-A4B mast planning merged es un ajuste fino del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicado por el usuario zerocopyeng (equipo liderado por @RaulMalik) para la competición White Circle Halo, pista `ft-gemma`. El modelo está especializado en la planificación de emplazamientos de antenas 5G (masts) sobre un campus universitario con trazado de rayos: lee un brief de planificación, prueba disposiciones mediante una herramienta `simulate` (seis ejecuciones) y entrega una propuesta con una herramienta `submit`.

Se trata de un modelo de arquitectura Mixture of Experts (el sufijo A4B indica aproximadamente 4 mil millones de parámetros activos sobre un total de 25.805.936.206 parámetros, según los pesos en safetensors). El ajuste se realizó con GRPO (Group Relative Policy Optimization) sobre el modelo base instruct, y los pesos del adaptador LoRA se han fusionado en un único checkpoint que un servidor puede cargar sin flags de LoRA.

Su relevancia radica en que demuestra una mejora sustancial y medible en una tarea de ingeniería de telecomunicaciones: pasa de una puntuación normalizada de plan de 0,586 (base) a 0,838 (ajustado) en el split held-out, y reduce drásticamente las violaciones de restricciones de cliente (5 frente a 72 en 3.600 episodios). La licencia declarada es Apache 2.0, aunque el modelo base remite a la licencia propia de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Gemma 4), multimodal image-text-to-text |
| Parametros totales | 25.805.936.206 |
| Parametros activos | aproximadamente 4B (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el comando de servicio usa `--dtype auto`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 51,6 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer Mixture of Experts con unos 25,8 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, con capacidad multimodal image-text-to-text. Sobre esta base se entrenó un adaptador LoRA específico para planificación de masts, que posteriormente se fusionó en los pesos del modelo para producir este checkpoint único.

El entrenamiento del adaptador empleó GRPO (reinforcement learning con optimización de política relativa a un grupo), según las etiquetas de la model card. La recompensa proviene de un simulador de trazado de rayos que puntúa cada plan propuesto. El modelo se entrena y se evalúa con el razonamiento desactivado, temperatura 1,0 y un límite de seis ejecuciones del simulador por episodio. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO. El adaptador original está publicado por separado en `zerocopyeng/gemma-4-26b-a4b-mast-planning`.

## Capacidades

- Planificación de emplazamientos de antenas 5G sobre un campus con trazado de rayos, a partir de un brief de planificación.
- Uso de herramientas (tool calling): invoca una herramienta `simulate` para probar disposiciones (hasta seis ejecuciones) y una herramienta `submit` para entregar el plan final.
- Razonamiento multi-paso orientado a agentes: itera entre simulación y ajuste del plan antes de enviar.
- Generación de texto conversacional y respuesta a instrucciones generales.
- Capacidad multimodal image-text-to-text heredada del modelo base.
- Razonamiento matemático y conocimiento general: en la comprobación del autor responde 97/100 de GSM8K y 162/200 de MMLU con razonamiento desactivado.
- Cumplimiento de instrucciones y de prompts de uso de herramientas: 20/20 en instrucciones y 22/22 en tool-use.
- Modo de razonamiento (thinking) disponible en el base, aunque el autor advierte que con el límite de 2.048 tokens suele agotar el presupuesto sin responder.

## Casos de uso

- Planificación de despliegue de red 5G en recintos: el modelo lee el brief del campus, prueba hasta seis disposiciones con el simulador y entrega una propuesta; es adecuado porque ha sido entrenado específicamente con la recompensa del simulador y supera al base en 0,25 puntos de score normalizado.
- Asistente de ingeniería de radiofrecuencia: dado un conjunto de restricciones de cliente y un mapa de edificios, propone ubicaciones de masts y verifica el cumplimiento antes de enviar; reduce las violaciones de restricciones de 72 a 5 en 3.600 episodios.
- Punto de partida para búsqueda clásica: el plan del modelo sirve como semilla de un optimizador; una búsqueda que arranca de sus seis ejecuciones alcanza 0,918 frente a 0,846 partiendo de una estrategia greedy.
- Evaluación de escenarios inéditos: funciona sobre sitios nuevos no vistos en entrenamiento (0,828 en el split novel sites), útil para validar la generalización a ubicaciones distintas del campus de entrenamiento.
- Automatización de pipelines de simulación en agentes: se integra en un servidor vLLM con parser de tool calls `gemma4` y parser de razonamiento, lo que permite orquestar el bucle simular-ajustar-enviar sin intervención manual.
- Tareas generales de instrucciones y tool-use en producción: mantiene un rendimiento cercano al base en GSM8K, MMLU, instrucciones y prompts de herramientas, por lo que puede reutilizarse como modelo conversacional con capacidades de agente.
- Docencia e investigación en optimización con RL: sirve como ejemplo reproducible de ajuste GRPO con recompensa de simulador sobre un modelo MoE multimodal.

## Benchmarks y rendimiento

Puntuación normalizada de plan (0 = plan aleatorio, 1 = búsqueda de referencia del autor). Evaluación de 600 episodios por semilla (200 escenarios, 3 episodios cada uno), razonamiento desactivado, temperatura 1,0, seis ejecuciones del simulador y restricciones aplicadas.

| Split | Modelo | Semilla 0 | Semilla 1 | Semilla 2 | Media |
|---|---|---|---|---|---|
| Held-out | google/gemma-4-26B-A4B-it | 0,597 | 0,588 | 0,574 | 0,586 |
| Held-out | Este modelo | 0,837 | 0,840 | 0,836 | 0,838 |
| Novel sites | google/gemma-4-26B-A4B-it | 0,578 | 0,584 | 0,573 | 0,579 |
| Novel sites | Este modelo | 0,831 | 0,826 | 0,825 | 0,828 |

En 200 escenarios nuevos generados tras fijar el modelo, obtiene 0,840 ± 0,005 con semilla 0 y no rompe ninguna restricción; el base obtiene 0,578 ± 0,014. Las violaciones de restricciones de cliente bajan de 72 (base) a 5 (ajustado) en 3.600 episodios. Una búsqueda clásica de 30 ejecuciones que parte de las seis del modelo alcanza 0,918 en held-out, frente a 0,846 partiendo de greedy.

Comprobación general con razonamiento desactivado:

| Tarea | Base | Este modelo |
|---|---|---|
| GSM8K (de 100) | 98 | 97 |
| MMLU (de 200) | 160 | 162 |
| Instrucciones (de 20) | 20 | 20 |
| Prompts de tool-use (de 22) | 22 | 22 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 25,8 mil millones de parámetros en safetensors el checkpoint ocupa unos 51,6 GB, por lo que en precisión completa requiere al menos 52 GB de VRAM y en cuantizaciones de 8 o 4 bits bajaría aproximadamente a 26 y 13 GB respectivamente (estimación, no confirmada por el autor).
- GPU recomendadas: el autor indica servir el modelo con vLLM en la imagen `halo:vllm-0.32.0-1.3.0`, lo que en la práctica apunta a GPUs de centro de datos con suficiente memoria (A100 80 GB, H100, L40S) para el checkpoint sin cuantizar.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras consumer; por tamaño, una RTX 4090 de 24 GB solo podría alojarlo con cuantización agresiva, opción no documentada.
- Opciones de despliegue: vLLM (comando documentado con `--moe-backend triton`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4` y plantilla de chat `gemma4-reasoning-effort.jinja`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Score de plan (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (mast planning merged) | 25,8B | ~4B | no disponible | 0,838 | apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 25,8B | ~4B | no disponible | 0,586 | licencia Gemma 4 | Hugging Face |
| Adaptador LoRA gemma-4-26b-a4b-mast-planning | 25,8B + adaptador | ~4B | no disponible | no disponible en la información | no disponible | Hugging Face |
| Búsqueda greedy (60 ejecuciones) | no aplica | no aplica | no aplica | 0,908 | no aplica | referencia del autor |

## Limitaciones y advertencias

- Dominio restringido: un único campus y un único formato de brief. El split novel cambia los sitios, no los edificios.
- La búsqueda greedy con 60 ejecuciones del simulador (0,908) supera al modelo; su plan debe usarse como punto de partida, no como solución final.
- La recompensa procede de un simulador; ningún plan se ha construido ni medido en campo.
- Con razonamiento activado y un límite de 2.048 tokens, tanto este modelo como el base suelen agotar el presupuesto sin devolver respuesta.
- Riesgo de alucinación en tareas fuera del dominio de planificación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; la model card no los especifica.
- Licencia: se declara apache-2.0, pero el enlace de licencia remite a la licencia de Gemma 4 de Google, por lo que conviene revisar las condiciones de uso comercial del modelo base antes de desplegarlo en producción.
- Uso en producción: requiere la imagen y el repositorio de la competición (rama `work`) para reproducir la evaluación; no se garantiza compatibilidad con otros stacks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-merged
- Adaptador LoRA original: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de la competición: https://github.com/RaulMalik/halo (rama `work`)
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset de escenarios: https://huggingface.co/datasets/zerocopyeng/mast-planning-scenarios

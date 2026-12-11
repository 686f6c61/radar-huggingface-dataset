# zerocopyeng/gemma-4-26b-a4b-mast-planning-merged

## Resumen

Gemma 4 26B-A4B for mast planning (merged) es un ajuste fino del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por el usuario zerocopyeng en el marco de la competición White Circle Halo (track `ft-gemma`). El modelo está especializado en la planificación de emplazamientos de antenas 5G (masts) sobre un campus universitario modelado con trazado de rayos. Para ello, el modelo recibe un briefing de planificación, prueba distintas disposiciones espaciales mediante una herramienta `simulate` (hasta seis ejecuciones) y presenta una propuesta final con una herramienta `submit`.

El modelo parte de una arquitectura Mixture of Experts (MoE) con 25.805.936.206 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token (según la nomenclatura A4B del modelo base). Se ha entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base, y los pesos del adaptador LoRA se han fusionado en un único checkpoint cargable directamente con transformers o vLLM sin necesidad de flags adicionales.

Su relevancia radica en que demuestra una mejora sustancial y medible frente al modelo base en una tarea de razonamiento espacial y uso de herramientas: pasa de una puntuación normalizada de 0,586 a 0,838 en el split held-out, y reduce las violaciones de restricciones de cliente de 72 a 5 en 3.600 episodios de evaluación. Es un caso práctico de cómo el RL con recompensa de simulador puede especializar un modelo generalista para un dominio técnico concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Gemma 4 |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4.000 millones (denominacion A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF/AWQ no documentada por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B, un transformer con capas de mezcla de expertos (MoE) que activa aproximadamente 4.000 millones de parámetros por token sobre un total de 25.800 millones. Es un modelo multimodal de tipo image-text-to-text, aunque el ajuste fino se centra en la generación de texto y el uso de herramientas. El adaptador se entrenó con GRPO (reinforcement learning con recompensa basada en el simulador de trazado de rayos del campus) y posteriormente se fusionó con los pesos base para producir un checkpoint único.

El entrenamiento se realizó en el contexto de la competición Halo, con un formato de tarea concreto: lectura de un briefing, invocación de la herramienta `simulate` (seis ejecuciones por episodio) y envío de la propuesta con `submit`. La recompensa es la puntuación normalizada del simulador, donde 0 corresponde a un plan aleatorio y 1 a la búsqueda de referencia del autor. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO más allá del GRPO.

## Capacidades

- Planificación espacial de emplazamientos de antenas 5G sobre un campus modelado con trazado de rayos.
- Uso de herramientas (tool calling): invocación de `simulate` para evaluar disposiciones y `submit` para entregar la propuesta final.
- Razonamiento multi-paso dentro de un episodio de planificación, con hasta seis iteraciones de simulación.
- Generación de texto general: en la evaluación del autor responde correctamente 97 de 100 problemas de GSM8K y 162 de 200 preguntas de MMLU con el razonamiento desactivado.
- Seguimiento de instrucciones: 20 de 20 instrucciones correctas en la comprobación del autor.
- Uso de herramientas en prompts generales: 22 de 22 prompts de tool-use correctos.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque no se documenta su rendimiento tras el ajuste.
- Modo de razonamiento (thinking) disponible mediante el parser `gemma4` de vLLM, aunque el autor recomienda desactivarlo porque el modelo fue entrenado sin él.

## Casos de uso

- Planificación de despliegue de redes 5G en entornos controlados: el modelo lee un briefing de cobertura y restricciones, prueba hasta seis configuraciones con el simulador y entrega una propuesta que respeta las restricciones del cliente. Es adecuado porque el ajuste GRPO ha reducido drásticamente las violaciones de restricciones (5 frente a 72 del modelo base en 3.600 episodios).
- Generación de puntos de partida para optimización clásica: una búsqueda clásica que arranca desde las seis simulaciones del modelo alcanza 0,918 en el split held-out, frente a 0,846 si arranca desde una estrategia greedy. El modelo sirve como inicializador inteligente de pipelines de optimización.
- Evaluación de escenarios de cobertura en campus y recintos universitarios: útil para equipos de ingeniería de radio que necesitan explorar rápidamente alternativas de emplazamiento antes de un estudio detallado.
- Automatización de informes técnicos de planificación: el modelo puede redactar la justificación de una propuesta a partir del briefing y de los resultados de simulación, integrado en un pipeline de documentación.
- Asistente de tool calling en dominios técnicos: sirve como referencia para construir agentes que encadenan llamadas a simuladores o servicios externos con validación de restricciones.
- Investigación en RL con recompensa de simulador: el checkpoint y el adaptador publicado permiten reproducir y extender el experimento de GRPO sobre una tarea de planificación espacial con métricas objetivas.
- Pruebas de robustez de agentes en producción: con 0,840 ± 0,005 en 200 escenarios frescos y cero violaciones de restricciones, es un candidato para validar pipelines de agentes que requieren cumplimiento estricto de reglas.

## Benchmarks y rendimiento

Puntuación normalizada de plan (0 = plan aleatorio, 1 = búsqueda de referencia del autor). Evaluación con razonamiento desactivado, temperatura 1,0, seis ejecuciones de simulador y restricciones aplicadas; 600 episodios por split y semilla.

| Split | Modelo | Semilla 0 | Semilla 1 | Semilla 2 | Media |
|---|---|---|---|---|---|
| Held-out | google/gemma-4-26B-A4B-it | 0,597 | 0,588 | 0,574 | 0,586 |
| Held-out | Este modelo | 0,837 | 0,840 | 0,836 | 0,838 |
| Novel sites | google/gemma-4-26B-A4B-it | 0,578 | 0,584 | 0,573 | 0,579 |
| Novel sites | Este modelo | 0,831 | 0,826 | 0,825 | 0,828 |

En 200 escenarios frescos generados tras fijar el modelo, este obtiene 0,840 ± 0,005 (semilla 0) sin violar restricciones, frente a 0,578 ± 0,014 del modelo base.

Comprobación general fuera del dominio de planificación (razonamiento desactivado):

| Tarea | Modelo base | Este modelo |
|---|---|---|
| GSM8K (aciertos de 100) | 98 | 97 |
| MMLU (aciertos de 200) | 160 | 162 |
| Instrucciones (aciertos de 20) | 20 | 20 |
| Tool-use (aciertos de 22) | 22 | 22 |

Referencia de búsqueda clásica: partiendo de las seis simulaciones del modelo alcanza 0,918 tras 30 ejecuciones de simulador en held-out; partiendo de greedy, 0,846. Una búsqueda greedy con 60 ejecuciones alcanza 0,908, por encima del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8 mil millones de parámetros en safetensors, en FP16 requiere aproximadamente 52 GB de VRAM; en cuantización de 8 bits, unos 26 GB; en 4 bits, unos 13-14 GB (estimaciones a partir del tamaño del repo de 51,6 GB; el autor no publica requisitos oficiales).
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantización de 8 bits; RTX 4090 24 GB o RTX 3090 24 GB con cuantización de 4 bits.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente con cuantización de 4 bits y asumiendo posibles degradaciones de calidad no documentadas.
- Despliegue: vLLM es la opción recomendada por el autor, con la imagen `halo:vllm-0.32.0-1.3.0` y flags específicos (`--moe-backend triton`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4`, `--chat-template` con el template de reasoning effort). También es cargable con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 26B-A4B mast planning) | 25,8 mil millones (aprox. 4 mil millones activos) | No disponible | 0,838 en held-out; 0,828 en novel sites | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 25,8 mil millones (aprox. 4 mil millones activos) | No disponible | 0,586 en held-out; 0,579 en novel sites | Apache 2.0 | Hugging Face |
| Búsqueda greedy con 60 simulaciones | No aplica (algoritmo) | No aplica | 0,908 en held-out | No aplica | Referencia interna del autor |
| Búsqueda clásica desde el modelo (30 simulaciones) | No aplica (algoritmo) | No aplica | 0,918 en held-out | No aplica | Referencia interna del autor |

No se dispone de comparación con otros modelos de la misma categoría (ajustes finos de planificación de redes) en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: un solo campus y un único formato de briefing. El split novel cambia los emplazamientos, pero no los edificios.
- Una búsqueda greedy con 60 ejecuciones de simulador (0,908) supera al modelo; la propuesta del modelo debe entenderse como punto de partida para una búsqueda posterior, no como solución final.
- La recompensa proviene del simulador: ningún plan fue construido ni medido en campo, por lo que la validez física real no está verificada.
- Con el modo thinking activado y un límite de 2.048 tokens, tanto el modelo como la base a menudo agotan el límite y no devuelven respuesta; el autor recomienda ejecutarlo con razonamiento desactivado.
- Riesgo de alucinación en la justificación de propuestas y en la interpretación de briefings fuera del formato entrenado.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no documentados; el ajuste se realizó sobre un dominio y formato en inglés presumiblemente, sin confirmación.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de uso comercial de Gemma antes de desplegar en producción.
- El checkpoint fusionado elimina la necesidad de cargar LoRA, pero impide separar el adaptador del modelo base para experimentos de ablación (el adaptador original está publicado por separado).
- No se documentan requisitos de hardware oficiales ni latencias; las estimaciones de VRAM son cálculos a partir del tamaño del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-merged
- Adaptador LoRA original: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de la competición: https://github.com/RaulMalik/halo (rama `work`)
- Dataset de escenarios: https://huggingface.co/datasets/zerocopyeng/mast-planning-scenarios
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

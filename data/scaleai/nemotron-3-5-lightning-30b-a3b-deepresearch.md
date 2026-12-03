# ScaleAI/Nemotron-3.5-Lightning-30B-A3B-DeepResearch

## Resumen

Nemotron-3.5-Lightning-30B-A3B-DeepResearch es un modelo de investigación profunda (deep research) desarrollado por Scale AI mediante ajuste fino sobre NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16. Se trata de un modelo híbrido Mamba-Transformer con arquitectura de mezcla de expertos (MoE) que cuenta con 31.577.940.288 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. Está diseñado específicamente para operar en un bucle agéntico que combina búsqueda web, lectura de páginas y ejecución de código Python hasta emitir una respuesta final.

La relevancia de este checkpoint radica en que representa la etapa "After RL" del proceso de post-entrenamiento descrito en el whitepaper de Scale AI, donde el modelo alcanza mejoras sustanciales frente a su base en benchmarks de investigación como HLE (37,2 frente a 25,8), GAIA (80,6 frente a 65,7), BrowseComp (46,4 frente a 37,0) y DeepSearchQA (76,0 frente a 69,1). El modelo está pensado para ser desplegado dentro de un arnés agéntico (NeMo Gym) con herramientas de búsqueda, visita de páginas y Python, no como un chat aislado.

El modelo se distribuye bajo licencia OpenMDW-1.1, soporta únicamente inglés, y requiere transformers 5.x para cargarse correctamente, ya que la arquitectura `nemotron_h` no está presente en la rama 4.x. Su ventana de contexto operativa es de 131.072 tokens, con hasta 32.768 tokens de salida por turno y hasta 400 turnos por rollout.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-Transformer con mezcla de expertos (MoE), `nemotron_h` |
| Parametros totales | 31.577.940.288 |
| Parametros activos | Aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en BF16/safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (license: other) |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer híbrido que combina capas Mamba con capas de atención y una arquitectura MoE de 30B totales con unos 3B activos. El proceso de post-entrenamiento consta de tres fases: primero, un ajuste fino supervisado (SFT) sobre trayectorias multi-turno de investigación profunda que incluyen reinicios de contexto (156 pasos); segundo, una fusión por interpolación lineal de los pesos ajustados con los del modelo base (0,7 ajustado, 0,3 base); y tercero, un entrenamiento con refuerzo (RL) usando NeMo RL y el entorno NeMo Gym de investigación profunda, con 30 pasos sobre 800 prompts de razonamiento, consulta y multi-hop, calificación mediante un modelo juez, tasa de aprendizaje 5e-6, contexto de 131.072 tokens y hasta 400 turnos sin reinicio de contexto durante el entrenamiento.

Una innovación destacable del flujo de evaluación es el mecanismo de reinicio de contexto: cuando el prompt supera el límite, el historial se recorta a la pregunta y a las últimas 3 rondas de herramientas (límite de 97.280 tokens para HLE, GAIA y DeepSearchQA, y 50.000 para BrowseComp). Además, cada pregunta admite hasta 3 intentos y se aplica una lista de bloqueo que elimina de los resultados de búsqueda y visitas los sitios conocidos por publicar respuestas de benchmarks. Es importante señalar que la cabeza de predicción multi-token (MTP) del modelo base no fue entrenada y no está incluida en este checkpoint (`num_nextn_predict_layers` es 0), por lo que no debe usarse decodificación especulativa MTP con este modelo.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a investigación profunda.
- Uso de herramientas (tool calling / function calling) con soporte para búsqueda web, visita de páginas y ejecución de Python.
- Operación agéntica en bucle: búsqueda, lectura, ejecución de código y síntesis de respuesta final.
- Modo de razonamiento activado por defecto, desactivable mediante `chat_template_kwargs={"enable_thinking": False}`.
- Conservación del razonamiento de turnos anteriores en el prompt (`truncate_history_thinking=False` por defecto), relevante en conversaciones con múltiples preguntas del usuario.
- Capacidad multi-hop: resolución de preguntas que requieren encadenar varias consultas y fuentes.
- Soporte de contexto largo (131.072 tokens) para acumular resultados de herramientas y páginas visitadas.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación web automatizada: el modelo ejecuta un bucle de búsqueda, visita de páginas y síntesis, adecuado para generar informes sobre temas que requieren consultar múltiples fuentes y encadenar hallazgos (multi-hop).
- Asistentes de análisis competitivo: dado un contexto de 131.072 tokens, puede acumular resultados de búsqueda y páginas visitadas de varios competidores y producir una comparativa estructurada con citas de las fuentes consultadas.
- Verificación de datos con ejecución de código: al disponer de una herramienta Python, puede calcular agregados, validar cifras extraídas de páginas web o transformar datos tabulares antes de responder.
- Automatización de due diligence documental: combinando búsqueda web y lectura de páginas, resulta adecuado para recopilar y contrastar información pública sobre empresas, personas o productos en flujos de investigación con múltiples turnos.
- Integración en pipelines de agentes vía vLLM: el modelo se sirve con `--enable-auto-tool-choice` y parsers `nemotron_v3` y `qwen3_coder`, lo que permite conectarlo a orquestadores de agentes que expongan herramientas mediante la API compatible con OpenAI.
- Generación de respuestas fundamentadas en fuentes: el diseño del bucle agéntico (búsqueda, visita, Python) y el bloqueo de sitios con respuestas de benchmarks lo orientan a tareas donde la trazabilidad de fuentes es importante, como resúmenes de literatura técnica o monitoring de noticias.
- Evaluación interna de agentes de investigación: sirve como modelo de referencia para comparar arneses agénticos propios frente a los resultados publicados en HLE, GAIA, BrowseComp y DeepSearchQA.

## Benchmarks y rendimiento

| Modelo | HLE | GAIA | BrowseComp | DeepSearchQA (Mean-F1) |
|---|---|---|---|---|
| Nemotron 3.5 Lightning (base) | 25,8 | 65,7 | 37,0* | 69,1 |
| After SFT and merge | 32,5 | 72,5 | 38,8 | 73,0 |
| Nemotron-3.5-Lightning-30B-A3B-DeepResearch (after RL) | 37,2 | 80,6 | 46,4 | 76,0 |

Notas de medición: el arnés es el bucle de investigación profunda de NeMo Gym con tres herramientas (búsqueda web, visita de página, Python); contexto de 131.072 tokens, hasta 32.768 tokens de salida por turno y 400 turnos; reinicio de contexto a 97.280 tokens para HLE, GAIA y DeepSearchQA y a 50.000 para BrowseComp; temperatura 1,0 y top_p 0,95; conjuntos completos: HLE text-only (2.158), GAIA text-only validation (103), BrowseComp (1.266), DeepSearchQA (900); media de 3 ejecuciones (avg@3); jueces: o3-mini (HLE, BrowseComp), gpt-4.1 (GAIA), gemini-2.5-flash (DeepSearchQA). El asterisco en BrowseComp del modelo base indica que es la cifra publicada por NVIDIA, no medida por Scale AI. La fila de este modelo aplica las mismas reglas de errores de herramientas que su entrenamiento RL (reintento de búsquedas fallidas, protección contra llamadas duplicadas), mientras que las otras dos filas no. Los resultados provienen del bucle agéntico completo; una llamada de chat aislada con estos pesos no los reproduce.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en BF16 (31.577.940.288 parámetros) se requieren aproximadamente 63 GB solo para los pesos, más memoria para KV cache y contexto; el despliegue probado usa 2 GPU H100 con tensor-parallel de 2.
- GPU recomendadas: 2× H100 (configuración validada con vLLM 0.27.1); configuraciones multi-GPU con A100 80 GB son viables por capacidad de memoria, aunque no se han validado en la información disponible.
- GPU de consumo: no cabe en una GPU de consumo individual en BF16; no se dispone de información sobre cuantizaciones GGUF/INT4 publicadas para este checkpoint.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--tensor-parallel-size 2 --max-model-len 131072 --reasoning-parser nemotron_v3 --tool-call-parser qwen3_coder --enable-auto-tool-choice`) y transformers 5.17.0 o superior; sin los paquetes `mamba-ssm` y `causal-conv1d`, transformers usa código PyTorch más lento para las capas Mamba. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HLE | GAIA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-DeepResearch | 31,5B totales / ~3B activos | 131.072 | 37,2 | 80,6 | OpenMDW-1.1 | Hugging Face (ScaleAI) |
| Nemotron 3.5 Lightning (base) | 31,5B totales / ~3B activos | No disponible | 25,8 | 65,7 | No disponible | Hugging Face (nvidia) |
| After SFT and merge (etapa intermedia) | 31,5B totales / ~3B activos | No disponible | 32,5 | 72,5 | No disponible | No distribuido como checkpoint independiente en la información disponible |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría (agentes de investigación profunda) en la información proporcionada.

## Limitaciones y advertencias

- El modelo fue entrenado para investigación web en inglés; el soporte de otros idiomas no está garantizado y la model card solo declara `en`.
- Los resultados publicados solo se reproducen dentro del bucle agéntico completo (herramientas, reinicio de contexto y reintentos); una llamada de chat aislada no alcanza esas cifras.
- La cabeza MTP no está incluida (`num_nextn_predict_layers` = 0); no debe usarse decodificación especulativa MTP con este checkpoint.
- Requiere transformers 5.x; la rama 4.x no incluye la arquitectura `nemotron_h`.
- Sin `mamba-ssm` y `causal-conv1d`, la inferencia en transformers es notablemente más lenta en las capas Mamba; para servicio se recomienda vLLM.
- El modo de razonamiento está activado por defecto y `truncate_history_thinking` es `False`, lo que incrementa el consumo de contexto en conversaciones multi-turno.
- Riesgo de alucinación: no se documenta en la información disponible un mecanismo de verificación de fuentes más allá del bucle de herramientas; las respuestas finales dependen de la calidad de las búsquedas y páginas visitadas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia OpenMDW-1.1: deben revisarse los términos del archivo LICENSE del repositorio antes de un uso comercial; la model card no detalla restricciones adicionales.
- El uso de listas de bloqueo de sitios con respuestas de benchmarks en la evaluación implica que el rendimiento en dominios donde abundan respuestas filtradas puede diferir del reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScaleAI/Nemotron-3.5-Lightning-30B-A3B-DeepResearch
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Whitepaper (Scale AI Labs): https://labs.scale.com/papers/post-training-nemotron-for-deep-research
- Licencia (archivo en el repositorio): LICENSE

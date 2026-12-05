# philomath-1209/gpt2-reward_model_hh-rlhf

## Resumen

El modelo `philomath-1209/gpt2-reward_model_hh-rlhf` es un modelo de recompensa (reward model) construido sobre el backbone de GPT-2 y entrenado con el dataset de preferencias Anthropic HH-RLHF. Lo desarrolla el usuario independiente philomath-1209 y su funcion es asignar una puntuacion escalar a una respuesta de texto, de forma que, ante dos respuestas a un mismo prompt, la preferida por humanos reciba una puntuacion mayor. Es, por tanto, una pieza del pipeline de RLHF (Reinforcement Learning from Human Feedback), no un modelo generativo.

La relevancia del modelo es fundamentalmente didactica y de investigacion: implementa el objetivo Bradley-Terry desde cero en lugar de recurrir a frameworks preexistentes de entrenamiento de reward models, lo que lo convierte en una referencia util para entender la mecanica de preference learning. Con 124,4 millones de parametros y una ventana de 512 tokens, es deliberadamente pequeno y cabe en cualquier GPU de consumo.

No obstante, su rendimiento es modesto: una precision de validacion del 62,48 % y de test del 62,61 %, apenas por encima del azar (50 %) en una tarea de comparacion por pares. Debe entenderse como una prueba de concepto o una base sobre la que experimentar, no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 con cabeza lineal de recompensa (reward head) |
| Parametros totales | 124.440.577 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone Transformer de GPT-2 (openai-community/gpt2) como extractor de representaciones. Para cada respuesta de entrada, el tokenizador de GPT-2 produce la secuencia de tokens, el Transformer genera estados ocultos contextuales y se selecciona la representacion del ultimo token no de padding (calculado como la suma de la mascara de atencion menos uno). Esa representacion pasa por una capa lineal que devuelve un unico escalar de recompensa, sin aplicar sigmoide: el objetivo Bradley-Terry opera directamente sobre la diferencia de recompensas entre la respuesta elegida y la rechazada, usando `logsigmoid` por estabilidad numerica.

El entrenamiento se realizo sobre el split de entrenamiento de Anthropic/hh-rlhf, dividido de forma determinista en 144.720 ejemplos de entrenamiento y 16.080 de validacion, manteniendo separado el split de test original de 8.552 ejemplos, usado solo para evaluacion final. La configuracion fue: longitud maxima 512, batch de 32, learning rate 1e-5, weight decay 0,01, gradient clipping 1,0, cinco epocas configuradas, precision mixta BF16, scheduler de warmup lineal (10 %) y decaimiento, semilla 42 y AdamW con grupos de parametros separados para excluir bias y normalizacion del weight decay. Se guardaron checkpoints por epoca (`latest_model.pt` y `best_model.pt`), seleccionandose la epoca 4 por mejor precision de validacion. El autor documenta un fallo de implementacion del scheduler que desincronizo el numero de pasos configurados (22.615) del contador global real (27.138), llevando el learning rate a cero en la ultima epoca; el checkpoint elegido (epoca 4) no se vio afectado.

## Capacidades

- Puntuacion de respuestas: devuelve un escalar de recompensa para una respuesta dada, util para ranking y filtrado.
- Comparacion por pares: dados dos textos de respuesta, permite determinar cual recibe mayor recompensa y, por tanto, cual se prefiere segun el modelo.
- Preference learning: entrenado con el objetivo Bradley-Terry sobre pares elegido/rechazado.
- Extraccion de caracteristicas: la etiqueta `feature-extraction` indica que puede usarse para obtener representaciones internas del backbone GPT-2.
- Integracion en pipelines de RLHF: pensado como componente de recompensa en procesos de optimizacion de politicas.
- Idioma: solo ingles; no se documenta soporte multilingue.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de respuestas generadas: dado un conjunto de candidatas para un mismo prompt, el modelo las puntua y se conservan las de mayor recompensa; adecuado por su bajo coste computacional (124 M de parametros) para prefiltrar grandes volumenes antes de una revision humana.
- Investigacion en RLHF: sirve como reward model de referencia en experimentos academicos donde se quiere evitar depender de frameworks cerrados y entender cada etapa del pipeline.
- Docencia y prototipado: su implementacion desde cero del objetivo Bradley-Terry lo hace idoneo para explicar preference learning en cursos y talleres.
- Evaluacion comparativa de modelos generativos: usar la recompensa como metrica automatica aproximada para comparar dos versiones de un modelo de chat en ingles.
- Construccion de datasets de preferencias: puntuar pares de respuestas para generar etiquetas sinteticas que amplien o depuren un dataset de preferencias, siempre con supervision humana posterior.
- Baseline en experimentos de alineamiento: punto de partida para medir la mejora de reward models mas grandes o mejor entrenados sobre HH-RLHF.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Epoca del mejor checkpoint | 4 |
| Perdida de validacion | 0,6311 |
| Precision de validacion | 62,48 % |
| Perdida de test | 0,6362 |
| Precision de test | 62,61 % |
| Perdida de entrenamiento (epoca 5) | 0,5704 |
| Precision de entrenamiento (epoca 5) | 68,78 % |

La diferencia entre precision de validacion y de test es de solo 0,13 puntos porcentuales. No se han publicado comparaciones con otros reward models en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (124 M de parametros), alrededor de 0,25 GB en BF16/FP16 y menos de 0,2 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU moderna es suficiente; se puede ejecutar en CPU con latencia aceptable para lotes pequenos.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria del sistema.
- Opciones de despliegue: transformers (libreria nativa, requiere `trust_remote_code` por el tag `custom_code`); no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia muy rapida en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-reward_model_hh-rlhf | 124 M | 512 | Reward model (Bradley-Terry) | MIT | Hugging Face |
| Reward models de OpenAssistant (p. ej. basados en DeBERTa) | no disponible | no disponible | Reward model | no disponible | no disponible |
| Reward models de Anthropic/otros sobre HH-RLHF | no disponible | no disponible | Reward model | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Precision modesta: 62,6 % en test implica que el modelo se equivoca en aproximadamente 4 de cada 10 comparaciones; no es fiable como juez automatico sin supervision.
- Solo ingles: entrenado exclusivamente con HH-RLHF en ingles; su uso en castellano no esta validado.
- Ventana limitada: 512 tokens, insuficiente para respuestas largas o conversaciones multi-turno extensas.
- Sesgos del dataset: hereda los sesgos presentes en Anthropic HH-RLHF, incluidos sesgos de estilo y de contenido de las anotaciones humanas.
- Riesgo de recompensa espuria: al ser un reward model pequeno, puede explotarse mediante reward hacking en bucles de RL; requiere regularizacion y evaluacion cuidadosa.
- Fallo documentado de entrenamiento: el scheduler presento una desincronizacion de pasos que llevo el learning rate a cero en la ultima epoca; aunque el checkpoint elegido no se vio afectado, conviene revisar la implementacion antes de reentrenar.
- Licencia MIT: permite uso comercial, pero el modelo base GPT-2 y el dataset HH-RLHF tienen sus propias condiciones que deben verificarse por separado.
- Requiere `trust_remote_code`: el tag `custom_code` implica ejecutar codigo del repositorio, con el riesgo de seguridad asociado.
- Escaso soporte de la comunidad: 145 descargas y 0 likes en el momento de la consulta, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philomath-1209/gpt2-reward_model_hh-rlhf
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
- Dataset Anthropic HH-RLHF: https://huggingface.co/datasets/Anthropic/hh-rlhf

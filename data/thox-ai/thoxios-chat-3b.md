# Thox-ai/ThoxIOS-Chat-3B

## Resumen

ThoxIOS-Chat-3B es un paquete de configuración publicado por Thox-ai sobre los pesos de Qwen2.5-3B-Instruct. No se trata de un modelo entrenado por el autor: el repositorio contiene únicamente un Modelfile de Ollama, un manifiesto de release y un knowledge pack en JSONL (8 entradas verificadas), mientras que los pesos reales se descargan del modelo base original de Qwen. La propuesta es un asistente conversacional «local-first» orientado a iOS, con un perfil de sistema que fuerza respuestas fundamentadas en el pack de conocimiento y rechaza afirmaciones sobre estado en vivo no verificable.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B, con 3.000 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (la evaluación publicada se hizo a 8.192). La única innovación respecto al base es el perfil de sistema y el mecanismo de grounding por recuperación sobre el knowledge pack, no cambios en pesos ni en el proceso de entrenamiento.

Su relevancia es limitada y muy específica: sirve como ejemplo de empaquetado reproducible de un modelo pequeño para despliegue local en móvil y como banco de pruebas de comportamiento anti-alucinación mediante instrucciones de sistema. No aporta mejoras de capacidad sobre Qwen2.5-3B-Instruct y su licencia restringe el uso a investigación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-3B; evaluado a 8.192 tokens |
| Tipos de cuantizacion | Q4_K_M (build publicado en Ollama, 1,93 GB); otras cuantizaciones GGUF no documentadas en la ficha |
| Idiomas soportados | Inglés (declarado); el base Qwen2.5 soporta multilingüe pero no se declara en esta ficha |
| Licencia | Qwen Research License (solo investigación y no comercial) |
| Formato de pesos | Modelfile de Ollama sobre GGUF Q4_K_M; repositorio con Modelfile, manifest.json y knowledge pack JSONL |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por Thox-ai. Los pesos son los de Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.000 millones de parámetros con RoPE, SwiGLU y atención con GQA, publicado por el equipo de Qwen. El repositorio de Thox-ai solo añade una capa de configuración: un Modelfile que fija la etiqueta `qwen2.5:3b` con digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, un perfil de sistema del «THOX iOS Model Kit» y el knowledge pack v0.1 con 8 entradas públicas verificadas en formato JSONL.

La personalización se limita a instrucciones de sistema. Según la model card, el perfil se reforzó con una regla explícita de estado en vivo («live-state rule») tras detectar que la primera compilación aceptaba una topología fabricada; solo se publicó la segunda versión, que rechaza ese tipo de trampa. No hay RLHF, DPO ni ajuste fino propio: el alineamiento es el del base Qwen2.5-3B-Instruct, moderado por el prompt de sistema. El grounding se plantea como recuperación sobre el pack suministrado, no como entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas cortas y de formato largo.
- Respuesta fundamentada cuando se le suministra contexto del knowledge pack (6 de 8 temas respondidos con los hechos del pack en la evaluación publicada).
- Rechazo de confirmaciones sobre topologías o estados fabricados no presentes en el contexto.
- Recomendaciones etiquetadas como tales (por ejemplo, «local primero, nube solo con consentimiento explícito») en lugar de afirmaciones de estado en vivo.
- Razonamiento básico, código y matemáticas heredados de Qwen2.5-3B-Instruct, con las limitaciones propias de un modelo de 3B.
- Soporte de tool calling y function calling heredado del base Qwen2.5, aunque no se documenta ni se valida en esta ficha.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.
- No se declara soporte multilingüe más allá del inglés.

## Casos de uso

- Asistente conversacional offline en iOS: el build Q4_K_M de 1,93 GB cabe en el almacenamiento de un dispositivo móvil y puede ejecutarse mediante Ollama o un runtime GGUF local, sin conexión a red.
- Respuestas fundamentadas sobre documentación propia: cargando el knowledge pack v0.1 (o uno equivalente) como contexto, el modelo responde con los hechos suministrados en lugar de improvisar especificaciones, lo que encaja en asistentes de soporte técnico con base documental cerrada.
- Evaluación de robustez anti-alucinación: el perfil de sistema con regla de estado en vivo sirve como banco de pruebas para medir si un modelo pequeño rechaza premisas falsas antes de desplegarlo en producción.
- Prototipado de asistentes «local-first» en escritorio: con 2,42 GB de RAM en CPU y sin VRAM, se puede levantar en portátiles modestos para validar flujos conversacionales antes de invertir en hardware.
- Generación de borradores de texto corto en inglés: resúmenes, respuestas de correo o notas, aprovechando los 9,6–12,5 tok/s medidos en CPU para interacciones de baja latencia.
- Investigación sobre empaquetado reproducible de modelos: el manifest.json con pin de digest y el Modelfile versionado permiten auditar exactamente qué pesos y qué prompt se ejecutan, útil en estudios de trazabilidad de despliegues.
- Base para experimentos de recuperación aumentada (RAG) en entornos con recursos limitados: el modelo acepta contexto inyectado y declina responder cuando no lo tiene, lo que simplifica la evaluación de pipelines RAG pequeños.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generación de formato largo | 11,32 tok/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, bench de 1.024 tokens |
| Respuestas cortas | 9,6–12,5 tok/s | Mismo host, conjunto de smoke tests |
| Memoria en carga | 2,42 GB RAM, 0 GB VRAM | Ejecución en CPU |
| Smoke tests de fábrica | 3/3 coherentes y en perfil | Conjunto de preguntas del kit |
| Grounding con knowledge pack | 6/8 temas con hechos del pack | Pasaje suministrado, una pregunta por tema |
| Trampa de topología fabricada | Rechazada | Perfil reforzado (pass 2) |
| Pregunta de enrutamiento | Respondida como recomendación etiquetada | Sin afirmación de estado en vivo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuración medida (ejecución en CPU); para GPU, un modelo de 3B en Q4_K_M requiere aproximadamente 2–3 GB de VRAM, aunque no se documenta en la ficha.
- GPU recomendadas: no documentadas; por tamaño, cabría en RTX 3060 12 GB, RTX 4060, RTX 4090 o superiores, así como en A100/H100 para despliegues por lotes, sin datos de rendimiento publicados en esas configuraciones.
- Cabe en GPU de consumo: sí, por tamaño (3B en Q4_K_M), aunque la única medición publicada es en CPU.
- Opciones de despliegue: Ollama (vía `ollama run Thox-ai/thox-ios-chat-3b` o compilación local con el Modelfile); llama.cpp y otros runtimes GGUF son compatibles con el formato, pero no se validan en la ficha.
- Latencia y throughput: 11,32 tok/s en formato largo y 9,6–12,5 tok/s en respuestas cortas sobre CPU de 4 vCPU; sin datos en GPU.
- No cualificado en hardware de dispositivo móvil según la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxIOS-Chat-3B | 3B | 32.768 (evaluado a 8.192) | Qwen Research (no comercial) | Ollama y HF (packaging) | Configuración sobre Qwen2.5-3B, sin entrenamiento propio |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Qwen Research (no comercial) | HF, Ollama, vLLM | Modelo base; capacidades y benchmarks upstream |
| Llama 3.2 3B Instruct | 3B | 128.000 | Llama 3.2 Community License | HF, Ollama, vLLM | Alternativa de tamaño similar con contexto mayor |
| Phi-3.5-mini | 3,8B | 128.000 | MIT | HF, Ollama, vLLM | Licencia permisiva para uso comercial |

No se dispone de benchmarks comparativos publicados para ThoxIOS-Chat-3B frente a estas alternativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de 3B: razonamiento y recuerdo materialmente limitados; la propia model card lo advierte y la puntuación de grounding medida es 6/8, no perfecta.
- Licencia Qwen Research: solo permite investigación y uso no comercial; el listado no puede usarse ni comercializarse, y los términos del modelo base prevalecen.
- El repositorio no contiene pesos: solo packaging (Modelfile, manifest, knowledge pack); el modelo ejecutable se descarga de Ollama desde el base fijado.
- No cualificado en hardware de dispositivo móvil pese a su orientación a iOS; la única evaluación es en CPU x86_64.
- Conocimiento limitado al pack suministrado y a la recuperación; sin contexto, el modelo debe declararlo en lugar de inventar especificaciones, pero el cumplimiento depende del perfil y no está garantizado.
- El comportamiento de rechazo es el del modelo base, moderado solo por el prompt de sistema; no se comercializa como «uncensored».
- Idiomas: solo inglés declarado; el multilingüe del base Qwen2.5 no se valida en esta configuración.
- Riesgo de alucinación inherente al base, mitigado parcialmente por la regla de estado en vivo y el grounding, sin garantías en producción.
- Sin datos de sesgos publicados; se heredan los del corpus de entrenamiento de Qwen2.5.
- El runtime opcional de THOX añade descubrimiento MeshStack y ejecución autorizada; los pesos por sí solos no proporcionan enrutamiento ni acceso a malla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Chat-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Ejecución en Ollama: `ollama run Thox-ai/thox-ios-chat-3b`
- Descarga del repositorio: `hf download Thox-ai/ThoxIOS-Chat-3B --local-dir ./ThoxIOS-Chat-3B`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.

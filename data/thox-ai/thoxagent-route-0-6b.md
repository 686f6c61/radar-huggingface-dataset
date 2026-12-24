# Thox-ai/ThoxAgent-Route-0.6B

## Resumen

ThoxAgent-Route-0.6B es un modelo de 0,6 mil millones de parámetros publicado por Thox-ai como capa de enrutamiento y clasificación dentro de la familia THOX Agent. El modelo no entrena pesos nuevos: empaqueta los pesos upstream de Qwen/Qwen3-0.6B, byte a byte idénticos según la model card, junto con un perfil de sistema orientado a clasificación y propuesta estructurada de rutas, más un Knowledge Pack versionado (v0.1, 8 entradas JSONL). Es, por tanto, un release de configuración y empaquetado, no de entrenamiento.

La propuesta encaja en el segmento local-first / on-device: el repositorio se distribuye como definición de Ollama y como GGUF cuantizado Q4_K_M de 523 MB, con soporte declarado para llama.cpp y Ollama. Su relevancia para desarrolladores es concreta: sirve como pieza barata de decisión (elegir herramienta, ruta o respuesta) dentro de un pipeline de agentes, dejando el razonamiento caro a un modelo mayor.

El contexto declarado en la card es de 8.192 tokens con una huella de 1,53 GB medida, y el idioma soportado según los metadatos es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-0.6B); detalles concretos de capas y atención no disponibles en la información proporcionada |
| Parámetros totales | 0,6B |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (huella de 1,53 GB declarada para ese contexto) |
| Tipos de cuantización | GGUF Q4_K_M (archivo de 523 MB); safetensors mencionado en la card anterior |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0, heredada de Qwen3; elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) |
| Formato de pesos | GGUF / definición Modelfile para Ollama; safetensors mencionado |

## Arquitectura y entrenamiento

El modelo reutiliza los pesos de Qwen3-0.6B sin modificación. La model card es explícita: "THOX did not train these weights" y los pesos son byte-idénticos al modelo base fijado. Por tanto no hay dataset de entrenamiento propio, ni fase de RLHF/DPO, ni técnica de atención nueva atribuible a este release. Lo que aporta Thox-ai es el empaquetado: un Modelfile para Ollama, un manifiesto de release con el pin del modelo base, un perfil de sistema especializado en clasificación y propuesta de rutas, y un Knowledge Pack v0.1 de 8 entradas verificadas en JSONL.

La especialización por configuración, y no por ajuste de pesos, explica los resultados medidos: las diferencias frente al base son pequeñas y dentro del ruido estadístico admisible (±4 puntos con 150 ítems). El efecto técnico principal observado es una reducción de longitud en las respuestas (639 tokens de mediana en GSM8K frente a 703 del base), lo que abarata la inferencia y encaja con la función de enrutador.

## Capacidades

- Generación de texto en inglés.
- Clasificación y propuesta estructurada de rutas, con un perfil de sistema diseñado para decidir a qué herramienta o submodelo derivar una solicitud.
- Soporte de function calling en formato nativo, con una tasa de llamada nativa del 95,9% sobre 146 prompts de evaluación.
- Capacidad de abstención explícita: 100% de no-llamada en las 100 preguntas de control sin herramienta aplicable.
- Razonamiento aritmético y de nivel escolar (GSM8K, MATH niveles 1–4), con modo de razonamiento activado (etiquetas think) durante la evaluación.
- Uso como pieza de agente de varios pasos, limitado por su tamaño y por una ventana de 8.192 tokens.
- No dispone de visión, audio ni capacidades multimodales según la información disponible.

## Casos de uso

- Enrutamiento de consultas en un pipeline de agentes: el modelo clasifica la entrada y propone la herramienta o modelo destino. Cabe en 523 MB en Q4_K_M, por lo que puede ejecutarse en el mismo nodo que el modelo principal sin competir por VRAM.
- Filtro previo de llamadas a herramientas: con un 100% de abstención cuando ninguna herramienta encaja, evita invocar funciones inexistentes y reduce errores en bucle de agente.
- Puerta de entrada en asistentes locales on-device: decide si una petición se resuelve con el Knowledge Pack v0.1 o se escala a un modelo mayor, manteniendo el tráfico sensible en local.
- Clasificación de intenciones en sistemas de una sola GPU pequeña o CPU: los 64,23 tok/s en CPU para respuestas largas declarados por el autor permiten atender clasificaciones cortas con latencia baja.
- Enrutado de tareas dentro de una malla de dispositivos (la arquitectura propietaria MeshStack de THOX): el modelo actúa como selector de nodo o especialista; su pequeño tamaño lo hace apto para dispositivos tipo PC o GPU de gama media.
- Evaluación de respuestas y validación de formato JSON: al proponer rutas estructuradas, sirve como capa de saneado entre el modelo grande y el orquestador, obligando a devolver un esquema fijo.
- Generación de razonamiento breve para tareas de matemáticas escolares: las métricas de 74% en GSM8K y 66% en MATH L1–4 lo sitúan justo en la frontera de utilidad para ejercicios de nivel escolar, con la ventaja de respuesta corta (medianas de 639 y 1.376 tokens).

## Benchmarks y rendimiento

Mediciones del autor, ejecutadas el 2026-12-13 sobre el modelo publicado en Ollama (versión 0.40.22), con 150 ítems por conjunto, razonamiento activado, semilla por ítem y prompt de sistema plano. El margen de error declarado es de ±4 puntos con 150 ítems y ±7 con 50, por lo que las diferencias pequeñas deben leerse como empates.

| Test | Base Qwen3-0.6B | ThoxAgent-Route-0.6B |
|---|---|---|
| GSM8K accuracy | 73,3% | 74,0% |
| MATH L1–4 accuracy | 66,7% | 66,0% |
| ARC-Challenge accuracy | 64,0% | 62,7% |
| Tool calls: native call made | 95,2% | 95,9% |
| Tool calls: exact match | 34,2% | 35,6% |
| No call when no tool fits | 100,0% | 100,0% |
| GSM8K median reply tokens | 703 | 639 |
| MATH median reply tokens | 1.528 | 1.376 |
| ARC median reply tokens | 482 | 452 |

Rendimiento de inferencia declarado por el autor: 64,23 tok/s en CPU para generación larga, con huella de 1,53 GB a 8.192 tokens de contexto.

## Requisitos de hardware

- VRAM estimada: 523 MB de carga en disco para GGUF Q4_K_M; huella total medida por el autor de 1,53 GB a 8.192 tokens de contexto, lo que deja el consumo real en torno a esa cifra.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; RTX 4090, A100 o H100 resultan sobredimensionadas para este modelo y solo tienen sentido si se comparte el nodo con el modelo principal de la pipeline.
- Cabe en cualquier GPU de consumo (GTX 1650, RTX 3050, RTX 4060 y superiores) y también en CPU, con 64,23 tok/s medidos en esta última.
- Opciones de despliegue: Ollama (publicado como `thox-ai/thoxagent-route-0.6b`), llama.cpp y GGUF en otros runtimes compatibles. vLLM y TGI no están mencionados en la información disponible.
- Latencia y throughput: 64,23 tok/s medidos en CPU para generación larga; no se publican cifras de latencia en GPU ni de time-to-first-token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAgent-Route-0.6B | 0,6B | 8.192 | Apache-2.0 | GSM8K 74%, MATH L1–4 66%, ARC-C 62,7%, tool calls exact 35,6% | GGUF y Ollama; repo con 0 descargas |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en esta información | Apache-2.0 | GSM8K 73,3%, MATH L1–4 66,7%, ARC-C 64,0%, tool calls exact 34,2% | Disponible en Hugging Face; ampliamente usado |
| Funciones del propio ThoxAgent | No disponibles | No disponibles | No disponibles | No disponibles | No disponibles |

El comparable directo es Qwen3-0.6B: dentro del margen de error declarado, las cifras son equivalentes, y las ganancias se concentran en longitud de respuesta y en una tasa de coincidencia exacta en tool calls ligeramente mejor. En la información disponible no se han listado modelos alternativos de enrutamiento de tamaño similar; no hay datos.

## Limitaciones y advertencias

- No hay entrenamiento: cualquier mejora observada proviene del perfil de sistema y del prompt utilizado, no de pesos ajustados. El autor advierte que las secciones heredadas de la card anterior no se volvieron a medir.
- Ventana de contexto de 8.192 tokens: insuficiente para documentos largos, historiales extensos o prompts de sistema con un Knowledge Pack amplio. El propio Knowledge Pack v0.1 solo ocupa 4,6 KB y 8 entradas.
- Idioma: únicamente inglés según los metadatos; no hay declaración de soporte para castellano ni otros idiomas.
- Coincidencia exacta de tool calls del 35,6%: un tercio de las llamadas salen mal formadas o con argumentos incorrectos. En producción hay que validar y reparar la salida antes de ejecutarla.
- Sesgos: al heredar los pesos de Qwen3-0.6B, arrastra los sesgos de su corpus de entrenamiento; no hay evaluación de sesgos en la información disponible.
- Riesgo de alucinación: alto en un modelo de 0,6B. La precisión de 62,7% en ARC-Challenge y 66% en MATH L1–4 indica que no es fiable como generador de respuesta final sin verificación.
- Licencia Apache-2.0 con obligación de mantener el aviso de Qwen3. Los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) tienen su propio marco, que no se detalla en la card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y creado el 2026-11-01: no hay evidencia de uso en comunidad ni de soporte a largo plazo.
- El tamizaje para dispositivos THOX no está cerrado: la card indica literalmente "Not sized for THOX devices: device fit not measured yet".
- Las métricas proceden de una única ejecución en un solo PC; el autor recomienda tratar números próximos como empate.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxAgent-Route-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Ejecución con Ollama: `ollama run thox-ai/thoxagent-route-0.6b`
- Badges del modelo: https://huggingface.co/Thox-ai/ThoxAgent-Route-0.6B/resolve/main/assets/thoxagent-route-0.6b-badges.png
- Diagrama de construcción y ejecución: https://huggingface.co/Thox-ai/ThoxAgent-Route-0.6B/resolve/main/assets/thoxagent-route-0.6b-stack.png
- Gráfica de precisión en razonamiento: https://huggingface.co/Thox-ai/ThoxAgent-Route-0.6B/resolve/main/assets/thoxagent-route-0.6b-accuracy.png
- Gráfica de tool calling: https://huggingface.co/Thox-ai/ThoxAgent-Route-0.6B/resolve/main/assets/thoxagent-route-0.6b-tools.png
- Gráfica de longitud de respuesta: https://huggingface.co/Thox-ai/ThoxAgent-Route-0.6B/resolve/main/assets/thoxagent-route-0.6b-tokens.png
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.

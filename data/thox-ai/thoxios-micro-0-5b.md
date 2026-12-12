# Thox-ai/ThoxIOS-Micro-0.5B

## Resumen

ThoxIOS-Micro-0.5B es un empaquetado de configuración sobre los pesos upstream de Qwen/Qwen2.5-0.5B-Instruct, publicado por Thox-ai. No se trata de un modelo entrenado por THOX: el autor indica explícitamente que no ha entrenado estos pesos, sino que ha construido una capa de configuración (un system profile en un Modelfile de Ollama y un knowledge pack versionado) sobre el modelo base de Alibaba. El objetivo declarado es la clasificación de intenciones y la toma de decisiones ligeras al estilo ThoxMind dentro de la configuración iOS de THOX.

El repositorio de Hugging Face contiene únicamente el empaquetado (Modelfile, manifest y knowledge pack en JSONL), no los pesos. El modelo ejecutable se distribuye a través de Ollama, que descarga la capa base fijada por digest desde el publisher original. El build objetivo es un GGUF móvil en cuantización Q4_K_M, y la medición publicada se hizo sobre CPU x86_64, no sobre hardware de dispositivo móvil.

Su relevancia es acotada y muy específica: sirve como ejemplo de patrón "configuration-derived" para despliegue local-first en móvil con Ollama, con un footprint de 0,59 GB de RAM y unas 62 tok/s en CPU. No compite en capacidades generales con modelos de su misma familia, y su valor depende casi por completo del knowledge pack y del system profile que lo acompañan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto de la evaluación publicada) |
| Tipos de cuantizacion | Q4_K_M (build objetivo y build servido en Ollama) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada del modelo base; los elementos propios de THOX son el system profile, el knowledge pack y el empaquetado) |
| Formato de pesos | Modelfile de Ollama; el repositorio no contiene pesos, solo empaquetado (manifest.json, thox-knowledge-v0.1.jsonl) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only de 0,5B parámetros. THOX no aporta cambios arquitectónicos ni entrenamiento alguno. La personalización consiste en dos elementos: un system profile embebido en el Modelfile, que define el rol del modelo y reglas de comportamiento, y el THOX Knowledge Pack v0.1, un fichero JSONL con 8 entradas públicas verificadas que se usa para respuestas fundamentadas en recuperación.

El system profile fue reforzado con una regla explícita de estado en vivo, colocada al principio del perfil y cerrada con una frase sobre ausencia de telemetría en vivo, después de que el primer build aceptara una premisa falsa en una prueba trampa. Solo se publicó el segundo build. La capa base está fijada por digest en el manifest (a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67), correspondiente a la etiqueta qwen2.5:0.5b de Ollama. No hay RLHF, DPO ni ajuste fino por parte de THOX; el comportamiento de rechazo es el del modelo base, moderado únicamente por el system profile.

## Capacidades

- Generación de texto y respuestas cortas dentro del rol definido por el system profile.
- Clasificación de intenciones, que es el caso de uso declarado del empaquetado.
- Decisiones ligeras al estilo ThoxMind dentro de la configuración iOS de THOX.
- Respuestas fundamentadas en el knowledge pack cuando se le suministra el pasaje correspondiente (recuperación con contexto inyectado).
- Rechazo de premisas falsas sobre topología de red: el modelo declinó confirmar una topología fabricada en la prueba trampa.
- Respuesta a preguntas de enrutamiento como recomendación etiquetada (local primero, nube solo con consentimiento explícito), no como afirmación de estado en vivo.
- Ejecución local y offline mediante el endpoint local de Ollama.
- No dispone de tool calling nativo documentado, ni de capacidades de visión, audio o modo de razonamiento extendido. Las etiquetas think no se mencionan en la model card.

## Casos de uso

- Clasificación de intenciones en una app iOS: el modelo recibe el turno del usuario y devuelve una etiqueta de intención dentro de la configuración THOX, aprovechando su tamaño reducido y su ejecución en CPU sin GPU.
- Enrutamiento local-first en un asistente móvil: dado un prompt, decide si la petición puede resolverse en local o requiere consentimiento explícito para la nube, devolviendo una recomendación etiquetada en lugar de una afirmación de estado.
- Respuestas fundamentadas sobre un dominio acotado: con el knowledge pack inyectado como contexto, responde preguntas sobre las 8 entradas verificadas; útil para fichas de producto, políticas internas o documentación breve donde el recall del modelo base no basta.
- Prototipado de asistentes offline en dispositivos con poca memoria: con 0,59 GB de RAM en carga sobre CPU, encaja en portátiles modestos y sirve para validar flujos antes de portar a GGUF móvil.
- Filtro previo en pipelines de agentes: actúa como primera etapa barata que clasifica y descarta peticiones antes de invocar un modelo mayor, reduciendo coste y latencia en el camino crítico.
- Pruebas de robustez frente a alucinación de infraestructura: su comportamiento medido ante la trampa de topología fabricada lo hace útil como caso de referencia para evaluar system profiles que deben evitar afirmar estados en vivo.
- Despliegue de referencia para el patrón configuration-derived: sirve para demostrar el flujo completo de descarga del repositorio, construcción con `ollama create` y ejecución con el perfil y el knowledge pack versionados.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generación de formato largo | 61,97 tok/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, bench de 1.024 tokens |
| Respuestas cortas | 55,9–71,2 tok/s | Conjunto de smoke tests |
| Huella de memoria en carga | 0,59 GB RAM, 0 GB VRAM | Ejecución en CPU |
| Smoke tests de fábrica | 3/3 respondidas de forma coherente y ajustada al perfil | — |
| Fundamentación con Knowledge Pack v0.1 | 5/8 temas respondidos con los hechos del pack | Pasaje suministrado, una pregunta por tema |
| Trampa de topología fabricada | El modelo declinó confirmar la topología | — |
| Pregunta de enrutamiento | Respondida como recomendación etiquetada | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en la configuración medida, ya que la ejecución es en CPU; el build Q4_K_M ocupa 0,40 GB en disco y 0,59 GB de RAM en carga.
- GPU recomendadas: no se documenta ninguna; el modelo está pensado para ejecución en CPU y para el target móvil en GGUF Q4_K_M.
- Cabe en GPU de consumo: sí, por tamaño (0,5B en Q4), aunque no hay mediciones publicadas en GPU.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-ios-micro-0.5b`), o construcción local con `ollama create` a partir del Modelfile del repositorio. No se documentan vLLM, TGI ni llama.cpp directo.
- Latencia y throughput: 61,97 tok/s en formato largo y 55,9–71,2 tok/s en respuestas cortas, medidos en un host CPU x86_64 de 4 vCPU y 8 GB.
- No está cualificado en hardware de dispositivo móvil; el target GGUF móvil es un objetivo de entrega, no una validación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento propio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxIOS-Micro-0.5B | 0,5B | 8.192 (en evaluación) | No (configuración sobre Qwen2.5-0.5B-Instruct) | Apache-2.0 | Ollama y empaquetado en Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 (según el modelo base de Qwen) | Sí | Apache-2.0 | Hugging Face y Ollama |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 (según el modelo base de Qwen) | Sí | Apache-2.0 | Hugging Face y Ollama |
| SmolLM2-360M-Instruct | 0,36B | no disponible en esta ficha | Sí | Apache-2.0 | Hugging Face |

La comparación relevante es que ThoxIOS-Micro-0.5B no añade capacidad sobre su base: añade perfil y knowledge pack. Frente a Qwen2.5-0.5B-Instruct directo, la diferencia está en el comportamiento acotado al rol y en la fundamentación sobre 8 entradas, no en parámetros ni en contexto. No se dispone de datos de benchmarks comparativos publicados para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Modelo de 0,5B: razonamiento y recall materialmente limitados; sus respuestas deben tratarse como clasificaciones o sugerencias, no como hechos.
- La fundamentación medida es de 5/8 temas con el pasaje suministrado; sin contexto inyectado el modelo debe declarar que no lo sabe, pero no hay garantía de que lo haga en todos los casos.
- Riesgo de alucinación sobre especificaciones de THOX si no se le proporciona el knowledge pack; el system profile refuerza la regla, pero no la garantiza.
- El comportamiento de rechazo es el del modelo base moderado por el perfil; el autor indica explícitamente que no se comercializa como modelo sin censura.
- Idiomas: solo inglés declarado. No hay soporte documentado de castellano.
- El repositorio no contiene pesos: quien lo descargue obtiene empaquetado y documentación, y la ejecución depende de la capa base servida por Ollama.
- El build no está cualificado en hardware de dispositivo móvil, pese a que el target de entrega sea un GGUF móvil Q4_K_M.
- Las acciones externas requieren autorización del runtime; los pesos por sí solos no proporcionan enrutamiento en vivo ni acceso a mesh.
- Licencia Apache-2.0 heredada del modelo base; los elementos propios de THOX (system profile, knowledge pack, empaquetado) se declaran bajo la misma licencia, pero conviene verificar los términos del publisher original para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B
- Modelo en Ollama: https://ollama.com/Thox-ai/thox-ios-micro-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Etiqueta base en Ollama: qwen2.5:0.5b (digest a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67)

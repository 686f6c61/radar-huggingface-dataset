# Thox-ai/ThoxHuman-Chat-8B

## Resumen

ThoxHuman-Chat-8B es un paquete de configuración publicado por Thox-ai sobre los pesos upstream de Qwen3-8B, orientado a conversación de "humanos digitales" dentro del ecosistema THOX (ThoxChat, ThoxOS, MeshStack). No se trata de un modelo entrenado: el repositorio contiene únicamente el Modelfile de Ollama, un manifiesto de release y un Knowledge Pack en JSONL con ocho entradas verificadas. Los pesos son byte-idénticos al tag `qwen3:8b` de Ollama, fijado por digest. La personalización consiste en un system profile de agente con roles (Sadie, Ava, Mira y el resto del equipo) más recuperación local del Knowledge Pack.

El modelo hereda de Qwen3-8B una arquitectura transformer densa de 8.000 millones de parámetros, licencia Apache-2.0 y soporte de etiquetas think para razonamiento. La propuesta de THOX es el despliegue local-first: el modelo corre en Ollama en un portátil o estación de trabajo, sin dependencia de la nube, y declara explícitamente su naturaleza sintética al usuario. Es relevante como ejemplo de patrón de empaquetado reproducible (pin por digest, hashes SHA-256 de cada fichero, mediciones fechadas) más que por capacidades nuevas del modelo base.

Las cifras publicadas por el autor son modestas pero verificables: 49,78 tok/s en generación larga sobre 1.400 tokens, 6,31 GB de huella total (toda en VRAM) con contexto de 8.192 tokens, y una cobertura de 7/8 temas del Knowledge Pack con las respuestas estrictas. El repositorio de Hugging Face ocupa 0,0 GB porque no contiene pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B upstream), con modo de razonamiento por etiquetas think |
| Parametros totales | 8B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en la evaluación publicada; el contexto nativo de Qwen3-8B es mayor, pero THOX no documenta el valor configurado |
| Tipos de cuantizacion | No disponible (el paquete se distribuye como Modelfile de Ollama sobre el tag `qwen3:8b`; la cuantización efectiva la fija ese tag, no se detalla) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0, heredada de Qwen3; los elementos propios de THOX (system profile, knowledge pack, empaquetado) quedan bajo la misma licencia |
| Formato de pesos | Modelfile de Ollama; los pesos viven en el tag `qwen3:8b` (digest sha256:500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41). El repo de Hugging Face no contiene safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por THOX. La base es Qwen3-8B, un transformer denso de 8.000 millones de parámetros con atención estándar y un modo de razonamiento que el modelo activa mediante etiquetas think; THOX no documenta cambios en la arquitectura ni en los pesos. La capa de personalización es puramente de inferencia: un system profile de agente incluido en el Modelfile que define el rol de humano digital y un bloque de grounding explícito, añadido tras detectar que el perfil original improvisaba la respuesta sobre el principio de marca. Ese bloque obliga al modelo a citar literalmente el principio de marca y a tratar los hechos operativos afirmados por el usuario como no verificados.

No hay datos de entrenamiento, RLHF, DPO ni ajuste fino que reportar: la model card lo declara abiertamente ("No training"). El Knowledge Pack v0.1 es un fichero JSONL de 4.652 bytes con ocho entradas públicas verificadas, recuperado localmente por la aplicación y no integrado en los pesos. La reproducibilidad se garantiza por pin de digest y hashes SHA-256 de los tres ficheros del paquete (Modelfile, manifest.json y thox-knowledge-v0.1.jsonl), lo que permite auditar exactamente qué configuración produjo las mediciones.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con el tono y los roles definidos por el system profile de THOX.
- Razonamiento explícito mediante etiquetas think, heredado de Qwen3-8B.
- Generación de código y matemáticas: capacidad heredada del modelo base, no evaluada ni documentada por THOX.
- Grounding sobre el Knowledge Pack local: responde con hechos verificados del pack y marca como no verificados los datos operativos aportados por el usuario.
- Transparencia sintética: el perfil declara que el modelo es artificial y sigue la persona suministrada por la aplicación.
- Despliegue standalone y offline: funciona sin conexión una vez descargado el tag de Ollama.
- Soporte de tool calling y function calling: no documentado por THOX; el modelo base Qwen3 lo soporta, pero el perfil publicado no lo menciona.
- Capacidades multimodales (visión, audio): no disponibles; es un modelo de solo texto.
- Multilingüismo: limitado al inglés según la model card, aunque Qwen3-8B tiene cobertura multilingüe más amplia que el empaquetado no declara.

## Casos de uso

- Conversación de humano digital en ThoxChat: el modelo mantiene diálogos multi-turno bajo una persona concreta (Sadie, Ava, Mira) aplicando el system profile del Modelfile, lo que permite desplegar varios asistentes con personalidad distinta sobre el mismo tag base sin reentrenar.
- Asistente de producto con hechos verificados: con el Knowledge Pack v0.1 cargado por la aplicación, responde sobre el ecosistema THOX citando las entradas del pack y rechazando como no verificadas las afirmaciones del usuario, útil en soporte de preventa donde la exactitud importa más que la fluidez.
- Despliegue local-first en portátil: con 6,31 GB de huella en VRAM a 8.192 tokens, cabe en GPUs de 8-16 GB y permite un asistente personal completamente offline sin coste de API ni fuga de datos.
- Base para prototipado de agentes con persona: el patrón de Modelfile más manifiesto más Knowledge Pack es replicable; un equipo puede copiar la estructura para empaquetar su propio perfil de rol sobre Qwen3-8B y publicar hashes y mediciones.
- Evaluación de pipelines de grounding: el informe 7/8 con la nota sobre el octavo tema (MeshStack) sirve como caso de estudio de cómo medir y documentar la fidelidad de un RAG local sobre un modelo pequeño.
- Demo educativa de transparencia sintética: el modelo declara su naturaleza artificial y sigue el perfil de aplicación, adecuado para entornos donde se exige identificar claramente a los agentes conversacionales.
- Integración en ThoxOS y MeshStack: como tier de conversación del stack, enruta peticiones completas a nodos que ejecutan el modelo entero, sin partir el modelo entre nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas son las mediciones propias del autor, fechadas el 2026-11-01 sobre una estación x86_64 con GPU de clase 16 GB en ejecución compartida y contexto de 8.192 tokens:

| Medida | Resultado |
|---|---|
| Huella de memoria a 8.192 ctx | 6,31 GB total, 6,31 GB en VRAM |
| Throughput en generación larga | 49,78 tok/s sobre 1.400 tokens generados |
| Throughput en respuestas cortas | 49,57–50,86 tok/s en el set de fábrica |
| Preguntas de fábrica | 3 prompts: Q1 respondida (210 tokens), Q2 respondida (323 tokens), Q3 respondida (1.170 tokens) |
| Grounding del Knowledge Pack | 7/8 temas respondidos con los hechos verificados del pasaje suministrado |

La nota del autor aclara que el octavo tema (MeshStack) se respondió correctamente en sustancia —el modelo afirmó que MeshStack no reparte un modelo entre nodos y enruta peticiones completas a nodos que ejecutan el modelo entero— pero su formulación no superó la comprobación estricta de claves.

## Requisitos de hardware

- VRAM estimada: 6,31 GB medidos a 8.192 tokens de contexto, incluyendo pesos y caché KV en el caso evaluado.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; el autor midió sobre una GPU de clase 16 GB en estación x86_64.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB en adelante (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090) siempre que la cuantización del tag `qwen3:8b` se mantenga en el rango medido.
- Opciones de despliegue: Ollama es la vía oficial (`ollama run thox-ai/thoxhuman-chat-8b` o build local con `ollama create`). vLLM, llama.cpp, TGI y otros runners no están documentados por el autor; al ser pesos Qwen3-8B estándar, son técnicamente posibles pero sin soporte declarado del perfil THOX.
- Latencia y throughput: 49,78 tok/s en generación larga y 49,57–50,86 tok/s en respuestas cortas, medidos en la configuración indicada; no hay datos de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxHuman-Chat-8B | 8B (Qwen3-8B) | 8.192 tokens en la evaluación | 49,78 tok/s, 6,31 GB, grounding 7/8 | Apache-2.0 | Ollama y Hugging Face (solo empaquetado) |
| Qwen3-8B (upstream) | 8B | Contexto nativo de Qwen3-8B, no disponible en la información | Benchmarks oficiales de Qwen, no incluidos aquí | Apache-2.0 | Hugging Face y Ollama (`qwen3:8b`) |
| Llama 3.1 8B | 8B | No disponible en la información | No disponible en la información | Llama 3.1 Community License | Hugging Face, Ollama |
| Mistral 7B | 7B | No disponible en la información | No disponible en la información | Apache-2.0 | Hugging Face, Ollama |

La comparación relevante es contra el propio Qwen3-8B upstream: ThoxHuman-Chat-8B no añade capacidad de modelo, solo un perfil de sistema y un Knowledge Pack. Frente a Llama 3.1 8B y Mistral 7B, la diferencia práctica es la licencia Apache-2.0 sin restricciones de comunidad y la integración nativa con Ollama, no un salto de rendimiento.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier expectativa de mejora sobre Qwen3-8B en razonamiento, código o matemáticas es infundada; el paquete solo cambia el comportamiento conversacional vía prompt de sistema.
- El repositorio de Hugging Face no contiene pesos (0,0 GB): quien descargue solo el repo de HF no obtiene un modelo ejecutable sin el tag `qwen3:8b` de Ollama.
- Cobertura de grounding incompleta: 7/8 temas en la comprobación estricta; el octavo se respondió correctamente en sustancia pero con formulación que no pasó la verificación por claves.
- Riesgo de alucinación en hechos operativos: el propio autor detectó que el perfil original improvisaba la respuesta sobre el principio de marca, lo que motivó el bloque de grounding; sin ese bloque, el riesgo persiste.
- Idioma: solo inglés declarado; el uso en castellano no está soportado ni evaluado por el autor.
- Contexto: la evaluación se hizo a 8.192 tokens; no se documenta el comportamiento a contextos mayores ni el valor nativo configurado.
- Tool calling y agentes multi-paso: no documentados en el perfil publicado, aunque el modelo base los soporte; no asumir su funcionamiento en producción sin validación propia.
- Licencia: Apache-2.0 permite uso comercial, pero obliga a conservar el aviso de Apache y a no atribuir a THOX el entrenamiento de los pesos; los elementos propios de THOX (perfil, knowledge pack) también quedan bajo Apache-2.0 según la card.
- Métricas de un solo host y fecha: 49,78 tok/s y 6,31 GB provienen de una ejecución compartida en una estación concreta; el rendimiento en otros equipos puede diferir.
- Sin datos de sesgos, seguridad o filtrado: la model card no reporta evaluaciones de seguridad, toxicidad ni sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxHuman-Chat-8B
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-8B
- Modelo en Ollama: `ollama run thox-ai/thoxhuman-chat-8b` (tag referenciado en la model card; no se proporciona URL directa)
- Tag base en Ollama: `qwen3:8b`, digest sha256:500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.

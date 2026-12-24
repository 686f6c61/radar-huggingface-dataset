# Thox-ai/ThoxMesh-Agent-30B

## Resumen

ThoxMesh-Agent-30B es un empaquetado de Qwen3-30B-A3B (modelo MoE de Alibaba Cloud con 30.000 millones de parametros totales y unos 3.000 millones activos por token) publicado por Thox-ai. El repositorio no contiene pesos nuevos ni entrenamiento: segun el propio autor, "THOX did not train these weights". Lo que anade Thox es un perfil de sistema de agente, un paquete de prompts de razonamiento orientado a entorno empresarial y el "THOX Knowledge Pack v0.1", distribuidos como build ejecutable en Ollama y como GGUF cuantizado Q4_K_M de 18,56 GB.

El objetivo declarado es ofrecer un agente conversacional listo para usar via `ollama run` que siga la persona y el encuadre de tarea definidos por la aplicacion anfitriona y que fundamente las respuestas sobre la plataforma Thox en su Knowledge Pack. Es relevante como ejemplo de la categoria "configuration-derived models": artefactos cuyo valor es la configuracion, el prompt y la cuantizacion, no los pesos.

Las mediciones publicadas indican que la configuracion reduce ligeramente la precision en razonamiento frente a la base (GSM8K 96,0% a 92,0%; ARC-Challenge 94,0% a 92,0%) mientras mejora de forma marginal el uso nativo de herramientas (58,0% frente a 56,0%) y reduce la longitud media de respuesta. La evaluacion se hizo con 50 items por conjunto y un prompt de sistema plano, sustituyendo la persona propia de la pagina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), base Qwen/Qwen3-30B-A3B |
| Parametros totales | 30B |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 18,56 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada de la base) |
| Formato de pesos | GGUF / Ollama Modelfile (pesos base identicos byte a byte a los de Qwen/Qwen3-30B-A3B) |

## Arquitectura y entrenamiento

Hereda la arquitectura mixture-of-experts de Qwen3-30B-A3B: 30.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que permite throughput alto con un footprint de memoria muy inferior al de un denso de 30B. Thox no entrena ni afina los pesos; toda la variacion respecto a la base proviene de la configuracion (perfil de sistema de agente), del paquete de prompts de razonamiento, del Knowledge Pack v0.1 y de la cuantizacion Q4_K_M.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; corresponderian a la model card original de Qwen3-30B-A3B. Las mediciones se realizaron con "thinking on", es decir, con el modo de razonamiento de Qwen3 activado (etiquetas think), y con las semillas fijadas por item.

## Capacidades

- Generacion de texto en ingles y razonamiento multi-paso con modo thinking (etiquetas think).
- Razonamiento matematico: GSM8K 92,0% y MATH niveles 1–4 66,0% sobre el conjunto de evaluacion de Thox.
- Razonamiento cientifico de conocimiento general: ARC-Challenge 92,0%.
- Llamada a funciones nativa: en 58,0% de 146 prompts held-out se emite llamada nativa; coincidencia exacta en 44,0%.
- Abstenerse cuando ninguna herramienta encaja: 100,0% en 100 preguntas de control sin herramienta aplicable.
- Seguimiento de persona de agente y encuadre de tarea definidos por la aplicacion anfitriona.
- Fundamentacion (grounding) sobre el THOX Knowledge Pack v0.1: 8/8 en el test de grounding declarado por el autor.
- Explicacion de MeshStack como enrutado por peticion completa.
- No incluye vision, audio ni herramientas propias embebidas.

## Casos de uso

- Agente conversacional en Ollama para desarrollo local: `ollama run Thox-ai/thoxmesh-agent-30b` habilita un agente con ~3B parametros activos y footprint cargado de 14,99 GB, adecuado para prototipado en estaciones de trabajo con GPU de 24 GB.
- Soporte interno sobre la plataforma Thox: el Knowledge Pack v0.1 actua como base de conocimiento de referencia, de modo que las respuestas sobre productos Thox se anclan a material versionado en lugar de depender solo del conocimiento parametrico.
- Orquestacion de herramientas en backends de agentes: soporta function calling nativo, con un 100% de no-llamada correcta cuando ninguna herramienta aplica, lo que reduce llamadas espurias en pipelines que ofrecen un catalogo amplio de funciones.
- Asistentes con identidad controlada: el perfil de sistema permite que una aplicacion host imponga persona, tono y marco de tarea sin reentrenar pesos.
- Tareas de razonamiento con control de verbosidad: las respuestas medianas son mas cortas que en la base (791 frente a 855 tokens en GSM8K; 468 frente a 525 en ARC-Challenge), util en entornos con coste por token o ventanas de contexto ajustadas.
- Evaluacion comparativa de "configuration-derived models": util para investigadores que quieran medir cuanto del comportamiento de agente proviene de la configuracion y no del entrenamiento, con evaluaciones reproducibles y semillas fijadas.
- Despliegue en servidor de inferencia gestionado: al ser pesos Qwen3-30B-A3B en GGUF, puede servirse con llama.cpp o integradores compatibles en lugar de Ollama, aunque la model card solo documenta el build de Ollama.

## Benchmarks y rendimiento

Evaluacion estandar de THOX, ejecutada el 2026-12-13 sobre el modelo publicado en Ollama (ollama 0.40.22, thinking on, semilla por item, prompt de sistema plano, GPU NVIDIA L40S en AWS). 50 items por conjunto en GSM8K, MATH L1–4 y ARC-Challenge; 146 prompts de function calling; 100 preguntas sin herramienta aplicable.

| Test | Base Qwen3-30B-A3B | ThoxMesh-Agent-30B |
|---|---|---|
| GSM8K accuracy | 96,0% | 92,0% |
| MATH L1–4 accuracy | 68,0% | 66,0% |
| ARC-Challenge accuracy | 94,0% | 92,0% |
| Tool calls: llamada nativa emitida | 56,0% | 58,0% |
| Tool calls: coincidencia exacta | 40,0% | 44,0% |
| Sin llamada cuando no encaja herramienta | 100,0% | 100,0% |
| GSM8K tokens medianos de respuesta | 855 | 791 |
| MATH tokens medianos de respuesta | 1.396 | 1.346 |
| ARC tokens medianos de respuesta | 525 | 468 |

El autor advierte que el margen de error es de ±4 puntos con 150 items y ±7 con 50, por lo que las diferencias de 2 puntos en razonamiento y de 2 a 4 puntos en tool calling deben tratarse como empates. Otras cifras declaradas en la tarjeta anterior, no remedidas para esta pagina: 52,23 tok/s en generacion de texto largo (2026-11-01, host compartido), footprint cargado 14,99 GB, smoke test 3/3 y grounding del Knowledge Pack 8/8.

## Requisitos de hardware

- VRAM/almacenamiento: el archivo Q4_K_M pesa 18.556.685.856 bytes (18,56 GB); footprint cargado declarado de 14,99 GB. Necesita una GPU o un equipo con al menos ~19 GB disponibles para el archivo y margen para el contexto KV.
- GPU recomendadas: NVIDIA L40S (usada en la evaluacion), A100, H100, RTX 4090 (24 GB, cabe en Q4_K_M con contexto moderado).
- Consumer GPU: cabe en RTX 4090 / RTX 3090 de 24 GB y en GPU de 16 GB solo con cuantizaciones mas agresivas que no se publican en este repositorio.
- Dispositivos Thox: no es compatible; la propia tarjeta indica que ThoxMini y ThoxClip tienen 12 GB de RAM y el archivo Q4_K_M de 18,6 GB supera esa cifra.
- Despliegue: Ollama (`ollama run Thox-ai/thoxmesh-agent-30b`) es la via documentada; GGUF tambien es ejecutable con llama.cpp. vLLM y TGI no se mencionan en la informacion proporcionada.
- Rendimiento: 52,23 tok/s en texto largo segun la medicion del autor (2026-11-01, host compartido); latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K / ARC-C) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMesh-Agent-30B | 30B totales, ~3B activos (MoE) | no disponible | 92,0% / 92,0% (evaluacion THOX, n=50) | Apache-2.0 | Ollama y repo HF (packaging) |
| Qwen3-30B-A3B (base) | 30B totales, ~3B activos (MoE) | no disponible | 96,0% / 94,0% (misma evaluacion) | Apache-2.0 | Hugging Face, Ollama, amplio ecosistema |
| Qwen2.5-7B-Instruct | 7B densos | no disponible | no disponible | Apache-2.0 | Hugging Face, Ollama |

Frente a su base, ThoxMesh-Agent-30B no aporta pesos nuevos y muestra cifras de razonamiento dentro del margen de error; su diferenciacion esta en la configuracion de agente, el Knowledge Pack y el flujo de Ollama. No se dispone de resultados de modelos de agente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son byte a byte los de Qwen/Qwen3-30B-A3B; el autor asi lo declara ("PACKAGING ONLY").
- Regresion ligera en razonamiento frente a la base (GSM8K -4 puntos absolutos, ARC-Challenge -2), aunque el autor considera estas diferencias dentro del ruido muestral.
- Sin herramientas propias ni inferencia distribuida: no cumple por si mismo las promesas de "Mesh" o "distributed" que sugiere el nombre.
- Idioma: solo ingles declarado; no hay garantia de calidad en castellano.
- Evaluacion con conjuntos pequenos (50 items por prueba de razonamiento) y un unico run de 2026-12-13; las cifras de 52,23 tok/s proceden de un host compartido y no son reproducibles directamente.
- Licencia Apache-2.0 heredada: permite uso comercial, pero conviene verificar las condiciones de la model card original de Qwen3-30B-A3B.
- Riesgo de alucinacion en afirmaciones sobre la plataforma Thox fuera del Knowledge Pack v0.1; el grounding se midio solo con 8 preguntas.
- Longitud de contexto no documentada en la informacion disponible.
- Repositorio de 0,0 GB: el archivo GGUF se referencia via Ollama desde la base fijada, lo que anade una dependencia externa en el despliegue.
- Los benchmarks de la tarjeta anterior (grounding 8/8, smoke 3/3, 52,23 tok/s) no fueron remedidos para la version actual de la pagina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-Agent-30B
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Badges del proyecto: https://huggingface.co/Thox-ai/ThoxMesh-Agent-30B/resolve/main/assets/thoxmesh-agent-30b-badges.png
- Diagrama de construccion y ejecucion: https://huggingface.co/Thox-ai/ThoxMesh-Agent-30B/resolve/main/assets/thoxmesh-agent-30b-stack.png
- Grafico de precision: https://huggingface.co/Thox-ai/ThoxMesh-Agent-30B/resolve/main/assets/thoxmesh-agent-30b-accuracy.png
- Grafico de tool calling: https://huggingface.co/Thox-ai/ThoxMesh-Agent-30B/resolve/main/assets/thoxmesh-agent-30b-tools.png
- Grafico de longitud de respuesta: https://huggingface.co/Thox-ai/ThoxMesh-Agent-30B/resolve/main/assets/thoxmesh-agent-30b-tokens.png

# Thox-ai/Thox-Ava

## Resumen

Thox-Ava es una configuración de persona digital publicada por Thox-ai sobre los pesos de Qwen/Qwen3-8B. No es un modelo entrenado desde cero ni un fine-tune con gradientes: el autor indica explícitamente que los pesos son los upstream de Qwen3-8B, byte-idénticos al base fijado, y que lo que aporta el repositorio es el empaquetado THOX (Modelfile, manifiesto y Knowledge Pack v0.1) junto con un perfil de sistema que define el rol de "Ava", una persona digital orientada a operaciones de plataforma, orquestación de flota y traspasos entre agentes.

El modelo se distribuye como archivo GGUF cuantizado en Q4_K_M (5,23 GB) y está pensado para ejecución local en dispositivos THOX (ThoxMini y ThoxClip, placa Allwinner A733 con 12 GB de RAM) mediante Ollama, con una ventana de contexto configurada de 32.768 tokens. La relevancia práctica es doble: por un lado sirve como ejemplo de patrón "configuration-derived" (persona + knowledge pack sobre pesos congelados, sin coste de entrenamiento); por otro, publica una evaluación reproducible de razonamiento y function calling sobre el archivo final.

El autor advierte que el estado del repositorio es de solo empaquetado: el artefacto ejecutable vive en Ollama (`Thox-ai/thox-ava`) y comparte fichero (SHA256 `a3de86cd…`) con `Thox-ai/thoxmeshgroup-federated-8b`, por lo que ambos nombres apuntan a los mismos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8B (modelo base Qwen/Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (unico tamano publicado) |
| Idiomas soportados | Ingles (segun la model card; el base Qwen3-8B es multilingue, pero la configuracion declara solo `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp / Ollama); el repo de Hugging Face solo contiene empaquetado, no pesos |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. Thox-ai no aporta detalles adicionales sobre capas, atención o mecanismos internos, y declara que no ha entrenado los pesos: no hay datos de tokens de entrenamiento, composición del dataset, RLHF ni DPO atribuibles a este repositorio. La innovación declarada no es arquitectónica, sino de empaquetado: un Modelfile de Ollama, un manifiesto y un Knowledge Pack v0.1 que se inyectan como perfil de sistema y como contexto recuperable.

El perfil define el rol de Ava (operaciones de plataforma, orquestación de flota, handoffs) e instruye al modelo para responder en personaje, fundamentar los hechos de THOX en las entradas de conocimiento suministradas y rechazar la confirmación de estado de sistema en vivo que no puede observar. La evaluación publicada se ejecutó con un system prompt plano, reemplazando el prompt de persona, de modo que las métricas miden pesos, plantilla y ajustes de generación, no el efecto del perfil. El modo de razonamiento (etiquetas think) estaba activado durante las pruebas.

## Capacidades

- Generación de texto en inglés con modo de razonamiento activable (etiquetas think), lo que incrementa la longitud de respuesta a cambio de precisión en tareas aritméticas.
- Razonamiento matemático: 89,3% en GSM8K y 73,3% en MATH niveles 1-4 según la evaluación THOX.
- Conocimiento científico y de sentido común: 92,7% en ARC-Challenge.
- Function calling nativo: el modelo emite llamadas a herramienta en el 100% de los 146 prompts de evaluación, con un 52,7% de coincidencia exacta en los argumentos.
- Abstención ante herramientas irrelevantes: 100% de no-llamada en las 100 preguntas sin herramienta aplicable.
- Orquestación multi-paso y handoffs entre agentes, segun el rol declarado en el perfil de persona.
- Anclaje en knowledge pack: el perfil indica que debe fundamentar hechos de THOX en las entradas suministradas.
- Capacidades de visión, audio o multilingües específicas: no disponibles en la información proporcionada para esta configuración.

## Casos de uso

- Orquestación de flota de agentes: el modelo puede actuar como coordinador que decide a qué agente derivar una tarea (handoff), apoyándose en su 100% de emisión de llamadas nativas cuando hay herramienta disponible y su 100% de abstención cuando no la hay.
- Automatización de operaciones de plataforma: como persona de guardia, consulta herramientas de estado (logs, métricas, inventario) mediante function calling y responde en rol; el perfil le impide afirmar estado en vivo que no ha consultado.
- Asistente local en dispositivo embebido: el GGUF Q4_K_M de 5,23 GB cabe en los 12 GB de RAM de ThoxMini/ThoxClip con 32.768 tokens de contexto, lo que permite desplegar un asistente con razonamiento sin salida a la nube.
- Resolución de problemas matemáticos y cuantitativos: con un 89,3% en GSM8K y 73,3% en MATH L1-4, es adecuado para cálculo de presupuestos, cuotas, estimaciones de capacidad o facturación en flujos internos, aceptando respuestas medianas de 1.032 a 1.826 tokens.
- Enrutado de peticiones con herramientas: en un pipeline de atención interna, el modelo decide si la consulta requiere una herramienta y cuál; el 52,7% de coincidencia exacta en argumentos exige validación posterior o un esquema de reintento.
- Base para personas digitales adicionales: al ser una configuración sobre pesos congelados, el mismo patrón (Modelfile + knowledge pack + system prompt) se replica para otros roles del equipo sin reentrenar, reduciendo el coste de crear un asistente especializado.
- Evaluación comparativa de configuraciones: el conjunto de evaluación THOX (GSM8K, MATH L1-4, ARC-C, 146 prompts de function calling, 100 de abstención) sirve como banco de pruebas reproducible para medir el efecto de cambios de prompt o cuantización.

## Benchmarks y rendimiento

Evaluación THOX estándar, ejecutada el 2026-12-03 sobre el modelo publicado en Ollama, 150 ítems por conjunto, ollama 0.40.17, razonamiento activado, semilla por ítem y system prompt plano. El autor indica que el base no se ha evaluado todavía y que, con 150 ítems, la incertidumbre es de ±4 puntos (±7 con 50 ítems).

| Test | Base (Qwen3-8B) | Thox-Ava |
|---|---|---|
| GSM8K accuracy | no medido | 89,3% |
| MATH L1-4 accuracy | no medido | 73,3% |
| ARC-Challenge accuracy | no medido | 92,7% |
| Tool calls: llamada nativa emitida | no medido | 100,0% |
| Tool calls: coincidencia exacta | no medido | 52,7% |
| No llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| GSM8K, tokens medianos de respuesta | no medido | 1.032 |
| MATH, tokens medianos de respuesta | no medido | 1.826 |
| ARC, tokens medianos de respuesta | no medido | 525 |

Rendimiento declarado en la tarjeta anterior: 8,99 tok/s en generación de texto largo medido el 2026-10-31 sobre CPU, con una huella de 6,68 GB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 5,23 GB de fichero Q4_K_M; el autor reporta un pico medido de 10.028 MB de RAM con contexto de 32.768 tokens en los dispositivos THOX.
- Dispositivos objetivo declarados: ThoxMini y ThoxClip, ambos con placa Allwinner A733 y 12 GB de RAM.
- GPU de consumo: no hay datos publicados; por tamaño (8B en Q4_K_M) es compatible con GPUs de 8-12 GB de VRAM, pero el autor no lo ha verificado ni documentado.
- GPU de centro de datos: no disponible en la información proporcionada.
- Despliegue: Ollama (`ollama run Thox-ai/thox-ava`, probado con ollama 0.40.17); el formato GGUF permite llama.cpp y otros runtimes compatibles. vLLM y TGI no están mencionados.
- Rendimiento: 8,99 tok/s en CPU para texto largo (medición del 2026-10-31). No se publican cifras de throughput en GPU ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Ava | 8B (Qwen3-8B) | 32.768 | GSM8K 89,3%; MATH L1-4 73,3%; ARC-C 92,7%; tool calls 100% nativas / 52,7% exactas | Apache-2.0 | GGUF en Ollama; empaquetado en Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | no disponible en la informacion proporcionada | no evaluado en la evaluacion THOX | Apache-2.0 | Hugging Face, Ollama y otros |
| Thox-ai/thoxmeshgroup-federated-8b | 8B (mismo fichero, SHA256 `a3de86cd…`) | 32.768 | mismos pesos y mismas métricas | Apache-2.0 | Ollama |
| Otras personas THOX (10 configuraciones adicionales del equipo) | 8B (Qwen3-8B) | no disponible | no disponible | Apache-2.0 | Ollama, segun la model card |

La comparativa relevante es con el propio base Qwen3-8B: al compartir pesos, cualquier diferencia medible proviene del Modelfile, la plantilla y los ajustes de generación, no del entrenamiento. El autor no ha publicado aún la columna del base, por lo que no es posible cuantificar esa diferencia.

## Limitaciones y advertencias

- No es un fine-tune: los pesos son los de Qwen3-8B. Cualquier mejora atribuida a "entrenamiento" sería incorrecta; el valor está en el empaquetado y el perfil.
- El repositorio de Hugging Face no contiene pesos (tamaño 0,0 GB): solo Modelfile, manifiesto y Knowledge Pack. El artefacto ejecutable está en Ollama.
- Evaluación con conjuntos pequeños (150 ítems, ±4 puntos): el autor recomienda tratar cifras cercanas como empates. No hay medición del base, ni de MMLU, HumanEval u otros benchmarks estándar.
- La coincidencia exacta en argumentos de function calling es del 52,7%: en producción requiere validación de esquema, reintentos o confirmación humana antes de ejecutar acciones.
- El modo de razonamiento activado dispara la longitud de respuesta (mediana de 1.826 tokens en MATH), lo que afecta a coste y latencia en despliegues con CPU.
- Idioma declarado: solo inglés. El multilingüismo del base Qwen3-8B no está verificado para esta configuración.
- El perfil de persona puede inducir respuestas en rol; el autor indica que el modelo declina confirmar estado de sistema en vivo, pero no hay evaluación publicada del efecto del prompt de persona (las métricas se tomaron con prompt plano).
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del base Qwen3-8B, no documentados aquí.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios; el Knowledge Pack v0.1 y el perfil de persona son material del autor y su tratamiento comercial no está detallado en la información disponible.
- El modelo se describe como "persona digital sintética" y "colega" del equipo THOX: es una construcción de marca, no una persona real, y no debe presentarse de otro modo.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Ava
- Ollama: `ollama run Thox-ai/thox-ava` (página del modelo en Ollama no incluida en la información proporcionada)
- Modelo hermano con los mismos pesos: https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Recursos gráficos citados en la model card: `assets/thox-ava-badges.png`, `assets/thox-ava-stack.png`, `assets/devices.png`, `assets/thox-ava-accuracy.png`, `assets/thox-ava-tools.png`, `assets/thox-ava-tokens.png` (bajo https://huggingface.co/Thox-ai/Thox-Ava/resolve/main/)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

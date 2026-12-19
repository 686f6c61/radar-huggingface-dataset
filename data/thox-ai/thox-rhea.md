# Thox-ai/Thox-Rhea

## Resumen

Thox-Rhea es una configuración de persona digital publicada por Thox-ai sobre los pesos de Qwen/Qwen3-8B. No se trata de un modelo entrenado desde cero ni de un fine-tuning: la model card indica explícitamente que los pesos son idénticos byte a byte a los del modelo base Qwen3-8B y que Thox-ai solo añade un perfil de persona (system prompt, Modelfile, manifiesto y un "Knowledge Pack v0.1") empaquetado para su ejecución en Ollama. La persona corresponde a "Rhea", definida como gestora de personas con especialización en gestión de equipos y coordinación.

El artefacto distribuido es un GGUF cuantizado en Q4_K_M de 5,23 GB, orientado a ejecución local ("on-device") en dispositivos ThoxMini y ThoxClip (placa Allwinner A733 con 12 GB de RAM), con una ventana de contexto configurada de 32.768 tokens. La relevancia de esta ficha es acotada: sirve como ejemplo de empaquetado de personas sobre un modelo abierto y publica una evaluación propia (GSM8K, MATH L1-4, ARC-Challenge y function calling) que, según el autor, mide los pesos compartidos y no la persona.

Es importante señalar que el repositorio de Hugging Face tiene un tamaño de 0,0 GB y 0 descargas en el momento de la consulta, y que la model card advierte de que las afirmaciones de la sección histórica no fueron re-medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); no se detalla en la model card |
| Parametros totales | 8B (según el modelo base Qwen/Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el empaquetado para dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (único tamaño publicado, 5,23 GB) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ejecutable vía Ollama / llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. Thox-ai no aporta detalles adicionales sobre capas, cabezas de atención, tipo de atención o datos de preentrenamiento en la información disponible. La model card es explícita en que Thox-ai no entrenó estos pesos: el repositorio contiene únicamente el empaquetado (Modelfile, manifiesto y Knowledge Pack v0.1), y los pesos son los del modelo base fijado.

No se documenta ningún proceso de RLHF, DPO o fine-tuning propio. La "configuración" consiste en un perfil de sistema de persona, ajustes de inferencia y un paquete de conocimiento que el modelo debe usar para fundamentar hechos de THOX cuando se le proporcionan. Tampoco se describe ninguna innovación técnica (decodificación especulativa, atención lineal, etc.) más allá del empaquetado para ejecución local en hardware ARM con Ollama.

## Capacidades

- Generación de texto en inglés con el modo de razonamiento de Qwen3 activado ("thinking on" en la evaluación publicada).
- Razonamiento matemático y de sentido común: la evaluación propia reporta 89,3% en GSM8K, 73,3% en MATH niveles 1-4 y 92,7% en ARC-Challenge.
- Llamada a funciones (tool calling): 100% de llamadas nativas realizadas sobre 146 prompts reservados, con 52,7% de coincidencia exacta en los argumentos.
- Abstención ante herramientas no aplicables: 100% de no-llamada en 100 preguntas sin herramienta adecuada.
- Respuestas en rol de persona ("Rhea", gestora de personas), con estilo y especialización definidos por el perfil de sistema.
- Fundamentación en un paquete de conocimiento (Knowledge Pack v0.1) cuando se le suministran entradas.
- Declive explícito a confirmar estado de sistemas en vivo que no puede observar.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: no disponibles; solo inglés declarado.

## Casos de uso

- Asistente de coordinación de equipos en local: el modelo responde en el rol de gestora de personas y puede mantener conversaciones multi-turno con hasta 32.768 tokens de contexto, útil para resumir reuniones o preparar seguimientos sin salir del dispositivo.
- Automatización de atención interna con tool calling: con un 100% de llamadas nativas y un 52,7% de coincidencia exacta en argumentos, es viable para invocar funciones sencillas (crear tareas, consultar calendarios) siempre que se validen los parámetros antes de ejecutar.
- Despliegue en dispositivos con recursos limitados: el GGUF Q4_K_M de 5,23 GB y un pico de 10.028 MB de RAM medido permiten ejecutarlo en placas Allwinner A733 con 12 GB, lo que lo hace adecuado para entornos sin GPU dedicada.
- Enrutamiento con abstención: el 100% de no-llamada cuando ninguna herramienta encaja lo hace apto como clasificador previo que decide si debe invocarse una tool o responderse en texto.
- Base para prototipos de personas digitales: al ser una configuración sobre pesos abiertos con licencia Apache 2.0, sirve como plantilla para crear otras personas cambiando el system prompt y el Knowledge Pack.
- Razonamiento matemático de apoyo en local: los resultados en GSM8K (89,3%) permiten usarlo para comprobaciones aritméticas y problemas de varios pasos en entornos aislados, aceptando una longitud mediana de respuesta de 1.032 tokens.
- Evaluación comparativa de empaquetados: útil para investigadores que quieran medir cuánto de una "persona" proviene del prompt frente a los pesos, dado que el autor publica la configuración y los resultados del modelo base quedan pendientes.

## Benchmarks y rendimiento

Evaluación estándar de THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama (ollama 0.40.17, thinking on, semilla por ítem, system prompt plano en lugar del prompt de persona, 150 ítems por conjunto).

| Test | Base Qwen3-8B | Thox-Rhea |
|---|---|---|
| GSM8K accuracy | no medido | 89,3% |
| MATH L1-4 accuracy | no medido | 73,3% |
| ARC-Challenge accuracy | no medido | 92,7% |
| Tool calls: llamada nativa realizada | no medido | 100,0% |
| Tool calls: coincidencia exacta | no medido | 52,7% |
| No call cuando ninguna herramienta encaja | no medido | 100,0% |
| GSM8K tokens medianos de respuesta | no medido | 1.032 |
| MATH tokens medianos de respuesta | no medido | 1.826 |
| ARC tokens medianos de respuesta | no medido | 525 |

El propio autor advierte de que los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50) y medidos en un solo PC, por lo que diferencias pequeñas deben tratarse como empates. No hay columna de modelo base evaluada.

## Requisitos de hardware

- VRAM/RAM para inferencia: el empaquetado Q4_K_M ocupa 5,23 GB en disco y reporta un pico de 10.028 MB de RAM medido con contexto de 32.768 tokens.
- GPU recomendadas: no se especifican; el empaquetado está orientado a CPU/ARM (Allwinner A733).
- Compatibilidad con GPU de consumo: no disponible en la documentación; al ser GGUF puede ejecutarse con llama.cpp en GPU, pero no hay cifras publicadas.
- Dispositivos objetivo declarados: ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM).
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-rhea`), llama.cpp (formato GGUF).
- Rendimiento: 8,85 tok/s en generación de texto largo medido el 2026-10-31 en CPU; no hay datos de throughput en GPU ni de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Rhea | 8B | 32.768 | GSM8K 89,3%, MATH L1-4 73,3%, ARC-C 92,7% | Apache 2.0 | GGUF en Ollama; repo HF vacío (0,0 GB) |
| Qwen/Qwen3-8B (base) | 8B | no disponible en esta ficha | no evaluado por el autor | Apache 2.0 | Pesos en HF |
| Thox-ai/thoxmeshgroup-federated-8b | 8B | 32.768 | mismos pesos compartidos (SHA256 `a3de86cd…`) | Apache 2.0 | Ollama |
| Otras personas THOX (11 configuraciones) | 8B | 32.768 | no disponible | Apache 2.0 | Ollama |

La comparativa relevante es con el propio Qwen3-8B: al compartir pesos, cualquier diferencia medible atribuible a Thox-Rhea provendría del prompt de sistema y los ajustes, no del modelo. El autor no ha publicado la evaluación del base, por lo que no es posible cuantificar esa diferencia.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son los de Qwen3-8B; cualquier mejora de "persona" depende del system prompt y del Knowledge Pack, no de aprendizaje.
- El repositorio de Hugging Face no contiene los pesos (tamaño 0,0 GB); el modelo ejecutable está en Ollama. No es un artefacto autónomo en HF.
- Evaluación con conjuntos pequeños (150 ítems) y un solo equipo; los números tienen un margen de ±4 a ±7 puntos.
- El modelo base no fue evaluado, por lo que no hay evidencia de que la configuración mejore al base.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Coincidencia exacta en tool calling del 52,7%: los argumentos generados deben validarse antes de ejecutar acciones en producción.
- Riesgo de alucinación estándar de un modelo de 8B; la model card indica que declina confirmar estado de sistemas en vivo, pero no hay métricas de fidelidad factual.
- Las afirmaciones de la sección histórica de la model card ("Persona checks PASS", 8,85 tok/s, 6,68 GB) no fueron re-medidas según el propio autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y de cualquier componente del Knowledge Pack.
- No hay datos de sesgos, seguridad ni evaluaciones de red teaming.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Rhea
- Ollama: `ollama run Thox-ai/thox-rhea` (referencia a https://ollama.com/Thox-ai/thox-rhea)
- Modelo con pesos compartidos: https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Recursos gráficos de la model card: https://huggingface.co/Thox-ai/Thox-Rhea/resolve/main/assets/thox-rhea-badges.png, `thox-rhea-stack.png`, `devices.png`, `thox-rhea-accuracy.png`, `thox-rhea-tools.png`, `thox-rhea-tokens.png`

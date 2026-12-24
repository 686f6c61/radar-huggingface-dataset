# Thox-ai/Thox-Mira

## Resumen

Thox-Mira es una configuracion de persona digital-humana ("Knowledge SME", especializada en trabajo de conocimiento, recuperacion y runbooks) construida sobre los pesos de Qwen/Qwen3-4B. No se trata de un modelo entrenado desde cero ni ajustado con fine-tuning: THOX.ai empaqueta los pesos upstream, byte-identicos al base fijado, y anade un perfil de sistema de persona junto con el THOX Knowledge Pack v0.1. El repositorio de Hugging Face contiene solo el empaquetado (Modelfile, manifiesto y paquete de conocimiento); el modelo ejecutable se publica en Ollama como `Thox-ai/thox-mira`.

El modelo resuelve un caso de uso muy concreto: desplegar un asistente con rol definido y conocimiento acotado en dispositivos locales con recursos limitados. THOX lo posiciona para sus dispositivos ThoxMini y ThoxClip (placa Allwinner A733 con 12 GB de RAM), donde la variante Q4_K_M de 2,50 GB ocupa un pico medido de 7.427 MB y soporta una ventana de 32.768 tokens. Es relevante ahora porque ejemplifica una tendencia de empaquetado "local-first": reutilizar un modelo abierto pequeno (Qwen3-4B) y diferenciar el producto mediante configuracion, prompt de sistema y paquetes de conocimiento en lugar de entrenamiento.

Segun la model card, los resultados publicados corresponden a una unica ejecucion del estandar de evaluacion de THOX (150 items por conjunto, con el modo de razonamiento activado): 88,0 % en GSM8K, 75,3 % en MATH niveles 1-4, 88,7 % en ARC-Challenge, 41,8 % de llamadas nativas a herramientas y 29,5 % de coincidencia exacta en 146 prompts de function calling. El mismo archivo de pesos se sirve tambien bajo la pagina Thox-ai/thoxagent-core-4b, por lo que estos numeros son compartidos entre ambas publicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B (arquitectura exacta no detallada en la informacion disponible) |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B; no se publica desglose propio) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (configurado para Q4_K_M en dispositivos ThoxMini y ThoxClip) |
| Tipos de cuantizacion | Q4_K_M (unico tamano publicado, 2,50 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, distribuido para Ollama y llama.cpp |

## Arquitectura y entrenamiento

Thox-Mira no incorpora entrenamiento propio. La model card es explicita: "THOX did not train these weights"; los pesos son upstream Qwen3-4B, byte-identicos al base fijado (`Qwen/Qwen3-4B`), y lo que anade THOX es una capa de configuracion: perfil de sistema de la persona Mira (rol de Knowledge SME con especializacion en trabajo de conocimiento, recuperacion y runbooks), ajustes de ejecucion y el THOX Knowledge Pack v0.1. El repositorio de Hugging Face contiene el Modelfile, el manifiesto y el paquete de conocimiento; el artefacto ejecutable es el archivo GGUF `thox-mira:latest` de 2.497.280.480 bytes con SHA256 `3e4cb14174460404e7a233e531675303b2fbf7749c02f91864fe311ab6344e4f`, identico al de `Thox-ai/thoxagent-core-4b` en Ollama.

Al heredar los pesos de Qwen3-4B, el modelo conserva las capacidades del base (generacion de texto, razonamiento con etiquetas think, soporte de llamadas a herramientas mediante plantilla de chat), pero los ajustes de comportamiento proceden del prompt de sistema y de la configuracion de Ollama, no de un proceso de RLHF/DPO adicional documentado por THOX. La model card indica que las evaluaciones publicadas se ejecutaron con un prompt de sistema plano, sustituyendo el prompt de persona, de modo que miden pesos, plantilla y ajustes, no el efecto de la persona. No se detalla la composicion del dataset de entrenamiento de Qwen3-4B ni el numero de tokens, ya que corresponde al modelo upstream y no se reproduce en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con rol fijado (persona Mira, Knowledge SME).
- Razonamiento matematico: 88,0 % en GSM8K y 75,3 % en MATH niveles 1-4 en la evaluacion estandar de THOX.
- Razonamiento de sentido comun/ciencia: 88,7 % en ARC-Challenge.
- Modo de razonamiento activado por defecto en las pruebas (etiquetas think), con respuestas largas: mediana de 1.045 tokens en GSM8K, 1.438 en MATH y 970 en ARC-Challenge.
- Soporte de llamadas a herramientas (function calling) con plantilla nativa: 41,8 % de llamadas nativas realizadas y 29,5 % de coincidencia exacta sobre 146 prompts retenidos.
- Abstencion controlada: 100,0 % de no-llamada en 100 preguntas donde ninguna herramienta ofrecida era aplicable.
- Anclaje de hechos de THOX en las entradas del Knowledge Pack cuando se le proporcionan.
- Se niega a confirmar el estado en vivo de sistemas que no puede ver, segun la descripcion del perfil.
- Capacidades multilingues: no disponibles (solo ingles declarado).
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de conocimiento interno con retrieval: el modelo responde en rol de Knowledge SME anclando hechos de THOX en las entradas del Knowledge Pack, lo que reduce respuestas genericas cuando el contexto relevante se inyecta en el prompt.
- Soporte de runbooks operativos: ideal para desplegar una guia conversacional de procedimientos paso a paso en un dispositivo local, con la ventaja de que el modelo declina confirmar estado de sistemas que no observa.
- Desk de ayuda en ingles para personal tecnico: con 32.768 tokens de contexto puede mantener conversaciones multi-turno con historial de incidencias y documentacion adjunta sin salir de la ventana.
- Automatizacion de llamadas a herramientas en pipelines internos: el 100 % de abstención cuando ninguna herramienta aplica lo hace util como primer filtro, aunque su tasa de coincidencia exacta (29,5 %) exige validacion posterior y no lo hace apto para acciones criticas sin supervision.
- Despliegue en dispositivo de borde: el archivo Q4_K_M de 2,50 GB con pico de 7.427 MB encaja en ThoxMini y ThoxClip (Allwinner A733, 12 GB), permitiendo inferencia local sin GPU dedicada y sin salida de datos a la nube.
- Prototipado de personas digitales: sirve como plantilla para otros perfiles de la fabrica de modelos THOX, que publica once configuraciones de persona sobre la misma base.
- Evaluacion de empaquetado "configuration-derived": util para equipos que quieran comparar el efecto de prompt de sistema y paquete de conocimiento frente a fine-tuning convencional en tareas acotadas.

## Benchmarks y rendimiento

Evaluacion estandar de THOX, 150 items por conjunto, ejecutada el 2026-12-03 sobre el modelo publicado en Ollama 0.40.17, con modo de razonamiento activado, semilla por item y prompt de sistema plano.

| Test | Base Qwen3-4B | Thox-Mira |
|---|---|---|
| GSM8K (exactitud) | No medido | 88,0 % |
| MATH L1-4 (exactitud) | No medido | 75,3 % |
| ARC-Challenge (exactitud) | No medido | 88,7 % |
| Llamadas a herramientas: llamada nativa realizada | No medido | 41,8 % |
| Llamadas a herramientas: coincidencia exacta | No medido | 29,5 % |
| No llamada cuando ninguna herramienta aplica | No medido | 100,0 % |
| GSM8K: mediana de tokens de respuesta | No medido | 1.045 |
| MATH: mediana de tokens de respuesta | No medido | 1.438 |
| ARC: mediana de tokens de respuesta | No medido | 970 |

La model card advierte que los conjuntos son pequenos (+/-4 puntos a 150 items, +/-7 a 50) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empate. La columna del base no esta medida todavia.

## Requisitos de hardware

- Inferencia con Q4_K_M: archivo de 2,50 GB y pico de RAM medido de 7.427 MB con contexto de 32.768 tokens en la configuracion de THOX.
- Dispositivos objetivo declarados: ThoxMini y ThoxClip, ambos con placa Allwinner A733 y 12 GB de RAM, ejecutando `Thox-ai/thox-mira:latest` en Ollama.
- GPU: no se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible. Por tamano de pesos cuantizados, cabe en GPU de consumo como RTX 4090 o RTX 3090 (24 GB), aunque THOX no documenta estas configuraciones.
- Despliegue: Ollama (`ollama run Thox-ai/thox-mira`) es la via probada y publicada; al estar en formato GGUF tambien es compatible con llama.cpp.
- Latencia y throughput: 13,87 tok/s en generacion de texto largo medido el 2026-10-31 en CPU y un footprint de 3,89 GB segun la seccion heredada de la model card; estos datos no fueron re-medidos en la actualizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Mira | 4B (Qwen3-4B) | 32.768 | GSM8K 88,0 %; MATH L1-4 75,3 %; ARC-C 88,7 %; tool calls exacto 29,5 % | Apache 2.0 | Hugging Face (empaquetado) y Ollama |
| Qwen/Qwen3-4B (base) | 4B | No detallado en la informacion disponible | No medido en la evaluacion de THOX | Apache 2.0 | Hugging Face |
| Thox-ai/thoxagent-core-4b | 4B (mismo archivo, SHA256 identico) | 32.768 | Los mismos resultados compartidos | Apache 2.0 | Ollama |

La diferencia entre Thox-Mira y el base Qwen3-4B no es de pesos, sino de configuracion y paquete de conocimiento; no se han publicado comparativas frente a otros modelos de 4B en la informacion disponible.

## Limitaciones y advertencias

- No hay entrenamiento ni fine-tuning: cualquier mejora de comportamiento respecto al base proviene del prompt de sistema y del Knowledge Pack, no de los pesos. Las evaluaciones publicadas se hicieron con prompt plano, por lo que no miden el efecto de la persona.
- Evaluacion fragil: conjuntos de 150 items, una sola ejecucion, un solo PC y semillas fijas; la propia model card pide tratar diferencias pequenas como empates.
- Tool calling poco fiable para produccion: 41,8 % de llamadas nativas y 29,5 % de coincidencia exacta implican que mas de dos tercios de los prompts de function calling no producen la llamada correcta; requiere capa de validacion.
- Respuestas largas: medianas de 970 a 1.438 tokens en razonamiento aumentan coste y latencia en dispositivos de borde.
- Monolingue en ingles: sin soporte documentado de castellano ni otros idiomas.
- Sin vision ni audio: la modalidad es exclusivamente texto.
- Repositorio de Hugging Face vacio en cuanto a pesos (0,0 GB): el repositorio solo aloja empaquetado y manifiesto; para ejecutar hay que usar Ollama.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B y el empaquetado deben cumplir sus terminos; no se documentan restricciones adicionales de THOX en la informacion disponible.
- Riesgo de alucinacion propia de un modelo de 4B, mitigado parcialmente por la instruccion de anclaje al Knowledge Pack y de no confirmar estado de sistemas no observados; no hay datos que cuantifiquen esta tasa.
- Es una persona sintetica documentada por THOX; su uso en produccion deberia declararse como tal a los usuarios finales.
- Sin datos de descargas ni likes (0 y 0 en el momento de la consulta) y una adopcion no verificada fuera del ecosistema THOX.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Mira
- Ollama: https://ollama.com/Thox-ai/thox-mira
- Modelo relacionado (mismo archivo): https://ollama.com/Thox-ai/thoxagent-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Imagenes de la model card: https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/thox-mira-badges.png, https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/thox-mira-stack.png, https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/devices.png, https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/thox-mira-accuracy.png, https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/thox-mira-tools.png, https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/thox-mira-tokens.png

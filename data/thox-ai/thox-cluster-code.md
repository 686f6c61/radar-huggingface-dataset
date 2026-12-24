# Thox-ai/thox-cluster-code

## Resumen
`Thox-ai/thox-cluster-code` es una configuracion y distribucion (no un entrenamiento) de `Qwen/Qwen2.5-Coder-32B-Instruct`, el modelo de codigo de 32.000 millones de parametros de Alibaba Cloud. Thox-ai empaqueta los pesos base como un build ejecutable en Ollama en cuantizacion Q4_K_M de 19,85 GB, orientado a ingenieria de software local y despliegues sobre su capa MeshStack de inferencia distribuida multi-dispositivo. El autor declara explicitamente que no ha entrenado los pesos: su aportacion es la configuracion, la capa de clustering y la documentacion.

El modelo hereda del base su especializacion en generacion de codigo (la ficha de Alibaba indica cobertura de 92 lenguajes de programacion) y una ventana de contexto de 32.768 tokens. Es relevante para desarrolladores que quieran ejecutar un modelo de codigo de 32B en local con licencia Apache 2.0, sin dependencia de API, aunque el propio autor advierte que el archivo publicado no cabe en la RAM de sus dispositivos THOX (12 GB) y requiere un PC o GPU.

La evaluacion publicada (13 de diciembre de 2026, Ollama 0.40.22, NVIDIA L40S) muestra un rendimiento ligeramente inferior al base en GSM8K (86% frente a 90%), superior en MATH niveles 1-4 (78% frente a 72%) e identico en ARC-Challenge (94%), con un fallo total en function calling nativo (0% de llamadas exactas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-Coder-32B-Instruct; no se detalla en la informacion disponible) |
| Parametros totales | 32B (segun el modelo base Qwen2.5-Coder-32B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (modelo base; no confirmado en la informacion de la ficha) |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | en (ingles, segun la metadata); codigo en 92 lenguajes de programacion segun la ficha de Alibaba |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (build Ollama, 19,85 GB); repositorio HF solo con model card e imagenes |

## Arquitectura y entrenamiento
`thox-cluster-code` no es un modelo entrenado desde cero ni ajustado: la ficha declara que es una configuracion y distribucion de `Qwen/Qwen2.5-Coder-32B-Instruct`. La arquitectura corresponde, por tanto, al transformer denso de 32B de Qwen2.5-Coder, especializado en codigo, con soporte de contexto largo y el post-entrenamiento instructivo (SFT y RLHF/DPO segun el modelo base de Alibaba). La contribucion de Thox-ai se limita a la cuantizacion Q4_K_M, la plantilla y las opciones de inferencia, la integracion con Ollama y la capa de clustering MeshStack para repartir inferencia entre varios dispositivos.

El autor no publica detalles adicionales sobre datos de entrenamiento, composicion del dataset ni innovaciones tecnicas propias. La ficha incluye una correccion explicita: se eliminaron afirmaciones previas sobre competitividad con GPT-4o, puntuaciones de Aider y cifras de ROI no verificadas, y no se reivindica ningun dato de throughput, latencia, concurrencia, uptime ni ahorro de costes.

## Capacidades
- Generacion de codigo en 92 lenguajes de programacion (herencia de Qwen2.5-Coder, segun la ficha de Alibaba).
- Razonamiento matematico: 78% en MATH niveles 1-4 y 86% en GSM8K en la evaluacion THOX.
- Razonamiento de sentido comun: 94% en ARC-Challenge.
- Generacion de texto general en ingles (pipeline `text-generation`, idioma `en`).
- Respuesta en ingles con un prompt de sistema simple; el modelo responde correctamente cuando no hay herramienta aplicable (100% en las 100 pruebas sin herramienta adecuada).
- Soporte de tool calling: declarado en el pipeline, pero medido en 0% de llamadas nativas y 0% de coincidencia exacta sobre 146 prompts de function calling con herramientas disponibles.
- Capacidades de agente y multi-paso: no disponibles o no demostradas en la informacion publicada.
- Modo de razonamiento: la evaluacion se ejecuta sin thinking mode; no se documenta disponibilidad de etiquetas think.

## Casos de uso
- Asistencia de codigo en local: el modelo puede usarse como autocompletado o asistente de programacion en el IDE mediante el endpoint local de Ollama (`ollama run Thox-ai/thox-cluster-code`), evitando envio de codigo a servicios externos.
- Generacion de codigo en produccion con revision humana: su especializacion en 92 lenguajes permite generar funciones, tests y refactorizaciones; debe integrarse con revision de codigo porque el tool calling nativo es 0% y no hay metricas de calidad en HumanEval o SWE-bench.
- Despliegues en red multi-dispositivo MeshStack: el autor lo orienta a inferencia distribuida entre varios equipos; el build Ollama sirve como backend en un PC o GPU anfitrion con clientes en otros dispositivos.
- Razonamiento cuantitativo offline: con 78% en MATH L1-4 y 86% en GSM8K, puede resolver problemas matematicos de nivel escolar o universitario basico en entornos sin internet.
- Clasificacion y resumen de texto tecnico en ingles: la puntuacion de 94% en ARC-Challenge indica una capacidad solida de razonamiento sobre conocimiento general que se puede aprovechar para preguntas y respuestas sobre documentacion tecnica.
- Pruebas de inferencia local en PC con GPU consumer: el build Q4_K_M ocupa 19,85 GB y cabesolo en GPUs con al menos 24 GB de VRAM (por ejemplo RTX 3090 o RTX 4090) o con descarga parcial a RAM/CPU.
- Base para ajuste fino con LoRA: al ser Apache 2.0 y GGUF con pesos base conocidos, un equipo puede usar el modelo base Qwen2.5-Coder-32B para entrenar adaptadores de dominio propio sin depender de este empaquetado.

## Benchmarks y rendimiento
Evaluacion THOX del 13 de diciembre de 2026, ejecutada con el build Ollama, 50 items por conjunto, Ollama 0.40.22, sin thinking mode, seed por item, prompt de sistema simple, sobre NVIDIA L40S. El autor advierte de que con preguntas limitadas (150 o 50 elementos) el margen de error es de ±4 a ±7 puntos y que las diferencias pequeñas deben tratarse como empates.

| Test | Base Qwen2.5-Coder-32B-Instruct | thox-cluster-code |
|---|---|---|
| Precisión GSM8K | 90,0% | 86,0% |
| Precisión MATH L1-4 | 72,0% | 78,0% |
| Precisión ARC-Challenge | 94,0% | 94,0% |
| Llamada nativa de herramienta | 0,0% | 0,0% |
| Coincidencia exacta en tool calling | 0,0% | 0,0% |
| No llamar cuando ninguna herramienta es adecuada | 100,0% | 100,0% |
| Tokens medianos de respuesta en GSM8K | 293 | 308 |
| Tokens medianos de respuesta en MATH | 356 | 406 |
| Tokens medianos de respuesta en ARC | 3 | 3 |

No se han publicado resultados en HumanEval, MBPP, LiveCodeBench, SWE-bench ni otras pruebas de generacion de codigo en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 20-24 GB para el archivo Q4_K_M de 19,85 GB con overhead de contexto; 32-40 GB para cuantizaciones Q6-Q8 no publicadas; 64 GB o mas para FP16 del modelo base de 32B.
- GPU recomendadas: NVIDIA L40S (usada en la evaluacion), A100 40GB, H100, L40 y GPUs de 24 GB o mas para Q4_K_M.
- GPU consumer: cabe en RTX 3090, RTX 4090, RTX 5090 y similares con 24 GB o mas de VRAM; no cabe en GPUs de 12-16 GB sin descargar capas a CPU, lo que reduce el throughput de forma significativa.
- Dispositivos THOX: el autor indica que el archivo publicado no esta dimensionado para sus dispositivos, ya que ThoxMini y ThoxClip tienen 12 GB de RAM; el modelo se ejecuta en un PC o GPU mediante Ollama.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-cluster-code`), llama.cpp y cualquier runtime compatible con GGUF; no se documenta soporte de vLLM, TGI ni SGLang.
- Latencia y throughput: no disponibles; el autor no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-cluster-code | 32B (base Qwen2.5-Coder-32B-Instruct) | 32.768 (base, no confirmado) | GSM8K 86%, MATH 78%, ARC-C 94%, tool calling 0% | Apache 2.0 | GGUF en Ollama; HF solo model card |
| Qwen2.5-Coder-32B-Instruct | 32B | 32.768 | GSM8K 90%, MATH 72%, ARC-C 94% en la misma evaluacion THOX | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen2.5-Coder-32B-Instruct (Q4_K_M generico) | 32B | 32.768 | No disponible comparativo | Apache 2.0 | GGUF disponible via llama.cpp/Ollama |
| Qwen2.5-Coder-14B-Instruct | 14B | 32.768 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- No es un modelo entrenado: el rendimiento depende integramente de Qwen2.5-Coder-32B-Instruct y de los parametros de inferencia fijados por Thox-ai.
- Tool calling declarado pero sin funcionamiento medido: 0% de llamadas nativas y 0% de coincidencia exacta sobre 146 prompts con herramientas disponibles. No es fiable como agentes con function calling.
- Evaluacion con muestras pequeñas: 50 elementos por conjunto, margen de ±4 a ±7 puntos; los resultados no son concluyentes.
- Deterioro en GSM8K frente al base (86% frente a 90%) y mayor longitud media de respuesta en MATH (406 frente a 356 tokens), lo que encarece el coste de inferencia.
- Modelo base de 32B cuantizado a Q4_K_M: se esperan perdidas de precision adicionales no cuantificadas en la ficha.
- Idioma: solo se declara ingles en la metadata. Aunque el codigo es independiente del idioma natural, el soporte multilingue en prosa no esta confirmado ni evaluado.
- No apto para dispositivos THOX de 12 GB: requiere PC o GPU con al menos 24 GB de VRAM.
- Modo de razonamiento: la evaluacion se ejecuto sin thinking mode; no se documenta soporte ni comportamiento con etiquetas think.
- Sin garantias de latencia, throughput, concurrencia ni disponibilidad: el autor elimino explicitamente las afirmaciones de rendimiento y ROI no verificadas.
- Riesgo de alucinacion: no se documenta evaluacion de fiabilidad; un fallo de tool calling del 100% puede inducir respuestas erroneas en flujos automatizados.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el empaquetado THOX no ofrece ninguna garantia ni soporte.
- Repositorio Hugging Face sin pesos: solo contiene model card, imagenes y `.gitattributes` (0,0 GB en total); los pesos se distribuyen desde Ollama.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Thox-ai/thox-cluster-code
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Ejecucion en Ollama: `ollama run Thox-ai/thox-cluster-code`
- Imagen de badges: https://huggingface.co/Thox-ai/thox-cluster-code/resolve/main/assets/thox-cluster-code-badges.png
- Diagrama de la pila: https://huggingface.co/Thox-ai/thox-cluster-code/resolve/main/assets/thox-cluster-code-stack.png
- Grafica de precision: https://huggingface.co/Thox-ai/thox-cluster-code/resolve/main/assets/thox-cluster-code-accuracy.png
- Grafica de tool calling: https://huggingface.co/Thox-ai/thox-cluster-code/resolve/main/assets/thox-cluster-code-tools.png
- Grafica de longitud de respuesta: https://huggingface.co/Thox-ai/thox-cluster-code/resolve/main/assets/thox-cluster-code-tokens.png

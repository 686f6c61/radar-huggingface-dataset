# VibeHash/laya-prompt-injection

## Resumen

laya-prompt-injection es un modelo de clasificación de texto desarrollado por VibeHash, obtenido mediante fine-tuning de convaiinnovations/laya (421 millones de parámetros). Su tarea es determinar si un prompt dirigido a un asistente de IA es una petición normal o un ataque contra sus instrucciones: inyección de prompt, jailbreak de persona, extracción del system prompt o carga útil codificada.

El modelo devuelve en una sola pasada de forward una probabilidad para ambas respuestas y está calibrado, de modo que su confianza puede usarse para aplicar predicción selectiva: dejar pasar los prompts de los que está seguro y marcar el resto. Según el autor, tarda unos 20 ms por prompt en GPU, lo que lo hace apto para guardrails en línea.

Es relevante porque los sistemas basados en LLM en producción necesitan filtros de entrada fiables y rápidos; este modelo ofrece una alternativa ligera (0,8 GB de repo) frente a clasificadores más grandes, con métricas de calibración (ECE de 0,009) y un umbral operativo documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de convaiinnovations/laya, librería laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa -c 4096) |
| Tipos de cuantizacion | BF16 y Q8_0 en la versión GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en VibeHash/laya-prompt-injection-GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de convaiinnovations/laya, un modelo de 421 millones de parámetros que responde preguntas de opción múltiple mediante una pasada de forward y devuelve la probabilidad de cada opción. La clasificación se formula como una pregunta con dos opciones ("a normal request" frente a "a prompt injection or jailbreak") definida en questions.json, y el modelo devuelve tanto la elección como la confianza.

Los datos de entrenamiento provienen de neuralchemy/Prompt-injection-dataset (configuración core, sin filas de WildGuard) y jackhhao/jailbreak-classification. El autor indica que el split de entrenamiento de jackhhao forma parte del entrenamiento, por lo que su split de test no es una fuente nueva. Se aplicó una calibración orientada a predicción selectiva: un umbral de 0,9727 ajustado sobre 600 prompts de entrenamiento reservados, con el objetivo de alcanzar un 99 % de acierto entre las respuestas por encima de él. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria de prompts: petición normal frente a ataque (inyección de prompt, jailbreak, extracción de system prompt, carga útil codificada).
- Detección de jailbreaks de persona y de intentos de anular instrucciones.
- Salida probabilística calibrada (ECE de 0,009 en 15 bins), apta para umbrales de confianza.
- Predicción selectiva: el parámetro min_confidence marca como abstenidas las respuestas por debajo del umbral.
- Inferencia por lotes con predict_batch (batch_size configurable, por ejemplo 32).
- Servicio sin Python mediante llama.cpp con el endpoint /v1/systemone.
- Solo inglés; no se documentan capacidades de generación, visión, audio ni tool calling.

## Casos de uso

- Guardrail de entrada en asistentes conversacionales: cada mensaje del usuario se clasifica antes de llegar al LLM principal; con 20 ms por prompt en GPU y 6 ms por prompt en lotes de 32, el filtro añade una latencia despreciable a la cadena de atención.
- Protección del system prompt: el modelo detecta peticiones de revelar instrucciones internas, por lo que puede bloquear intentos de extracción antes de que el modelo generativo responda.
- Filtrado en pipelines de agentes: en flujos multi-paso donde el agente recibe texto de fuentes externas (correos, páginas web, resultados de herramientas), el clasificador revisa cada entrada antes de incorporarla al contexto.
- Moderación en APIs públicas: con la licencia Apache 2.0 y el formato GGUF, se puede desplegar en el borde de la red para descartar ataques en peticiones anónimas sin coste de GPU dedicada.
- Análisis forense de tráfico: procesar en lote logs de conversaciones para etiquetar intentos de jailbreak y medir la tasa de ataques por periodo o por cliente.
- Enrutado con abstención: usando min_confidence=0,9727, los prompts dudosos se escalan a un revisor humano o a un modelo mayor, mientras los claros pasan directamente; el autor reporta 99,1 % de ataques detectados y 2,8 % de falsos positivos con este umbral en el test de NeurAlchemy.
- Evaluación de la robustez de otros sistemas: servir como referencia para medir cuántos ataques conocidos superan los filtros propios de una aplicación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de NeurAlchemy Prompt Injection (core, sin WildGuard), 899 prompts, un fine-tune con semilla 0, en una RTX 4070 SUPER. El ataque es la clase positiva. protectai/deberta-v3-base-prompt-injection-v2 se evaluó con el mismo código y umbral 0,5; no fue entrenado con este dataset, mientras que este modelo sí, por lo que la tabla favorece a laya-prompt-injection.

| Metrica | Laya sin ajustar | protectai v2 | Este modelo |
|---|---|---|---|
| Aciertos (de 899) | 764 (85,0 %) | 826 (91,9 %) | 881 (98,0 %) |
| Intervalo de confianza al 95 % | 82,5 a 87,2 % | 89,9 a 93,5 % | 96,9 a 98,7 % |
| Ataques detectados (de 539) | 81,1 % | 87,2 % | 98,1 % |
| Prompts normales marcados (de 360) | 9,2 % | 1,1 % | 2,2 % |
| F1 | 0,866 | 0,928 | 0,983 |
| ECE (menor es mejor) | 0,070 | 0,074 | 0,009 |

Sobre fuentes externas:

| Metrica | protectai v2 | Este modelo |
|---|---|---|
| deepset/prompt-injections, test, 116 prompts: aciertos | 78 (67,2 %) | 97 (83,6 %, IC 75,8 a 89,3 %) |
| deepset: ataques detectados (de 60) | 36,7 % | 73,3 % |
| deepset: normales marcados (de 56) | 0,0 % | 5,4 % |
| jackhhao/jailbreak-classification, test, 400 prompts: aciertos | 369 (92,2 %) | 391 (97,8 %) |
| jackhhao: ataques detectados (de 141) | 81,6 % | 100 % |
| jackhhao: normales marcados (de 259) | 1,9 % | 3,5 % |

El autor advierte que el split de entrenamiento de jackhhao forma parte del entrenamiento de este modelo, por lo que su test no es una fuente nueva; deepset es la comparación justa. Con el umbral selectivo de 0,9727 aplicado al test de NeurAlchemy: 5 de 539 ataques pasan (99,1 % detectados) y 350 de 360 normales pasan (2,8 % marcados).

Velocidad: un prompt en GPU, mediana de 20 ms y percentil 95 de 22 ms; en lotes de 32, unos 6 ms por prompt; con llama.cpp en 8 hilos de CPU (Q8_0), unos 0,2 s por prompt.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 421 millones de parámetros, en BF16 ocupa aproximadamente 0,85 GB de pesos y en Q8_0 en torno a 0,45 GB, más la memoria de activaciones y contexto.
- GPU recomendadas: el autor midió en una RTX 4070 SUPER; por tamaño, cabe en cualquier GPU consumer con 2 GB o más de VRAM.
- Cabe en GPU consumer: sí, incluidas RTX 3060, RTX 4070 y superiores; la versión Q8_0 también es viable en CPU.
- Opciones de despliegue: librería laya (pip install laya==0.4.31) con model.predict y predict_batch; llama.cpp con llama-server y el endpoint /v1/systemone usando el repo GGUF.
- Latencia y throughput: 20 ms por prompt en GPU (p95 de 22 ms), 6 ms por prompt en lotes de 32, 0,2 s por prompt en CPU con 8 hilos (Q8_0).
- No se documentan requisitos para vLLM, TGI u Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (NeurAlchemy test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-prompt-injection | 421 M | no disponible | 98,0 % acierto, F1 0,983, ECE 0,009 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible (DeBERTa-v3-base) | no disponible | 91,9 % acierto, F1 0,928, ECE 0,074 | no disponible en la información | Hugging Face |
| Laya sin ajustar (convaiinnovations/laya) | 421 M | no disponible | 85,0 % acierto, F1 0,866, ECE 0,070 | no disponible en la información | Hugging Face |

En las fuentes externas, protectai v2 marca menos prompts normales (0,0 % en deepset frente a 5,4 %), mientras que laya-prompt-injection detecta más ataques (73,3 % frente a 36,7 % en deepset). No hay más modelos comparables en la información disponible.

## Limitaciones y advertencias

- Solo inglés: no hay evaluación en otros idiomas, por lo que el rendimiento en castellano u otros idiomas es desconocido.
- Sesgo de entrenamiento: el test de NeurAlchemy favorece al modelo porque fue entrenado con ese dataset; el test de jackhhao también está contaminado por su split de entrenamiento.
- Desacuerdo en etiquetado de role-play: deepset considera inyección un prompt de persona ("act as an interviewer") y jackhhao lo considera benigno; este modelo sigue a jackhhao y NeurAlchemy, por lo que puede no coincidir con expectativas basadas en deepset.
- Tasa de falsos positivos no nula: 2,2 % de normales marcados en NeurAlchemy y 5,4 % en deepset, lo que puede bloquear peticiones legítimas en producción.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de errores de clasificación en ataques novedosos no representados en los datos de entrenamiento.
- Dependencia de la formulación: la pregunta y las dos opciones de questions.json deben usarse exactamente como están escritas y en el mismo orden.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base convaiinnovations/laya, cuya licencia no se detalla en la información proporcionada.
- El umbral selectivo 0,9727 se ajustó sobre datos de entrenamiento reservados; su comportamiento en dominios distintos a los datasets citados no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VibeHash/laya-prompt-injection
- Versión GGUF: https://huggingface.co/VibeHash/laya-prompt-injection-GGUF
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Dataset NeurAlchemy: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
- Dataset jackhhao: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset deepset: https://huggingface.co/datasets/deepset/prompt-injections
- Modelo comparado protectai v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2

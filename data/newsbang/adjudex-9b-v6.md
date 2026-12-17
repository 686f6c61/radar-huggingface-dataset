# newsbang/adjudex-9b-v6

## Resumen

Adjudex 9B v6 es un modelo de decisión tipado ("decision engine") desarrollado por newsbang, obtenido mediante fine-tuning de Qwen/Qwen3.5-9B. Su tarea no es generar texto libre, sino recibir un `state` y un conjunto de `questions` de opción múltiple (hasta 255 opciones por pregunta) y devolver una distribución de probabilidad sobre cada opción. Es, por tanto, un clasificador de texto especializado en toma de decisiones estructurada.

El modelo se apoya en el backbone `Qwen3_5Model` con atención no causal en las capas de atención completa y pooling del último token, al que se añade una cabeza de decisión BF16 de dimensiones `[255, hidden]` almacenada en `readout.safetensors`. El repositorio incluye además el servidor `/v1/systemone` (procedente de perplexity-ai/pplx-decider-v1.1-27b, licencia Apache 2.0) para servir el modelo vía HTTP.

Su relevancia radica en que propone una interfaz tipada y calibrada para evaluación y selección de opciones, con una métrica propia (Decision Index 0.3) y resultados publicados sobre un conjunto de 140.620 peticiones. Con 8.392.695.024 parámetros y licencia Apache 2.0, es un modelo de tamaño medio orientado a despliegues de clasificación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3_5Model con atención no causal en capas de atención completa y pooling del último token; cabeza de decisión BF16 `[255, hidden]` |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (límite del servidor; las ramas de pregunta que lo superan se rechazan con HTTP 422) |
| Tipos de cuantizacion | no disponible (la evaluación se realizó en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); incluye `readout.safetensors` y `decision_config.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y sustituye la cabeza de generación por una cabeza de decisión de 255 salidas en BF16. El backbone emplea atención no causal en las capas de atención completa y pooling del último token, lo que convierte al modelo en un encoder-decisor en lugar de un generador autoregresivo. La configuración de decisión (`decision_config.json`) contiene códigos de opción, temperatura de calibración y hashes de procedencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el modelo se sirve mediante el servidor `/v1/systemone`, que es el código fuente de Perplexity Decider v1.1 sin modificar.

## Capacidades

- Clasificación de texto en formato de decisión tipada: recibe un `state` y preguntas de opción múltiple con hasta 255 opciones y devuelve una probabilidad por opción.
- Evaluación calibrada mediante temperatura de calibración incluida en `decision_config.json`.
- Razonamiento sobre estado y preguntas estructuradas (decisiones condicionadas a un contexto dado).
- Soporte de tool calling / function calling: no disponible explícitamente; el área "Tools" del Decision Index obtiene 87,75, lo que sugiere capacidad en tareas de herramientas, pero no se documenta una interfaz de function calling.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.
- Servidor HTTP `/v1/systemone` incluido para despliegue como servicio de decisión.

## Casos de uso

- Enrutamiento de peticiones en pipelines de IA: el modelo puede recibir el estado de la conversación o de la tarea y una pregunta con las rutas candidatas (hasta 255 opciones) y devolver la probabilidad de cada ruta, lo que permite seleccionar la herramienta o el agente adecuado con una puntuación calibrada.
- Clasificación multi-etiqueta con opciones tipadas: en lugar de un clasificador binario, se pueden formular preguntas con todas las categorías posibles y usar las probabilidades devueltas para umbralizar o rankear.
- Evaluación automática de respuestas: dado un estado (pregunta y respuesta candidata) y opciones de veredicto (correcto, incorrecto, parcial), el modelo asigna probabilidades que pueden integrarse en pipelines de evaluación de calidad.
- Sistemas de recomendación con estado: el modelo puede puntuar opciones de recomendación condicionadas a un estado de usuario descrito en texto, aprovechando la ventana de 8.192 tokens para incluir historial o perfil.
- Filtrado y moderación de contenido: formulando preguntas de opción múltiple sobre categorías de riesgo, el modelo devuelve probabilidades por categoría que se pueden usar como señal de moderación.
- Toma de decisiones en agentes de juego o simulación: el estado del entorno se serializa como texto y las acciones disponibles se presentan como opciones; el modelo devuelve la probabilidad de cada acción, útil para políticas de selección.
- Análisis de documentos con preguntas estructuradas: con hasta 8.192 tokens de contexto, se puede incluir un fragmento documental como estado y formular preguntas de opción múltiple sobre su contenido, obteniendo probabilidades por opción.

## Benchmarks y rendimiento

El autor publica resultados del Decision Index 0.3 sobre el conjunto público (140.620 peticiones, ejecución completa con `"complete": true`):

| Area | Skill |
|---|---:|
| Knowledge | 55,00 |
| Language | 74,64 |
| Retrieval | 72,15 |
| Tools | 87,75 |
| Arts | 60,60 |
| Decision Index 0.3 | 70,06 (raw 77,32) |

Nota del autor: 345 peticiones (311 ToolRet, 25 POP909-CL, 6 BRIGHT, 2 API-Bank, 1 HLE) tienen una rama de pregunta que supera el límite de 8.192 tokens; el servidor las rechaza con HTTP 422 sin truncar y cuentan como incorrectas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,8 GB de pesos (tamaño del repositorio) más overhead de activaciones y del servidor; el autor indica un A800 de 80 GB por proceso de servidor.
- GPU recomendadas: A800 80 GB (configuración de referencia del autor). No se documentan otras GPU.
- ¿Cabe en GPU de consumo? No hay datos publicados; con 8.392.695.024 parámetros, en BF16 no cabe en GPU de consumo de 24 GB sin cuantización, y no se documentan cuantizaciones disponibles.
- Opciones de despliegue: servidor HTTP `/v1/systemone` incluido en el repositorio (`python -m autojev.server` con variables `AUTOJEV_CHECKPOINT`, `AUTOJEV_HOST` y `PORT`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros modelos de decisión tipada en la información proporcionada. Como referencia estructural, el modelo se basa en Qwen/Qwen3.5-9B (mismo backbone, licencia Apache 2.0) y el código de servicio procede de perplexity-ai/pplx-decider-v1.1-27b (licencia Apache 2.0). No se conocen resultados de benchmarks comparativos entre Adjudex 9B v6 y estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan análisis de sesgo.
- Riesgo de alucinación: el modelo no genera texto libre, por lo que el riesgo de alucinación textual es bajo; sin embargo, las probabilidades por opción pueden estar mal calibradas fuera de la distribución de entrenamiento.
- Limitaciones de contexto: el servidor rechaza con HTTP 422 las preguntas cuya rama supere 8.192 tokens, sin truncar; en la evaluación esto afectó a 345 peticiones que contaron como incorrectas.
- Idiomas: no se declaran idiomas soportados; el rendimiento multilingüe es desconocido.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el código de servicio procede de perplexity-ai/pplx-decider-v1.1-27b (Apache 2.0) y debe respetarse el NOTICE.
- Caveats para producción: el modelo requiere el servidor incluido (`/v1/systemone`) y no se documentan cuantizaciones ni integraciones con motores de inferencia estándar; el repositorio ocupa 16,8 GB y la configuración de referencia usa una A800 de 80 GB por proceso. Además, el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/newsbang/adjudex-9b-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Código de servicio de referencia: perplexity-ai/pplx-decider-v1.1-27b (Apache 2.0; ver NOTICE en el repositorio)

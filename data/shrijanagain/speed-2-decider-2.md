# Shrijanagain/SPEED-2-DECIDER-2

## Resumen

SPEED-2-DECIDER-2 (también denominado Decider-2.0) es un modelo de lenguaje de la familia Speed-2 desarrollado por el usuario Shrijanagain, especializado en toma de decisiones tipadas: dado un estado y una lista de opciones, selecciona una respuesta con probabilidades calibradas. Se trata de un modelo MoE (Mixture of Experts) personalizado entrenado desde cero, con aproximadamente 740 millones de parámetros activos según la model card, y 880.507.392 parámetros totales según los metadatos del Hub.

El modelo está afinado específicamente sobre el split de entrenamiento de un benchmark de decisiones tipadas (1200 casos) y se publica como especialista, no como modelo de propósito general. Su interés radica en que expone un método reproducible para obtener distribuciones de probabilidad calibradas sobre opciones discretas, con métricas publicadas (accuracy 0,5955, KL 0,286, Brier 0,156, ECE 0,084) y predicciones públicas para que terceros puedan re-evaluarlo.

La arquitectura es un transformer MoE con código personalizado (`trust_remote_code=True`), licencia Apache 2.0, formato safetensors y un tamaño de repositorio de 3,5 GB. Por su enfoque acotado y sus limitaciones declaradas (batch size 1, sin máscara de atención), está pensado para integrarse como componente de decisión dentro de flujos más amplios, no como chatbot generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE personalizado (código propio, requiere `trust_remote_code=True`) |
| Parámetros totales | 880.507.392 (metadatos del Hub); la model card indica ~740M para el MoE |
| Parámetros activos | No disponible (la model card menciona ~740M como tamaño del MoE, sin desglose de activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos se publican en safetensors; la model card usa bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE (Mixture of Experts) construida desde cero, según indica la model card. Emplea código personalizado distribuido con el repositorio, por lo que la carga exige `trust_remote_code=True`. La model card no detalla el número de expertos, la estrategia de enrutamiento, la dimensión del modelo ni la composición del dataset de preentrenamiento.

El ajuste fino se realizó sobre el split de entrenamiento del benchmark de decisiones tipadas, compuesto por 1200 casos. El formato de entrada es un prompt con secciones `### User:` y `### Assistant:` que incluye instrucciones, estado y una lista `Options:` con pares etiqueta-descripción; el modelo responde con una etiqueta corta y la generación se detiene en `###`. El repositorio incluye un archivo `calibration_params.json` con temperaturas por flujo o pregunta ajustadas sobre el split de entrenamiento, que deben aplicarse como `softmax(logprobs / T)` para mejorar KL y Brier. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Toma de decisiones tipadas: selecciona una opción de una lista dada con probabilidades calibradas mediante softmax sobre log-probabilidades de las etiquetas.
- Generación de texto conversacional en el formato `### User:` / `### Assistant:`.
- Salida de etiquetas cortas con parada automática en el delimitador `###`.
- Calibración ajustable mediante temperaturas por flujo o pregunta incluidas en el repositorio.
- Evaluación reproducible: predicciones públicas en el repositorio SPEED-2-DECISION-SFT/typed-decisions.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos (facturación, envíos, técnico) y devuelve la etiqueta más probable con su distribución de probabilidad, útil para asignación automática con umbral de confianza.
- Aprobación o denegación de reembolsos: con el estado de la solicitud y opciones `true`/`false`, el modelo produce una probabilidad calibrada que puede compararse con un umbral de política antes de escalar a revisión humana.
- Clasificación multi-etiqueta controlada: cualquier tarea donde las categorías sean discretas y conocidas (prioridad, departamento, tipo de incidencia) se modela como lista de opciones y el modelo devuelve la distribución completa.
- Enrutamiento en pipelines de agentes: como componente de decisión intermedio que elige la siguiente acción o herramienta entre un conjunto finito, aprovechando las probabilidades para aplicar fallback cuando la confianza es baja.
- Moderación o triaje de contenido: dado un texto y opciones de categoría (permitir, revisar, bloquear), obtener una distribución calibrada para priorizar la cola de revisión humana.
- Evaluación de sistemas de decisión: el modelo y sus métricas publicadas (accuracy, KL, Brier, ECE) sirven como línea base reproducible para comparar otros clasificadores de decisión sobre el mismo benchmark.
- Decisión con temperatura ajustada por flujo: en entornos con múltiples flujos de decisión, aplicar la temperatura específica de `calibration_params.json` para mejorar la calibración de las probabilidades en producción.

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre el benchmark de decisiones tipadas (tabla de especialistas, ajustado sobre el split de entrenamiento):

| Métrica | Valor |
|---|---|
| Accuracy | 0,5955 |
| KL | 0,286 |
| Brier | 0,156 |
| ECE | 0,084 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 880,5M de parámetros totales, en bfloat16 los pesos ocupan aproximadamente 1,76 GB; en float32, unos 3,5 GB. La model card no proporciona cifras de VRAM.
- GPU recomendadas: no disponible en la documentación; por tamaño, el modelo cabe en GPU de consumo con al menos 4-6 GB de VRAM en bfloat16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `device_map="cuda"` (único método documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el código personalizado y la ausencia de máscara de atención limitan las alternativas.
- Latencia y throughput: no disponibles. La model card exige batch size 1 para generación, lo que restringe el throughput.
- Restricción operativa: Speed-2 no tiene máscara de atención; el padding por la derecha solo es seguro en las posiciones de respuesta.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un especialista de decisión de ~880M parámetros entrenado desde cero con arquitectura MoE propia, sin alternativas equivalentes identificadas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SPEED-2-DECIDER-2 | 880,5M totales (~740M MoE según model card) | No disponible | Apache 2.0 | Hugging Face |
| SPEED-2-DECISION-SFT | No disponible | No disponible | No disponible | Hugging Face (modelo general/zero-shot de la misma familia) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo especialista: está ajustado sobre el split de entrenamiento de decisiones tipadas (1200 casos); para uso general o zero-shot el autor remite a SPEED-2-DECISION-SFT.
- Las métricas publicadas (accuracy 0,5955) se obtuvieron sobre el split de entrenamiento, por lo que no constituyen una estimación de generalización fuera de distribución.
- Sin máscara de atención: la generación debe hacerse con batch size 1; el padding por la derecha solo es seguro en las posiciones de respuesta.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repositorio; conviene auditar el código antes de desplegarlo en producción.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del formato `### User:` / `### Assistant:`.
- Riesgo de alucinación no evaluado en la documentación; el modelo responde con etiquetas de la lista de opciones, pero no se documenta qué ocurre ante opciones mal formadas o estados ambiguos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales.
- La calibración depende de aplicar las temperaturas de `calibration_params.json`; sin ellas, las probabilidades pueden estar peor calibradas (KL y Brier).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shrijanagain/SPEED-2-DECIDER-2
- Predicciones públicas del benchmark: https://huggingface.co/Shrijanagain/SPEED-2-DECISION-SFT/tree/main/typed-decisions
- Modelo general de la familia: https://huggingface.co/Shrijanagain/SPEED-2-DECISION-SFT

# Tanat05/Korcen-Laya-Custom-Rule

## Resumen

Korcen-Laya-Custom-Rule es un modelo cross-encoder en coreano desarrollado por Tanat05 para moderación de contenido en servidores de Discord. A diferencia de los clasificadores de toxicidad tradicionales que predicen sobre categorías fijas, este modelo recibe un par formado por la descripción de una regla personalizada del servidor y el mensaje del usuario, y devuelve una probabilidad de infracción entre 0 y 1.

El modelo se construye sobre el backbone `convaiinnovations/laya-multilingual`, un ModernBERT de 322 millones de parámetros, y añade una cabeza de clasificación binaria con mean pooling. Su entrenamiento combina registros reales de reglas personalizadas de moderación de Discord con pares derivados de nueve categorías estándar de contenido dañino, con reciclaje semanal mediante reentrenamiento automático.

Es relevante porque aborda el problema de la moderación condicionada por reglas: cada comunidad define sus propias normas y un clasificador de toxicidad genérico no puede evaluar incumplimientos específicos como "prohibido el lenguaje informal" o "prohibido publicar enlaces externos". El modelo evalúa esas reglas arbitrarias en una sola pasada sin necesidad de reentrenar por servidor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre ModernBERT (backbone Laya-multilingual) con cabeza binaria (mean pooling → Linear(h, 128) → GELU → Dropout → Linear(128, 1)) |
| Parametros totales | 322 millones (backbone ModernBERT) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (no disponible el formato exacto de serialización) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: la regla y el mensaje se concatenan en una sola secuencia con el formato `[규칙] {rule_name}: {rule_description}` y `[메시지] {message_text}`, y el backbone procesa ambos de forma conjunta para emitir un único logit binario. La cabeza de clasificación aplica mean pooling sobre las representaciones del backbone y pasa por un MLP de dos capas (h → 128 → 1) con GELU y dropout. El backbone es `convaiinnovations/laya-multilingual`, un ModernBERT de 322 millones de parámetros.

El entrenamiento de la versión v10 utiliza tokenización previa con padding dinámico, pérdida `BCEWithLogitsLoss` ponderada por clase, `GradScaler` con AMP y preservación de etiquetas curado/feedback. Los datos combinan logs reales de reglas personalizadas de moderación de Discord (`custom_rule`) con pares generados a partir de nueve categorías estándar de contenido dañino. El autor indica que el modelo se reentrena automáticamente cada domingo, aunque no se detallan la composición exacta del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Clasificación binaria de infracción de reglas personalizadas en coreano, con probabilidad continua entre 0 y 1.
- Evaluación conjunta de regla y mensaje en una sola pasada (cross-encoding), lo que permite reglas arbitrarias sin reentrenamiento por servidor.
- Generalización zero-shot a reglas no vistas durante el entrenamiento (Track A del benchmark).
- Evaluación de especificidad ante pares contrafactuales de reglas (Track B), evitando que el modelo ignore la regla y bloquee por toxicidad intrínseca.
- Aplicación a moderación de contenido en comunidades, específicamente orientada a Discord.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.

## Casos de uso

- Moderación de servidores de Discord con reglas propias: el modelo permite al operador describir sus normas (por ejemplo, prohibición de lenguaje informal o de enlaces externos) y obtener la probabilidad de incumplimiento de cada mensaje, sin desarrollar un clasificador específico para cada comunidad.
- Sistemas de alerta con umbral configurable: la salida continua 0-1 permite fijar thresholds distintos según la tolerancia de cada canal o comunidad, por ejemplo 0.5 para revisión humana y 0.85 para auto-sanction.
- Filtrado en pipelines de chat en tiempo real: al ser un cross-encoder de 322 millones de parámetros, la inferencia es una única pasada por mensaje, adecuada para premoderación o postmoderación de mensajes cortos.
- Cola de revisión humana priorizada: ordenar los mensajes de un servidor por probabilidad de infracción para que los moderadores revisen primero los casos de mayor riesgo.
- Auditoría retroactiva de comunidades: procesar historiales de mensajes frente a una regla nueva para detectar infracciones pasadas antes de aplicarla.
- Detección de incumplimientos no tóxicos: reglas de formato, de idioma o de contexto que un clasificador de toxicidad estándar no capturaría, como prohibir ciertos formatos o temas en un canal concreto.
- Integración en bots de moderación personalizados: el script `predict_custom_rule` del repositorio acepta `rule_name`, `rule_description`, `text` y `threshold`, lo que facilita su integración directa en un bot de Discord.

## Benchmarks y rendimiento

El autor define tres pistas de evaluación en el notebook de Kaggle (`tanat05/korcen-laya-custom-rule`), pero indica que la GPU de entrenamiento de v10 seguía en curso en el momento de publicar la model card y que las cifras reales se subirán cuando termine. No se han publicado resultados numéricos de benchmarks en la información disponible.

| Track | Composición | Objetivo de evaluación |
|---|---|---|
| Track A | 10 reglas reales de Discord no vistas × 20 casos (200 casos equilibrados) | Generalización zero-shot a nuevas reglas |
| Track B | Pares contrafactuales de reglas cruzadas (100 casos, todos normales) | Especificidad: evitar sobrebloqueo al ignorar la regla |
| Track C | Split held-out de datos reales `custom_rule` en producción | Rendimiento en la distribución real de reglas personalizadas |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone ModernBERT de 322 millones de parámetros en precisión completa el modelo ronda el orden de 1-1,5 GB de pesos, y significativamente menos con cuantización, pero el autor no publica mediciones.
- GPU recomendadas: no disponibles. El entrenamiento se ha realizado en Kaggle, lo que implica GPUs de la plataforma, pero no se detalla el hardware de inferencia.
- Encaje en consumer GPU: previsiblemente sí por tamaño del backbone (322M), aunque no se han publicado cifras verificadas.
- Opciones de despliegue: el autor proporciona un script Python (`predict.py`) sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Korcen-Laya-Custom-Rule | Cross-encoder (ModernBERT) | 322M | No disponible | Apache 2.0 | Regla personalizada + mensaje, coreano |
| Tanat05/Korcen-Laya (modelo principal) | Clasificador de toxicidad | No disponible | No disponible | No disponible | Categorías fijas estándar, coreano |
| convaiinnovations/laya-multilingual | Backbone ModernBERT encoders | 322M | No disponible | No disponible | Modelo base multilingüe |
| Clasificadores de toxicidad genéricos (p. ej. basados en BERT) | Text classification | Variable | Variable | Variable | Categorías fijas, sin regla condicional |

La diferencia principal frente a clasificadores genéricos es que Korcen-Laya-Custom-Rule incorpora la regla en la entrada, lo que permite condiciones arbitrarias por comunidad en lugar de etiquetas fijas. No se dispone de datos comparativos de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Entrenado exclusivamente en coreano: no se garantiza su funcionamiento en otros idiomas.
- No se han publicado todavía las métricas de los tracks A, B y C; el rendimiento real y la generalización zero-shot están sin verificar.
- El dataset de entrenamiento es privado y no se detalla su composición, tamaño ni sesgos, lo que dificulta auditar el comportamiento.
- Al depender de registros reales de moderación de Discord, puede heredar sesgos de las decisiones de moderadores humanos.
- Riesgo de alucinación conceptual: al ser un clasificador binario no genera texto, pero puede producir falsos positivos o falsos negativos ante reglas ambiguas; el umbral debe calibrarse por caso de uso.
- La longitud de contexto del backbone no se documenta en la información disponible, por lo que mensajes y reglas largos podrían truncarse.
- La licencia Apache 2.0 permite uso comercial, pero el backbone base `convaiinnovations/laya-multilingual` tiene su propia licencia que conviene revisar por separado antes de producción.
- El reentrenamiento semanal automático implica que los pesos pueden cambiar con el tiempo, lo que afecta a la reproducibilidad de las evaluaciones si no se fija una versión.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: ecosistema de validación todavía muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Tanat05/Korcen-Laya-Custom-Rule
- Modelo principal: https://huggingface.co/Tanat05/Korcen-Laya
- Backbone: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio GitHub: https://github.com/Tanat05/Korcen-Laya
- Directorio `custom_rule`: https://github.com/Tanat05/Korcen-Laya/tree/main/custom_rule
- Licencia: https://github.com/Tanat05/Korcen-Laya/blob/main/LICENSE
- Notebook de Kaggle: https://www.kaggle.com/code/tanat05/korcen-laya-custom-rule

# ymoslem/cre-router-estimators-cv

## Resumen

`ymoslem/cre-router-estimators-cv` es un repositorio de estimadores de calidad (quality estimators) que forman la etapa 2 del sistema *Cluster, Route, Escalate* (CRE-Router), desarrollado por Yasmin Moslem y colaboradores. Cada estimador es un clasificador ModernBERT-base que recibe una pregunta, la respuesta de un modelo concreto y la longitud de esa respuesta en tokens, y devuelve la probabilidad de que la respuesta sea correcta. El router escala la consulta al modelo fuerte salvo que esa probabilidad supere 0,5.

El repositorio agrupa 16 checkpoints independientes, uno por combinación de benchmark (AIME, TeleMath, TeleQnA) y modelo evaluado (VibeThinker-1.5B, Gemma4-26B, Gemma4-E2B, Gemma4-E4B, Qwen3-4B-Instruct), con y sin razonamiento activado. Es relevante porque permite construir cascadas de inferencia que reduzcan latencia y coste en hardware autoalojado, decidiendo de forma adaptativa cuándo basta un modelo pequeño y cuándo hace falta escalar a uno grande.

La arquitectura base es ModernBERT-base, con contextos de entrada de hasta 4.096 tokens para AIME y TeleMath y de 512 tokens para TeleQnA. El repositorio ocupa 9,6 GB e incluye, por cada carpeta, el checkpoint, su tokenizador, `cv.json` con la configuración de validación cruzada y `oof.jsonl` con las puntuaciones out-of-fold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (encoder transformer) para clasificación de secuencias |
| Parametros totales | No disponible en la información proporcionada (modelo base: ModernBERT-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (AIME y TeleMath); 512 tokens (TeleQnA) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints por subcarpeta con tokenizador incluido) |

## Arquitectura y entrenamiento

Cada estimador es un `AutoModelForSequenceClassification` basado en `answerdotai/ModernBERT-base`. La entrada se construye con `format_qe_input` del módulo `cre_router.qe` y combina la pregunta, la respuesta del modelo y la longitud de la respuesta en tokens. La salida es una probabilidad de corrección que el router compara con un umbral de 0,5.

El entrenamiento se realizó por separado para cada combinación de benchmark y modelo evaluado, sobre las respuestas graduadas de ese modelo a las preguntas de entrenamiento del benchmark correspondiente. Se usó validación cruzada de 5 folds agrupada por pregunta (semilla 42) para elegir el número de épocas entre 1 y 10, y después se reentrenó con todas las respuestas de entrenamiento. Hiperparámetros: learning rate 2e-5, batch size 64, hasta 10 épocas, con `--grad-accum 4` para mantener el batch en una GPU de 48 GB. El entrenamiento se sirvió en una o dos A100. Los valores por defecto corresponden a `cre qe-train` del paquete `cre-router` versión 0.7.0 o superior.

## Capacidades

- Estimación de calidad de respuestas: devuelve la probabilidad de que una respuesta generada por un modelo concreto sea correcta para una pregunta dada.
- Clasificación de texto con contexto largo: hasta 4.096 tokens en los estimadores de AIME y TeleMath, lo que permite incluir respuestas extensas con cadenas de razonamiento.
- Soporte de routing en cascadas: integrado en CRE-Router para decidir si se escala una consulta a un modelo mayor.
- Evaluación por lotes: el comando `cre qe-score` puntúa ficheros de generaciones (`*_generations.jsonl`) y produce `scores.jsonl`.
- Cobertura de múltiples modelos evaluados: VibeThinker-1.5B, Gemma4-26B, Gemma4-E2B, Gemma4-E4B y Qwen3-4B-Instruct, con variantes con y sin razonamiento.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento adaptativo en producción: dado un modelo pequeño y uno grande, el estimador puntúa la respuesta del pequeño y solo se escala al grande si la probabilidad de corrección no supera 0,5, reduciendo coste y latencia media.
- Cascadas de razonamiento en matemáticas: con los estimadores de AIME entrenados sobre VibeThinker-1.5B, se puede decidir cuándo una respuesta de un modelo de 1,5B es fiable y cuándo conviene invocar un modelo mayor.
- Evaluación de calidad en dominios técnicos: los estimadores de TeleMath y TeleQnA permiten filtrar respuestas de modelos en preguntas de telecomunicaciones antes de servirlas al usuario.
- Control de coste en hardware autoalojado: al puntuar respuestas localmente con un encoder pequeño, se evita lanzar el modelo grande en consultas que el modelo pequeño ya resuelve correctamente.
- Monitorización de deriva de modelos: puntuar periódicamente las respuestas de un modelo desplegado con el estimador correspondiente permite detectar caídas de calidad sin anotación humana.
- Selección de variante de inferencia: comparar estimadores con razonamiento activado y desactivado (por ejemplo `tm1x_e2b` frente a `tm1x_e2bthink`) ayuda a decidir si merece la pena activar el modo razonamiento para un modelo dado.
- Investigación en routing de LLM: los ficheros `oof.jsonl` y `cv.json` permiten reproducir y comparar estrategias de enrutamiento sobre las puntuaciones out-of-fold.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las puntuaciones de los estimadores sobre las respuestas de test están en el dataset `ymoslem/cre-decision-scores`, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de ModernBERT-base, el checkpoint completo cabe holgadamente en GPUs de consumo, aunque el tamaño exacto por subcarpeta no se detalla.
- GPU recomendadas: el entrenamiento se realizó en A100 (una o dos, con 48 GB de VRAM para el batch de 64 con acumulación de gradiente 4); para inferencia no se especifican GPU concretas.
- GPU de consumo: no disponible; por el tamaño del modelo base es previsible que quepa en RTX 4090 y gamas similares, pero no se confirma en la información.
- Opciones de despliegue: carga directa con `transformers` (`AutoModelForSequenceClassification` y `AutoTokenizer` con `subfolder`); puntuación por lotes con el comando `cre qe-score` del paquete `cre-router`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros estimadores de calidad ni con modelos de routing alternativos.

## Limitaciones y advertencias

- Cada estimador está especializado en un benchmark y un modelo concretos: `tm1x_e2b` puntúa respuestas de Gemma4-E2B en TeleMath y no debe usarse para otros modelos o dominios sin reentrenar.
- El umbral de decisión (0,5) es una elección del sistema CRE-Router; no se documenta su calibración por benchmark en la información disponible.
- Solo soporta inglés (`language: en`), lo que limita su uso en consultas en castellano u otros idiomas.
- La longitud máxima de entrada es de 512 tokens en TeleQnA, por lo que respuestas más largas se truncan y la puntuación puede degradarse.
- El repositorio ocupa 9,6 GB por incluir 16 checkpoints, tokenizadores y ficheros auxiliares; conviene descargar solo la subcarpeta necesaria.
- Licencia MIT: permite uso comercial, pero se recomienda citar el paper asociado.
- Riesgo de alucinación del estimador: al ser un clasificador de probabilidad, puede asignar alta confianza a respuestas incorrectas; no se documentan métricas de calibración en la información disponible.
- Algunos estimadores no se usaron en el paper (`tm2x_e2b`, `tm2x_e2bthink`, `tq1x_e2b`, `tq2x_q4bi`), por lo que su validación empírica es menor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ymoslem/cre-router-estimators-cv
- Dataset de datos de entrenamiento: https://huggingface.co/datasets/ymoslem/cre-router-estimator-data
- Dataset de puntuaciones de decisión: https://huggingface.co/datasets/ymoslem/cre-decision-scores
- Repositorio GitHub de CRE-Router: https://github.com/ymoslem/CRE-Router
- Paper (arXiv): https://arxiv.org/abs/2606.27457
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base

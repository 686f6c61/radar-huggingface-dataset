# optimumPride/out-roberta-financialTweetsV2-full-3e-05

## Resumen

out-roberta-financialTweetsV2-full-3e-05 es un modelo de clasificación de texto obtenido mediante fine-tuning de FacebookAI/roberta-base sobre un corpus de tuits financieros (el nombre del checkpoint sugiere el dataset FinancialTweetsV2, aunque la model card no lo confirma). Lo publica el usuario optimumPride en Hugging Face bajo licencia MIT. Su función es asignar una etiqueta categórica a textos cortos de temática financiera, una tarea típica de análisis de sentimiento o clasificación de eventos de mercado.

Arquitectura transformer encoder de tipo RoBERTa en su variante base, con 124.647.939 parámetros totales y pesos en formato safetensors. El entrenamiento se realizó durante 3 épocas con learning rate 3e-05, batch de 32 y precisión mixta nativa (AMP), alcanzando en el conjunto de evaluación un loss de 1,0139, un Macro F1 de 0,8233 y una accuracy de 0,8267.

El modelo es relevante como componente ligero y desplegable en CPU para pipelines de clasificación de noticias y opiniones financieras, aunque su documentación es mínima: no se especifican el dataset exacto, el número de clases, los idiomas ni los usos previstos. La fecha de creación del repositorio (2026-12-04) indica que es un artefacto reciente y sin tracción (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) |
| Parametros totales | 124.647.939 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (RoBERTa base admite hasta 512 tokens de posición) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16; convertible a int8 mediante cuantización dinámica de PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | FacebookAI/roberta-base |
| Tamaño del repositorio | 0,5 GB |
| Fecha de creación | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/roberta-base, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, preentrenado por Facebook AI sobre corpus web en inglés. Sobre esa base se añade una cabeza de clasificación de secuencias y se realiza un fine-tuning supervisado con los siguientes hiperparámetros: learning rate 3e-05, batch de entrenamiento 32, batch de evaluación 128, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 266 pasos de warmup, 3 épocas y precisión mixta nativa (AMP), semilla 0. El framework utilizado fue Transformers 5.20.2 sobre PyTorch 2.11.0+cu130.

La evolución del entrenamiento muestra un ajuste progresivo: el loss de validación bajó de 0,9792 en la época 1 a 0,9742 en la época 2, pero repuntó a 1,0139 en la época 3, mientras que el Macro F1 y la accuracy siguieron mejorando ligeramente (0,8044 → 0,8213 → 0,8233 y 0,8082 → 0,8253 → 0,8267). Este patrón sugiere un inicio de sobreajuste en la última época. No se documenta el dataset de entrenamiento, su composición, número de tokens ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador).

## Capacidades

- Clasificación de texto corto: asigna una etiqueta a cada entrada, orientada a textos financieros tipo tuit.
- Análisis de sentimiento o clasificación de eventos financieros (inferido del nombre del checkpoint; las clases concretas no están documentadas).
- Procesamiento de secuencias de hasta 512 tokens gracias a la arquitectura RoBERTa base.
- Inferencia rápida en CPU y GPU de gama baja por su tamaño reducido (124,6 M de parámetros).
- Compatibilidad con la librería transformers y con Text Embeddings Inference (etiqueta text-embeddings-inference en el repo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidades multilingües: no documentadas; el preentrenamiento de RoBERTa base es predominantemente en inglés.

## Casos de uso

- Análisis de sentimiento en redes sociales financieras: clasificar tuits sobre acciones o criptomonedas en categorías (positivo, negativo, neutral) para alimentar indicadores de opinión de mercado; el modelo está ajustado específicamente sobre este dominio.
- Monitorización de reputación de empresas: procesar menciones en redes sociales y etiquetar su tono para alertar a equipos de comunicación ante picos negativos.
- Filtrado y enrutado de noticias financieras: clasificar titulares o fragmentos cortos por temática o relevancia antes de pasarlos a un pipeline de análisis más costoso.
- Señales auxiliares para trading algorítmico: incorporar la etiqueta predicha como feature categórica en modelos de predicción de volatilidad o volumen.
- Moderación y clasificación de contenido en foros de inversión: detectar mensajes con carga negativa o potencialmente tóxicos en comunidades financieras.
- Etiquetado asistido para anotación humana: preetiquetar grandes volúmenes de tuits financieros y reducir el coste de anotación manual, con revisión posterior por analistas.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB y ejecutarse en CPU, puede integrarse en servicios serverless o contenedores pequeños con latencias de milisegundos por petición.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no especificado):

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 (final) |
|---|---|---|---|
| Validation loss | 0,9792 | 0,9742 | 1,0139 |
| Macro F1 | 0,8044 | 0,8213 | 0,8233 |
| Accuracy | 0,8082 | 0,8253 | 0,8267 |

No se han publicado resultados comparativos con otros modelos (MMLU, GLUE, Financial PhraseBank u otros) en la información disponible. El model-index del repositorio está vacío.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32; unos 0,25 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona sin problema en GTX 1650, RTX 3060, RTX 4090, A100 o H100 (el hardware no es limitante).
- Cabe holgadamente en GPU de consumo e incluso en CPU: es viable ejecutarlo en portátiles y en instancias pequeñas de cloud.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (etiqueta presente en el repo), TorchServe, ONNX Runtime o cuantización dinámica de PyTorch para CPU.
- Latencia y throughput: no disponible en la información proporcionada; por el tamaño del modelo se espera del orden de milisegundos por lote en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| out-roberta-financialTweetsV2-full-3e-05 | 124,6 M | 512 tokens (RoBERTa base) | Clasificación de texto financiero | MIT | Hugging Face, 0 descargas |
| FacebookAI/roberta-base | 124,6 M | 512 tokens | Modelo base (no clasificador específico) | MIT | Hugging Face, ampliamente usado |
| ProsusAI/finbert | ~110 M | 512 tokens | Análisis de sentimiento financiero | Apache 2.0 | Hugging Face, muy extendido |
| yiyanghkust/finbert-tone | ~110 M | 512 tokens | Tono financiero (3 clases) | Apache 2.0 | Hugging Face, muy extendido |

La comparación con finbert y finbert-tone es la más directa por dominio y tamaño, pero no hay datos de rendimiento de este checkpoint frente a ellos en la información disponible; los valores de Macro F1 y accuracy (0,8233 y 0,8267) corresponden a un conjunto de evaluación no descrito y no son directamente comparables con los publicados por esos modelos.

## Limitaciones y advertencias

- Documentación mínima: no se especifican el dataset de entrenamiento, el número ni el significado de las clases, los idiomas ni los usos previstos; esto impide validar su comportamiento fuera del dominio asumido.
- Riesgo de sobreajuste: el loss de validación repunta en la época 3 mientras las métricas siguen subiendo ligeramente, lo que sugiere que la época 2 podría generalizar mejor.
- Sesgos desconocidos: al no documentarse la composición del corpus, no es posible evaluar sesgos de género, geográficos o de mercado presentes en los tuits de entrenamiento.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de etiquetas erróneas en textos ambiguos, irónicos o fuera de dominio.
- Limitación de idioma: el preentrenamiento de RoBERTa base es mayoritariamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Restricciones de licencia: MIT permite uso comercial y modificación con atribución; no obstante, el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no declaradas.
- Sin tracción ni validación externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni evaluaciones independientes.
- Fecha de creación futura (2026-12-04) respecto a la fecha habitual de consulta: conviene verificar la integridad y procedencia del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/optimumPride/out-roberta-financialTweetsV2-full-3e-05
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Paper de RoBERTa (Liu et al., 2019): https://arxiv.org/abs/1907.11692
- Documentación de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference

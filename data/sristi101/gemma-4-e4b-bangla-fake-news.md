# sristi101/gemma-4-e4b-bangla-fake-news

## Resumen

Gemma 4 E4B Bangla Fake News es un adaptador LoRA de clasificación binaria de noticias falsas en bengalí, desarrollado por el usuario sristi101 sobre el modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una versión cuantizada en 4 bits del Gemma 4 E4B instruct de Google. El adaptador transforma un modelo generativo de propósito general en un clasificador especializado que distingue entre noticias reales y falsas en bengalí, una tarea de moderación de contenido relevante para medios digitales, plataformas sociales y verificadores de hechos en el ecosistema lingüístico bengalí.

El modelo resuelve un problema concreto: la detección automática de desinformación en un idioma con recursos limitados y con una producción masiva de contenido noticioso en línea. Frente a clasificadores específicos entrenados desde cero, aprovecha el conocimiento multilingüe del Gemma 4 subyacente y lo adapta mediante QLoRA con un conjunto de 4.000 artículos etiquetados, logrando una precisión del 97,88% en el split de test según la model card.

La relevancia actual radica en la combinación de un modelo base reciente (Gemma 4, familia de Google) con una técnica de ajuste eficiente en parámetros (LoRA de rango 16) que requiere solo 5,41 GB de VRAM en pico durante el entrenamiento y una latencia de inferencia de 282 ms por muestra. Es un ejemplo de adaptación de bajo coste de un LLM generativo a una tarea discriminativa concreta, publicada bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B) + adaptador LoRA sobre capas de atención y MLP |
| Parámetros totales | No disponible (el adaptador LoRA tiene rango 16; el modelo base no reporta cifra en la información) |
| Parámetros activos | No disponible |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | Base en 4-bit (bnb-4bit); adaptador en safetensors |
| Idiomas soportados | Bengalí (`bn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Tarea | Clasificación binaria de texto (Real News / Fake News) |
| Framework de ajuste | Unsloth + TRL (SFTTrainer) |
| Tamaño del repo | 0,2 GB |
| Descargas | 4 |
| Fecha de creación | 2026-12-03 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Gemma 4 E4B, un transformer decoder-only de la familia Gemma de Google, en su variante instruct (`-it`) y cuantizada en 4 bits mediante bitsandbytes por el equipo de Unsloth. Sobre esa base se aplica QLoRA con rango `r=16`, `alpha=16`, `lora_dropout=0` y módulos objetivo que cubren las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de la MLP (`gate_proj`, `up_proj`, `down_proj`). La longitud máxima de secuencia se fija en 512 tokens, lo que condiciona tanto el entrenamiento como la inferencia.

El entrenamiento se realizó con el `SFTTrainer` de TRL sobre el dataset `saidurahrarsristi/bangla-fake-news-final`, un conjunto fusionado de 4.000 filas (2.880 de entrenamiento, 320 de validación y 800 de test) compilado a partir de BanglaFakeNews2025 (2.000 noticias reales y 2.000 falsas en bengalí, licencia CC BY 4.0). Se usaron 2 épocas, learning rate de 2e-4 con schedule coseno y 5% de warmup, optimizador `adamw_8bit`. El tiempo total de entrenamiento fue de 75,27 minutos con un pico de 5,41 GB de VRAM. No se reporta uso de RLHF ni DPO; el ajuste es supervisado sobre pares prompt-respuesta generados a partir de las etiquetas del dataset.

## Capacidades

- Clasificación binaria de noticias en bengalí: distingue entre "Real News" y "Fake News" a partir del texto del artículo.
- Salida restringida: el prompt de sistema fuerza una respuesta de solo una de las dos etiquetas, lo que simplifica el post-procesado.
- Aprovechamiento del conocimiento del modelo base Gemma 4 E4B instruct, incluyendo su comprensión del bengalí y de contextos noticiosos.
- Inferencia determinista recomendada (`do_sample=False`) para clasificación estable.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma nativa en esta configuración: el adaptador está orientado a una única tarea discriminativa.
- No se reportan capacidades de visión, audio ni modo de pensamiento (thinking) en la información disponible.
- Capacidad multilingüe limitada al bengalí para esta tarea; el modelo base es multilingüe, pero el adaptador se entrenó solo con datos en `bn`.

## Casos de uso

- Moderación de contenido en medios digitales bengalíes: el clasificador puede prefiltrar artículos entrantes y marcar los sospechosos de ser falsos antes de la revisión humana, con una latencia de 282 ms por muestra que permite procesar lotes grandes en tiempo casi real.
- Verificación de hechos asistida: integrado en un pipeline de fact-checking, el modelo prioriza qué artículos requieren revisión manual, reduciendo el volumen de trabajo de los verificadores.
- Monitorización de redes sociales: clasificación de publicaciones y enlaces compartidos en bengalí para detectar campañas de desinformación, usando la ventana de 512 tokens para titulares y resúmenes.
- Investigación académica en PLN bengalí: el adaptador sirve como línea base reproducible para estudios de detección de noticias falsas, con licencia Apache 2.0 y dataset de origen documentado.
- Alertas tempranas para agencias de noticias: un sistema que consume feeds RSS en bengalí y clasifica cada artículo antes de su publicación o redistribución.
- Filtrado en agregadores de noticias: etiquetado automático de contenido para usuarios finales, con revisión humana obligatoria en los casos marcados como falsos.
- Evaluación comparativa de técnicas QLoRA: por su configuración documentada (r=16, 2 épocas, 512 tokens), es un caso de referencia para experimentos de ajuste eficiente en idiomas de bajos recursos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test de 800 muestras:

| Métrica | Valor |
|---|---|
| Accuracy | 0,9788 (97,88%) |
| Macro Precision | 0,9790 |
| Macro Recall | 0,9788 |
| Macro F1 | 0,9787 |
| Tiempo de entrenamiento | 75,27 min |
| VRAM pico en entrenamiento | 5,41 GB |
| Latencia de inferencia | 282,31 ms/muestra |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base se carga en 4 bits; con el adaptador y una secuencia de 512 tokens, se puede operar en GPUs consumer de 8 GB o superiores, aunque la cifra exacta de VRAM en inferencia no se reporta.
- VRAM pico en entrenamiento: 5,41 GB, lo que confirma que el ajuste QLoRA cabe en GPUs consumer de gama media-alta.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, al menos en las de 8-12 GB con cuantización 4-bit.
- Opciones de despliegue: Unsloth (`FastModel`), PEFT, y previsiblemente vLLM o TGI cargando el adaptador sobre el base; llama.cpp/Ollama requerirían conversión del adaptador a GGUF, no documentada.
- Latencia y throughput: 282,31 ms por muestra en la configuración reportada; el throughput agregado dependerá del batch size y del hardware.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos de detección de noticias falsas en bengalí en la información proporcionada. Como referencia cualitativa:

| Modelo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 E4B Bangla Fake News (este) | Gemma 4 E4B + LoRA | 512 tokens | Apache 2.0 | Hugging Face |
| Clasificadores BERT bengalíes (p. ej. BanglaBERT) | BERT | 512 tokens | Variable | Hugging Face |
| Modelos multilingües zero-shot (p. ej. XLM-R) | XLM-R | 512 tokens | Variable | Hugging Face |

No se han publicado resultados comparativos directos en la información disponible.

## Limitaciones y advertencias

- Entrenado sobre solo 4.000 artículos (2021-2025); el rendimiento puede degradarse en temas fuera de dominio, sátira o artículos más largos que la ventana de 512 tokens.
- El propio autor advierte que las predicciones no deben usarse como única base para moderación automática sin revisión humana.
- Sesgos potenciales derivados de la composición del dataset de origen (BanglaFakeNews2025), no analizados en la model card.
- Riesgo de alucinación: aunque la tarea es de clasificación cerrada, el modelo base es generativo y podría producir respuestas fuera del formato esperado si el prompt no se aplica correctamente.
- Limitación idiomática: solo bengalí; no se garantiza rendimiento en otras lenguas.
- La licencia Apache 2.0 se hereda del modelo base Gemma 4; conviene verificar los términos de uso de Gemma de Google para despliegues comerciales.
- No se documentan evaluaciones de robustez frente a adversarial examples ni de calibración de probabilidades.
- El repositorio tiene solo 4 descargas y 0 likes, lo que indica escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sristi101/gemma-4-e4b-bangla-fake-news
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Dataset en Kaggle: https://www.kaggle.com/datasets/saidurahrarsristi/bangla-fake-news-final
- Dataset BanglaFakeNews2025 (Mendeley Data): https://data.mendeley.com/datasets/c6hf7g5f3t/3
- DOI del dataset: 10.17632/c6hf7g5f3t.3
- Unsloth: https://github.com/unslothai/unsloth
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

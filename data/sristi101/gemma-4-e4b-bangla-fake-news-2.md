# Sristi101/gemma-4-e4b-bangla-fake-news

## Resumen

Gemma 4 E4B Bangla Fake News es un adaptador LoRA de clasificación de texto entrenado sobre el modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una versión cuantizada a 4 bits del Gemma 4 E4B instruct de Google. Lo desarrolla el usuario Sristi101 y resuelve una tarea concreta: la detección binaria de noticias falsas en bengalí (etiquetas "Real News" frente a "Fake News"). No se trata de un modelo completo, sino de un adaptador PEFT que debe cargarse junto al modelo base para funcionar.

El interés del artefacto es doble. Por un lado, aborda un idioma de bajos recursos como el bengalí, para el que existen pocos clasificadores especializados de verificación de hechos. Por otro, demuestra un flujo de trabajo reproducible con Unsloth y TRL sobre un conjunto de datos pequeño (4.000 artículos), con un coste de entrenamiento de 75 minutos y un pico de 5,41 GB de VRAM, lo que lo sitúa al alcance de una GPU de consumo.

El adaptador se publica bajo licencia Apache 2.0, igual que el modelo base, y ocupa 0,2 GB en el repositorio. La model card reporta una precisión del 97,88 % en la partición de test de 800 muestras, aunque esa cifra procede del propio autor y no de una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 4 E4B |
| Parametros totales | no disponible (adaptador LoRA con r=16; el base es Gemma 4 E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | base en 4 bits (bnb-4bit); adaptador en safetensors |
| Idiomas soportados | bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un Gemma 4 E4B instruct cuantizado a 4 bits, un transformer decoder-only de la familia Gemma. El ajuste fino emplea QLoRA con rango 16 y alpha 16, sin dropout, sobre los módulos de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Se entrenó durante 2 épocas con `adamw_8bit`, tasa de aprendizaje 2e-4 con schedule coseno y 5 % de warmup, longitud máxima de 512 tokens y el `SFTTrainer` de TRL gestionado desde Unsloth.

Los datos provienen del conjunto `saidurahrarsristi/bangla-fake-news-final`, una fusión de 4.000 filas (2.880 de entrenamiento, 320 de validación y 800 de test) compilada a partir de BanglaFakeNews2025 (2.000 noticias reales y 2.000 falsas en bengalí, CC BY 4.0). No se documenta ningún proceso de RLHF o DPO adicional; es un ajuste supervisado de clasificación. La innovación técnica destacable es el uso de Unsloth para reducir el coste de entrenamiento a 75,27 minutos con 5,41 GB de VRAM pico.

## Capacidades

- Clasificación binaria de texto en bengalí: distingue "Real News" de "Fake News".
- Respuesta restringida a una de las dos etiquetas mediante prompt de sistema, con `max_new_tokens=6` y decodificación greedy.
- Hereda del modelo base Gemma 4 E4B instruct la capacidad general de seguir instrucciones y conversar, aunque el adaptador está especializado en la tarea de clasificación.
- Soporte de chat template del tokenizador base para formatear los mensajes de sistema y usuario.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la model card.
- Capacidad multilingüe limitada en la práctica: el adaptador se entrenó solo con datos en bengalí.

## Casos de uso

- Moderación de contenidos en medios bengalíes: el adaptador clasifica titulares y cuerpos de noticia como reales o falsos, integrándose como filtro previo a la revisión humana en una redacción digital.
- Verificación de hechos asistida: se usa como señal de triaje para priorizar qué artículos debe revisar un periodista, dado su bajo coste de inferencia (282 ms por muestra).
- Investigación académica sobre desinformación en lenguas de bajos recursos: sirve como línea base reproducible para comparar con otros clasificadores en bengalí.
- Monitorización de redes sociales: procesamiento por lotes de publicaciones en bengalí para detectar patrones de noticias falsas antes de que se viralicen.
- Enriquecimiento de datasets: etiquetado automático de grandes volúmenes de texto bengalí para construir corpus de entrenamiento posteriores, con revisión humana de las muestras dudosas.
- Despliegue en hardware modesto: al requerir solo 5,41 GB de VRAM en entrenamiento y un adaptador de 0,2 GB, puede ejecutarse en una GPU de consumo para prototipos y demos locales.
- Filtrado en agregadores de noticias: clasificación en tiempo real de fuentes bengalíes para marcar contenido sospechoso antes de mostrarlo al lector.

## Benchmarks y rendimiento

Resultados reportados por el autor en la partición de test de 800 muestras:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9788 (97,88 %) |
| Macro precision | 0,9790 |
| Macro recall | 0,9788 |
| Macro F1 | 0,9787 |
| Tiempo de entrenamiento | 75,27 min |
| VRAM pico en entrenamiento | 5,41 GB |
| Latencia de inferencia | 282,31 ms/muestra |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB con el base en 4 bits y el adaptador cargado; el adaptador por sí solo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; una RTX 3060, RTX 4060 o RTX 4090 son suficientes. Para entrenamiento, el autor reporta 5,41 GB de pico, por lo que una GPU de consumo de gama media basta.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más.
- Opciones de despliegue: Unsloth con `FastModel.from_pretrained` y `load_in_4bit=True` (flujo documentado); también es posible cargar el adaptador con PEFT sobre el base cuantizado en frameworks compatibles, aunque no se detallan en la model card.
- Latencia y throughput: 282,31 ms por muestra en la configuración del autor; el throughput agregado no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B Bangla Fake News (este) | Adaptador LoRA sobre Gemma 4 E4B | 512 tokens | Clasificación binaria bn | Apache 2.0 | Hugging Face |
| Clasificadores BanglaFakeNews2025 de referencia | no disponible | no disponible | Clasificación binaria bn | CC BY 4.0 (dataset) | Mendeley Data |
| Gemma 4 E4B instruct (base) | no disponible | no disponible | Generación general | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El conjunto de entrenamiento es pequeño (4.000 artículos de 2021-2025), por lo que el rendimiento puede degradarse en temas fuera de dominio, sátira o artículos de más de 512 tokens.
- El autor advierte explícitamente que las predicciones no deben usarse como única base para moderación automatizada sin revisión humana.
- Riesgo de alucinación inherente al modelo base generativo: aunque la tarea es de clasificación, el modelo podría producir respuestas fuera de las dos etiquetas si el prompt no se restringe.
- Sesgos potenciales derivados de la composición del dataset (fuentes, temas y periodos concretos), no analizados en la model card.
- Limitación idiomática: solo se entrenó en bengalí; no se garantiza comportamiento en otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la compatibilidad con los términos del modelo base Gemma 4 y con la licencia CC BY 4.0 del dataset (que exige atribución).
- El adaptador requiere el modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` para funcionar; no es autónomo.
- Las métricas reportadas proceden del propio autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Sristi101/gemma-4-e4b-bangla-fake-news
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Dataset en Kaggle: https://www.kaggle.com/datasets/saidurahrarsristi/bangla-fake-news-final
- Dataset BanglaFakeNews2025 (Mendeley): https://data.mendeley.com/datasets/c6hf7g5f3t/3
- DOI del dataset: 10.17632/c6hf7g5f3t.3
- Unsloth: https://github.com/unslothai/unsloth
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

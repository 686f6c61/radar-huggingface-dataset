# Zhaoming213/ChatBox6-unrestricted

## Resumen

ChatBox6-unrestricted es la sexta generación de la serie ChatBox del autor Zhaoming213, un modelo de generación de texto en chino con un enfoque declarado de "sin censura" (uncensored), pensado para conversación general y contenido que otros modelos suelen rechazar. Se obtiene mediante un ajuste supervisado (SFT) sobre el modelo base ChatBox6-base-finall, entrenado desde cero con un dataset de conversación humana pura (PureHumen) y un corpus de preentrenamiento en chino (ChinesePT).

El modelo tiene 93,4 millones de parámetros, una arquitectura transformer con hidden_size de 768 y 12 capas, y una longitud máxima de secuencia de 700 tokens. El autor lo presenta como una alternativa ligera a los modelos GPT-2 clásicos, con una composición de datos más equilibrada y un entrenamiento más completo, aunque con limitaciones claras de escala y contexto.

Es relevante para desarrolladores que buscan un modelo pequeño, de licencia Apache 2.0, entrenado en chino y sin mecanismos de rechazo, para experimentación, investigación sobre comportamiento conversacional o despliegue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (estilo GPT-2, según la model card) |
| Parametros totales | 93,4 M (93.410.304 pesos según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 700 tokens (max_seq_len) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo decoder-only, con hidden_size de 768, 12 capas y una ventana máxima de 700 tokens. El autor indica que se entrenó desde cero, alejándose de la aproximación de fine-tuning sobre GPT-2 de generaciones anteriores, con el objetivo de equilibrar tamaño de modelo y volumen de datos para lograr una convergencia más completa.

El preentrenamiento se realizó durante más de 78 horas en 2 GPU T4 de 16 GB, con decenas de miles de pasos. El corpus de preentrenamiento (ChinesePT) incluye baikeqa2018 (1,32 GB, corte 2018), ChineseWebText (2,54 GB, corte 2023), wikizh2019 (1,23 GB, corte 2019) y CommunityDialogue (3,14 GB, corte 2019). El SFT se realizó durante más de 12 horas sobre el dataset PureHumen, descrito como 100 % conversación humana. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en chino.
- Respuestas sin mecanismos de rechazo ni tono moralizante, según el autor.
- Generación de contenido sobre temas adultos y políticos (característica declarada del modelo).
- Conversación multi-turno dentro de la ventana de 700 tokens.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al chino según los metadatos.

## Casos de uso

- Experimentación en investigación sobre modelos sin censura: el modelo permite estudiar cómo se comporta un transformer pequeño entrenado con datos conversacionales filtrados para eliminar rechazos, útil para analizar sesgos y mecanismos de negativa.
- Chatbot de conversación casual en chino: con 93,4 M de parámetros y contexto de 700 tokens, puede gestionar diálogos breves de carácter coloquial en entornos con recursos mínimos.
- Despliegue en hardware de consumo: al ocupar aproximadamente 0,2 GB en safetensors, cabe en cualquier GPU consumer e incluso en CPU, lo que facilita prototipos locales.
- Generación de datos sintéticos de conversación: puede usarse para producir diálogos en chino que sirvan como material de entrenamiento o evaluación para otros modelos.
- Evaluación de riesgos y seguridad: útil como caso de estudio para medir tasas de rechazo, toxicidad y alucinación en modelos pequeños sin alineamiento.
- Pruebas de pipelines de inferencia: por su tamaño reducido, sirve para validar integraciones con TGI, llama.cpp u otros servidores antes de escalar a modelos mayores.
- Educación y demostraciones: permite mostrar en un aula o taller cómo funciona un transformer entrenado desde cero sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona cualitativamente que el modelo logra "un buen rendimiento" y que la composición de datos es efectiva, pero no incluye tablas con MMLU, HumanEval, GSM8K ni métricas comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (93,4 M de parámetros equivalen a unos 374 MB en fp32 y unos 187 MB en fp16). El repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó con 2 x T4 de 16 GB, pero la inferencia es viable en GPUs mucho menores.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o incluso en CPU.
- Opciones de despliegue: la model card indica descargar los archivos y ejecutar Run.py, lo que sugiere un script propio; los tags incluyen text-generation-inference, por lo que es compatible con TGI. No se documenta compatibilidad con llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ChatBox6-unrestricted | 93,4 M | 700 | Chino | Apache 2.0 | Sin censura, entrenado desde cero |
| GPT-2 medium | 355 M | 1024 | Inglés | MIT | Referencia citada por el autor; mayor tamaño y contexto |
| ChatBox5 | No disponible | No disponible | Chino | No disponible | Generación anterior de la misma serie |
| ChatBox6-base-finall | No disponible | No disponible | Chino | No disponible | Modelo base sobre el que se aplica el SFT |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Tamaño muy reducido (93,4 M) y contexto de solo 700 tokens: el modelo tiene capacidad limitada para razonamiento complejo, conocimiento factual y conversaciones largas.
- Riesgo alto de alucinación: los ejemplos de la model card muestran respuestas factualmente incorrectas (por ejemplo, atribuciones erróneas sobre figuras históricas y sobre la sede de Apple).
- Sesgos y contenido problemático: el modelo está diseñado explícitamente para no rechazar contenido adulto o político, lo que implica riesgos de generar material inapropiado, ofensivo o desinformativo.
- Idioma: solo chino; no hay soporte documentado para otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede infringir normativas según el contexto de uso; se recomienda revisión legal.
- Entrenamiento con datos de corte antiguo (2018-2023) y recursos limitados (2 x T4), lo que puede afectar la actualidad y calidad de las respuestas.
- La model card advierte de que se usan "palabras clave personalizadas" y requiere descargar todos los archivos y ejecutar Run.py, lo que puede complicar la integración estándar.
- El autor indica que esta podría ser la última generación de la serie, por lo que el mantenimiento futuro no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zhaoming213/ChatBox6-unrestricted
- Modelo base: https://huggingface.co/Zhaoming213/ChatBox6-base-finall
- Dataset de preentrenamiento: https://huggingface.co/datasets/Zhaoming213/ChinesePT
- Dataset de SFT: https://huggingface.co/datasets/Zhaoming213/PureHumen
- Primera generación: https://huggingface.co/Zhaoming213/ChatBox-unrestricted
- Segunda generación: https://huggingface.co/Zhaoming213/ChatBox2-unrestricted
- Tercera generación: https://huggingface.co/Zhaoming213/ChatBox3-unrestricted
- Tercera generación (versión completa): https://huggingface.co/Zhaoming213/ChatBox3.1-unrestricted
- Cuarta generación: https://huggingface.co/Zhaoming213/ChatBox4-unrestricted
- Quinta generación: https://huggingface.co/Zhaoming213/ChatBox5

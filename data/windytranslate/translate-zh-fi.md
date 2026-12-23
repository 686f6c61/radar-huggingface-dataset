# WindyTranslate/translate-zh-fi

## Resumen

`WindyTranslate/translate-zh-fi` es un modelo de traducción automática neuronal para el par de idiomas chino a finés, publicado por Windstorm Labs dentro de su catálogo abierto de modelos. Se trata de un fine-tune completo del modelo `Helsinki-NLP/opus-mt-zh-fi` de la familia Opus-MT (arquitectura Marian), entrenado sobre datos del corpus paralelo OPUS-100. El modelo tiene 77,48 millones de parámetros y se distribuye en formato safetensors para su uso directo con la librería `transformers`.

El modelo resuelve una tarea muy concreta: la traducción unidireccional de texto en chino a finés. Es relevante porque el par chino-finés está poco cubierto en la mayoría de sistemas de traducción comerciales, y este modelo ofrece una alternativa ligera (0,3 GB de repositorio) y con licencia Apache 2.0 que puede desplegarse en hardware modesto. No obstante, la propia model card reporta una calidad limitada en la evaluación de cribado (chrF++ de 29,33 sobre FLORES-200 dev), por lo que debe considerarse un modelo experimental o de nicho más que una solución de producción de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian), encoder-decoder |
| Parametros totales | 77.484.009 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; la model card menciona builds alternativos en CTranslate2 INT8 que no se incluyen |
| Idiomas soportados | Chino (zh) y finés (fi); traducción unidireccional zh a fi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build de transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal. Hereda la estructura y los pesos de `Helsinki-NLP/opus-mt-zh-fi`, un modelo de la colección Opus-MT entrenado originalmente sobre corpus paralelos de OPUS. Windstorm Labs aplicó un fine-tune completo (`deep-finetune`) sobre datos del corpus OPUS-100, modificando 253 de los 254 tensores del modelo, con un delta absoluto máximo de peso de 1,513e-02.

La verificación de cambios se realizó tensor a tensor contra el original el 26 de julio de 2026, en lugar de comparar hashes de fichero, ya que los contenedores safetensors y PyTorch `.bin` producen hashes distintos aunque los tensores sean idénticos. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino como RLHF o DPO, más allá de la mención al corpus OPUS-100.

## Capacidades

- Traducción automática unidireccional de chino a finés.
- Generación de texto seq2seq mediante la pipeline `translation` de `transformers`.
- Carga directa con `AutoTokenizer` y `AutoModelForSeq2SeqLM` de la librería `transformers`.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada exclusivamente al par zh-fi.

## Casos de uso

- Traducción de documentación técnica china a finés: el modelo puede procesar lotes de frases mediante `generate` con padding, adecuado para documentación interna de proyectos open source que necesiten una primera versión en finés antes de revisión humana.
- Localización de contenidos web de bajo volumen: para sitios con tráfico moderado, el modelo de 77 millones de parámetros puede ejecutarse en CPU o GPU de gama baja, ofreciendo una alternativa sin coste de API para traducciones no críticas.
- Preprocesamiento en pipelines de datos multilingües: útil para generar corpus paralelos zh-fi sintéticos o para normalizar textos en finés a partir de fuentes chinas en tareas de investigación.
- Traducción de reseñas y comentarios de usuario: al ser un modelo ligero, puede integrarse en sistemas de análisis de opiniones que necesiten entender contenido chino y presentarlo en finés.
- Prototipado de sistemas de atención al cliente en finés para usuarios chinos: aunque la calidad es limitada, sirve para validar flujos de conversación antes de invertir en un modelo de mayor calidad.
- Investigación en traducción automática de bajos recursos: el par zh-fi es poco común, y este modelo con licencia Apache 2.0 y pesos verificados frente al original es útil como punto de partida para experimentos de fine-tune o evaluación comparativa.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (chino a finés) | 29,33 | 5,66 | Limited |

La model card indica que la medición se realizó el 4 de agosto de 2026 y que se trata de una puntuación de cribado, no de un resultado de publicación. Las bandas definidas por el autor son: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15 (chrF++). Con 29,33, el modelo se sitúa en el límite inferior de la banda "Limited".

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 310 MB para los pesos (77,48 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en GPU.
- VRAM estimada en fp16: aproximadamente 155 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU para volúmenes moderados.
- Cabe holgadamente en GPU consumer de gama baja e incluso en Raspberry Pi o entornos sin GPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (nativo), y la model card menciona builds alternativos en CTranslate2 INT8 que no se incluyen en el repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (FLORES-200 dev zh-fi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zh-fi | 77,48 M | No disponible | 29,33 (48 frases) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zh-fi | No disponible en la información | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos Opus-MT zh-fi | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa directa. El modelo base `Helsinki-NLP/opus-mt-zh-fi` es el antecesor directo y la referencia natural, pero no se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de OPUS-100 y Opus-MT, es previsible que herede los sesgos de esos corpus, pero no se documentan.
- Riesgo de alucinación: propio de los modelos seq2seq de traducción; con chrF++ de 29,33 en cribado, la fidelidad de las traducciones es limitada y requiere revisión humana.
- Limitación de idioma: el modelo solo traduce de chino a finés; no soporta la dirección inversa ni otros pares.
- Limitación de contexto: no se especifica la longitud máxima de secuencia; los modelos Marian suelen tener límites de 512 tokens, pero este dato no está confirmado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; la model card incluye el aviso de atribución a Helsinki-NLP/opus-mt-zh-fi.
- La evaluación es una puntuación de cribado de 48 frases, no un resultado de publicación; la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tune aplicado, según advierte el propio autor.
- Los builds en CTranslate2 INT8 mencionados no están incluidos en el repositorio, por lo que no se puede desplegar directamente con esa optimización sin generarlos.
- El modelo tiene 21 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy baja y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-zh-fi
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-fi
- Catálogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-zh-fi
- Aplicación web Windy Traveler: https://windytraveler.com

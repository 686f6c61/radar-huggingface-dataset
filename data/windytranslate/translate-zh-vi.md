# WindyTranslate/translate-zh-vi

## Resumen

`translate-zh-vi` es un modelo de traducción automática neuronal para el par de idiomas chino a vietnamita, publicado por WindyTranslate (Windstorm Labs) dentro de su catálogo abierto de modelos. Se trata de un derivado de `Helsinki-NLP/opus-mt-zh-vi`, un modelo Marian de tipo seq2seq, y conserva la misma arquitectura y tamaño de parámetros (aproximadamente 77,5 millones), con una licencia Apache 2.0.

El modelo no ha sido reentrenado: los pesos se han modificado mediante una transformación numérica documentada denominada `epsilon-noise-fog`, aplicada a 72 de los 254 tensores, con un delta absoluto máximo de 5,243e-07. Es decir, se trata de una variante de procedencia verificada tensor a tensor respecto al original, pensada para su distribución dentro del catálogo de Windstorm Labs.

Su relevancia es limitada pero concreta: cubre una dirección de traducción poco frecuente (zh→vi) con un modelo ligero, desplegable en hardware modesto y con licencia permisiva para uso comercial. El rendimiento medido en una evaluación de cribado sobre FLORES-200 dev (48 frases) es de 28,07 chrF++ y 9,83 BLEU, lo que la propia model card clasifica como banda "Limited".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian), encoder-decoder |
| Parametros totales | 77.484.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; la model card menciona que existen builds en CTranslate2 INT8 fuera de este repo |
| Idiomas soportados | chino (zh) como origen y vietnamita (vi) como destino; una sola direccion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un Marian seq2seq estándar, la arquitectura de traducción automática de Helsinki-NLP, con encoder y decoder transformer y aproximadamente 77,5 millones de parámetros. El repositorio contiene un único build en formato safetensors cargable directamente con `AutoModelForSeq2SeqLM` y `AutoTokenizer` de la librería transformers.

No se ha realizado ningún entrenamiento nuevo en este repositorio. Según la model card, los pesos provienen de `Helsinki-NLP/opus-mt-zh-vi` y han sido modificados mediante el método `epsilon-noise-fog`, que altera 72 de los 254 tensores con un delta absoluto máximo de 5,243e-07. La verificación se hizo tensor a tensor contra el original el 26 de julio de 2026, ya que comparar hashes de fichero entre safetensors y `.bin` de PyTorch no resulta concluyente. No se dispone de información sobre los datos de entrenamiento originales del modelo base (número de tokens, composición del corpus ni si hubo ajuste con RLHF o DPO).

## Capacidades

- Traducción automática de texto de chino a vietnamita, en una única dirección.
- Generación de texto condicionada a la secuencia de entrada mediante decodificación autoregresiva estándar de Marian.
- Compatible con el pipeline `translation` de transformers y con endpoints compatibles (`endpoints_compatible` en los tags del Hub).
- Soporte de procesamiento por lotes (`padding=True` en el tokenizador) para traducir varias frases en una pasada.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües más allá del par zh→vi.

## Casos de uso

- Traducción de documentación técnica y manuales de producto del chino al vietnamita: el modelo permite procesar lotes de frases con el pipeline de transformers y es adecuado para textos cortos y de dominio general, aunque la calidad medida (28,07 chrF++) exige revisión humana en documentos críticos.
- Localización de interfaces y cadenas de software: al ser un modelo de 77,5 millones de parámetros y 0,3 GB de repositorio, puede desplegarse en un servicio interno que traduzca cadenas de recursos de forma masiva y económica.
- Traducción de reseñas y comentarios de usuarios para análisis de opinión: la dirección zh→vi encaja en flujos de moderación o monitorización de mercados vietnamitas donde la fuente original está en chino.
- Pretraducción asistida en herramientas de gestión de traducción: el modelo genera una primera versión que el traductor humano post-edita, reduciendo el tiempo de partida en pares zh→vi poco cubiertos por herramientas comerciales.
- Prototipado de asistentes de atención al cliente bilingües: integrado detrás de una API, permite traducir consultas o respuestas en un flujo zh↔vi combinando este modelo con el inverso si existe.
- Investigación en procedencia y reproducibilidad de modelos: el repositorio documenta una transformación numérica verificable tensor a tensor, lo que lo convierte en un caso de estudio para auditoría de derivados de modelos abiertos.
- Evaluación comparativa de modelos Marian: sirve como referencia ligera para medir el impacto de perturbaciones mínimas de pesos (delta máximo 5,243e-07) en la calidad de traducción.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (zh → vi) | 28,07 | 9,83 | Limited |

La medición se realizó el 4 de agosto de 2026 y la propia model card la describe como una puntuación de cribado, no como un resultado publicable. Las bandas definidas por el autor son: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30 y Not recommended <15 (chrF++). No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 310 MB solo para pesos (77,5 millones de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en cualquier GPU con 1 GB o más.
- En cuantización INT8 (build CTranslate2 mencionado pero no incluido en el repositorio) el peso se reduciría a unos 80 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; no requiere A100, H100 ni RTX 4090. Una GTX 1650, RTX 3050 o incluso CPU con AVX2 son suficientes.
- Cabe en GPU consumer y también en CPU: el tamaño del repositorio es de 0,3 GB.
- Opciones de despliegue: transformers con `AutoModelForSeq2SeqLM` (forma documentada en la model card), pipeline `translation` de transformers, y CTranslate2 si se genera el build INT8 fuera del repositorio. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento zh→vi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zh-vi | 77,5 M | no disponible | 28,07 chrF++ / 9,83 BLEU (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zh-vi (modelo base) | 77,5 M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros modelos Marian de Helsinki-NLP para pares asiáticos | rango 70-80 M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base declarado, ya que no se dispone de resultados de benchmarks de alternativas en la información proporcionada. Cualquier comparación de calidad frente al original exigiría evaluar ambos con el mismo conjunto y protocolo.

## Limitaciones y advertencias

- Una sola dirección de traducción: zh → vi. No cubre vi → zh ni otros pares.
- La evaluación es una puntuación de cribado sobre 48 frases (FLORES-200 dev), no un resultado publicable; la banda asignada por el propio autor es "Limited".
- Los pesos están modificados respecto al original mediante `epsilon-noise-fog`; la verificación de procedencia no implica mejora de calidad, y la model card advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste aplicado.
- Riesgo de alucinación y de traducciones inexactas en textos largos, técnicos o con terminología especializada, dado el rendimiento medido.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto o idioma más allá de la dirección única.
- Licencia Apache 2.0: permite uso comercial con atribución; la model card incluye el aviso de atribución exigido a Helsinki-NLP.
- En producción conviene envolver el modelo con controles de calidad y revisión humana, especialmente en dominios sensibles (legal, médico, financiero).
- El repositorio solo incluye el build safetensors; los builds CTranslate2 INT8 mencionados no están incluidos y habría que generarlos aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zh-vi
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-vi
- Catálogo y puntuaciones del autor: https://windytranslate.com/models/translate-zh-vi
- Aplicación web del autor: https://windytraveler.com

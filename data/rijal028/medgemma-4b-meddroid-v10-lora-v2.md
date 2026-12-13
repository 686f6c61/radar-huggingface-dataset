# rijal028/medgemma-4b-meddroid-v10-lora-v2

## Resumen

El modelo `rijal028/medgemma-4b-meddroid-v10-lora-v2` es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario rijal028, construido sobre el modelo base `google/medgemma-4b-it` de Google. Se trata, por tanto, de un ajuste fino ligero del modelo multimodal médico MedGemma de 4.000 millones de parámetros en su variante instruction-tuned, orientado a tareas de generación de texto en el dominio sanitario. El repositorio contiene únicamente los pesos del adaptador en formato safetensors (0,2 GB), no el modelo completo, por lo que para su uso es imprescindible descargar y cargar primero el modelo base y aplicar después el adaptador mediante la librería PEFT.

La relevancia de esta publicación es limitada desde el punto de vista técnico: la model card es una plantilla estándar sin rellenar, en la que todos los campos (autoría, datos de entrenamiento, hiperparámetros, evaluación, licencia, idiomas) aparecen como "More Information Needed". No se documenta el dataset utilizado, el procedimiento de ajuste, ni métricas de evaluación. El número de descargas y likes es cero en el momento de la consulta, lo que sugiere que se trata de un experimento personal o de un artefacto de investigación no validado externamente.

A pesar de la escasez de información, el modelo hereda las capacidades del MedGemma base (razonamiento clínico, respuesta a preguntas médicas, interpretación de imágenes radiológicas y dermatológicas), y el adaptador presumiblemente busca especializarlo en un subdominio concreto que el autor no especifica. Cualquier uso en producción requeriría una evaluación independiente exhaustiva antes de considerar su despliegue en entornos clínicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: google/medgemma-4b-it) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base, no documentada aqui) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (precision original del entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.21.2, transformers |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-generation |
| Modelo base | google/medgemma-4b-it |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, una técnica de ajuste fino eficiente en parámetros que congela los pesos del modelo base e introduce matrices de baja dimensión en determinadas capas (típicamente las proyecciones de atención y MLP). El repositorio solo contiene estas matrices adaptadoras, de ahí su reducido tamaño (0,2 GB frente a los aproximadamente 8 GB en bf16 que ocuparía el modelo base completo de 4.000 millones de parámetros). La arquitectura subyacente es la de MedGemma 4B IT, un transformer decoder-only multimodal desarrollado por Google a partir de la familia Gemma 3, con capacidad de procesar texto e imágenes médicas.

No se dispone de información sobre el dataset de ajuste, el número de tokens utilizados, la composición de los datos, la presencia de RLHF/DPO, ni los hiperparámetros del entrenamiento (rango LoRA, alpha, tasa de aprendizaje, épocas). La model card no documenta ninguno de estos extremos y no incluye código de ejemplo para la carga del adaptador. La única referencia técnica explícita es la versión de PEFT empleada (0.21.2) y la etiqueta del modelo base. El sufijo "meddroid-v10-lora-v2" sugiere una décima iteración de un proyecto denominado "meddroid" y una segunda versión del adaptador, pero no hay documentación pública que lo confirme.

## Capacidades

- Generación de texto conversacional en el dominio médico, heredada del modelo base MedGemma 4B IT.
- Razonamiento clínico y respuesta a preguntas médicas (el base está entrenado para ello; el adaptador puede reforzar o especializar este comportamiento, sin datos que lo confirmen).
- Procesamiento de imágenes médicas en el modelo base (radiología, dermatología, oftalmología); el adaptador, al ser de texto según el pipeline declarado, no añade capacidades de visión propias, pero puede modificar el comportamiento textual ante descripciones de imágenes.
- Soporte de tool calling y function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el modelo base MedGemma está orientado principalmente al inglés.
- Modo thinking explícito: no documentado.
- Capacidades de audio: no disponibles.

## Casos de uso

- Experimentación en investigación médica: el adaptador puede cargarse sobre MedGemma 4B IT para probar si el ajuste mejora tareas específicas de razonamiento clínico, siempre que el investigador valide los resultados con un conjunto de evaluación propio, dado que el autor no publica métricas.
- Prototipado de asistentes clínicos de bajo coste: al requerir solo 0,2 GB adicionales sobre el modelo base, permite iterar rápidamente en entornos de desarrollo con una única GPU consumer (por ejemplo, RTX 4090) para generar borradores de respuestas a preguntas médicas.
- Educación médica y simulación de casos: generación de explicaciones o resúmenes de casos clínicos ficticios para formación, con revisión humana obligatoria.
- Clasificación y resumen de notas clínicas: si el ajuste se orientó a este dominio (no confirmado), podría emplearse para condensar historiales o extraer entidades, aunque sin evaluación publicada el riesgo de error es alto.
- Investigación sobre ajuste fino eficiente: el adaptador sirve como ejemplo práctico de cómo especializar MedGemma con LoRA y puede reutilizarse como punto de partida para nuevos experimentos.
- Comparación de adaptadores en el ecosistema PEFT: útil para estudiar cómo distintos LoRA sobre el mismo base alteran el comportamiento, siempre en un contexto de laboratorio y no de producción clínica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador añade un consumo mínimo (menos de 1 GB). El modelo base MedGemma 4B IT requiere aproximadamente 8-9 GB en bf16/fp16 para inferencia, y alrededor de 3-4 GB si se cuantiza a 4 bits (aunque cuantizar el base y aplicar un adaptador LoRA en precisión original puede degradar la calidad y requiere técnicas como QLoRA en inferencia).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 permite cargar el base en bf16 con margen; una RTX 4060 Ti de 16 GB o una RTX 4080 también son suficientes en bf16. Para despliegues multiusuario se recomienda A100 40 GB o H100.
- Cabe en GPU consumer: sí, en tarjetas con al menos 12-16 GB de VRAM para el base en bf16, o 8 GB con cuantización 4-bit.
- Opciones de despliegue: transformers + peft (carga del adaptador), vLLM (soporta adaptadores LoRA en algunos modelos, verificar compatibilidad con MedGemma), TGI y llama.cpp (este último requeriría fusionar el adaptador en el base y convertir a GGUF).
- Latencia y throughput: no disponibles; dependen del hardware y del backend, y no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rijal028/medgemma-4b-meddroid-v10-lora-v2 | 4B (base) + LoRA | No disponible | No disponible | Hugging Face (0 descargas) | Adaptador sin documentar ni evaluar |
| google/medgemma-4b-it | 4B | No disponible en esta ficha | Gemma Terms of Use (uso comercial permitido con restricciones) | Hugging Face, Vertex AI | Modelo base oficial, con model card completa y evaluación publicada por Google |
| google/medgemma-27b-text-it | 27B | No disponible en esta ficha | Gemma Terms of Use | Hugging Face | Variante mayor solo texto, mayor calidad pero más coste de inferencia |
| Modelos médicos abiertos tipo BioMistral o Meditron | 7B-70B | Variable | Apache 2.0 / otros | Hugging Face | Alternativas abiertas con documentación y evaluación más completas |

La comparativa directa es difícil porque el adaptador no publica métricas ni licencia. Frente al MedGemma base, la única ventaja demostrable es el posible ajuste a un subdominio, no verificado; frente a otros modelos médicos abiertos, carece de la documentación y evaluación que estos sí ofrecen.

## Limitaciones y advertencias

- Model card vacía: no se documentan datos de entrenamiento, hiperparámetros, evaluación ni uso previsto, lo que impide valorar su calidad o sesgos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, hereda las restricciones de la licencia Gemma del modelo base, que exige cumplir sus términos de uso.
- Riesgo elevado de alucinación: al ser un modelo médico sin evaluación publicada, puede generar información clínica incorrecta con apariencia de verosimilitud.
- Sin validación externa: cero descargas y cero likes, sin evidencia de uso o revisión por la comunidad.
- Idiomas no documentados: probablemente limitado al inglés por herencia del base, lo que lo hace inadecuado para castellano sin evaluación adicional.
- Contexto no documentado: se desconoce si el adaptador modifica la ventana de contexto del base.
- No apto para uso clínico directo: cualquier aplicación en diagnóstico, tratamiento o triaje requiere validación regulatoria y supervisión médica; este artefacto no cumple esos requisitos.
- Posible sobreajuste al dataset privado del autor: el sufijo "v10" sugiere múltiples iteraciones sobre datos no públicos, con riesgo de sesgos no detectables.
- Requiere el modelo base: no es autónomo; la carga incorrecta del adaptador o una versión incompatible de PEFT puede producir errores silenciosos.

## Enlaces

- Hugging Face: https://huggingface.co/rijal028/medgemma-4b-meddroid-v10-lora-v2
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de MedGemma (Google): no disponible en la informacion proporcionada.

# xiain/medgemma2-e4b-slake-qlora

## Resumen

MedGemma 2 E4B x SLAKE QLoRA es un adaptador LoRA (QLoRA, cuantización 4-bit NF4) publicado por el usuario xiain sobre el modelo base google/medgemma-2-E4B-it de Google. Su propósito es el问答 visual médico bilingüe (inglés/chino) sobre el conjunto SLAKE, un benchmark de VQA médica con imágenes y preguntas de tipo abierto, cerrado (sí/no), posición, anormalidad, cantidad, órgano, modalidad y conocimiento (KG).

El adaptador se entrenó en dos fases sobre GPUs Kaggle T4: una primera época con 9.835 ejemplos y una segunda época con 13.513 ejemplos que incluye 3.678 copias aumentadas con flip horizontal de los tipos de pregunta débiles (con intercambio de izquierda/derecha o 左/右 en pregunta y respuesta). El resultado reportado es del 85,34 % de precisión canónica sobre el conjunto de test completo de SLAKE (n = 2.094), frente al 81,52 % de la versión anterior.

Es relevante ahora porque demuestra que un ajuste LoRA de bajo coste (r=16, alpha=32, presupuesto de 280 soft tokens de imagen, entrenamiento en T4) puede llevar a un modelo médico multimodal de 4B parámetros a un rendimiento competitivo en VQA médica bilingüe, aunque el propio autor lo declara como artefacto de investigación/educación no validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (MedGemma 2 E4B); QLoRA 4-bit NF4, LoRA r=16, alpha=32 |
| Parametros totales | No disponible (adaptador LoRA sobre base E4B; tamano de repo 0,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (QLoRA); presupuesto de 280 soft tokens de imagen |
| Idiomas soportados | Ingles y chino (bilingue EN/ZH segun la model card) |
| Licencia | other (sujeta a los terminos Health AI Developer Foundations del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 y alpha 32 aplicado mediante QLoRA en 4-bit NF4 sobre google/medgemma-2-E4B-it, un modelo multimodal médico de 4B parámetros de Google. El entrenamiento se realizó en dos etapas sobre el dataset SLAKE (CC BY 4.0, Liu et al., ISBI 2021): la etapa 1 cubre 1 época sobre 9.835 ejemplos con learning rate 2e-4 y scheduler coseno; la etapa 2 continúa desde el adaptador de la etapa 1 durante una segunda época con lr 5e-5 coseno, LoRA dropout 0 y 13.513 ejemplos, que incluyen 3.678 copias aumentadas con flip horizontal de los tipos de pregunta débiles (todas las de Position y Abnormality, la mitad de KG), intercambiando Left/Right y 左/右 en pregunta y respuesta para alinear con la imagen volteada. La etapa 2 realizó 423 pasos de optimizador con pérdida de 0,170 a 0,138. Todo el entrenamiento se hizo en GPUs Kaggle T4.

La innovación destacable es el esquema de aumento de datos consciente del intercambio izquierda/derecha para corregir confusiones de lateralidad y presencia de anormalidad, que son los fallos principales identificados en la versión anterior. La inferencia se realiza con el modelo base cargado en 4-bit NF4, el adaptador y max_soft_tokens=280, coherente con el entrenamiento, con decodificación greedy.

## Capacidades

- Generación de respuestas a preguntas visuales médicas (VQA) sobre imágenes clínicas.
- Preguntas de tipo abierto y cerrado (sí/no) en inglés y chino.
- Clasificación de posición/lateralidad, presencia de anormalidad, cantidad, órgano, modalidad de imagen y conocimiento médico (KG).
- Capacidad multimodal imagen-texto heredada de MedGemma 2 E4B (no se detallan otras modalidades en la información disponible).
- No hay información sobre tool calling, function calling, agentes o razonamiento multi-paso en la documentación disponible.
- No se describe un modo de razonamiento (thinking mode) ni etiquetas think en la model card.

## Casos de uso

- Evaluación de sistemas de VQA médica en investigación: el adaptador permite reproducir el benchmark SLAKE con el protocolo reportado (n=2.094, greedy, exact match y canon) para comparar arquitecturas o técnicas de ajuste.
- Asistencia a la anotación de datasets médicos: el modelo puede predecir respuestas tentativas a preguntas sobre imágenes para que un revisor humano las valide, acelerando el etiquetado.
- Docencia y formación de profesionales sanitarios: uso en entornos educativos para ilustrar cómo un modelo multimodal responde a preguntas estructuradas sobre imágenes clínicas, siempre con supervisión.
- Investigación en técnicas de aumento de datos: el esquema de flip horizontal con intercambio izquierda/derecha sirve como referencia para estudiar cómo mitigar sesgos de lateralidad en modelos médicos.
- Benchmarking de adaptadores LoRA de bajo coste: permite medir el impacto de un ajuste entrenado en T4 sobre un modelo base de 4B frente a otras configuraciones (rango, épocas, aumento).
- Validación de pipelines de cuantización: el adaptador se ha evaluado en 4-bit NF4, por lo que es útil para estudiar el efecto de la cuantización en tareas de VQA médica.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test completo de SLAKE (n = 2.094), modelo base en 4-bit NF4 con adaptador, max_soft_tokens=280, decodificación greedy, cero predicciones vacías. Exact = coincidencia exacta normalizada; Canon = normaliza sinónimos de sí/no (Yes / 是 / 存在).

| Split | n | Exact | Canon |
|---|---:|---:|---:|
| Global | 2094 | 85,10 % | 85,34 % |
| Inglés | 1061 | no disponible | 85,67 % |
| Chino | 1033 | no disponible | 85,00 % |
| Abierto | 1258 | no disponible | 82,75 % |
| Cerrado (sí/no) | 836 | no disponible | 89,23 % |

Mejoras por tipo de pregunta tras la etapa 2 (exact match):

| Tipo | Etapa 1 | Versión actual |
|---|---:|---:|
| Position | 66,93 % | 75,73 % |
| Abnormality | 68,17 % | 74,60 % |
| KG | 72,28 % | 78,65 % |
| Quantity | 79,78 % | 85,39 % |
| Organ | 90,73 % | 91,72 % |
| Modality | 96,05 % | 97,37 % |

Versión anterior (superada): etapa 1, 1 época sin aumento, 81,52 % canon (81,23 % exact); inglés 82,00 %, chino 81,03 %, abierto 77,34 %, cerrado 87,80 %. La versión actual mejora +3,82 puntos en canon. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en GPUs Kaggle T4 (16 GB VRAM), lo que sugiere que el modelo base en 4-bit NF4 con adaptador cabe en ese entorno.
- GPU recomendadas: no se especifican; T4 es la referencia del entrenamiento. No hay datos para A100, H100 o RTX 4090.
- Cabe en consumer GPU: no confirmado; el uso de QLoRA 4-bit NF4 y el entrenamiento en T4 indican viabilidad en GPUs de 16 GB, pero no se detalla.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SLAKE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiain/medgemma2-e4b-slake-qlora | Adaptador LoRA sobre E4B | no disponible | 85,34 % canon (n=2094) | other (terminos Health AI Developer Foundations) | Hugging Face, 0 descargas |
| google/medgemma-2-E4B-it | 4B | no disponible | no disponible | other (Health AI Developer Foundations) | Hugging Face |
| Versión anterior del adaptador (etapa 1) | Adaptador LoRA sobre E4B | no disponible | 81,52 % canon | other | Reemplazada |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación/educación: el autor declara explícitamente que NO está validado para uso clínico.
- La licencia "other" remite a los términos Health AI Developer Foundations del modelo base, que exigen aceptarlos y proporcionar un token de Hugging Face para cargar el modelo; restricciones comerciales concretas no disponibles.
- Sesgos potenciales: el ajuste se centra en SLAKE, por lo que puede degradarse en dominios clínicos distintos o en imágenes fuera de distribución.
- Riesgo de alucinación en respuestas abiertas (precisión del 82,75 % en preguntas abiertas) y en preguntas de posición/lateralidad (75,73 % exact), donde siguen produciéndose confusiones izquierda/derecha.
- Cobertura lingüística limitada a inglés y chino; no se garantiza rendimiento en otros idiomas.
- La evaluación usa decodificación greedy y un presupuesto fijo de 280 soft tokens; resultados pueden variar con otras configuraciones.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación independiente.
- Longitud de contexto no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/xiain/medgemma2-e4b-slake-qlora
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Dataset SLAKE: https://huggingface.co/datasets/BoKelvin/SLAKE
- Sitio del dataset SLAKE: https://www.med-vqa.com/slake
- Paper SLAKE (Liu et al., ISBI 2021): no disponible como enlace directo en la información proporcionada

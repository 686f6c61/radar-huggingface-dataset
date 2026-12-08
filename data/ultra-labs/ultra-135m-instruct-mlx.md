# ultra-labs/Ultra-135M-Instruct-MLX

## Resumen

Ultra-135M-Instruct-MLX es una cuantización de 4 bits en formato MLX del modelo SmolLM2-135M-Instruct, publicada por el colectivo ultra-labs. El modelo base, desarrollado por Hugging Face, es un transformer decoder-only de 134.515.008 parámetros (aproximadamente 135 millones) diseñado para ejecutarse en dispositivos con recursos muy limitados. Esta versión concreta está optimizada para inferencia local en Apple Silicon mediante la librería MLX, lo que permite ejecutarla en Macs con chip de la serie M e integrarla en LM Studio a través de su soporte MLX.

El propósito de esta ficha es documentar una variante de cuantización, no un modelo nuevo: el interés reside en el empaquetado (4 bits, MLX, safetensors) y en su orientación a edge AI. El repositorio ocupa apenas 0,1 GB, lo que lo hace adecuado para prototipado rápido, pruebas de pipelines y despliegues en entornos sin GPU dedicada. No se dispone de información sobre licencia, idiomas ni pipeline declarados en la model card.

La relevancia actual de este tipo de artefactos es práctica: permiten validar flujos de inferencia y agentes ligeros en hardware de consumo antes de escalar a modelos mayores, y sirven como referencia de cuantización para la familia SmolLM2. Al tratarse de una cuantización de un modelo ya publicado, sus capacidades heredan las del original, con la pérdida de precisión inherente a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base SmolLM2-135M-Instruct de Hugging Face: un transformer decoder-only de aproximadamente 135 millones de parámetros, pensado para inferencia en el borde. Esta publicación no entrena un modelo nuevo, sino que aplica una cuantización de 4 bits con el formato de MLX, conservando la estructura de capas y los pesos del original en precisión reducida. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos pertenecen a la model card del modelo base y no se reproducen aquí.

La innovación técnica de esta variante es el empaquetado: pesos en safetensors compatibles con mlx-lm, lo que habilita ejecución nativa en Apple Silicon sin conversión adicional. No se documentan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento extendido en la información proporcionada.

## Capacidades

- Generación de texto instructiva, heredada de SmolLM2-135M-Instruct.
- Razonamiento básico y respuesta a instrucciones en formato conversacional.
- Generación de código y matemáticas elementales, limitada por el tamaño del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Prototipado de pipelines de inferencia en Mac: permite validar integraciones con mlx-lm y LM Studio en un chip M antes de migrar a modelos mayores, gracias a su reducido tamaño (0,1 GB) y a la ejecución nativa en Apple Silicon.
- Asistentes locales de bajo consumo: puede gestionar tareas de respuesta corta y clasificación en aplicaciones de escritorio donde no hay GPU dedicada, aprovechando la cuantización de 4 bits para minimizar el uso de memoria unificada.
- Generación de texto en herramientas de desarrollo: util para autocompletar plantillas, resúmenes breves o respuestas de FAQ en entornos de CI o scripts locales, donde el coste de arranque del modelo es mínimo.
- Pruebas de cuantización y evaluación de degradación: sirve como referencia para medir la pérdida de calidad de 4 bits frente a los pesos originales de SmolLM2-135M-Instruct en tareas concretas.
- Educación y demostraciones: adecuado para talleres y tutoriales sobre MLX y edge AI, ya que el modelo cabe en cualquier Mac moderna y se descarga en segundos.
- Filtrado y etiquetado ligero en el borde: puede emplearse para clasificar o resumir texto en dispositivos con recursos limitados, siempre que la tarea no exija razonamiento complejo ni contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de una cuantización de 4 bits de un modelo de 135M, el peso ronda los 0,1 GB; la memoria unificada necesaria para inferencia es muy reducida (del orden de unos pocos cientos de MB incluyendo overhead del runtime).
- GPU recomendadas: Apple Silicon (serie M1, M2, M3, M4) mediante MLX; no se documenta soporte para GPU NVIDIA en esta variante.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip de la serie M; en el ecosistema NVIDIA requeriría conversión a otro formato, no incluida en este repositorio.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), LM Studio con soporte MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultra-135M-Instruct-MLX | 134.515.008 | no disponible | 4-bit MLX | no disponible | Hugging Face (mlx) |
| SmolLM2-135M-Instruct (base) | ~135M | no disponible | pesos completos | no disponible | Hugging Face |
| SmolLM2-360M-Instruct | ~360M | no disponible | varias | no disponible | Hugging Face |

La comparación se limita a la familia SmolLM2 por ser el origen directo de esta cuantización; no se dispone de datos de rendimiento para contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- Al ser una cuantización de 4 bits, puede presentar degradación de calidad frente a los pesos originales, especialmente en tareas de razonamiento o generación de código.
- Riesgo de alucinación inherente a un modelo de 135M: la capacidad de fundamentar respuestas es limitada y no debe usarse como fuente de verdad.
- Longitud de contexto e idiomas soportados no documentados en la información disponible; conviene verificar la model card del modelo base antes de usarlo en producción.
- Licencia no declarada en el repositorio: es imprescindible consultar la licencia de SmolLM2-135M-Instruct antes de cualquier uso comercial.
- Sin datos de benchmarks publicados para esta variante; el rendimiento debe medirse en el caso de uso concreto.
- Orientado a Apple Silicon: no es directamente utilizable en entornos CUDA sin conversión previa.
- Repositorio con 0 descargas y creado recientemente: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultra-labs/Ultra-135M-Instruct-MLX
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos (sports-ultra.com, Larousse, Wikipedia, Ultra Music Festival) no guardan relación con el artefacto.

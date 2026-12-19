# ProjectEuphoria/Euphoria-27B

## Resumen

Euphoria-27B es un modelo de lenguaje de 27.356.728.560 parámetros desarrollado por ProjectEuphoria, una iniciativa independiente y no comercial orientada a la escritura creativa. El modelo parte de la familia Qwen3.5 y se ha construido en dos fases: un preentrenamiento continuado sobre 70 millones de artículos del corpus Euphoria-Writing-Pretrain-Corpus-70M usando el optimizador Muon, y un ajuste posterior mediante aprendizaje por refuerzo guiado por rúbricas (rubric-guided RL) sobre 15.000 prompts únicos repartidos en 14 tareas de escritura. El énfasis declarado del proyecto es mejorar la calidad de la escritura creativa, incluida la generación de contenido NSFW.

El modelo se publica en formato safetensors con un tamaño de repositorio de 54,7 GB, coherente con pesos en precisión de 16 bits para 27.356 millones de parámetros. La model card no detalla la longitud de contexto, los idiomas soportados ni la licencia, y el proyecto se presenta explícitamente como no comercial y destinado a investigación, aprendizaje y discusión.

Su relevancia actual radica en que documenta una metodología poco habitual en modelos abiertos de escritura creativa: recompensas estructuradas por rúbricas con criterios ponderados (requisitos binarios de idioma, longitud y punto de vista, y calidad de escritura de 0 a 4 sobre coherencia narrativa, motivación de personajes y ritmo), en lugar de preferencias humanas genéricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (no se detalla si es densa o MoE) |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el proyecto se declara no comercial) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 54,7 GB |
| Modelo base | ProjectEuphoria/Euphoria-27B-Base |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es una transformer derivada de Qwen3.5, con 27.356 millones de parámetros totales según los metadatos del Hub. No se especifica en la información disponible si emplea atención completa, atención lineal, mezcla de expertos u otra variante, ni el número de capas, cabezas o dimensión oculta.

El entrenamiento consta de dos etapas documentadas. La primera es un preentrenamiento continuado sobre 70 millones de artículos de Euphoria-Writing-Pretrain-Corpus-70M con predicción del siguiente token, usando el optimizador Muon con calentamiento de tasa de aprendizaje seguido de decaimiento coseno. La segunda es un ajuste por refuerzo guiado por rúbricas sobre Euphoria-Writing-RL-15k, un conjunto de 15.000 prompts únicos en 14 tareas de escritura; cada prompt lleva asociadas entre 15 y 20 criterios ponderados que actúan como recompensa. Los criterios se dividen en requisitos binarios (idioma, longitud y punto de vista, con valores 0 o 1) y calidad de escritura (escala 0 a 4, cubriendo coherencia narrativa, motivación de personajes y ritmo). La model card incluye curvas de pérdida de preentrenamiento y de recompensa de RL (hasta el paso 306 en Euphoria-9B y el paso 64 en Euphoria-27B), pero no se han proporcionado los valores numéricos.

## Capacidades

- Generación de texto orientada a escritura creativa: narrativa, ficción y contenido NSFW, según declara el autor.
- Seguimiento de instrucciones estructuradas mediante rúbricas: el ajuste por RL entrena el cumplimiento de requisitos de idioma, longitud y punto de vista.
- Razonamiento aplicado a escritura: el proyecto menciona un conjunto de SFT de razonamiento para escritura creativa (Euphoria-Creative-Writing-Reasoning-SFT-300k).
- Conversación multi-turno: la etiqueta de pipeline incluye el rasgo "conversational".
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Generación de ficción y narrativa larga: el modelo está ajustado específicamente para coherencia narrativa, motivación de personajes y ritmo, por lo que es adecuado para redactar relatos, capítulos y borradores de novela con control de punto de vista y longitud.
- Escritura de contenido NSFW con control de requisitos: el ajuste por RL incluye criterios explícitos de idioma, longitud y punto de vista, lo que permite imponer restricciones formales en encargos de ficción para adultos.
- Asistente de escritura con rúbricas: dado que el entrenamiento optimiza criterios ponderados, el modelo puede usarse para generar variantes de un mismo texto y evaluarlas frente a una rúbrica definida por el usuario.
- Investigación sobre alineación y recompensas: el modelo y sus datasets asociados sirven para estudiar cómo las rúbricas ponderadas y el RL moldean el estilo y el contenido de los textos generados.
- Generación de diálogos de personajes: la combinación de conversación multi-turno y criterios de motivación de personajes lo hace útil para prototipar sistemas de personajes con consistencia narrativa.
- Creación de datasets sintéticos de escritura: puede emplearse para producir corpus etiquetados por calidad (0 a 4) que alimenten posteriores entrenamientos o evaluaciones.
- Evaluación comparativa de modelos de escritura creativa: como referencia abierta de 27B especializada en escritura, sirve de línea base frente a modelos generalistas en pruebas de coherencia y ritmo narrativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye gráficas de pérdida de preentrenamiento y de recompensa de RL, sin valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño de parámetros (27,36 B), los pesos en FP16/BF16 ocupan aproximadamente 54,7 GB, por lo que se requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) o repartir el modelo entre varias GPU.
- Cuantización: no se publican versiones cuantizadas. En caso de generarlas con herramientas externas, una cuantización de 8 bits reduciría los pesos a unos 27 GB y una de 4 bits a unos 14 GB, cifras estimadas a partir del número de parámetros y no confirmadas por el autor.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para precisión completa. No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantización agresiva.
- Opciones de despliegue: no se documentan en la información disponible. Al publicarse en safetensors con arquitectura Qwen3.5, sería compatible con servidores de inferencia que soporten dicha arquitectura, pero no hay confirmación del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphoria-27B | 27,36 B | no disponible | Escritura creativa, RL por rúbricas | no disponible (proyecto no comercial) | safetensors en Hugging Face |
| Euphoria-9B | no disponible | no disponible | Escritura creativa, misma metodología | no disponible (proyecto no comercial) | Hugging Face (mismo proyecto) |
| Qwen3.5 (base) | no disponible | no disponible | Modelo generalista | no disponible en la información | no disponible en la información |

La única comparación documentada por el autor es con Euphoria-9B, el modelo hermano de 9B entrenado con la misma metodología. No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado explícitamente para generar contenido NSFW; algunos prompts de entrenamiento contienen material explícito o sensible, lo que implica riesgos de seguridad en despliegues sin filtros.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; al estar especializado en ficción, su utilidad para tareas factuales no está verificada.
- Licencia no disponible: el proyecto se declara independiente y no comercial, y los modelos se comparten "solo para investigación, aprendizaje y discusión", por lo que el uso comercial no está autorizado de forma explícita.
- Longitud de contexto e idiomas soportados no documentados, lo que impide garantizar el comportamiento en contextos largos o en idiomas distintos del entrenado.
- No hay versiones cuantizadas oficiales, lo que dificulta el despliegue en hardware de consumo.
- El ajuste por RL se documenta hasta el paso 64 en el modelo de 27B, frente al paso 306 del modelo de 9B; la model card no explica si el entrenamiento del 27B se completó.
- No se publican benchmarks, por lo que las afirmaciones de calidad narrativa no son verificables de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ProjectEuphoria/Euphoria-27B
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-27B-Base
- Dataset de preentrenamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Dataset de SFT de razonamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Creative-Writing-Reasoning-SFT-300k

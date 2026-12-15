# Valen-Team/Valen-Decision-1.5-4B

## Resumen

Valen-Decision-1.5-4B es un modelo especializado en toma de decisiones estructuradas sobre entradas multimodales (texto e imagen) desarrollado por Valen-Team. Se construye como un fine-tuning de Qwen/Qwen3.5-4B y no está pensado para generar texto libre, sino para responder preguntas tipificadas (predicados, elecciones, puntuaciones y cajas delimitadoras) devolviendo probabilidades y coordenadas en una única pasada hacia delante.

El modelo incorpora dos innovaciones técnicas: atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding (bbox grounding head). Con 4.547.291.949 parámetros y licencia Apache 2.0, se posiciona como una alternativa ligera para clasificación de mensajes, verificación de imágenes y etiquetado de vídeo en pipelines de producción.

La familia Valen-Decision-1.5 se publica en cinco tamaños (0.8B, 2B, 4B, 9B y 27B) y tres formatos (pesos nativos para Transformers, ONNX y GGUF para el runtime Valen llama.cpp 0.2.0). El modelo base es Qwen3.5-4B, lo que le aporta capacidades multimodales heredadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B con block-bidirectional attention y bbox grounding head |
| Parametros totales | 4.547.291.949 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (backbone), FP32 (cabezas de decisión y grounding); versiones GGUF y ONNX publicadas aparte |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos nativos), ONNX, GGUF |
| Tamano del repo | 9.1 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

Valen-Decision-1.5-4B parte del backbone Qwen3.5-4B y añade dos componentes específicos: atención bidireccional por bloques y una cabeza de grounding para cajas delimitadoras. El modelo devuelve, en una sola pasada hacia delante, probabilidades para preguntas de tipo predicado, elección y puntuación, además de una caja para cada pregunta de tipo bbox. Los pesos nativos almacenan el backbone en BF16 y las cabezas de decisión y grounding en FP32.

Los datos de entrenamiento de Valen-Decision-1.5 no son públicos. El código de entrenamiento sí está disponible en el repositorio GitHub de Valen-Team, lo que permite reentrenar o ajustar el modelo con datos propios. No se detalla en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicado con salida probabilística.
- Verificación de imágenes frente a requisitos definidos, con probabilidades por pregunta.
- Identificación de acciones en vídeos.
- Grounding visual: devuelve cajas delimitadoras (bbox) para preguntas de localización.
- Salida estructurada tipada (predicate, choice, score, bbox) en una sola pasada.
- Soporte de dos formatos de API de decisión: SystemOne (Jev) y Decisions (OpenAI).
- Procesamiento multimodal imagen-texto a través del backbone Qwen3.5-4B.
- No es un modelo de generación de texto libre; su salida es estructurada por diseño.

## Casos de uso

- Enrutado de tickets de soporte: el modelo clasifica mensajes de cliente con preguntas de tipo choice o predicate y devuelve probabilidades que permiten aplicar umbrales de confianza antes de asignar el ticket a un equipo.
- Cribado de imágenes de producto: se definen requisitos (fondo blanco, producto centrado, ausencia de texto) como preguntas predicate y el modelo devuelve la probabilidad de cumplimiento de cada uno en una sola pasada.
- Etiquetado de vídeo: identificación de acciones concretas mediante preguntas predicate sobre fotogramas o clips, útil para indexación y búsqueda.
- Localización de objetos en imagen: las preguntas de tipo bbox devuelven coordenadas de caja, aprovechables en pipelines de inspección visual o recorte automático.
- Moderación de contenido multimodal: combinación de preguntas predicate sobre texto e imagen para detectar contenido no permitido con umbrales de probabilidad configurables.
- Puntuación de calidad: preguntas de tipo score permiten obtener una valoración numérica de imagen o texto, por ejemplo para ranking de anuncios o selección de miniaturas.
- Integración vía API sin GPU: el modelo se sirve en los IDs `valen-0.8b`, `valen-2b` y `valen-4b` en la API gratuita de Valen-Team, lo que permite prototipar sin descargar pesos.
- Ajuste fino con datos propios: el código de entrenamiento público permite adaptar el modelo a dominios específicos (por ejemplo, catálogos internos o taxonomías de tickets).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un "Decision Index" como métrica propia en la que los tamaños mayores obtienen puntuaciones superiores, pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB para los 4.547 millones de parámetros más overhead de activaciones y cabezas en FP32.
- El tamaño del repositorio es de 9.1 GB, coherente con pesos en BF16 más ficheros auxiliares.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) para inferencia local cómoda.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y previsiblemente en GPUs de 12 GB o más usando las versiones GGUF cuantizadas.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `attn_implementation="sdpa"`; ONNX Runtime mediante la versión ONNX publicada; runtime Valen llama.cpp 0.2.0 mediante la versión GGUF.
- Latencia y throughput estimados: no disponible.
- Requiere `torch`, `torchvision`, `transformers`, `pillow` y `av` para entrada de imagen y vídeo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-4B | 4.547M | no disponible | Decisiones estructuradas multimodales | Apache 2.0 | HF, ONNX, GGUF, API gratuita |
| Valen-Decision-1.5-2B | no disponible | no disponible | Igual, menor tamano | Apache 2.0 | HF, API gratuita |
| Valen-Decision-1.5-9B | no disponible | no disponible | Igual, mayor tamano | Apache 2.0 | HF |
| Qwen/Qwen3.5-4B (base) | 4B aprox. | no disponible | Generacion multimodal general | no disponible | HF |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo responde a preguntas tipificadas (predicate, choice, score, bbox). No es adecuado para tareas generativas.
- Los datos de entrenamiento no son públicos, lo que dificulta auditar sesgos y cobertura de dominios.
- No se especifican los idiomas soportados; conviene validar el rendimiento en castellano antes de usarlo en producción.
- La longitud de contexto no está documentada, lo que limita el diseño de entradas largas.
- Riesgo de alucinación en las probabilidades: al ser salidas calibradas por el modelo, es recomendable aplicar umbrales de confianza y validación humana en decisiones críticas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; auditar antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El modelo está orientado a decisiones y grounding; no se documentan capacidades de tool calling ni de agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Versión 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Versión 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Versión 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Versión 27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Versión ONNX: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-ONNX
- Versión GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-GGUF
- Demo web y API: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Repositorio GitHub: https://github.com/Valen-Team/Valen
- Cookbook: https://valen-team.github.io/cookbook/
- Documentación Transformers: https://valen-team.github.io/docs/valen/quickstart/
- Documentación API: https://valen-team.github.io/docs/valen/api/
- Referencia arXiv: arxiv:2612.19976

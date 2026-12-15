# oguzhanercan/Mavera-9B-VLM

## Resumen

Mavera-9B-VLM es un modelo de visión y lenguaje (VLM) de código abierto orientado al turco, desarrollado por el autor independiente oguzhanercan como una vista previa de investigación. Se construye sobre el modelo de texto `BILGEM-AI/Bilge-9B-base` de TÜBİTAK BİLGEM y el codificador visual `google/siglip2-base-patch16-256`, unidos mediante un proyector entrenado y un adaptador QLoRA. El proyecto no es una publicación oficial de Bilge ni está respaldado por TÜBİTAK.

El repositorio contiene únicamente los pesos específicos de Mavera (adaptador LoRA y proyector), mientras que el modelo base y el codificador visual se descargan de sus repositorios originales en revisiones fijadas. El modelo procesa imágenes de 256×256 que se comprimen a 64 tokens visuales insertados en el prefijo del prompt. Está diseñado para preguntas visuales breves y tareas de reconocimiento de objetos, con soporte para turco e inglés.

Es relevante ahora porque representa un esfuerzo temprano de adaptación multimodal en turco sobre un backbone abierto, pero el propio autor advierte que no está listo para producción general y que las descripciones abiertas suelen ser incorrectas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: backbone Bilge-9B-base + codificador SigLIP 2 Base + proyector lineal |
| Parámetros totales | No disponible (el backbone Bilge-9B-base no se incluye en el repo; el adaptador LoRA tiene 47.185.920 parámetros y el proyector 19.951.616) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit NF4 con doble cuantización y cómputo bf16 (usado en los resultados reportados) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License) |
| Formato de pesos | PEFT LoRA adapter (safetensors) y projector.safetensors, ambos en fp32 |

## Arquitectura y entrenamiento

El modelo sigue un diseño tipo LLaVA: un codificador visual SigLIP 2 Base congelado recibe imágenes de 256×256, y sus estados de parche de la última capa (16×16) se agrupan por promedio en una rejilla de 8×8, produciendo 64 tokens visuales. Un proyector aprendido añade embeddings de posición de fila y columna, aplica Linear(768→4096), GELU, Linear(4096→4096) y una LayerNorm con ganancia fija para que cada token visual tenga norma L2 de 1,830. Los 64 embeddings visuales se insertan directamente después de la cabecera de usuario ChatML, antes del texto de la pregunta, sin token de imagen especial. La decodificación es greedy con padding a la izquierda y position IDs explícitos.

El entrenamiento consistió únicamente en adaptación multimodal mediante predicción supervisada del siguiente token sobre tokens de respuesta, con datos de pares imagen-texto (leyendas en turco e inglés, VQA general y composicional, preguntas espaciales y de atributos, reconocimiento de objetos) y una pequeña proporción de replay solo de texto. El checkpoint recibió 1.439.808 tokens de respuesta supervisados en aproximadamente 9,8 horas de entrenamiento registrado en una única NVIDIA RTX 3090 (24 GB). El backbone se cargó en 4-bit NF4 con doble cuantización y cómputo bf16. El adaptador LoRA tiene r=16, α=32, se aplica a todas las proyecciones de atención y MLP en 36 capas.

## Capacidades

- Generación de texto y respuesta a preguntas visuales breves.
- Reconocimiento de objetos en imágenes (destaca en reconocimiento de objeto dominante en COCO según los resultados reportados).
- Preguntas de atributos y espaciales (pares espaciales naturales).
- Descripción de imágenes (leyendas), aunque el autor advierte que las descripciones abiertas suelen ser incorrectas.
- Soporte multilingüe limitado a turco e inglés.
- VQA en turco (subconjunto personalizado VQAv2-TR).
- No se menciona soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Investigación académica en adaptación multimodal en turco: el modelo sirve como punto de partida reproducible para estudiar cómo conectar un backbone de texto turco con un codificador visual mediante un proyector y QLoRA, con código de evaluación abierto.
- Preguntas visuales cerradas de respuesta corta: clasificación de objetos o atributos en imágenes donde se espera una respuesta breve (por ejemplo, "¿qué animal hay?"), aprovechando su rendimiento razonable en tareas de reconocimiento.
- Reconocimiento de objeto dominante: tareas de etiquetado automático de la categoría principal de una imagen, donde el modelo obtiene 65,20 % en COCO según los resultados reportados.
- Evaluación comparativa de VLM: uso como baseline en estudios que comparan modelos multilingües con backbone turco frente a modelos generalistas como Qwen3.5-9B.
- Prototipado de asistentes visuales en turco: integración en demos de investigación para validar flujos de imagen-texto antes de escalar a modelos en producción.
- Análisis de pares espaciales: preguntas sobre relaciones espaciales entre objetos (arriba/abajo, izquierda/derecha) en entornos controlados, con la advertencia de que la precisión es limitada (52,32 % en pares espaciales naturales).

## Benchmarks y rendimiento

Porcentajes. Baseline: Qwen3.5-9B con entrada 256×256 equivalente, NF4, thinking desactivado, greedy, 12 tokens nuevos.

| Evaluación | Alcance | Mavera-9B-VLM | Qwen3.5-9B |
|---|---:|---:|---:|
| CV-Bench, precisión oficial ponderada por fuente | 2.638 (completo) | 48,86 | 78,67† |
| POPE accuracy, filtrado por exposición | 8.388 de 9.000 | 79,26 | 86,50 |
| POPE F1, filtrado por exposición | 8.388 de 9.000 | 75,44 | 85,21 |
| VQAv2-TR exact match estricto, filtrado (subconjunto turco personalizado) | 2.196 | 62,16 | 80,92 |
| GQA exact match estricto (subconjunto balanced-val) | 1.500 | 36,53 | 65,00 |
| Pares espaciales naturales, ambos correctos | 388 pares | 52,32 | 57,22 |
| Reconocimiento de objeto dominante COCO‡ | 1.000 | 65,20 | 49,30 |
| Leyendas útiles y fiables, conjunto sellado | No disponible (texto truncado en la model card) | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 10 GB en una GPU CUDA; reserva máxima medida en una RTX 3090 de 7,0 GiB con cuantización 4-bit NF4.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB) es la referencia usada en entrenamiento y evaluación; cualquier GPU CUDA con 10 GB o más debería ser suficiente para inferencia en 4-bit.
- Cabe en GPU de consumo: sí, en GPUs con al menos 10 GB (por ejemplo, RTX 3080/3090, RTX 4070 Ti o superiores).
- Opciones de despliegue: el modelo no está registrado en las clases Auto de `transformers`, no necesita `trust_remote_code` y no tiene interfaz `pipeline`. Se usa mediante el paquete `mavera-vlm` del repositorio de GitHub (instalación con `pip install "mavera-vlm[demo] @ git+https://github.com/Oguzhanercan/Mavera-9B-VLM.git"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (CV-Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mavera-9B-VLM | Backbone 9B + adaptador LoRA (47,2M) + proyector (20,0M) | No disponible | 48,86 | bilge-community-1.0 | Hugging Face (repo de adaptador) |
| Qwen3.5-9B | 9B | No disponible | 78,67† | No disponible en la información | No disponible en la información |
| Bilge-9B-base | 9B | No disponible | No aplica (modelo solo texto) | bilge-community-1.0 | Hugging Face (gated) |

No se dispone de datos de otros VLM comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que es una vista previa de investigación y no un VLM de propósito general listo para producción.
- Las descripciones abiertas de imágenes suelen ser incorrectas; el modelo solo maneja razonablemente preguntas visuales breves en algunas tareas.
- Rendimiento muy inferior al baseline Qwen3.5-9B en CV-Bench (48,86 frente a 78,67), GQA (36,53 frente a 65,00) y VQAv2-TR (62,16 frente a 80,92).
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: alto en descripciones abiertas según el propio autor.
- Limitaciones de idioma: solo turco e inglés.
- Restricciones de licencia: licencia bilge-community-1.0; el backbone Bilge-9B-base está restringido (gated) en Hugging Face y requiere aceptar la licencia e iniciar sesión.
- El modelo no está registrado en las clases Auto de `transformers` ni tiene interfaz `pipeline`, lo que complica su integración estándar.
- El repositorio solo contiene el adaptador y el proyector; el backbone y el codificador visual deben descargarse por separado en revisiones fijadas.
- Proyecto independiente no respaldado por TÜBİTAK ni TÜBİTAK BİLGEM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oguzhanercan/Mavera-9B-VLM
- Repositorio GitHub: https://github.com/Oguzhanercan/Mavera-9B-VLM
- Artículo de investigación: https://oguzhanercan.github.io/
- Sitio del autor: https://oguzhanercan.github.io/
- Modelo base Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- LLaVA (Liu et al., 2023): https://arxiv.org/abs/2304.08485
- PORTAL (Gröger et al., 2026): https://arxiv.org/abs/2610.18598
- Li et al., 2025: https://arxiv.org/abs/2512.08374
- LoRA: https://arxiv.org/abs/2106.09685
- QLoRA: https://arxiv.org/abs/2305.14314

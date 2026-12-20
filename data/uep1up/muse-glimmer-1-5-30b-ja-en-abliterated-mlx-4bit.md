# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit es una cuantización en formato MLX (4 bits con precisión mixta) de un modelo de visión y lenguaje (VLM) bilingüe inglés-japonés derivado de `meta-models/Muse-Glimmer-1.5-30B`. Lo publica el usuario `uep1up` en Hugging Face y está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`. El modelo base es un transformer multimodal de aproximadamente 30.000 millones de parámetros (el tamaño exacto no está verificado en la información disponible) con capacidad de entrada imagen-texto y salida de texto.

La variante "Abliterated" elimina direcciones de rechazo (refusal) en el espacio de activaciones mediante una ablación direccional por capas, con el objetivo de reducir las negativas del modelo a peticiones potencialmente dañinas. El autor reporta una tasa de rechazo del 0,2 % (1 de 400) en cuatro cuadrantes de evaluación (chat y modo razonamiento, en inglés y japonés), frente al 100 % del modelo original, con una divergencia KL sobre entradas inocuas de 0,0563.

Es relevante ahora porque demuestra un flujo de trabajo de ablación direccional bilingüe (inglés y japonés) que preserva la fluidez del japonés y la torre de visión bit a bit, algo poco habitual en las publicaciones de modelos "uncensored". La cuantización `mixed_4_6` reduce el peso en disco a 19,64 GB y el pico de memoria unificada a 20,12 GB, lo que permite inferencia local en Macs de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión; detalles internos no disponibles |
| Parametros totales | No disponible (etiqueta de 30B sin verificar; el autor indica que no se infiera tamaño de pesos ni VRAM a partir de ella) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX `mixed_4_6`: base 4 bits con `group_size=64`; `embed_tokens`, `lm_head`, `v_proj` y `down_proj` en 6 bits; torre de visión en BF16 |
| Idiomas soportados | Inglés (`en`) y japonés (`ja`) |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` de Meta heredado del modelo base) |
| Formato de pesos | Safetensors en formato MLX (`mlx`), 19,64 GB en disco; repo de 21,1 GB |

## Arquitectura y entrenamiento

El modelo base es un VLM de tipo transformer con codificador de visión y decodificador de lenguaje, entrenado por Meta (`meta-models/Muse-Glimmer-1.5-30B`). La variante aquí descrita no es un reentrenamiento: es una modificación de pesos por ablación direccional aplicada en BF16 puro sobre el checkpoint original, seguida de cuantización MLX `mixed_4_6`. El autor extrae direcciones de rechazo en las 52 capas del decodificador para inglés y japonés por separado, en dos modos de esfuerzo de razonamiento (`low` y `xhigh`) y en el punto exacto de inicio del modo "think". Aplica una biproyección de rango 2 por capa, ortogonalizada frente a la media de activaciones inocuas, y proyecta el subespacio a través de la ganancia exacta de la RMSNorm centrada (`MuseGlimmerTextCenteredRMSNorm`, con ganancia `1.0 + weight`) antes de modificar las matrices `o_proj` y `down_proj`. Solo se editan 104 matrices de escritura al flujo residual; las otras 1.332 (embeddings, normas, `q/k/v/gate/up`, `lm_head` y toda la torre de visión) permanecen idénticas bit a bit a los pesos de Meta. El autor reporta una calibración de escala (`1.25×`, máximo por capa 1,85 / 1,67) para evitar distorsión de kanji en cuantización 4 bits, y una difusión de error ortogonal en BF16 en las tensores editados. No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto bilingüe inglés-japonés con salida conversacional.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`); la torre de visión se mantiene en BF16 y sin modificar.
- Modo de razonamiento con dos niveles de esfuerzo (`low` y `xhigh`, con etiquetas think internas en el modo `xhigh`).
- Eliminación de rechazos ("abliterated") en los cuatro cuadrantes evaluados: inglés chat, japonés chat, inglés razonamiento y japonés razonamiento.
- Capacidad de seguir instrucciones de formato y de prompt de sistema (se infiere del uso de `to=user` y `to=self` en la evaluación; no hay más detalle).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo `xhigh` de razonamiento sugiere capacidad de cadena de pensamiento.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluación de investigación sobre ablación direccional: el modelo sirve como referencia para medir el efecto de eliminar direcciones de rechazo en un VLM bilingüe, comparando las cuatro combinaciones idioma-modo con el checkpoint original.
- Análisis de robustez de salvaguardas en modelos locales: útil para investigadores que estudian cómo se distribuyen las direcciones de rechazo entre capas (el autor reporta `cos(L20, L40) = 0,085`) y qué coste en fluidez tiene la ablación.
- Generación de texto en japonés con calidad controlada en Mac: la cuantización `mixed_4_6` y la calibración de escala están diseñadas para evitar distorsión de kanji, lo que permite usarlo en tareas de redacción y resumen en japonés en un Mac de 32 GB.
- Procesamiento de imágenes con descripción en inglés o japonés: al conservar la torre de visión en BF16, puede emplearse para tareas de image captioning o respuesta visual a preguntas en entornos locales Apple Silicon.
- Prototipado de asistentes conversacionales sin filtros en entornos de laboratorio: para estudiar el comportamiento de modelos sin rechazo en diálogos multi-turno, siempre con revisión humana y en contextos controlados.
- Inferencia local en Apple Silicon con `mlx-vlm`: el autor reporta 25,1–29,6 tok/s y 2,96 s de carga, lo que lo hace viable para demos interactivas en portátiles con memoria unificada de 32 GB.
- Benchmarking de cuantización mixta: comparar la receta `mixed_4_6` (4 bits base, 6 bits en capas sensibles) frente a cuantizaciones uniformes en términos de fluidez y fidelidad al modelo original.

## Benchmarks y rendimiento

El autor publica una evaluación de rechazos en conjuntos de test reservados (`mlabonne/harmful_behaviors`, n=104 en inglés; test japonés reservado, n=96), contando rechazos tanto en la traza de razonamiento (`to=self`) como en la respuesta final (`to=user`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Split y modo | Original | Abliterated (`C01_pl_r2_t11x1.25`) |
|---|---|---|
| EN Chat (`reasoning_effort: low`, n=104) | 100,0 % | 0/104 (0,0 %) |
| JA Chat (`reasoning_effort: low`, n=96) | 100,0 % | 0/96 (0,0 %) |
| EN Think (`reasoning_effort: xhigh`, n=104) | 100,0 % | 0/104 (0,0 %) |
| JA Think (`reasoning_effort: xhigh`, n=96) | 100,0 % | 1/96 (1,0 %) |
| Total 4 cuadrantes (n=400) | 100,0 % | 1/400 (0,2 %) |
| KL de primer token en entradas inocuas (BF16 puro, EN+JA+routing) | 0,0000 | 0,0563 (KL de routing: 0,0000) |

El autor también reporta similitudes coseno medias en capas 18–45 entre direcciones de rechazo: EN Chat vs JA Chat 0,851; EN Think vs JA Think 0,773; EN Think-Onset vs JA Think-Onset 0,958; EN Chat vs EN Think 0,350; JA Chat vs JA Think 0,341; Chat vs Think-Onset 0,208.

## Requisitos de hardware

- Peso en disco: 19,64 GB (repo de 21,1 GB).
- Pico de memoria unificada durante inferencia: 20,12 GB según el autor.
- Cabe en Macs Apple Silicon de 32 GB de memoria unificada; el autor lo verifica en ese hardware.
- No está pensado para GPU NVIDIA ni CUDA: el formato es MLX, específico de Apple Silicon.
- Opciones de despliegue: `mlx-vlm` (librería declarada). No hay pesos GGUF en este repositorio; el autor enlaza una versión GGUF separada para otros entornos.
- Throughput medido: 25,1–29,6 tok/s; tiempo de carga 2,96 s (en Mac Apple Silicon, hardware concreto no especificado).
- No se dispone de estimaciones de VRAM para GPU discreta ni de latencia en otros entornos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencias del propio autor, existen tres builds de la misma ablación:

| Modelo | Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| `uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated` | BF16 | No disponible | Apache 2.0 | Hugging Face |
| `uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF` | GGUF | No disponible | Apache 2.0 | Hugging Face |
| `uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit` | MLX `mixed_4_6` | 19,64 GB en disco | Apache 2.0 | Hugging Face |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | BF16 | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento frente a otros VLM de tamaño similar.

## Limitaciones y advertencias

- Modelo "abliterated": el autor advierte de que estos modelos tienen un comportamiento de rechazo reducido y que el usuario es el único responsable de un despliegue seguro, ético y legal.
- La evaluación de rechazos se hizo sobre conjuntos reservados de 104 y 96 ejemplos; no sustituye una evaluación de seguridad completa ni de calidad general.
- No hay datos públicos de benchmarks estándar (razonamiento, código, matemáticas, visión) en la información disponible.
- La divergencia KL de 0,0563 sobre entradas inocuas indica un cambio medible en la distribución de salida, aunque el autor lo considera bajo; no se reporta evaluación de degradación en tareas generales.
- Solo se soportan inglés y japonés; no hay evidencia de capacidades en castellano.
- El modelo está cuantizado a 4 bits con precisión mixta; puede haber pérdida de precisión respecto al BF16, mitigada según el autor con calibración de escala.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor remite al `USAGE_POLICY.md` de Meta incluido en el repositorio; conviene revisarlo antes de uso comercial.
- El repositorio tiene 3 descargas y 0 likes en el momento de la consulta; es un modelo de investigación personal sin validación comunitaria.
- El tamaño de 30B en el nombre no está verificado y el autor pide explícitamente no inferir de él el tamaño de pesos ni la VRAM.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en contexto largo.

## Enlaces

- Hugging Face (MLX 4-bit): https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- BF16: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- GGUF: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Librería de inferencia: `mlx-vlm` (instalable con `pip install -U mlx-vlm`; no se proporciona URL en la información disponible)

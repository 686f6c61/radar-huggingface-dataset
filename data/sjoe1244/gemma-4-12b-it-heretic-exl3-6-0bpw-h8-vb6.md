# sjoe1244/gemma-4-12b-it-heretic-exl3-6.0bpw-h8-vb6

## Resumen

Esta ficha describe `sjoe1244/gemma-4-12b-it-heretic-exl3-6.0bpw-h8-vb6`, una cuantización EXL3 realizada por el usuario sjoe1244 sobre el modelo `trohrbaugh/gemma-4-12b-it-heretic`. Ese modelo intermedio es, a su vez, una versión "abliterada" (decensurada) de `google/gemma-4-12b-it`, generada con la herramienta Heretic mediante ablación direccional de las proyecciones `attn.o_proj` y `mlp.down_proj`. El objetivo del cuantizador es ofrecer una versión de 6 bits por peso (con cabeza de salida a 8 bits y codificador de visión a 6 bits) que quepa en una única GPU de consumo de 24 GB y que pueda servirse con la pila ExLlamaV3/TabbyAPI.

El modelo conserva la naturaleza multimodal del Gemma 4 original (entrada de imagen y texto, salida de texto) y mantiene el codificador de visión unificado `Gemma4UnifiedForConditionalGeneration`. El interés práctico ahora es doble: por un lado, permite ejecutar un modelo de 12 mil millones de parámetros en formato de pesos EXL3 con un consumo de VRAM muy contenido (el autor indica unos 12 GB en una RTX 3090 con contexto de 16384 tokens); por otro, ofrece una variante sin filtrado de seguridad para casos en los que el rechazo del modelo base resulta un obstáculo (generación creativa, investigación sobre alineación, descripción de imágenes sin restricciones).

El dato de parámetros totales reportado en safetensors es de 5.629.157.168, cifra que no coincide con la denominación "12b" del modelo base. Es una discrepancia relevante que conviene tener en cuenta: la nomenclatura comercial del modelo original no se corresponde con el recuento real de tensores del repositorio cuantizado. El repositorio ocupa 22,5 GB y acumula 59 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje + codificador de visión unificado, `Gemma4UnifiedForConditionalGeneration`) |
| Parametros totales | 5.629.157.168 (según safetensors del repo cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16384 tokens (configuración recomendada por el autor en TabbyAPI) |
| Tipos de cuantizacion | EXL3: decodificador 6,0 bpw, `lm_head` 8 bpw, capas de visión 6 bpw; codebook `mul1`; escalas de salida `auto` |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors EXL3 (librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12b-it`, un transformer multimodal de la familia Gemma 4 con capacidad de entrada de imagen y texto. Sobre él, trohrbaugh aplicó Heretic v1.2.0+custom para realizar una ablación direccional de las proyecciones de atención de salida (`attn.o_proj`) y de las proyecciones descendentes del MLP (`mlp.down_proj`). Según la model card del modelo fuente, el resultado presenta una divergencia KL de 0,0177 respecto al original y reduce los rechazos de 99 a 1 sobre 100 consultas de prueba. No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset) ni si hubo etapas de RLHF o DPO.

La cuantización EXL3 se realizó con exllamav3 1.6.9 usando una calibración de 250 filas por 2048 columnas del mix de calibración incluido en la librería. El autor documenta una particularidad técnica relevante: el `config.json` del codificador de visión unificado carece de `vision_config.model_patch_size`, lo que provoca que exllamav3 1.6.9 rechace el modelo. El valor correcto es 48 (capa `patch_dense` con 3 × 48 × 48 = 6912 entradas, correspondiente a `patch_size` 16 × `pooling_kernel_size` 3); el autor lo añadió al config antes de la conversión y lo incluye en el repo. Gemma 4 no dispone de cabeza MTP (multi-token prediction) integrada, por lo que no hay decodificación especulativa nativa.

## Capacidades

- Generación de texto conversacional multi-turno en el idioma en que se le consulte (idiomas no documentados explícitamente).
- Entrada de imagen y texto con salida de texto (pipeline `image-text-to-text`): descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Razonamiento y generación de código heredados del Gemma 4 instruct original, aunque la cuantización a 6 bpw puede degradar ligeramente tareas de precisión.
- Sin filtrado de seguridad efectivo: la ablación elimina en gran medida los rechazos, lo que habilita contenido sensible o inapropiado.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta modo "thinking" ni capacidades de audio.
- Capacidad de visión opcional: en TabbyAPI se activa con `vision: true` y se desactiva con `vision: false` para ahorrar VRAM.

## Casos de uso

- Descripción automática de imágenes para un modelo generador de imágenes: el autor indica que lo emplea como "escritor dedicado de descripciones de fotos" para otro modelo de imagen. La capacidad de visión a 6 bpw y el contexto de 16k permiten procesar lotes de imágenes con prompts largos.
- Investigación sobre alineación y rechazo: al reducir los rechazos de 99 a 1 (según el modelo fuente), sirve para estudiar el comportamiento de modelos decensurados frente a los filtrados, comparando respuestas y midiendo divergencia KL.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido para adultos donde el modelo base rechazaría la petición; útil en entornos controlados y con revisión humana.
- Asistente conversacional local en una sola GPU de 24 GB: con `cache_mode: "8,6"` y 16384 tokens de contexto consume unos 12 GB, lo que deja margen para otros modelos en la misma tarjeta (el autor lo ejecuta junto a otros en una RTX 3090).
- Análisis de documentos con imágenes (facturas, capturas, diagramas) en pipelines internos donde se requiere contexto largo y no hay restricciones de contenido corporativo.
- Prototipado de agentes multimodales en investigación: la combinación de visión y conversación multi-turno permite construir bucles de percepción-acción sin depender de APIs externas, aunque el soporte de tool calling no está documentado.
- Evaluación de cuantizaciones EXL3: sirve como caso de estudio de la pérdida de calidad a 6 bpw frente al BF16 original en tareas de visión y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas del proceso de ablación del modelo fuente (divergencia KL de 0,0177 y 1 rechazo de 100 frente a 99 del original), que no son benchmarks de capacidad.

## Requisitos de hardware

- VRAM estimada: unos 12 GB en una RTX 3090 (24 GB) con `cache_mode: "8,6"`, contexto de 16384 tokens y visión activada, según el autor.
- GPU recomendadas: RTX 3090 (validada por el autor), RTX 4090, A100 y H100 por margen de VRAM; cualquier GPU con al menos 16-24 GB debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, en RTX 3090 y previsiblemente en RTX 4080/4090; en tarjetas de 16 GB requeriría reducir contexto o desactivar visión.
- Opciones de despliegue: TabbyAPI con exllamav3 1.6.9 o superior (requisito explícito); no es compatible con llama.cpp, Ollama ni vLLM en formato EXL3.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (EXL3 6.0 bpw) | 5.629.157.168 (safetensors) | 16384 | Sí (6 bpw) | Apache 2.0 | EXL3 safetensors | Decensurado; requiere exllamav3 |
| `trohrbaugh/gemma-4-12b-it-heretic` (BF16) | no disponible | no disponible | Sí | Apache 2.0 | safetensors BF16 | Modelo fuente sin cuantizar; mayor VRAM |
| `google/gemma-4-12b-it` (BF16) | no disponible | no disponible | Sí | Licencia Gemma 4 | safetensors | Original con filtrado de seguridad |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | Sí | Apache 2.0 | EXL3 | No se dispone de datos de alternativas comparables |

## Limitaciones y advertencias

- El filtrado de seguridad está en gran medida eliminado: el modelo puede producir contenido sensible, ofensivo o inapropiado. La responsabilidad de uso recae en el operador.
- La cuantización a 6 bpw introduce pérdida de precisión respecto al BF16; no se han publicado evaluaciones que cuantifiquen esa degradación.
- Discrepancia entre el nombre "12b" y los 5.629.157.168 parámetros reales del repo: conviene verificar el recuento antes de dimensionar infraestructura.
- Requiere exllamav3 1.6.9 o superior; no funciona con otras pilas de inferencia en este formato.
- Los idiomas soportados no están documentados; el rendimiento en castellano no está verificado.
- El `config.json` original carecía de `vision_config.model_patch_size`; el autor lo corrigió, pero cualquier reutilización del config fuera de este repo puede fallar.
- No hay datos de benchmarks ni de latencia/throughput publicados; no se puede garantizar un rendimiento concreto en producción.
- La licencia Apache 2.0 del repo cuantizado convive con la licencia de Gemma 4 de Google enlazada por el autor; conviene revisar ambas para uso comercial.
- Riesgo de alucinación inherente a los modelos de 12B, no mitigado por la ablación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sjoe1244/gemma-4-12b-it-heretic-exl3-6.0bpw-h8-vb6
- Modelo base (BF16): https://huggingface.co/trohrbaugh/gemma-4-12b-it-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-12b-it
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

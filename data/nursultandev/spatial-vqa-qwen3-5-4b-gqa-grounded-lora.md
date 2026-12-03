# nursultandev/spatial-vqa-qwen3.5-4b-gqa-grounded-lora

## Resumen

El modelo `spatial-vqa-qwen3.5-4b-gqa-grounded-lora` es un adaptador LoRA de PEFT desarrollado por el usuario nursultandev sobre el checkpoint base Qwen3.5-4B de Alibaba Qwen. Su propósito es especializar un modelo visión-lenguaje de 4.000 millones de parámetros en tareas de razonamiento espacial y respuesta a preguntas visuales (VQA), concretamente en el dataset GQA. El adaptador no modifica los pesos originales del modelo base: entrena únicamente proyecciones de atención del decodificador de lenguaje mientras mantiene congelados el codificador visual y los pesos BF16 del LLM.

La contribución principal es doble: por un lado, mejora la precisión en preguntas de relación espacial (izquierda, derecha, encima, debajo) sobre imágenes; por otro, incorpora una capacidad de *grounding* que permite al modelo localizar una frase anotada devolviendo sus coordenadas de bounding box en el rango entero 0-1000. Esta combinación de respuesta corta y localización espacial es poco habitual en adaptadores de este tamaño y resulta relevante para pipelines de robótica, accesibilidad o análisis de escenas que necesitan no solo qué hay en la imagen, sino dónde está y cómo se relaciona con otros objetos.

El adaptador se distribuye en formato Safetensors con los factores LoRA en FP32 y está pensado para cargarse junto al checkpoint original Qwen3.5-4B mediante Transformers + PEFT o mediante el runtime MLX del proyecto del autor en Apple Silicon. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia no está declarada explícitamente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-4B (decoder-only con vision encoder) |
| Parametros totales | 7.188.480 parámetros entrenables en el adaptador (152 proyecciones de lenguaje en 32 capas); el modelo base Qwen3.5-4B no se cuantifica en esta ficha |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se publican en FP32; el base se usa en BF16) |
| Idiomas soportados | en |
| Licencia | no disponible (la model card remite a la licencia upstream `LICENSE-Qwen.txt` del backbone) |
| Formato de pesos | Safetensors (layout PEFT), factores LoRA en FP32 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un modelo visión-lenguaje con codificador visual y decodificador de lenguaje tipo transformer. El entrenamiento congela tanto el vision encoder como los pesos BF16 originales del lenguaje y solo actualiza 152 proyecciones de lenguaje repartidas en 32 capas mediante LoRA de rango 8 y alpha 16, con factores en FP32. El total de parámetros entrenables es de 7.188.480. Se realizó una única pasada sobre 25.000 preguntas de entrenamiento de GQA, en el mismo orden para ambos adaptadores del proyecto, con 3.125 actualizaciones AdamW y un batch efectivo de ocho preguntas. La tasa de aprendizaje calienta durante 100 actualizaciones hasta 0,0001.

La innovación técnica destacable es la tarea auxiliar de *grounding*: en ejemplos elegibles de GQA, se marca una frase anotada en el prompt y se pide al modelo que devuelva su bounding box en coordenadas enteras de 0 a 1000, usando la imagen original. Esta pérdida auxiliar tiene un coeficiente de 0,1 y se entrena sobre 20.318 tareas adicionales de localización. El resultado es un adaptador que aprende simultáneamente a responder preguntas cortas y a localizar la región correspondiente a una frase, sin tocar los pesos del backbone. No se menciona en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Respuesta a preguntas visuales (VQA) en inglés sobre imágenes naturales, con respuestas cortas.
- Razonamiento espacial: relaciones del tipo "¿qué hay a la izquierda de la bicicleta?", con precisión destacada en el eje espacial evaluado.
- *Grounding* visual: localización de una frase anotada mediante bounding box en coordenadas enteras de 0 a 1000 sobre la imagen original.
- Comprensión de escenas basada en grafos de escena de GQA (objetos, atributos y relaciones).
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking en la información disponible.

## Casos de uso

- Análisis de escenas para robótica móvil: dado un frame de cámara, el adaptador puede responder "¿qué hay a la izquierda de la mesa?" y devolver la caja del objeto referenciado, lo que permite a un planificador de navegación razonar sobre relaciones espaciales sin un módulo de detección separado.
- Accesibilidad visual: descripción asistida de fotografías para personas con discapacidad visual, combinando respuesta corta y localización de la región descrita para resaltarla en pantalla.
- Anotación semiautomática de datasets: el *grounding* con coordenadas 0-1000 facilita preetiquetar bounding boxes a partir de frases anotadas en GQA u ontologías similares, reduciendo el coste de etiquetado manual.
- Verificación de inventario en retail: preguntas del tipo "¿cuántas cajas hay encima del estante?" con localización de cada instancia, útil en auditoría de estanterías a partir de imágenes fijas.
- Control de calidad en líneas de montaje: comprobar relaciones espaciales entre piezas ("¿el tornillo está a la derecha de la brida?") y señalar la región implicada para revisión humana.
- Investigación en razonamiento espacial: evaluación controlada de modelos VLM pequeños sobre GQA y What'sUp, con un adaptador de solo 7,19 M de parámetros que permite iterar rápido en Apple Silicon o GPUs modestas.
- Asistencia en documentación técnica: a partir de una foto de un diagrama o maqueta, responder preguntas de disposición relativa de componentes y marcar la zona consultada.

## Benchmarks y rendimiento

| Dataset y metrica | Resultado |
|---|---:|
| GQA balanced test-dev, exact-match global | 8354 / 12.578 (66,42 %) |
| GQA balanced test-dev, exact-match espacial | 1893 / 2.485 (76,18 %) |
| What'sUp A+B, balanced accuracy mismo eje | 1.612 / 1.640 (98,29 %) |

Las evaluaciones usan generación greedy en MLX nativo con el base BF16 congelado. En What'sUp se emplean las etiquetas primarias auditadas y una pregunta positiva y una negativa por fotografía: el adaptador acertó 820 de 820 preguntas positivas y 792 de 820 negativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del checkpoint base Qwen3.5-4B en BF16 (aproximadamente 8 GB solo para pesos del LLM, más el vision encoder) y del adaptador LoRA, que añade unos 28 MB en FP32.
- GPU recomendadas: no especificadas por el autor; el runtime evaluado es MLX en Apple Silicon. Para PyTorch se sugiere una GPU con al menos 16 GB de VRAM para BF16, aunque no es un dato confirmado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y RTX 3090 en BF16; en GPUs de 8-12 GB requeriría cuantización del base, no documentada.
- Opciones de despliegue: MLX (runtime evaluado), Transformers + PEFT en PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spatial-vqa-qwen3.5-4b-gqa-grounded-lora | 7,19 M entrenables sobre base 4B | no disponible | LoRA VQA espacial + grounding | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | VLM generalista | licencia Qwen upstream | Hugging Face |
| Alternativas VQA espacial de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre GQA en inglés; el rendimiento fuera de ese dominio (fotos médicas, diagramas, imágenes aéreas) no está validado.
- El *grounding* solo se activa en ejemplos elegibles de GQA; la precisión de las coordenadas 0-1000 fuera de ese formato no está documentada.
- Riesgo de alucinación inherente a los VLM: el adaptador puede generar respuestas plausibles pero incorrectas en escenas ambiguas u objetos poco representados.
- Licencia no declarada en la model card; para uso comercial debe verificarse la licencia upstream del backbone Qwen3.5-4B (`LICENSE-Qwen.txt`) y aclararse con el autor la del adaptador.
- El adaptador está acoplado a una revisión concreta del base (`851bf6e8...`); usar otra revisión puede degradar el rendimiento o romper la carga.
- El runtime evaluado es MLX; el camino PyTorch con PEFT se documenta pero no se han publicado métricas en ese entorno.
- Sin soporte documentado de tool calling ni agentes, lo que limita su integración directa en pipelines agénticos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/nursultandev/spatial-vqa-qwen3.5-4b-gqa-grounded-lora
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Código y evaluación del proyecto: https://github.com/nursultanamanzholdev/Spatial-VQA-Project/tree/f0256a41b031d27163492629341bbb119625ba38
- Dataset GQA (preguntas y grafos de escena): https://cs.stanford.edu/people/dorarad/gqa/download.html

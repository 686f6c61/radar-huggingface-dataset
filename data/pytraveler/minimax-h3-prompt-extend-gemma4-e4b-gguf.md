# pytraveler/MiniMax-H3-Prompt-Extend-Gemma4-E4B-GGUF

## Resumen

MiniMax-H3 Prompt Extend Gemma 4 E4B GGUF es una cuantización en formato GGUF del ajuste fino de Wuli-art sobre Gemma 4 E4B, publicada por pytraveler. Su función no es generar vídeo ni audio, sino reescribir una petición breve del usuario y convertirla en un prompt estructurado de vídeo y sonido para el modelo generativo MiniMax-H3. El resultado es texto que se alimenta, junto con el material original, al pipeline de generación de H3.

El checkpoint cubre dos flujos de trabajo con las mismas pesas: FL2VA (texto, primer fotograma, último fotograma o ambos) y Ref2VA (referencias ordenadas), seleccionando las instrucciones de sistema adecuadas para cada tarea. Al tratarse de un modelo multimodal image-text-to-text, incorpora codificadores de visión y audio propios del tamaño E4B, con un proyector (mmproj) de 0,990 GB compartido por las cinco cuantizaciones.

Es relevante para desarrolladores que quieran ejecutar la reescritura de prompts de forma local y sin dependencias de servicios en la nube: el repositorio ofrece cinco niveles de cuantización (Q3_K_M a Q8_0) que caben en GPU de consumo, y el autor documenta pruebas de carga y de generación con llama.cpp en las tres tareas principales. El modelo base declara 7.463.013.674 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 4 E4B, con codificadores propios de visión y audio y proyector mmproj |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en la configuración de prueba documentada por el autor |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0; proyector mmproj en F16 (0,990 GB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (pesas cuantizadas e imatrix); las workflows originales de ComfyUI usan safetensors |

## Arquitectura y entrenamiento

La ficha del repositorio indica que las pesas derivan del ajuste fino de Wuli-art sobre Gemma 4 en su variante E4B y que la relación con el modelo base es de cuantización. El tamaño E4B utiliza codificadores de visión y audio propios, distintos de los de la arquitectura unificada de 12B, y por eso su proyector es más grande y debe emparejarse con este tamaño de modelo y no con el de 12B. El autor señala explícitamente que los cinco cuantos E4B comparten el mismo mmproj F16.

No se publica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Sí se documenta el procedimiento de cuantización: el repositorio está etiquetado con `imatrix`, lo que implica cuantización guiada por matriz de importancia, y las pruebas se realizaron con llama.cpp b13627 con las instrucciones de Wuli-art, "thinking enabled" (etiquetas think), temperatura 1,0, top-k 64, top-p 0,95, min-p 0, semilla 42, contexto de 16.384 tokens y límite de generación de 8.192 tokens. El ejemplo en Python adjunto lee un workflow FL2VA o Ref2VA fijado a una revisión concreta de Wuli-art, verifica su hash y extrae el texto de sistema; solo el servidor local recibe el prompt y las imágenes.

## Capacidades

- Generación de texto estructurado orientada a la reescritura de prompts de vídeo y sonido para MiniMax-H3.
- Soporte de dos flujos de trabajo con las mismas pesas: FL2VA (texto, primero, último o ambos fotogramas) y Ref2VA (referencias ordenadas mediante etiquetas tipo `<Picture 1>`).
- Entrada multimodal image-text-to-text: codificadores de visión y audio propios del tamaño E4B y proyector F16 compartido.
- Modo de razonamiento activado mediante etiquetas think en las pruebas del autor.
- Capacidades multilingües limitadas a inglés y chino.
- Ejemplo de referencia en Python 3.10+ con biblioteca estándar, con soporte para `--ratio`, `--duration`, `--first`, `--last`, `--reference`, `--raw` y `--folder`.
- Compatible con endpoints según las etiquetas del Hub y con el servidor llama-server de llama.cpp.
- No se documentan en la información disponible capacidad de tool calling ni de razonamiento agéntico multipaso.

## Casos de uso

- Reescritura local de prompts para pipelines de vídeo generativo: el modelo toma una descripción corta ("un pequeño bote de madera sobre un lago al amanecer, plano continuo") y la expande a un prompt estructurado con cabeceras ordenadas, primer plano y campos de sonido, listo para alimentar MiniMax-H3.
- Generación vídeo a partir de fotogramas clave: con `--first` y `--last` el modelo produce un prompt FL2VA alineado con una transición entre dos imágenes, útil en flujos de producción que fijan el inicio y el final del plano.
- Animación de objetos de referencia: con `--reference` repetido en orden de etiqueta, el modelo genera prompts Ref2VA que describen el movimiento de objetos concretos identificados como `<Picture 1>`, `<Picture 2>`, etc.
- Integración en nodos personalizados de ComfyUI: el autor mantiene un rewriter para ComfyUI que puede consumir este GGUF para reescribir el prompt antes de lanzar la generación, manteniendo el texto local y sin salida a servicios externos.
- Prototipado y pruebas de pipelines: la cuantización Q3_K_M (5,088 GB) permite iterar localmente sobre instrucciones de sistema y plantillas de workflow antes de fijar la versión final, y el autor publica un resultado Pass en las tres tareas para los cinco cuantos.
- Ejecución en entornos con presupuesto de memoria reducido: Q4_K_M (5,302 GB) o Q3_K_M (5,088 GB) más el proyector de 0,990 GB caben en GPU de consumo de 8-12 GB, lo que permite usar el modelo en portátiles o estaciones sin A100/H100.
- Despliegue como servicio HTTP interno: llama-server expone el modelo con alias (`--alias h3-pe`), `--jinja`, `-c 16384`, `-np 1` y `--ngl 99`, un esquema apto para un microservicio que recibe la petición del usuario y devuelve el prompt extendido.
- Validación de prompts antes de un render caro: el modelo verifica que la estructura del prompt contiene la línea de alineación, el primer plano y los dos campos de sonido, y el ejemplo restaura el prefijo `integrated_multimodal_description:` si falta y están presentes esas secciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta únicamente una matriz de verificaciones manuales con llama-server (instrucciones de Wuli-art, etiquetas think, temperatura 1,0, top-k 64, top-p 0,95, min-p 0, semilla 42, contexto 16.384, límite de generación 8.192), con el resultado Pass/Pass/Pass para las tres tareas T2VA (texto), Ref2VA (una imagen) y FL2VA (dos fotogramas) en los cinco cuantos:

| Cuantizacion | T2VA · texto | Ref2VA · una imagen | FL2VA · dos fotogramas |
|---|---|---|---|
| Q3_K_M | Pass | Pass | Pass |
| Q4_K_M | Pass | Pass | Pass |
| Q5_K_M | Pass | Pass | Pass |
| Q6_K | Pass | Pass | Pass |
| Q8_0 | Pass | Pass | Pass |

Las comprobaciones cubren finalización normal, cabeceras de sección ordenadas y contenido básico; las pruebas con imagen emplearon un disco azul y una transición azul-rojo sin nombrar los objetos. No se reportan métricas numéricas tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Pesas en disco (GB decimales): Q3_K_M 5,088 GB, Q4_K_M 5,302 GB, Q5_K_M 5,724 GB, Q6_K 6,172 GB y Q8_0 7,973 GB.
- Proyector imagen F16: 0,990 GB, compartido por los cinco cuantos E4B; el total con proyector va de 6,078 GB (Q3_K_M) a 8,963 GB (Q8_0).
- VRAM estimada para inferencia: el autor no la publica; hay que añadir al peso en disco la memoria de contexto (16.384 tokens en la configuración de prueba) y el procesamiento de imagen y audio, además de la caché KV.
- GPU recomendadas: no disponibles de forma explícita en la documentación. El tamaño de las cuantizaciones permite plantear GPU de consumo de 8-12 GB para Q3_K_M y Q4_K_M, y de 12-16 GB para Q5_K_M y Q6_K; el despliegue en A100, H100 o RTX 4090 no está documentado por el autor.
- Cabe en GPU de consumo: el autor indica que Q3_K_M y Q4_K_M "ahorran espacio" y que Q5_K_M es el punto de partida sugerido; no se enumeran modelos concretos de GPU.
- Despliegue: llama.cpp con llama-server (probado con b13627), con `-ngl 99` para descargar todas las capas a GPU, `--mmproj` para el proyector, `--jinja` para las plantillas y `-c 16384`. El servidor expone `--host 127.0.0.1 --port 8080` y un alias `h3-pe`.
- Otras opciones: no se documenta compatibilidad con vLLM, Ollama ni TGI. Los archivos GGUF requieren un cargador compatible y una plantilla de tarea en cualquier otro frontend; las workflows originales de ComfyUI son en safetensors y no son intercambiables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 Prompt Extend Gemma 4 E4B GGUF | 7.463.013.674 (metadatos Hub) | 16.384 en configuración de prueba | Sin métricas numéricas; verificación funcional Pass en 5 cuantos y 3 tareas | apache-2.0 | Hub (GGUF) |
| MiniMax-H3 Prompt Extend Gemma 4 12B GGUF (pytraveler) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hub (GGUF) |
| Gemma 4 E4B base (sin ajustar) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hub |
| Modelos de reescritura de prompts genéricos | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa citada en la propia ficha del repositorio es la cuantización hermana de Gemma 4 12B GGUF del mismo autor, publicada en el Hub. No se documentan comparativas frente a otros modelos de reescritura de prompts.

## Limitaciones y advertencias

- El modelo no genera vídeo ni audio: produce únicamente texto que debe alimentar el pipeline de MiniMax-H3, junto con el material original.
- Idiomas limitados a inglés y chino según las etiquetas del Hub; el comportamiento en castellano no está documentado ni verificado.
- El proyector mmproj F16 es específico de la variante E4B y no es intercambiable con el de la arquitectura unificada de 12B.
- Las workflows de ComfyUI de Wuli-art usan safetensors; estos GGUF solo funcionan con llama.cpp o con un frontend que disponga de cargador compatible y plantilla de tarea.
- La extracción del texto de sistema se hace leyendo los JSON de workflow de Wuli-art de una revisión fijada (hash 5b026a984e3483aa8b773c755a49dcb11dab7399); en uso offline hay que descargar ambos JSON y pasarlos con `--folder`.
- El ejemplo restaura por defecto un prefijo `integrated_multimodal_description:` ausente solo cuando están presentes la línea de alineación, el primer plano y los dos campos de sonido; con `--raw` se obtiene el texto del modelo sin modificar.
- Las comprobaciones del autor son funcionales (Pass/Pass/Pass) y no cuantitativas; no hay datos de calidad lingüística, fidelidad de prompt ni robustez frente a entradas adversarias.
- Posible riesgo de alucinación en la descripción de imágenes, objetos y transiciones no presentes en la entrada; no se han publicado evaluaciones de fidelidad visual.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia apache-2.0 en el repositorio de la cuantización; conviene verificar la licencia del modelo base y del ajuste fino de Wuli-art antes de un uso comercial.
- El autor solo lista estudios con llama.cpp b13627; versiones distintas pueden requerir ajustes de plantilla o cargador.
- No hay información sobre tool calling, agentes o razonamiento multipaso más allá del modo de etiquetas think usado en las pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Extend-Gemma4-E4B-GGUF
- Modelo base (ajuste fino): https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend
- Pesas originales BF16 (revisión fijada): https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/tree/5b026a984e3483aa8b773c755a49dcb11dab7399
- Workflow FL2VA fijado: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/blob/5b026a984e3483aa8b773c755a49dcb11dab7399/minimax_h3_gemma4_pe_fl2va.json
- Workflow Ref2VA fijado: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/blob/5b026a984e3483aa8b773c755a49dcb11dab7399/minimax_h3_gemma4_pe_ref2va.json
- Variante Gemma 4 12B GGUF: https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Extend-Gemma4-12B-GGUF
- Rewriter para ComfyUI: https://github.com/pytraveler/MiniMax-H3-Prompt-Rewriter-ComfyUI
- Modelo objetivo MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- llama.cpp (revisión de referencia): https://github.com/ggml-org/llama.cpp/tree/7106edaffcf384d6c72a290cb3c2b7e01991b096
- Proyector mmproj F16: https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Extend-Gemma4-E4B-GGUF/resolve/main/mmproj-MiniMax-H3-Prompt-Extend-Gemma4-E4B-F16.gguf

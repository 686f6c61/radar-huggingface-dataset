# ZeyuLing/hftrainer_magi2_preview

## Resumen

MAGI-2 Preview 114B en formato HFTrainer es una conversión del checkpoint base publicado por SandAI (sand-ai/MAGI-2-preview) a la librería HFTrainer, mantenida por el usuario ZeyuLing. No se trata de un modelo nuevo ni de un fine-tune sobre el original: el repositorio empaqueta el mismo conjunto de pesos (denoiser, codificador de texto, tokenizador, codificador de imagen, decodificadores de vídeo y audio, y refinador de alta resolución) en un formato listo para ejecutarse con las herramientas de HFTrainer. El pipeline declarado es text-to-video, con soporte adicional de image-to-video y generación de audio sincronizado.

El modelo pertenece a la familia MAGI-2 de SandAI, orientada a generación de vídeo con audio nativo. El nombre del repositorio indica 114B parámetros, aunque la model card no desglosa la distribución entre componentes. El checkpoint completo ocupa 306.721.970.420 bytes (unos 306,7 GB) repartidos en 141 archivos, lo que da una idea de la escala de almacenamiento necesaria incluso antes de cuantizar.

Su relevancia es fundamentalmente práctica: permite reproducir el pipeline de inferencia de MAGI-2 dentro del ecosistema HFTrainer con un comando único, y el autor documenta una comparación numérica contra la ejecución de referencia en ocho H200. La licencia Apache 2.0 facilita su uso comercial, si bien las condiciones del modelo base de SandAI deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusión para vídeo con audio; componentes: denoiser, text encoder, tokenizer, image encoder, decodificadores de vídeo y audio, refinador de alta resolución) |
| Parametros totales | 114B (según el nombre del repositorio; desglose no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (141 archivos de checkpoint) |
| Tamano del repositorio | 306,7 GB (306.721.970.420 bytes) |
| Pipeline | Text-to-video (con image-to-video y audio) |
| Libreria | hftrainer |
| Modelo base | sand-ai/MAGI-2-preview |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la enumeración de componentes: un denoiser, un codificador de texto, un tokenizador, un codificador de imagen, decodificadores de vídeo y audio, y un refinador de alta resolución. Esta composición es coherente con un sistema de generación de vídeo por difusión que produce pistas de audio de forma conjunta, pero no se especifica el tipo de backbone del denoiser (transformer, DiT u otro), el número de tokens de entrenamiento ni la composición del dataset.

Este repositorio concreto no documenta entrenamiento propio: es una conversión de formato de los pesos publicados por SandAI. La model card menciona un entrenamiento de la cabeza de salida sobre CREMA-D documentado por separado, fuera de este checkpoint base. Tampoco se indican fases de RLHF, DPO ni técnicas de decodificación especulativa. La única innovación operativa documentada es la integración con HFTrainer y la validación de equivalencia numérica frente a la ejecución original, que se detalla en la sección de benchmarks.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de salida verificada de 896 × 512.
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de audio sincronizado con el vídeo, incluyendo diálogo estéreo según el ejemplo de demostración.
- Refinado de alta resolución mediante un componente dedicado dentro del checkpoint.
- Control de la generación mediante semilla y número de pasos de denoising (100 pasos en los ejemplos documentados).
- Producción de clips de al menos 10 segundos según la muestra de demostración.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni soporte multilingüe explícito.

## Casos de uso

- Prototipado de vídeo publicitario: generar clips cortos con audio integrado a partir de un guion textual, usando el refinador de alta resolución para obtener material presentable en revisiones internas antes de una producción real.
- Creación de avatares parlantes: el ejemplo de la model card ("A person speaks with a sad expression") y la generación de diálogo estéreo permiten producir escenas de personajes con voz sincronizada para demos o contenidos formativos.
- Previsualización de storyboards: convertir descripciones de escena en vídeo animado de 10 segundos para validar encuadres y ritmo antes de rodar, aprovechando el modo image-to-video para partir de bocetos.
- Generación de contenido para redes sociales: clips verticales u horizontales con audio nativo, generados por lotes cambiando la semilla, sin necesidad de pipeline de audio separado.
- Investigación en generación conjunta de vídeo y audio: el checkpoint permite reproducir experimentos de SandAI dentro de HFTrainer y comparar resultados con la implementación original, útil para estudiar sincronización audio-vídeo.
- Evaluación de infraestructura de inferencia: al estar validado contra una ejecución de referencia en ocho H200, sirve como banco de pruebas para medir rendimiento y fidelidad de despliegues multi-GPU con HFTrainer.
- Docencia y formación técnica: el comando de inferencia único y la documentación de parámetros (pasos, semilla, resolución) facilitan demostraciones reproducibles en cursos de generación multimodal.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad frente a la ejecución de referencia en ocho H200, no benchmarks de calidad estándar (MMLU, HumanEval, etc.), que no aplican a este tipo de modelo.

| Configuracion | Pasos | GPU | PSNR de video (dB) | Coseno de forma de onda decodificada |
|---|---|---|---|---|
| Inferencia nativa | 100 | 2 × H200 | 27,15 | 0,9895 |
| Diagnóstico separado | 4 | No disponible | 50,61 | 0,1068 |

La comparación de 100 pasos se realizó sobre el prompt de retrato con luz diurna documentado por el autor. El resultado de cuatro pasos corresponde a un diagnóstico separado y muestra una divergencia clara en la forma de onda de audio (coseno 0,1068), lo que sugiere que reducir pasos afecta gravemente a la fidelidad del audio respecto a la referencia. No se han publicado resultados de benchmarks de calidad perceptual (FVD, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 306,7 GB solo para el checkpoint en safetensors; se recomienda espacio adicional para pesos temporales y salidas.
- Inferencia validada en 2 × H200; la ejecución de referencia de SandAI usó 8 × H200.
- VRAM estimada: no disponible de forma explícita; por el tamaño del checkpoint y la necesidad de cargar denoiser, codificadores y decodificadores, es previsible que requiera múltiples GPU de数据中心, pero no se aportan cifras.
- No hay evidencia de que quepa en GPU de consumo (RTX 4090, etc.); no disponible.
- Despliegue: HFTrainer con el extra `magi2-preview` (`python -m pip install -e '.[magi2-preview]'`) y el script `tools/infer.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que la generación se probó en dos H200.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card únicamente referencia el propio modelo base sand-ai/MAGI-2-preview, del que este repositorio es una conversión de formato, por lo que una comparativa con alternativas de la misma categoría (generación de vídeo con audio) no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZeyuLing/hftrainer_magi2_preview | 114B (según nombre) | No disponible | Apache 2.0 | Hugging Face |
| sand-ai/MAGI-2-preview | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Alternativas de la categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo entrenado por el autor del repositorio; cualquier mérito o defecto del modelo base se hereda íntegramente.
- La demostración incumple la instrucción de plano continuo: aparece un corte hacia el primer plano del cartel aunque el prompt pide una toma única, lo que indica inconsistencias en el control temporal.
- El diagnóstico con cuatro pasos muestra una fidelidad de audio muy baja frente a la referencia (coseno 0,1068), por lo que reducir pasos de denoising no es una vía segura para acelerar la inferencia.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones idiomáticas; el soporte de idiomas figura como no disponible.
- La licencia del repositorio es Apache 2.0, pero deben revisarse las condiciones del modelo base sand-ai/MAGI-2-preview antes de un uso comercial, ya que la ficha no las detalla.
- El tamaño de 306,7 GB y la necesidad de múltiples GPU de数据中心 hacen inviable el despliegue en hardware de consumo.
- El repositorio tiene 33 descargas y 0 likes en el momento de la consulta, con creación y actualización el mismo día (2026-12-01), lo que indica escasa validación por parte de la comunidad.
- No hay información sobre cuantizaciones, por lo que no puede confirmarse ninguna ruta de reducción de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZeyuLing/hftrainer_magi2_preview
- Modelo base en Hugging Face: https://huggingface.co/sand-ai/MAGI-2-preview/tree/2dea51b64db47ee5b4402d36fd90829a0c58913b
- Model card y protocolo de evaluación de HFTrainer: https://github.com/ZeyuLing/HFTrainer/blob/c3b8acedc5abaa69ffc2edc7a6ffa90fccce6014/docs/en/models/magi2_preview.md
- Implementación original de SandAI: https://github.com/SandAI-org/MAGI-2-preview/tree/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61
- Demo de vídeo (workshop): https://huggingface.co/ZeyuLing/hftrainer_magi2_preview/resolve/main/demo/hftrainer_workshop.mp4
- Prompt completo de la demo: https://huggingface.co/ZeyuLing/hftrainer_magi2_preview/resolve/main/demo/hftrainer_workshop_prompt.txt
- Muestra de comparación de referencia a 100 pasos: https://huggingface.co/ZeyuLing/hftrainer_magi2_preview/resolve/main/demo/magi2_preview.mp4

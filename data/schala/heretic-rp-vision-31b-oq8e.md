# Schala/heretic-rp-vision-31b-oQ8e

## Resumen

heretic-rp-vision-31b-oQ8e es una cuantización de precisión mixta del modelo sh0ck0r/heretic-rp-vision-31b, un modelo multimodal de 31.273B de parámetros orientado a roleplay y conversación con entrada imagen-texto. La cuantización la ha realizado el usuario Schala mediante la herramienta oQ (oMLX v0.8.9), generando un checkpoint en formato MLX con un promedio efectivo de 8.637 bits por peso y un almacenamiento total de 33.763 GB (31.444 GiB).

El modelo combina un language model de 30.704B de parámetros con un codificador de visión de 0.570B, lo que permite procesar tanto texto como imágenes en tareas conversacionales. Está pensado para ejecutarse en entornos Apple Silicon a través de la librería MLX de Apple, ya que el formato de los pesos es específico de MLX y no es directamente compatible con los stacks habituales de CUDA (vLLM, TGI, llama.cpp).

La relevancia de esta ficha radica en su carácter de cuantización lista para producción en hardware Apple: mantiene la práctica totalidad de los pesos (98.175%) en affine 8-bit con grupo 64, dejando solo un 1.825% en BF16, lo que reduce el tamaño desde una hipotética versión en BF16 (62.5 GB aproximados para 31.273B parámetros) a 33.763 GB sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base gemma4, cuantizada en MLX |
| Parametros totales | 31.273B (30.704B language model + 0.570B vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit group 64 (98.175% de pesos), BF16 (1.825%); media efectiva 8.637 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es sh0ck0r/heretic-rp-vision-31b, que a su vez deriva de la familia gemma4 según las etiquetas del repositorio. La cuantización oQ aplicada es de precisión mixta: 30.702B de pesos lógicos se almacenan en affine 8-bit con grupo 64 (30.381 GiB de almacenamiento, 8.50 bits/peso efectivo), mientras que 0.571B se mantienen en BF16 (1.063 GiB, 16.00 bits/peso). La suma da 31.444 GiB de almacenamiento frente a 31.273B de pesos lógicos.

El bloque de visión ocupa 0.570B de parámetros y 1.139 GB (1.061 GiB) de almacenamiento, mientras que el language model concentra 30.704B y 32.624 GB (30.383 GiB). No disponemos de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo entrenamiento con RLHF o DPO. Tampoco se documenta ninguna innovación técnica particular remarcable en la model card del repositorio.

## Capacidades

- Generación de texto conversacional multi-turno orientada a roleplay.
- Procesamiento de imágenes como entrada (pipeline image-text-to-text), lo que permite describir imágenes y mantener conversaciones basadas en contenido visual.
- Cuantización optimizada para inferencia en dispositivo Apple Silicon mediante MLX.
- Capacidades de razonamiento, código o matemáticas: no disponibles de forma explícita en la documentación.
- Soporte de tool calling o function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas soportados.
- Modo de pensamiento (etiquetas think): no disponible en la información.

## Casos de uso

- Roleplay conversacional en local en Mac: el modelo está cuantizado en MLX para ejecutarse en Apple Silicon, por lo que un usuario puede mantener conversaciones de personaje con contexto visual (por ejemplo, compartir una imagen de un personaje o escenario) sin depender de la nube.
- Aplicaciones de escritorio macOS con asistente visual: integrar el modelo con MLX en una app nativa para responder preguntas sobre capturas de pantalla o fotos del usuario.
- Prototipado de asistentes multimodales en investigación: la combinación de language model de 30.704B y encoder de visión de 0.570B permite experimentos de grounding visual sin salir del ecosistema MLX.
- Generación de descripciones de imágenes para narrativa interactiva: el modelo puede incorporar el contenido visual a una historia en curso, útil en juegos de texto con soporte de imágenes.
- Modo offline de bajo consumo: la cuantización 8-bit reduce el checkpoint a 33.763 GB, lo que permite llevarlo en discos externos o Mac con 64 GB de memoria unificada, habilitando casos de privacidad total sin red.
- Fine-tuning o LoRA sobre el modelo base en MLX: al ser un checkpoint MLX compatible con el ecosistema mlx-lm, se puede usar como punto de partida para adaptaciones específicas de dominio con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 31.444 GiB en disco (33.763 GB), por lo que la inferencia requiere al menos ~31.5 GiB de memoria unificada más el espacio para KV cache y activaciones. En la práctica conviene un Mac con 64 GB o más.
- GPU recomendadas: cualquier Apple Silicon con memoria unificada suficiente (M2 Max 64 GB, M2 Ultra, M3 Max 64 GB, M4 Max). En GPUs NVIDIA no es un checkpoint utilizable directamente porque el formato es MLX.
- Compatibilidad con consumer GPU: no es compatible con GPUs de consumo NVIDIA/AMD mediante MLA/CUDA; sólo cabe en Apple Silicon con memoria unificada.
- Opciones de despliegue: exclusivamente el stack MLX de Apple (librería mlx, mlx-lm/mlx-vlm). vLLM, TGI, llama.cpp u Ollama no son compatibles con este formato de pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| heretic-rp-vision-31b-oQ8e (este) | 31.273B | no disponible | Sí | gemma | MLX safetensors | Hugging Face |
| sh0ck0r/heretic-rp-vision-31b (base sin cuantizar) | ~31.3B | no disponible | Sí | gemma | safetensors (no MLX) | Hugging Face |
| Gemma 3 multimodal (referencia de la familia) | no disponible en la información | no disponible | Sí | gemma | safetensors, GGUF | Hugging Face |

Los datos de la familia base Gemma no están incluidos en la información proporcionada; se muestran solo como referencia de categoría. No hay más comparativas disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de roleplay derivado de Gemma, arrastra los sesgos del dataset de entrenamiento del base (no documentados aquí).
- Riesgo de alucinación: no cuantificado; como todo modelo de 31B en tareas de roleplay y visión, puede generar contenido plausible pero incorrecto sobre imágenes o contexto.
- Limitaciones de contexto o idioma: la model card no declara longitud de contexto ni idiomas soportados; se debe consultar el repositorio del modelo base antes de usarlo en producción.
- Restricciones de licencia: la licencia es `gemma`, con las restricciones de uso comercial propias de la licencia Gemma de Google (política de uso prohibido, obligaciones de atribución). Es necesario revisar el texto completo antes de uso comercial.
- Compatibilidad de formato: al ser un checkpoint MLX, no es funcional en stacks CUDA (vLLM, TGI, llama.cpp, Ollama). Requiere Apple Silicon.
- No se ha publicado nada sobre calidad tras cuantización 8-bit ni sobre la fidelidad respecto al modelo base.
- El aviso del propio autor indica que no se ha verificado el recuento de parámetros y que no se debe inferir tamaño de pesos ni VRAM a partir de él; los datos de memoria usados aquí provienen de la tabla de desglose de almacenamiento de la model card.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Schala/heretic-rp-vision-31b-oQ8e
- Modelo base: https://huggingface.co/sh0ck0r/heretic-rp-vision-31b
- Herramienta de cuantización oQ / oMLX: https://github.com/jundot/omlx
- Repositorio MLX de Apple: no enlazado en la información, disponible en https://github.com/ml-explore/mlx
- Documentación de la licencia Gemma: no enlazada en la información

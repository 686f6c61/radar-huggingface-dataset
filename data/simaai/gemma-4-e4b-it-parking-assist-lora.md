# simaai/Gemma-4-E4B-it-parking-assist-LoRA

## Resumen

Gemma-4-E4B-it-parking-assist-LoRA es un adaptador LoRA publicado por SiMa.ai sobre el modelo base google/gemma-4-E4B-it, orientado a la comprensión de escenas de aparcamiento (parking-scene understanding) en el contexto de su demo Palette IVI. El adaptador modifica únicamente las capas de lenguaje del modelo base, manteniendo intacto el codificador de visión nativo de Gemma 4, y se distribuye como pesos PEFT en formato safetensors con un tamaño de repositorio de 0,1 GB.

Se trata de un artefacto muy especializado, pensado para demostración y evaluación de casos de uso de asistencia al aparcamiento en vehículos o sistemas de infoentretenimiento, más que para uso general. Su relevancia radica en mostrar cómo un adaptador de bajo rango (rank 16, alpha 32) puede especializar un modelo multimodal de última generación para una tarea vertical concreta sin reentrenar el modelo completo, y en venir acompañado de una receta de compilación cuantizada (BF16 en visión, INT8 en prefill, INT4 en decode) para despliegue en hardware de borde.

La información pública disponible es escasa: no se especifican licencia del adaptador, idiomas soportados, pipeline ni resultados de benchmarks. La atribución de licencia Apache 2.0 mencionada en la model card aplica únicamente al modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Gemma 4; solo capas de lenguaje |
| Parametros totales | no disponible (adaptador de bajo rango sobre Gemma-4-E4B-it) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (visión), INT8 (prefill), INT4 (decode) en la receta compilada; pesos del adaptador en safetensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el adaptador; Apache 2.0 para el modelo base google/gemma-4-E4B-it |
| Formato de pesos | safetensors (PEFT/LoRA); librería peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado exclusivamente a las capas de lenguaje del modelo google/gemma-4-E4B-it. El codificador de visión nativo de Gemma 4 no se modifica, de modo que las capacidades visuales del modelo base se conservan tal cual. El repositorio contiene los pesos del adaptador y su configuración (adapter_config.json); los pesos base deben descargarse por separado.

No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens, la composición de las muestras ni si se empleó RLHF o DPO. La model card indica únicamente que el adaptador fue entrenado por SiMa.ai para comprensión de escenas de aparcamiento y que la política de preprocesado de imagen se documenta en preprocessing_policy.json, con entrada de imagen de 288 × 864 (alto × ancho). La receta de despliegue compilada asociada (Gemma-4-E4B-it-parking-assist-a16w8-4) utiliza BF16 en visión, INT8 en prefill e INT4 en decode, y no es un checkpoint GPTQ pre-cuantizado.

## Capacidades

- Comprensión de escenas de aparcamiento: interpretación de imágenes de plazas, vehículos y conteo de plazas libres u ocupadas, según la model card.
- Capacidades multimodales heredadas del modelo base Gemma 4 (visión + lenguaje), no alteradas por el adaptador.
- Generación de texto y respuestas en lenguaje natural orientadas a asistencia al conductor o al sistema de infoentretenimiento.
- Integración con el pipeline de compilación LLiMa 0.6.1 con configuración LoRA habilitada.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia al aparcamiento en vehículo: el adaptador analiza la imagen de la cámara y responde a preguntas sobre disponibilidad de plazas, integrándose en el sistema de infoentretenimiento Palette IVI de SiMa.ai.
- Demostración de especialización eficiente con LoRA: sirve como ejemplo reproducible de cómo adaptar un modelo multimodal de gran tamaño a una tarea vertical con un adaptador de 0,1 GB y rank 16.
- Evaluación de despliegue en hardware de borde: la receta compilada con INT8 en prefill e INT4 en decode permite probar el modelo en plataformas con presupuesto de memoria reducido.
- Conteo de plazas en escenas controladas: útil para validar pipelines de visión en cámaras de aparcamiento con encuadres y prompts acotados, tal como advierte la model card.
- Prototipado de funciones ADAS de bajo coste: base para experimentar con asistentes de aparcamiento en entornos de simulación o vehículos de prueba.
- Investigación en adaptadores multimodales: referencia para estudiar el efecto de LoRA solo en capas de lenguaje sobre tareas visoespaciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,1 GB y los pesos base de Gemma-4-E4B-it deben descargarse aparte.
- GPU recomendadas: no disponible; la receta compilada apunta a despliegue con BF16 en visión, INT8 en prefill e INT4 en decode, compatible con hardware de borde con soporte para esas precisiones.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: compilación con LLiMa 0.6.1 y configuración LoRA habilitada (--lora_name parking_assist --lora_path); descarga con hf download. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simaai/Gemma-4-E4B-it-parking-assist-LoRA | Adaptador LoRA sobre Gemma-4-E4B-it | no disponible (adaptador 0,1 GB) | no disponible | no disponible (base Apache 2.0) | Hugging Face, 40 descargas |
| google/gemma-4-E4B-it | Modelo base multimodal | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Gemma-4-E4B-it-parking-assist-a16w8-4 | Receta compilada del mismo adaptador | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Los conteos de plazas dependen del encuadre de la escena y de los prompts; la model card lo advierte explícitamente.
- Uso previsto para demostración y evaluación, no para producción sin validación adicional.
- Licencia del adaptador no especificada; la licencia Apache 2.0 solo aplica al modelo base de Google.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Riesgo de alucinación en conteos y descripciones de escenas no verificado con benchmarks públicos.
- Requiere descargar los pesos base por separado y compilar con LLiMa 0.6.1 y configuración LoRA; no es un checkpoint autónomo.
- Entrada de imagen fijada en 288 × 864 (alto × ancho) según la política de preprocesado; otros tamaños pueden degradar el rendimiento.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/simaai/Gemma-4-E4B-it-parking-assist-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Receta compilada: https://huggingface.co/simaai/Gemma-4-E4B-it-parking-assist-a16w8-4
- Demo Palette IVI: https://github.com/SiMa-ai/demo-palette-ivi

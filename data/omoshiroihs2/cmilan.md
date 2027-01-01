# Omoshiroihs2/cmilan

## Resumen

Omoshiroihs2/cmilan es un adaptador LoRA de tipo DreamBooth para generación de texto a imagen, entrenado sobre el modelo base Krea 2 RAW (krea/Krea-2-Raw) y pensado para ser usado con Krea 2 Turbo. El repositorio, publicado por el usuario Omoshiroihs2 con licencia Apache 2.0, ocupa 1,0 GB y se distribuye en formato compatible con la librería diffusers. Su propósito es fijar un concepto visual concreto —una mujer identificada por el token de activación «cmilan, a woman»— de modo que la tubería Krea2Pipeline pueda generar imágenes coherentes de ese sujeto en distintas escenas.

El adaptador no es un modelo independiente: requiere cargar primero Krea-2-Turbo (o el modelo base sobre el que se entrenó) y acto seguido aplicar los pesos LoRA. La model card indica que las muestras de ejemplo se generaron con 8 pasos de inferencia y guidance_scale a 0.0, lo que sitúa el uso típico dentro de un flujo de generación rápida con modelos destilados.

Su relevancia es limitada pero clara: se trata de un LoRA de nicho, con 0 descargas y 0 likes en el momento de la consulta, útil para quien necesite reproducir un personaje o rostro concreto en un pipeline de difusión basado en Krea 2 sin reentrenar el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de difusión texto a imagen (base Krea 2 RAW) |
| Parámetros totales | No disponible (el repo ocupa 1,0 GB; no se desglosa el número de parámetros del adaptador) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de generación de imagen; no se especifica longitud de prompt máxima) |
| Tipos de cuantización | No disponible (los pesos se distribuyen en el formato nativo de diffusers, presumiblemente bfloat16; no se listan variantes cuantizadas) |
| Idiomas soportados | No disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Compatible con diffusers (carga mediante `load_lora_weights`); no se indica GGUF ni safetensors explícitamente |

## Arquitectura y entrenamiento

El artefacto es un LoRA (Low-Rank Adaptation) de tipo DreamBooth aplicado sobre Krea 2 RAW, un modelo de difusión texto a imagen. El entrenamiento se realizó con el modelo base en su variante RAW y las inferencias de muestra se ejecutaron sobre Krea 2 Turbo con 8 pasos y guidance_scale 0.0. El token de activación definido por el autor es «cmilan, a woman», que debe incluirse en el prompt para invocar el concepto aprendido.

No se dispone de información sobre el número de imágenes de entrenamiento, el número de pasos, la tasa de aprendizaje, el rango del LoRA ni la composición del dataset. Tampoco se documenta el uso de técnicas de regularización, prior preservation u optimizaciones adicionales. La model card únicamente incluye tres prompts de ejemplo con sus imágenes de salida correspondientes (muestras `sample_0.png`, `sample_1.png` y `sample_2.png`).

## Capacidades

- Generación de imágenes fotorrealistas de un sujeto concreto identificado por el token «cmilan, a woman».
- Control de escena mediante prompt en lenguaje natural: interior sobre mesa de madera, exterior sobre hierba, primer plano sobre fondo plano.
- Integración con la tubería `Krea2Pipeline` de diffusers mediante `load_lora_weights`.
- Compatibilidad con el modo de inferencia rápida de Krea 2 Turbo (8 pasos, guidance_scale 0.0).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.
- No se documenta soporte de control de composición, inpainting, img2img ni controlnet.

## Casos de uso

- Generación de retratos consistentes de un personaje: el LoRA fija la identidad de «cmilan, a woman» y permite generar variaciones en distintas poses y escenarios manteniendo el parecido, algo útil para prototipado de personajes o storyboards.
- Creación de material visual para ficción o cómic: al invocar siempre el mismo token, se obtienen ilustraciones coherentes del personaje a lo largo de varias viñetas sin reentrenar el modelo.
- Pruebas de concepto en pipelines de difusión: sirve como ejemplo reproducible de cómo aplicar un LoRA DreamBooth sobre Krea 2 con la API de diffusers en 8 pasos.
- Generación de avatares o imágenes de perfil: los prompts de primer plano sobre fondo plano permiten obtener retratos limpios para uso interno o maquetas.
- Experimentación académica con adaptadores de bajo rango: el repositorio es un caso de estudio de un LoRA de 1,0 GB sobre un modelo RAW, útil para comparar coste y fidelidad frente a fine-tuning completo.
- Integración en demostraciones de inferencia rápida: al funcionar sobre Krea 2 Turbo con guidance_scale 0.0 y 8 pasos, encaja en entornos donde prima la latencia sobre el detalle fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (FID, CLIP score, similitud facial ni comparativas cuantitativas) y únicamente presenta tres imágenes de muestra generadas con el adaptador.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa 1,0 GB en disco, pero la inferencia requiere además cargar el modelo base Krea 2 (RAW o Turbo), cuyo tamaño no se detalla en la información proporcionada.
- GPU recomendadas: no disponibles. La model card solo indica `torch_dtype=torch.bfloat16` y `.to("cuda")`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; depende de los requisitos del modelo base Krea 2, que no se documentan aquí.
- Opciones de despliegue: diffusers con `Krea2Pipeline` es la única vía documentada. No se mencionan vLLM (no aplica a difusión), llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se sabe que las muestras se generaron con 8 pasos de inferencia sobre Krea 2 Turbo, pero no se reportan tiempos ni imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Omoshiroihs2/cmilan | LoRA DreamBooth sobre Krea 2 RAW | No disponible (repo de 1,0 GB) | No aplica | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| krea/Krea-2-Raw | Modelo base de difusión texto a imagen | No disponible en la información | No disponible | No disponible | No indicada en la información | Hugging Face (referenciado como base) |
| krea/Krea-2-Turbo | Variante destilada de Krea 2 | No disponible en la información | No disponible | No disponible | No indicada en la información | Hugging Face (usado en los ejemplos) |

No se dispone de datos suficientes para comparar el LoRA con otros adaptadores DreamBooth de la misma categoría (por ejemplo, LoRAs sobre SDXL o Flux), ya que la información proporcionada no incluye métricas ni modelos alternativos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al tratarse de un LoRA entrenado sobre un sujeto concreto, puede heredar los sesgos del dataset de entrenamiento y del modelo base Krea 2, pero no se detallan.
- Riesgo de alucinación: no aplica en el sentido textual; en generación de imagen el riesgo es de artefactos, deformaciones anatómicas o pérdida de identidad cuando el prompt se aleja de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: los prompts de ejemplo están en inglés y no se documenta soporte multilingüe. El token de activación «cmilan, a woman» debe reproducirse literalmente para invocar el concepto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Krea 2 RAW/Turbo debe verificarse por separado, ya que el adaptador no puede usarse sin él.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; el autor no documenta el dataset ni el proceso de entrenamiento, lo que dificulta evaluar la calidad y la reproducibilidad. El uso de guidance_scale 0.0 y 8 pasos está pensado para Krea 2 Turbo, no necesariamente para Krea 2 RAW.
- El adaptador no es un modelo autónomo: requiere descargar y cargar Krea 2 y la librería diffusers con soporte para `Krea2Pipeline`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omoshiroihs2/cmilan
- Modelo base Krea 2 RAW: https://huggingface.co/krea/Krea-2-Raw
- Modelo Krea 2 Turbo (usado en los ejemplos de la model card): https://huggingface.co/krea/Krea-2-Turbo
- Librería diffusers: https://github.com/huggingface/diffusers

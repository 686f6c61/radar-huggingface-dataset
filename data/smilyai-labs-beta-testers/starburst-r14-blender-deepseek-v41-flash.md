# Smilyai-labs-beta-testers/starburst-r14-blender-deepseek-v41-flash

## Resumen

Starburst r14 Blender DeepSeek V4.1 Flash es un modelo derivado de DeepSeek-V4.1-Flash, publicado por el colectivo Smilyai-labs-beta-testers en Hugging Face. Se trata de un ajuste fino (fine-tuning) especializado en la generación de código Python para Blender, concretamente mediante la API `bpy`, orientado a la automatización de tareas de modelado, scripting de escenas y generación de add-ons. El modelo se distribuye en formato safetensors con pesos en fp16 y un tamaño de repositorio de 38,6 GB, lo que sugiere una arquitectura Mixture-of-Experts (MoE) heredada del modelo base.

El modelo parte de DeepSeek-V4.1-Flash y ha sido sometido a un proceso de fusión de LoRA (lora-merged), lo que indica que el especializado se construyó entrenando adaptadores de bajo rango sobre el modelo base y posteriormente fusionándolos en los pesos finales. Su relevancia radica en que aborda un nicho muy concreto: la generación de código Blender correcto y ejecutable, un dominio donde los modelos generalistas suelen fallar por la complejidad y la evolución constante de la API `bpy`.

El acceso al modelo está restringido (gated) y la licencia es la licencia propia de DeepSeek (deepseek-license), por lo que su uso comercial requiere revisar los términos asociados. El modelo está etiquetado únicamente para inglés, aunque el código Python y la API `bpy` son independientes del idioma natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de DeepSeek-V4.1-Flash |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | en |
| Licencia | deepseek-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es DeepSeek-V4.1-Flash, un modelo Mixture-of-Experts según la etiqueta `mixture-of-experts` del repositorio. El modelo derivado se ha obtenido mediante fine-tuning con LoRA y posterior fusión de los adaptadores (lora-merged) en los pesos base, lo que da como resultado un checkpoint único en fp16 listo para inferencia sin necesidad de cargar adaptadores por separado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de fine-tuning, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal. El foco del ajuste es el dominio de Blender y la API `bpy`, con etiquetas que apuntan a generación de código Python específico para scripting 3D.

## Capacidades

- Generación de código Python para Blender usando la API `bpy`.
- Automatización de tareas de modelado, escenas, materiales y renderizado mediante scripts.
- Generación de add-ons y operadores personalizados de Blender.
- Razonamiento y generación de código general heredados del modelo base DeepSeek-V4.1-Flash.
- Soporte de tool calling y function calling heredado del modelo base (no documentado específicamente para este ajuste).
- Capacidad de agente y razonamiento multi-paso (heredada del base, no verificada en este checkpoint).
- Capacidades multilingües limitadas al inglés según la etiqueta del repositorio.

## Casos de uso

- Generación de scripts de modelado procedural: el modelo puede producir código `bpy` que cree mallas, modifique geometría o aplique modificadores a partir de una descripción en lenguaje natural, lo que acelera la creación de assets repetitivos en pipelines de producción 3D.
- Automatización de escenas y renderizado: útil para generar scripts que configuren cámaras, iluminación, materiales y ajustes de render (Cycles/Eevee) de forma reproducible, integrables en pipelines de CI para validar escenas.
- Desarrollo de add-ons de Blender: el ajuste en `bpy` facilita la generación de operadores, paneles y propiedades personalizadas, reduciendo el tiempo de desarrollo de extensiones internas para estudios.
- Asistencia en scripting dentro de Blender: integrable como asistente que sugiere y corrige código `bpy` en el editor de texto de Blender o en un IDE externo con acceso a la API.
- Conversión y limpieza de assets: generación de scripts para importar, normalizar y exportar modelos entre formatos (FBX, glTF, OBJ) con reglas de nomenclatura y organización de colecciones.
- Generación de utilidades de geometría: scripts para operaciones como remallado, decimación, aplicación de UVs o generación de LODs, aprovechando el conocimiento del modelo sobre la API de Blender.
- Educación y prototipado: útil para que artistas técnicos aprendan a escribir scripts `bpy` a partir de ejemplos generados y ejecutables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 38,6 GB en fp16, por lo que se requiere al menos ~40 GB de VRAM para cargar los pesos completos en fp16. Con cuantización a 8 bits se reduciría a ~20 GB y a 4 bits a ~10 GB, aunque no se distribuyen versiones cuantizadas oficiales.
- GPU recomendadas: A100 40GB/80GB, H100, o configuraciones multi-GPU para fp16 completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en fp16; sería necesario cuantizar a 8 o 4 bits para intentar cargarlo en una 4090 o en GPUs con 24 GB o más.
- Opciones de despliegue: vLLM, TGI o llama.cpp (si se generan cuantizaciones GGUF a partir de los safetensors); Ollama requeriría una conversión previa a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Starburst r14 Blender DeepSeek V4.1 Flash | no disponible (repo 38,6 GB fp16) | no disponible | Código Python para Blender (`bpy`) | deepseek-license | Gated en Hugging Face |
| DeepSeek-V4.1-Flash (base) | no disponible | no disponible | Modelo generalista MoE | deepseek-license | Público en Hugging Face |
| Modelos generalistas de código (p. ej. Qwen-Coder, DeepSeek-Coder) | variable | variable | Generación de código general | variable (Apache/MIT/etc.) | Público |

La comparativa se limita al modelo base y a modelos generalistas de código, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de este checkpoint para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- Licencia deepseek-license: revisar los términos antes de cualquier uso comercial; la etiqueta "other" en Hugging Face indica que no es una licencia estándar abierta.
- Idioma: etiquetado únicamente para inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación en código: como todo modelo generativo, puede producir llamadas a la API `bpy` inexistentes o con firmas incorrectas; se recomienda validar el código generado antes de ejecutarlo.
- Especialización estrecha: el ajuste está orientado a Blender y `bpy`, por lo que su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento del ajuste frente al base ni frente a alternativas.
- Tamaño del repositorio (38,6 GB en fp16): requiere hardware de gama alta o cuantización para su despliegue.
- Sin información sobre el dataset de entrenamiento: no se puede evaluar el sesgo ni la cobertura de la API `bpy` versiones concretas de Blender.

## Enlaces

- Hugging Face: https://huggingface.co/Smilyai-labs-beta-testers/starburst-r14-blender-deepseek-v41-flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash

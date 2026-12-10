# ThakiCloud/Qwen-Image-2.1-FewStep-v0.1

## Resumen

Qwen-Image-2.1-FewStep-v0.1 es un conjunto de dos adaptadores LoRA de destilación few-step para el modelo de generación de imágenes Qwen-Image-2.1, desarrollado por ThakiCloud. Su objetivo es reducir el coste de inferencia de un modelo de difusión de 7B parámetros desde las 40 pasos de la receta oficial hasta 8 o 5 pasos, manteniendo o mejorando la calidad percibida y sin necesidad de classifier-free guidance (CFG). Se publica como adaptador ligero sobre el pipeline original de diffusers, sin modificar los pesos del modelo base.

La relevancia práctica es directa: el modelo base emplea una arquitectura DiT de flujo único (single-stream DiT) de 7B parámetros junto con un codificador de texto Qwen3-VL-8B, lo que implica un coste computacional elevado por imagen. Estos adaptadores de rango 64 se cargan sobre el pipeline sin cambios y permiten generar imágenes a 1024² en una fracción de los pasos, lo que abarata el despliegue en producción y reduce la latencia por imagen.

El método de destilación es DMD2 (Distribution Matching Distillation) con simulación hacia atrás sobre el calendario sigma de despliegue, sin término GAN. Los adaptadores están entrenados únicamente para text-to-image; las capacidades de edición del modelo base no han sido verificadas con el adaptador cargado. La licencia heredada es la Qwen Research License, de uso no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT single-stream de 7B parámetros (base Qwen-Image-2.1) + codificador de texto Qwen3-VL-8B |
| Parámetros totales | No disponible (adaptador LoRA de rango 64; el modelo base es de 7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | No disponible en la ficha; los prompts de entrenamiento incluyen inglés, coreano y chino |
| Licencia | Qwen Research License (no comercial), heredada del modelo base |
| Formato de pesos | safetensors (dos ficheros de 335 MB cada uno) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen-Image-2.1, un modelo de difusión basado en un DiT single-stream de 7B parámetros que utiliza un codificador de texto Qwen3-VL-8B. Los LoRA tienen rango 64 y se insertan en los módulos `attn.to_q`, `attn.to_k`, `attn.to_v`, `attn.to_out.0`, `img_mlp.gate_layer`, `img_mlp.proj` e `img_mlp.out` de los 32 bloques del transformer. El entrenamiento emplea DMD2 con simulación hacia atrás sobre el calendario sigma de despliegue, actualizaciones de fake-score a dos escalas temporales y sin término GAN, con 1.200 actualizaciones del generador, batch global de 4 y resolución de 1024².

El conjunto de prompts de entrenamiento consta de unas 33.000 muestras: prompts detallados al estilo FLUX (licencia MIT), prompts cortos al estilo SD y prompts sintéticos de renderizado de texto en inglés, coreano y chino (el 8% de las extracciones para el adaptador de 8 pasos). Los objetivos de destilación son las propias salidas del modelo base, sin imágenes externas. El adaptador de 8 pasos usa la lista sigma del scheduler base con su desplazamiento dinámico a 1024² (exp(μ)=2.0) aplicado sobre una rejilla uniforme; el de 5 pasos emplea su propia lista sigma. Ambos se ejecutan sin CFG (`true_cfg_scale` = 1) y sin prompt negativo.

## Capacidades

- Generación de imágenes text-to-image a 1024² con 8 o 5 pasos de inferencia.
- Renderizado de texto en imagen con alta fidelidad en la evaluación interna (OCR exacto del 99% en el conjunto de prueba de renderizado de texto).
- Soporte multilingüe de prompts en la fase de entrenamiento: inglés, coreano y chino.
- Funcionamiento sin CFG, lo que elimina el coste del doble paso del modelo base.
- Carga como LoRA sobre el pipeline `QwenImage21Pipeline` de diffusers sin modificar los pesos base.
- Compatibilidad con fusión de LoRA (`fuse_lora()`) y compilación del transformer para reducir latencia.
- No verificado: edición de imágenes con referencias múltiples (el modelo base la soporta, pero el adaptador solo se entrenó y evaluó en T2I).
- No soporta tool calling ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Generación de ilustraciones y contenido visual en producción: el adaptador de 8 pasos permite generar imágenes a 1024² con una calidad de PickScore superior a la receta oficial de 40 pasos, reduciendo el coste por imagen en pipelines de contenido editorial o marketing.
- Renderizado de texto en carteles y materiales gráficos: con un OCR exacto del 99% en el conjunto de evaluación, es adecuado para generar rótulos, carteles y banners donde el texto debe aparecer legible y correcto.
- Prototipado rápido de conceptos visuales: el adaptador de 5 pasos minimiza el tiempo por imagen, útil en herramientas interactivas donde el usuario itera sobre prompts y necesita respuesta casi inmediata.
- Generación de assets para videojuegos o aplicaciones: la ventana de 1024² y la carga ligera del LoRA permiten integrarlo en flujos de generación por lotes con requisitos de throughput altos.
- Investigación en destilación de modelos de difusión: el repositorio documenta el método DMD2 con simulación hacia atrás y las listas sigma, lo que lo convierte en una referencia reproducible para estudiar few-step distillation.
- Generación multilingüe de imágenes con texto en coreano o chino: los prompts de entrenamiento incluyen estos idiomas, lo que lo hace útil para mercados de Asia Oriental en campañas localizadas.
- Despliegue en infraestructura con GPUs de gama alta: al requerir el modelo base de 7B más el codificador de 8B, encaja en servidores con B200, H100 o A100 para servicios de generación de imágenes a escala.

## Benchmarks y rendimiento

Evaluación sobre 500 prompts a 1024² con la misma semilla por prompt: PartiPrompts (200, estratificado), DrawBench (200) y renderizado de texto (100, en/ko/zh). PickScore y CLIP-H son medias sobre las 500 imágenes; el OCR se mide en el subconjunto de texto, transcrito por Qwen3-VL-8B.

| Modelo | Pasos | PickScore | CLIP-H | OCR exacto | OCR CER | Victoria PickScore vs Pruna |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1 (receta oficial) | 40 | 22,31 | 35,02 | 95% | 3,2% | — |
| Qwen-Image-2.1 sin adaptador | 8 | 21,47 | 34,24 | 81% | 9,6% | 17% |
| PrunaAI/Pruna-Qwen-Image-2.1 | 8 | 22,02 | 35,00 | 91% | 4,4% | — |
| Este repo, 8 pasos | 8 | 22,47 | 34,66 | 99% | 0,5% | 68% |
| Qwen-Image-2.1 sin adaptador | 5 | 21,35 | 34,29 | 82% | 10,2% | 14% |
| PrunaAI/Pruna-Qwen-Image-2.1 | 5 | 21,94 | 35,10 | 87% | 6,2% | — |
| Este repo, 5 pasos | 5 | 22,34 | 34,35 | 99% | 0,1% | 69% |

- 8 pasos vs Pruna 8 pasos: PickScore +0,46 (IC bootstrap del 95%: +0,38 a +0,53).
- 8 pasos vs base de 40 pasos: PickScore +0,16 (IC +0,09 a +0,23), tasa de victoria por prompt del 59%.
- Punto débil: CLIP-H entre 0,3 y 0,8 por debajo de Pruna y del base. En PartiPrompts el adaptador de 8 pasos empata con Pruna (32,95 vs 32,93); la diferencia proviene de DrawBench y del subconjunto de texto.
- Velocidad (una NVIDIA B200, 1024², batch 1, bf16, tiempo de pared por imagen incluyendo codificación de texto y decodificación VAE, mediana de 20 tras warm-up): los datos de la tabla de velocidad están truncados en la información disponible; no se dispone de los valores numéricos de segundos por imagen ni de la comparación con los 40 pasos.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 335 MB por fichero, pero requiere cargar el modelo base Qwen-Image-2.1 (DiT de 7B) y el codificador de texto Qwen3-VL-8B, lo que domina el consumo de VRAM.
- VRAM estimada para inferencia del modelo base en bf16: no disponible de forma explícita; por el tamaño de los componentes (7B + 8B) se sitúa en el rango de decenas de GB, lo que descarta GPUs de consumo para el pipeline completo sin cuantización.
- GPU recomendadas: NVIDIA B200 (usada en las mediciones de velocidad), H100 y A100 para el pipeline completo en bf16.
- En GPU de consumo: no hay datos que confirmen que el pipeline completo quepa en una RTX 4090; el adaptador por sí solo no reduce el requisito del modelo base.
- Opciones de despliegue: diffusers con `QwenImage21Pipeline`, carga del LoRA mediante `load_lora_weights`, fusión con `fuse_lora()` y compilación del transformer para la ruta más rápida. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: medidos en una B200 a 1024² con batch 1, pero los valores concretos no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Pasos | PickScore | CLIP-H | OCR exacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (8 pasos) | 8 | 22,47 | 34,66 | 99% | Qwen Research (no comercial) | Hugging Face, diffusers |
| PrunaAI/Pruna-Qwen-Image-2.1 | 8 | 22,02 | 35,00 | 91% | No disponible en la información | Hugging Face |
| Qwen-Image-2.1 base (receta oficial) | 40 | 22,31 | 35,02 | 95% | Qwen Research (no comercial) | Hugging Face, diffusers |
| Este repo (5 pasos) | 5 | 22,34 | 34,35 | 99% | Qwen Research (no comercial) | Hugging Face, diffusers |
| PrunaAI/Pruna-Qwen-Image-2.1 | 5 | 21,94 | 35,10 | 87% | No disponible en la información | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y al adaptador de PrunaAI, que son los únicos términos de comparación presentes en la información disponible.

## Limitaciones y advertencias

- Solo text-to-image: el adaptador no se entrenó ni evaluó para edición de imágenes con referencias múltiples; la calidad de edición con el adaptador cargado no está verificada.
- Los números de OCR son parcialmente in-distribution: los 100 prompts de evaluación de renderizado de texto son combinaciones retenidas de portador, estilo y palabra, pero comparten plantillas y vocabulario con los prompts de entrenamiento. Falta una medición out-of-distribution (LongText-Bench).
- CLIP-H inferior al base y a Pruna en 0,3-0,8 puntos, lo que indica un alineamiento prompt-imagen algo peor; PickScore premia el mayor contraste que tiende a producir DMD, por lo que ambas métricas deben leerse juntas.
- Entrenado únicamente a 1024²; otras resoluciones no han sido probadas.
- Licencia Qwen Research License, no comercial, heredada del modelo base: restringe el uso comercial del adaptador y del modelo base.
- Riesgo de sesgos y alucinaciones visuales inherente al modelo base y a los datos de entrenamiento; no se documentan evaluaciones de sesgo en la información disponible.
- Requiere desactivar el desplazamiento dinámico del scheduler base (`use_dynamic_shifting=False`, `shift=1.0`) para no aplicar el desplazamiento dos veces; un uso incorrecto degrada la calidad.
- No se debe usar prompt negativo ni `true_cfg_scale` distinto de 1 con estos adaptadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Colección de destilación few-step: https://huggingface.co/collections/ThakiCloud/qwen-image-21-few-step-distillation-6ab84f9aeaeed75d3a78e38a
- Model card en coreano: https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1/blob/main/MODEL_CARD.ko.md
- Adaptador de comparación (PrunaAI): https://huggingface.co/PrunaAI/Pruna-Qwen-Image-2.1
- Licencia: https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1/blob/main/LICENSE

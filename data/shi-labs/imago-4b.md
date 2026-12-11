# shi-labs/Imago-4B

## Resumen

Imago-4B es un modelo de generación de imágenes texto-a-imagen desarrollado por SHI-Labs, resultado de un post-entrenamiento mediante aprendizaje por refuerzo (RL) sobre el modelo base FLUX.2-klein-base-4B de Black Forest Labs. Se trata de un transformer DiT (Diffusion Transformer) afinado con parámetros completos, no un LoRA ni un adaptador, orientado específicamente a mejorar la generación visual composicional: relaciones espaciales, atributos múltiples y coherencia entre objetos en escenas complejas.

El modelo aborda uno de los problemas clásicos de los modelos de difusión: la dificultad para respetar composiciones complejas descritas en el prompt (por ejemplo, varias entidades con atributos cruzados y relaciones espaciales precisas). Según la model card, Imago-4B obtiene una puntuación media de 82,7 frente a 73,8 del modelo base en un conjunto de ocho benchmarks evaluados con un juez Kimi-K2.6, lo que supone una mejora sustancial en tareas de composición.

Con aproximadamente 3.875 millones de parámetros (3,87B) y pesos en safetensors de tipo bfloat16, el modelo se distribuye como pesos del transformer DiT que deben cargarse junto con el pipeline base Flux2KleinPipeline de diffusers. La licencia no está declarada en la información disponible, lo que constituye un punto crítico antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), derivada de FLUX.2-klein-base-4B |
| Parametros totales | 3.875.544.576 (aproximadamente 3,87B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors) + config.json |
| Libreria | diffusers |
| Tamano del repo | 16,1 GB |
| Modelo base | black-forest-labs/FLUX.2-klein-base-4B |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

Imago-4B es un transformer de difusión (DiT) de aproximadamente 3,87B de parámetros inicializado desde FLUX.2-klein-base-4B y post-entrenado con parámetros completos mediante aprendizaje por refuerzo. El entrenamiento sigue una receta de dos etapas secuenciales: primero 500 pasos sobre el conjunto Imago-Short y después 500 pasos sobre Imago-Long, con una tasa de aprendizaje de 1e-6. La recompensa proviene de un modelo juez zero-shot Qwen3.5-9B (ProbScore), es decir, no se emplea un reward model entrenado específicamente para la tarea.

El algoritmo de RL es DiffusionNFT con Tree Sampling (muestreo en el rango t entre 0,8 y 1,0), DAVE (aplicado en los bloques 14 y 25) y NormReg con beta=0,07. Destaca que el entrenamiento prescinde de CFG (classifier-free guidance) y de penalización KL, lo que simplifica el proceso y evita el coste computacional asociado al doble pase del guidance. La innovación principal es aplicar RL directo sobre un DiT de difusión para optimizar la fidelidad composicional respecto al prompt, en lugar de recurrir a fine-tuning supervisado con pares imagen-texto.

## Capacidades

- Generación de imágenes texto-a-imagen de alta fidelidad a partir de prompts descriptivos en lenguaje natural.
- Generación composicional mejorada: relaciones espaciales, atributos cruzados entre objetos y escenas con múltiples entidades.
- Soporte de múltiples estilos artísticos y relaciones de aspecto, desde 21:9 hasta 9:21 según la model card.
- Generación condicionada por semilla (generator con manual_seed), lo que permite reproducibilidad.
- Control del número de pasos de inferencia (por ejemplo, 50 pasos) y de la escala de guidance (por ejemplo, 4.0).
- Integración nativa con diffusers mediante Flux2KleinPipeline y Flux2Transformer2DModel.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni modo thinking; es un modelo puramente generativo de imágenes.

## Casos de uso

- Ilustración editorial y conceptual: generar imágenes que respeten descripciones densas con varios elementos y relaciones espaciales, aprovechando la mejora composicional medida en T2I-CompBench y SpatialGenEval.
- Diseño de producto y mockups: crear escenas con objetos, materiales y disposición espacial concretos a partir de especificaciones textuales detalladas.
- Storyboarding y previsualización audiovisual: producir fotogramas con relaciones de aspecto cinematográficas (21:9) y coherencia de escena para equipos de preproducción.
- Generación de assets para videojuegos: crear concept art de entornos y objetos con atributos bien definidos, usando semillas fijas para mantener consistencia entre iteraciones.
- Publicidad y marketing: generar variantes de una misma composición cambiando atributos del prompt, con control de estilo y formato.
- Investigación en generación visual: servir como punto de partida para experimentos de RL sobre modelos de difusión, dado que el código de entrenamiento y la infraestructura de evaluación (ImgEval) son públicos.
- Evaluación comparativa de modelos T2I: utilizar los benchmarks reportados (T2I-CompBench, TIIF-Bench, SpatialGenEval, T2I-CoReBench, LPD-Bench, Arena-T2I-Hard, LongBench-T2I, DrawBench) como referencia para medir mejoras composicionales.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados con juez Kimi-K2.6:

| Modelo | Media | T2I-CompBench | TIIF-Bench | SpatialGenEval | T2I-CoReBench | LPD-Bench | Arena-T2I-Hard | LongBench-T2I | DrawBench PickScore |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Imago-4B | 82,7 | 4,09 | 84,7 | 80,9 | 88,7 | 93,0 | 80,0 | 3,50 | 22,8 |
| FLUX.2-Klein-Base (4B) | 73,8 | 3,84 | 77,1 | 71,6 | 77,2 | 88,8 | 67,7 | 2,88 | 22,4 |

La mejora media es de 8,9 puntos. Los mayores incrementos se observan en Arena-T2I-Hard (+12,3), SpatialGenEval (+9,3) y T2I-CoReBench (+11,5), lo que es coherente con el objetivo declarado de mejorar la generación composicional. En DrawBench PickScore la diferencia es mínima (22,8 frente a 22,4). No se dispone de resultados de benchmarks adicionales fuera de los reportados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (aproximadamente 3,87B de parámetros), el transformer requiere en torno a 8 GB solo para pesos; sumando el codificador de texto y el VAE del pipeline base, se estima un consumo total en el rango de 12-16 GB, aunque no se documenta una cifra oficial.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) debería ser suficiente para inferencia en bfloat16 a 1024x1024.
- GPU de consumo: probablemente viable en RTX 4090 y RTX 3090 (24 GB); en GPUs de 16 GB o menos podría requerir cuantización u offloading, no documentado.
- Opciones de despliegue: diffusers con Flux2KleinPipeline (soporte oficial). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. La configuración de ejemplo usa 50 pasos de inferencia y guidance_scale 4.0.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Media benchmark (juez Kimi-K2.6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imago-4B | 3,87B | DiT + RL post-training | 82,7 | no disponible | Hugging Face (diffusers) |
| FLUX.2-Klein-Base-4B | aproximadamente 4B | DiT base | 73,8 | no disponible | Hugging Face (diffusers) |
| Otros modelos T2I comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con su modelo base FLUX.2-klein-base-4B, sobre el que mejora en todos los benchmarks reportados. No se dispone de datos de otros modelos T2I de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede determinar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base FLUX.2-klein-base-4B antes de desplegar en producción.
- Dependencia del pipeline base: el repositorio solo contiene los pesos del transformer DiT; es necesario descargar el pipeline completo de Black Forest Labs, lo que añade requisitos de almacenamiento y VRAM.
- Evaluación con juez automático: los benchmarks se han medido con un juez Kimi-K2.6, no con evaluación humana; los resultados pueden no reflejar la percepción subjetiva de calidad.
- Riesgo de sesgos: no se documenta análisis de sesgos demográficos, culturales o de estilo; al heredar el modelo base, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Alucinación visual: como todo modelo generativo, puede producir elementos no solicitados o interpretar erróneamente atributos y relaciones espaciales en prompts ambiguos.
- Idiomas: no se especifican los idiomas soportados en los prompts; se recomienda validar el comportamiento en castellano antes de usarlo en producción.
- Sin cuantizaciones documentadas: no hay variantes GGUF, INT8 ni FP8 publicadas, lo que limita el despliegue en hardware de gama baja.
- Madurez: el repositorio tiene 62 descargas y 0 likes en el momento de la consulta; es un modelo reciente con poca validación comunitaria.
- Sin soporte de tool calling ni agentes: no es adecuado para tareas de razonamiento textual o interacción multi-turno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shi-labs/Imago-4B
- Paper (arXiv:2612.16496): https://arxiv.org/abs/2612.16496
- Project page: https://jialuo-li.github.io/Imago-Web/
- Codigo de entrenamiento: https://github.com/SHI-Labs/Imago
- Infraestructura de evaluacion (ImgEval): https://github.com/SHI-Labs/ImgEval
- Coleccion en Hugging Face: https://huggingface.co/collections/shi-labs/imago
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B

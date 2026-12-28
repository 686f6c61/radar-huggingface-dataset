# realrebelai/Kreamagine_LoRA

## Resumen

Kreamagine v1.0 (LoRA Edition) es una adaptación LoRA de tipo *adapter* sobre el modelo de difusión Krea-2-Turbo, publicada por RealRebelAI en Hugging Face. Su propósito es modificar el comportamiento estilístico del modelo base sin alterar su arquitectura ni su velocidad de inferencia nativa: introduce iluminación más agresiva, mayor contraste y un aumento de la densidad de microdetalle en superficies, tejidos, piel y follaje.

El LoRA se entrenó con un conjunto de datos compuesto por generaciones de Grok Imagine v0.9 y v1.0, lo que desplaza al modelo base desde una iluminación más neutra hacia un espacio cinematográfico de alto contraste. Según la model card, no requiere palabra de activación (*trigger word*): las peticiones neutras permanecen cercanas al comportamiento del base, mientras que las que incluyen lenguaje de iluminación o cinematografía aplican el estilo con más fuerza.

Es relevante porque demuestra cómo un adaptador de bajo rango puede reorientar el estilo de un modelo DiT destilado sin sacrificar su velocidad de generación en pocos pasos (8 pasos con CFG 1.0). El repositorio ocupa 0,2 GB y se distribuye en formato compatible con diffusers y ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre modelo base DiT Krea-2-Turbo |
| Parametros totales | no disponible (rango del LoRA no especificado; repo de 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generación de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (Krea 2 Community License Agreement, heredada del base; restringe uso comercial) |
| Formato de pesos | safetensors / adapter compatible con diffusers y ComfyUI (repo 0,2 GB) |

## Arquitectura y entrenamiento

Kreamagine no es un modelo completo, sino un LoRA (adaptador de bajo rango) montado sobre Krea-2-Turbo, un modelo de difusión basado en arquitectura DiT (Diffusion Transformer) y destilado para generar en muy pocos pasos. El adaptador modifica los pesos del base únicamente en la dirección del estilo objetivo, manteniendo intacta la estructura y la velocidad nativa del modelo original.

El entrenamiento se realizó sobre un dataset ensamblado a partir de generaciones de Grok Imagine v0.9 y v1.0. El resultado es un desplazamiento estilístico hacia luces clave más duras, mayor caída de luz, ratios de contraste más profundos y una mayor disposición a dejar zonas completamente negras o sobreexpuestas, junto con un incremento de microdetalle en estructuras finas. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables de forma estándar a un LoRA de difusión).

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el modelo base Krea-2-Turbo con el LoRA aplicado.
- Aplicación de un estilo cinematográfico de alto contraste con iluminación agresiva y mayor densidad de microdetalle.
- Control estilístico dinámico: las peticiones neutras se mantienen cerca del comportamiento del base; las que incluyen terminología de iluminación, cámara o cinematografía activan el estilo con más fuerza.
- No requiere palabra de activación: el estilo está integrado de forma limpia.
- Generación rápida por destilación del base: 8 pasos, CFG 1.0, sampler Euler, scheduler Simple, shift 1.15, resolución óptima de 1024 a 1536.
- Compatibilidad con diffusers y ComfyUI.
- Soporte de tool calling, agentes, razonamiento multilingüe, visión o audio: no disponible (no es un modelo de lenguaje; es un adaptador de imagen).

## Casos de uso

- Generación de arte conceptual y *key art*: usar el LoRA sobre Krea-2-Turbo para producir imágenes con iluminación dramática y alto contraste, aprovechando las recomendaciones de 8 pasos y CFG 1.0 para obtener resultados rápidos.
- Creación de *moodboards* cinematográficos: aplicar prompts con lenguaje de iluminación y cámara para obtener composiciones de aspecto fílmico con caídas de luz profundas y zonas en negro.
- Ilustración editorial y portadas: la mayor densidad de microdetalle en tejidos y superficies resulta adecuada para piezas que requieren textura fina y contraste marcado.
- Diseño de *assets* para videojuegos o producciones: generar variaciones estilísticas cohesivas sin necesidad de reentrenar el modelo base.
- Exploración de estilos en flujos de ComfyUI: integrar el adaptador en *pipelines* de nodos para comparar el comportamiento del base frente al estilo Kreamagine con los mismos prompts.
- Prototipado rápido en investigación de adaptadores LoRA: servir como ejemplo reproducible de cómo un adaptador de bajo rango reorienta el estilo de un DiT destilado sin cambiar su velocidad.
- Generación de fondos y texturas con contraste fuerte: útil para escenas que requieren superficies detalladas y zonas de sombra profunda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el LoRA; el adaptador ocupa 0,2 GB y se suma a los requisitos del modelo base Krea-2-Turbo (no detallados en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base Krea-2-Turbo.
- Opciones de despliegue: diffusers y ComfyUI (según los tags y la model card).
- Latencia y throughput: no disponibles; la model card indica 8 pasos de inferencia con CFG 1.0, sampler Euler y scheduler Simple, lo que reduce el coste respecto a modelos no destilados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kreamagine LoRA | LoRA sobre DiT | no disponible (adapter 0,2 GB) | no aplica | sin benchmarks publicados; 8 pasos, CFG 1.0 | other (Krea 2 Community License, uso comercial restringido) | Hugging Face (realrebelai/Kreamagine_LoRA) |
| Krea-2-Turbo (base) | DiT destilado | no disponible | no aplica | sin datos en esta información | Krea 2 Community License | krea/Krea-2-Turbo |
| Otros LoRA de estilo para difusión | LoRA | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas numéricas con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Licencia restrictiva: hereda la Krea 2 Community License Agreement del base, que restringe el uso comercial. Debe revisarse antes de cualquier despliegue en producción.
- CFG obligatorio a 1.0: al ser el base un modelo destilado sin classifier-free guidance, subir el CFG distorsiona la salida; además, los prompts negativos se ignoran a CFG 1.0.
- Ajustes sensibles: la model card recomienda 8 pasos, sampler Euler, scheduler Simple, shift 1.15 y resolución óptima de 1024 a 1536; desviarse puede degradar la calidad.
- El estilo no se aplica de forma uniforme: depende del prompt, de modo que peticiones neutras se acercan al comportamiento del base y las que usan lenguaje de iluminación o cinematografía aplican el estilo con más intensidad, lo que introduce variabilidad estilística.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado con generaciones de Grok Imagine v0.9 y v1.0, puede heredar sesgos presentes en esos datos.
- Riesgo de alucinación: no aplica en el sentido de un modelo de lenguaje; en imagen se traduce en artefactos o detalles inventados, no documentados en la información disponible.
- Idioma del prompt: no se especifica en la model card; los prompts en inglés son la referencia habitual de los ajustes recomendados.
- Repositorio sin descargas y con actualización reciente; no hay benchmarks ni evaluación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/realrebelai/Kreamagine_LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Documentación de diffusers: https://huggingface.co/docs/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI

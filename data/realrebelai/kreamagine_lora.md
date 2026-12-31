# realrebelai/Kreamagine_LoRA

## Resumen

Kreamagine LoRA (v1.0) es una adaptación de bajo rango (LoRA) del modelo de difusión Krea-2-Turbo de Krea AI, publicada por el usuario realrebelai en Hugging Face. Aplica una transferencia de estilo derivada de las generaciones de Grok Imagine v0.9 y v1.0 sobre la arquitectura DiT (Diffusion Transformer) del modelo base, con el objetivo de desplazar el aspecto visual hacia una iluminación más cinematográfica, con mayor contraste y densidad de microdetalle.

El adaptador no modifica la estructura ni la velocidad nativa del modelo base: se distribuye como fichero LoRA compatible con diffusers y ComfyUI, sin palabra de activación obligatoria. La colección acumula 572 descargas y 35 "likes" desde su creación el 31 de julio de 2026, con última actualización el 29 de diciembre de 2026 y un tamaño de repositorio de aproximadamente 0,2 GB.

Su interés práctico radica en que permite obtener un look más agresivo en iluminación y detalle sobre un modelo destilado de 8 pasos, sin necesidad de reentrenar ni sustituir el modelo base, lo que reduce el coste de inferencia y de almacenamiento para pipelines de generación de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un Diffusion Transformer (DiT) |
| Parametros totales | No disponible (el adaptador ocupa ~0,2 GB en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de generación de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en texto; el autor no declara idiomas) |
| Licencia | other (hereda los términos del modelo base de Krea AI) |
| Formato de pesos | No disponible explícitamente; compatible con diffusers y ComfyUI |

## Arquitectura y entrenamiento

Kreamagine es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se suman a los pesos del modelo base Krea-2-Turbo. El modelo base es un Diffusion Transformer (DiT) destilado que funciona en 8 pasos de muestreo y sin classifier-free guidance, por lo que el adaptador no altera la arquitectura ni el proceso de muestreo, solo el comportamiento estilístico de la denoising network.

El adaptador se entrenó con un conjunto de datos ensamblado a partir de generaciones de Grok Imagine v0.9 y v1.0. Según la model card, el estilo resultante es dinámico y no está "horneado" de forma uniforme: los prompts neutros o descriptivos permanecen cercanos al comportamiento del base, mientras que los prompts que incorporan lenguaje de iluminación o cinematografía empujan el estilo con más fuerza. No se proporcionan datos sobre el número de imágenes de entrenamiento, hiperparámetros (rank, alpha, learning rate) ni si se usó algún tipo de refuerzo o preferencia.

## Capacidades

- Generación de imágenes mediante prompting de texto sobre el modelo base Krea-2-Turbo.
- Transferencia de estilo centrada en iluminación agresiva: luces clave más duras, mayor falloff, ratios de contraste más profundos y mayor disposición a dejar zonas completamente negras o sobreexpuestas.
- Aumento de la densidad de microdetalle en superficies, tejidos, piel y follaje, según el autor.
- Control estilístico por prompting: no requiere trigger word; el estilo se activa de forma natural con lenguaje de iluminación o cámara.
- Compatibilidad con ComfyUI y la librería diffusers.
- No se declaran capacidades de texto, visión, código, tool calling, agentes ni multilingüismo: es un modelo exclusivamente de imagen.

## Casos de uso

- Generación de concept art cinematográfico: encadenando el LoRA con prompts que incluyan terminología de iluminación (clave dura, alto contraste, falloff pronunciado) se obtienen imágenes con estética de fotograma de película, útil para previsualización de escenas.
- Producción de key visuals para campañas: el mayor contraste y detalle permiten generar piezas publicitarias con presencia visual fuerte en un número reducido de pasos, lo que acelera la iteración en un entorno de diseño.
- Assets para videojuegos y entornos oscuros: el modelo mantiene estructuras finas en vegetación, tejidos y superficies cuando se le pide sombras profundas, adecuado para arte de usuarios de fantasía o terror.
- Ilustración editorial con sombras dramáticas: se puede integrar en un pipeline de generación por lotes con ComfyUI para producir ilustraciones de alto contraste sin retocar manualmente curvas.
- Creación de retratos con iluminación de estudio: el LoRA realza luces de separación y sombras marcadas, útil para retratos estilizados o mockups de maquillaje y vestuario.
- Exploración de estilo rápido (moodboards): con ajustes de 8 pasos y CFG 1.0, la generación de variaciones estilísticas de un mismo sujeto es muy rápida, lo que permite al equipo descartar opciones antes de seleccionar una dirección visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score u otras) ni comparativas numéricas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación proporcionada; como adaptador de 0,2 GB sobre un modelo de difusión DiT, el requisito real lo marca el peso del modelo base Krea-2-Turbo, no el LoRA.
- GPU recomendadas: no disponible. Al tratarse de un adaptador, depende completamente del modelo base, que no se especifica en la información disponible.
- Cabe en GPU de consumo: no disponible (depende del modelo base).
- Opciones de despliegue: diffusers (librería indicada en los tags), ComfyUI (indicado en los tags).
- Latencia y throughput: no disponible. El autor indica que el LoRA no altera la velocidad nativa del modelo base (8 pasos, CFG 1.0).
- Resolución recomendada: 1024–1536 píxeles como rango óptimo. Ajustes recomendados por el autor: 8 pasos, CFG 1.0, sampler Euler, scheduler Simple, shift 1.15.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kreamagine LoRA (v1.0) | LoRA de estilo sobre DiT | krea/Krea-2-Turbo | No disponible (~0,2 GB) | No aplica | other (base: Krea AI) | Hugging Face, diffusers, ComfyUI |
| Krea-2-Turbo (base) | Modelo de difusión DiT | — | No disponible | No aplica | términos de Krea AI | Hugging Face (modelo base referenciado) |
| Otros LoRA de estilo sobre Krea-2-Turbo | LoRA | krea/Krea-2-Turbo | No disponible | No aplica | No disponible | No disponible en la información proporcionada |

No se dispone de datos numéricos ni de una comparativa cuantitativa con alternativas concretas; la comparación se limita a la naturaleza arquitectónica y a la licencia.

## Limitaciones y advertencias

- CFG debe fijarse estrictamente en 1.0: el autor advierte de que Krea-2-Turbo es un modelo destilado sin classifier-free guidance, por lo que subir el CFG no mejora la adherencia y sí distorsiona la salida.
- Los negative prompts se ignoran a CFG 1.0.
- Licencia "other": se heredan los términos del modelo base de Krea AI, por lo que las condiciones para uso comercial deben verificarse en la licencia del modelo base antes de producción.
- Estilo no uniforme: los prompts neutros apenas muestran el efecto del LoRA, algo relevante si se espera un cambio de estilo en cualquier tipo de prompt.
- Riesgo de sobreexposición y zonas completamente negras: es intencional en el estilo, pero puede ser problemático para pipelines que requieran rango dinámico controlado.
- No se documentan sesgos conocidos, idiomas soportados ni datos de entrenamiento sobre el origen y diversidad de las imágenes.
- No hay benchmarks publicados, por lo que no se puede cuantificar la mejora respecto al modelo base.
- Al ser un adaptador, no se puede usar sin Krea-2-Turbo y hereda todas las limitaciones de este.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/realrebelai/Kreamagine_LoRA
- Modelo base referenciado: https://huggingface.co/krea/Krea-2-Turbo
- Galería de imágenes de ejemplo: https://cdn-uploads.huggingface.co/production/uploads/68761990332d15464ccc8dee/k5mVHSLpMQtD5gwehb2FH.png (y resto de enlaces de la galería incluidos en la model card)

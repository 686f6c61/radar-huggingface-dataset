# zuraxe/tenten-renderoverse-illustrious-lora

## Resumen

`zuraxe/tenten-renderoverse-illustrious-lora` es un adaptador LoRA de personaje para el personaje Tenten del universo Naruto/Boruto, entrenado sobre la base AnyIllustrious XL v011 (familia SDXL). Lo publica el usuario zuraxe en Hugging Face como espejo de la versión 1.0.0 original, cuyo autor es NSFWstudio a través de la plataforma Renderoverse. No es un checkpoint autónomo: es un adaptador que debe cargarse junto a un modelo base SDXL compatible para generar imágenes.

El modelo resuelve un problema acotado y muy específico: la generación consistente de un personaje concreto con sus rasgos faciales, peinado y vestuario característicos, algo que los checkpoints genéricos de SDXL no garantizan sin un adaptador dedicado. Es relevante para quienes construyen pipelines de generación de imágenes con personajes recurrentes (fan art, ilustración, narrativa visual) y necesitan reproducibilidad del sujeto a través de prompts.

Técnicamente se trata de un LoRA de bajo rango en formato Safetensors de aproximadamente 185,7 MB (0,2 GB de repositorio), con licencia MIT y marcado como no apto para todas las audiencias por incluir material de entrenamiento sin ropa. No se dispone de información sobre arquitectura interna del adaptador, hiperparámetros de entrenamiento ni evaluación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre base SDXL / AnyIllustrious XL v011 |
| Parametros totales | no disponible (adaptador de 185.719.320 bytes en disco) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a imagen) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en Safetensors; la cuantizacion depende del checkpoint base) |
| Idiomas soportados | no disponible (los prompts se procesan con el text encoder de la base SDXL) |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El adaptador se basa en la arquitectura SDXL y está pensado para aplicarse sobre AnyIllustrious XL v011, según los metadatos embebidos en el propio archivo. Se trata de un LoRA de personaje, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base para desplazar su distribución hacia el sujeto objetivo sin reentrenar el checkpoint completo. El archivo ocupa 185.719.320 bytes y su SHA-256 es `877c0b73fb2aff902cefafeeb924101c23e0471101ef8d442e711375a12ff43d`.

No se ha publicado información sobre el número de imágenes de entrenamiento, la composición del dataset, el rango del LoRA, la tasa de aprendizaje ni si se aplicaron técnicas de regularización o captions específicos. La model card únicamente indica que los metadatos internos describen imágenes de entrenamiento con y sin ropa, y que los disparadores de prompt son `tenten_renderoverse` para el personaje y `Tentenoutfit` para el vestuario. No hay datos sobre evaluación cualitativa ni comparativas.

## Capacidades

- Generación de imágenes de texto a imagen del personaje Tenten (Naruto/Boruto) con identidad visual consistente.
- Control de vestuario mediante el token `Tentenoutfit`.
- Compatible con checkpoints SDXL de la familia Illustrious, en particular AnyIllustrious XL v011.
- Integración con ComfyUI mediante el nodo Load LoRA y con cualquier frontend que soporte LoRA en Safetensors (AUTOMATIC1111, Forge, etc.).
- Ajuste de fuerza del adaptador (strength) para modular la intensidad del personaje frente al estilo del checkpoint base.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje: es exclusivamente un adaptador de difusión para imagen.

## Casos de uso

- Fan art consistente de personaje: usar el token `tenten_renderoverse` junto a un checkpoint Illustrious para generar ilustraciones del personaje con rasgos estables entre iteraciones, útil en proyectos de cómic o ilustración seriada.
- Narrativa visual y storyboards: mantener la identidad del personaje a lo largo de varias escenas cambiando solo el prompt de entorno y acción, con el LoRA fijado a una fuerza constante.
- Generación de variantes de vestuario: combinar `Tentenoutfit` con descripciones de ropa alternativa para producir conjuntos de diseños de personaje coherentes.
- Prototipado de assets para juegos o proyectos creativos: generar bocetos de personaje en distintos ángulos y poses como referencia para modelado o ilustración final.
- Pruebas de pipelines de difusión: usar el adaptador como caso de prueba para validar la carga de LoRA, la resolución de tokens de disparo y el ajuste de strength en ComfyUI o AUTOMATIC1111.
- Archivado y preservación de adaptadores comunitarios: el repositorio actúa como espejo verificable (hash SHA-256 publicado) de la versión 1.0.0 original de Renderoverse, útil para replicar resultados en el futuro.
- Experimentación con mezclas de LoRA: al ser un adaptador ligero, se puede combinar con otros LoRA de estilo para explorar variaciones estéticas manteniendo el sujeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se incluye ninguna evaluación de calidad de imagen ni benchmark con este espejo.

## Requisitos de hardware

- VRAM estimada: depende enteramente del checkpoint base SDXL. Un SDXL en precisión fp16 requiere del orden de 8-10 GB de VRAM para inferencia; el LoRA añade una sobrecarga mínima (menos de 1 GB adicional en la mayoría de configuraciones).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 o H100 para lotes grandes o resoluciones altas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando el checkpoint base en fp16 o con optimizaciones de memoria (medvram, fp8, etc.).
- Opciones de despliegue: ComfyUI (ruta `ComfyUI/models/loras`), AUTOMATIC1111 WebUI, Forge, InvokeAI y cualquier runtime que cargue LoRA en Safetensors sobre SDXL.
- Latencia y throughput: no disponible; no se han publicado mediciones para este adaptador.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tenten-renderoverse-illustrious-lora (este) | LoRA de personaje | AnyIllustrious XL v011 / SDXL | 185,7 MB | no aplica | MIT | Hugging Face (espejo) |
| LoRA de personaje típico en Illustrious | LoRA de personaje | Illustrious XL | variable (50-200 MB) | no aplica | variable | Civitai / Hugging Face |
| Checkpoint SDXL base | Checkpoint completo | SDXL | ~6,9 GB (fp16) | no aplica | CreativeML Open RAIL++-M | Hugging Face / Stability |

No se dispone de datos de rendimiento comparativo ni de evaluaciones que permitan contrastar la fidelidad del personaje frente a otros adaptadores de Tenten. La comparación se limita a aspectos de formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Resultados dependientes del checkpoint base: la calidad y la fidelidad del personaje varían según el modelo SDXL/Illustrious utilizado y los ajustes de prompt y strength.
- Contenido no apto para todas las audiencias: los metadatos describen imágenes de entrenamiento con y sin ropa, por lo que el repositorio está marcado como `not-for-all-audiences`.
- Riesgo de sobreajuste o contaminación de estilo: un strength alto puede forzar el personaje sobre el estilo del checkpoint base y degradar la composición.
- Licencia MIT sobre el adaptador, pero sin cesión de derechos sobre el personaje: Tenten, Naruto y Boruto son marcas de sus titulares; la licencia no concede derechos sobre ellos y el uso comercial del personaje puede infringir derechos de terceros.
- Sin evaluación de sesgos ni de calidad: no hay benchmarks, métricas FID/CLIP ni estudios de robustez publicados.
- Idiomas: no se especifican; el comportamiento multilingüe depende del text encoder del checkpoint base.
- Es un espejo no oficial: el autor original es NSFWstudio y la fuente es Renderoverse; conviene conservar la atribución al redistribuir.
- Sin soporte de texto, código, razonamiento ni agentes: cualquier caso de uso fuera de la generación de imágenes no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/zuraxe/tenten-renderoverse-illustrious-lora
- Página original en Renderoverse: https://renderoverse.com/model/tenten-naruto-boruto
- Plataforma Renderoverse: https://renderoverse.com/

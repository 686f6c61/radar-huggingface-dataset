# ThalisAI/solstice-helen-parr-lora

## Resumen

Solstice Helen Parr LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de texto a imagen, entrenado sobre el modelo base ThalisAI/solstice-62m-pixel-art, un diffusion model de 62 millones de parámetros especializado en pixel art. Lo desarrolla ThalisAI y su propósito es especializar al modelo base para generar sprites y retratos en pixel art del personaje Helen Parr (Elastigirl, de la factoría Pixar), en distintos atuendos y proporciones, tanto de videojuego como cinematográficas.

El adaptador se publica en formato safetensors y ocupa 0,1 GB, lo que refleja que se trata de un LoRA de rango 16, no de un modelo completo. La relevancia reciente radica en que el modelo base Solstice 62M está diseñado específicamente para pixel art de 32x32, una tarea de nicho que los modelos genéricos de difusión abordan con dificultad; este LoRA demuestra que es posible añadir identidad de personaje a un modelo compacto sin sacrificar el estilo pixelado.

El adaptador es compatible con las variantes Regular y Turbo del modelo base y con tres codificadores de texto distintos (Solstice Prism 60M, Prism 140M y T5Gemma 2B), lo que facilita su integración en pipelines existentes de ComfyUI y scripts de generación por lotes.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre diffusion model base Solstice 62M |
| Parámetros totales | No disponible (LoRA de rango 16 y alpha 16, tamaño en disco de 0,1 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (texto a imagen) |
| Tipos de cuantización | fp32 (helen-parr.safetensors) y bf16 (helen-parr.bf16.safetensors) |
| Idiomas soportados | No disponible (las etiquetas de idioma no constan; los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un LoRA de rango y alpha 16 entrenado sobre las capas de atención y MLP del modelo base ThalisAI/solstice-62m-pixel-art. El entrenamiento se realizó con el modelo base en su versión 1.0 (identificador d62-1224) y utilizó sprites sintéticos generados con Krea 2, tanto de cuerpo entero como retratos, con aproximadamente un octavo del conjunto reservado para validación. Se aplicó un 50% de preservación previa (prior preservation) usando sprites ordinarios generados por el modelo base sin el disparador del personaje, lo que reduce el olvido de capacidades del modelo original. El optimizador empleado fue AdamW con lr 2e-4 (100 pasos de warmup y después constante), tamaño de batch 16 y espejado (mirroring) activado.

Cada subtítulo de entrenamiento fue codificado por uno de los tres codificadores de texto, elegido aleatoriamente: T5Gemma 2B para la mitad de las filas de entrenamiento, Prism 60M para una cuarta parte y Prism 140M para el resto (la model card se corta antes de completar este dato). El adaptador se publica con el rango completo de entrenamiento (rango 16). No se reportan datos sobre RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Generación de sprites pixel art de 32x32 del personaje Helen Parr en distintas poses (de mpie, corriendo, sentado, puñetazos laterales) y vistas (frontal, trasera, lateral).
- Generación de retratos de cabeza y hombros con vistas de tres cuartos.
- Control de proporciones mediante prompts: "game proportions" (cabeza más grande y cuerpo más corto) o "film proportions" (figura más alta), así como ausencia de proporciones explícitas para retratos.
- Selección de seis atuendos predefinidos: traje rojo con máscara y guantes/botas negros, traje blanco con ribetes rojos, top rojo con pantalón negro, vestido de noche rojo oscuro, vestido de cóctel rojo sin tirantes con tacones y mono negro con cinturón dorado y botas rojas.
- Activación por nombre: la inclusión de "Helen Parr" en el prompt es el disparador principal del personaje.
- Compatibilidad con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Compatibilidad con las variantes Regular y Turbo del modelo base; la configuración predeterminada es Turbo a 20 pasos.
- No dispone de function calling, tool calling, soporte de agentes ni capacidades multimodales de audio o vídeo.

## Casos de uso

- Creación de assets para un videojuego indie con estética pixel art: el LoRA genera sprites de 32x32 en vistas frontal y trasera para un personaje concreto, listos para importarse en un motor 2D sin retoque manual.
- Prototipado rápido de personajes para juegos de peleas: las poses de puñetazo lateral, carrera y sentado documentadas permiten construir hojas de sprites básicas antes de encargar arte definitivo.
- Generación de retratos pixel art para avatares o iconos de perfil: los retratos de cabeza a hombros se obtienen con prompts cortos y la vista de tres cuartos documentada.
- Automatización de variantes de vestuario para un catálogo de personajes: los seis atuendos descritos permiten producir una matriz de vistas y atuendos con los mismos seeds, útil para pruebas de consistencia visual.
- Integración en flujos de ComfyUI mediante el nodo LoRA de Pixel Art Nodes: los artistas pueden encadenar el adaptador con otros nodos de postprocesado o con el nodo de upscaling de pixel art.
- Control de coste computacional en entornos con GPU modestas: al ser un adaptador de 0,1 GB sobre un modelo de 62M, la inferencia puede realizarse en tarjetas consumer con pocos GB de VRAM, a diferencia de modelos de difusión de miles de millones de parámetros.
- Evaluación comparativa de la influencia del LoRA frente al modelo base: la model card documenta qué cambia en prompts no relacionados (por ejemplo, el traje rojo sin nombre aparece como el personaje, un caballero intercambia escudo por espada, una manzana gana destellos amarillos y rojos), lo que permite auditar el grado de contaminación del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del LoRA es de 0,1 GB en fp32 o aproximadamente la mitad en bf16, lo que se suma a la huella del modelo base de 62M parámetros y del codificador de texto. Los modelos de difusión de esta escala suelen ejecutarse en tarjetas consumer, aunque no se dispone de cifras concretas en la documentación.
- GPU recomendadas: no disponible. La model card no especifica GPU recomendadas ni mínimas.
- Cabe en GPU consumer: no disponible como afirmación explícita; el tamaño total del repositorio (0,1 GB) y el del modelo base sugieren viabilidad en tarjetas consumer, pero se indica como no disponible en ausencia de datos del autor.
- Opciones de despliegue: el nodo LoRA de Pixel Art Nodes para ComfyUI y el script `generate.py` del repositorio del modelo base, ejecutando mandatos como `python generate.py pytorch/d62-1224/student-20-step.safetensors --text-encoder prism-60m --lora path/to/helen-parr.safetensors ...`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos directamente comparables en la información proporcionada. El modelo es un LoRA de nicho para pixel art de 32x32 sobre un diffusion model de 62M, y no se han aportado datos de otras alternativas de la misma categoría. La siguiente tabla resume los datos del propio modelo frente al modelo base, único referente documentado:

| Aspecto | Solstice Helen Parr LoRA | Solstice 62M (base) |
|---|---|---|
| Tipo | LoRA sobre modelo base | Diffusion model texto a imagen |
| Parámetros | LoRA rango 16 (0,1 GB en disco) | 62M |
| Resolución | 32x32 (sprites y retratos) | 32x32 |
| Estilo | Pixel art con identidad Helen Parr | Pixel art genérico |
| Licencia | Apache 2.0 | No disponible en esta ficha |
| Codificadores compatibles | Prism 60M, Prism 140M, T5Gemma 2B | Los mismos del modelo base |

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan sesgos específicos en la documentación. Al tratarse de un personaje concreto, la diversidad de poses y expresiones está limitada a lo documentado (cuerpo entero, retratos, puñetazos laterales, carrera y sentado).
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de deriva visual: la model card documenta que el LoRA contamina prompts no relacionados, ya que el traje rojo sin nombre produce el personaje con máscara, un caballero cambia de arma y una manzana gana destellos de color. En producción hay que controlar la fuerza del LoRA (comenzar en 1.0) y verificar visualmente las salidas.
- Limitaciones de contexto o idioma: los prompts documentados están en inglés y no se declaran idiomas soportados; no se recomienda asumir buen rendimiento con instrucciones en castellano.
- Restricciones de licencia: licencia Apache 2.0, permisiva para uso comercial, pero cabe revisar la licencia del modelo base y del codificador T5Gemma 2B, que la model card describe como descarga con acceso restringido (gated).
- Caveats de producción: la model card menciona que el traje blanco tiende a salir sin máscara aunque se nombre; se recomienda usar el traje rojo o el mono negro cuando se requiera la máscara. El recuento de descargas es 0 en la fecha de consulta y el modelo se publicó el 19 de diciembre de 2026, por lo que la validación comunitaria es inexistente. El modelo no genera animaciones ni secuencias; son imágenes fijas en 32x32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-helen-parr-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas (explorador de pesos): https://thalismind.github.io/solstice-lora-atlas/#lora=helen-parr
- Embedding Atlas (explorador de embeddings de prompts): https://thalismind.github.io/solstice-embedding-atlas/
- Nodos para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes

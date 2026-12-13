# realrebelai/Ideogram-4.6-Dev_GGUFs

## Resumen

Ideogram 4.6 Dev es un modelo unificado de generacion y edicion de imagenes desarrollado por Ideogram AI, presentado como la siguiente iteracion de su arquitectura de imagen. Combina en un solo modelo tareas de text-to-image, edicion de imagen y condicionamiento por imagen de referencia, con un enfasis especial en tipografia, fotorrealismo, diseno grafico y adherencia a prompts estructurados (incluido prompting en JSON). El repositorio aqui descrito no contiene los pesos originales, sino una escalera completa de cuantizaciones publicada por el usuario independiente Rebel AI (realrebelai) bajo el ID `realrebelai/Ideogram-4.6-Dev_GGUFs`.

El transformador principal tiene 9.281.661.568 parametros (aproximadamente 9,28B), 34 bloques, dimension oculta de 4608, 18 cabezas de atencion de 256 dimensiones por cabeza y precision original BF16. Como codificador de texto emplea Qwen3-VL-8B, con una dimension de condicionamiento textual de 53248. La generacion recomendada es de 12 pasos con guia de un solo pase (equivalente a CFG 1.0).

La relevancia de este repositorio es de accesibilidad: ofrece variantes GGUF junto con cuantizaciones nativas en safetensors INT8 ConvRot, W6A8 y W4A8, pensadas para ejecutar el modelo en hardware de consumo con VRAM limitada. Las cuantizaciones cubren 170 matrices de pesos, aproximadamente el 93,34% de los parametros, y conservan los pesos de condicionamiento por imagen de referencia del modelo original. El repositorio ocupa 97,4 GB y acumula 8164 descargas y 26 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ideogram 4.6 Dev (transformer de difusion para imagen, 34 bloques) |
| Parametros totales | 9.281.661.568 (9,28B, transformador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (escalera completa), safetensors INT8 ConvRot, W6A8, W4A8, mixed-precision |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada de Ideogram) |
| Formato de pesos | GGUF, safetensors |
| Dimension oculta | 4608 |
| Cabezas de atencion | 18 |
| Dimension por cabeza | 256 |
| Precision original | BF16 |
| Codificador de texto | Qwen3-VL-8B |
| Dimension de condicionamiento textual | 53248 |
| Pasos de inferencia recomendados | 12 |
| Guia | single-pass, CFG equivalente 1.0 |
| Matrices cuantizadas | 170 |
| Cobertura de parametros cuantizados | aproximadamente 93,34% |
| Tamano del repositorio | 97,4 GB |
| Libreria | comfyui |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion para generacion de imagen con 34 bloques, dimension oculta de 4608 y 18 cabezas de atencion de 256 dimensiones, entrenado originalmente en BF16. La condicion de texto procede de un codificador Qwen3-VL-8B que produce una representacion de dimension 53248, lo que permite prompts estructurados complejos, incluido el prompting en JSON. La inferencia esta disenada para 12 pasos con guia de un solo pase (CFG equivalente 1.0), lo que reduce el coste computacional frente a esquemas de doble pase.

El repositorio de Rebel AI no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO; esos datos no estan disponibles. La innovacion tecnica documentada en esta ficha es la propia cuantizacion: se aplican esquemas INT8 ConvRot, W6A8 y W4A8 sobre 170 matrices de pesos (aproximadamente el 93,34% de los parametros) en precision mixta, conservando intactos los pesos de condicionamiento por imagen de referencia. Las cuantizaciones GGUF se distribuyen para su uso con nodos personalizados de ComfyUI, que detectan automaticamente el soporte nativo de Ideogram 4.6 en versiones recientes (ComfyUI 0.48.0 en adelante) manteniendo compatibilidad con versiones anteriores.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image).
- Edicion de imagen (image editing) dentro del mismo modelo.
- Condicionamiento por imagen de referencia (reference-image conditioning), con soporte de multiples referencias en los nodos de ComfyUI.
- Tipografia avanzada y renderizado de texto en imagen.
- Fotorrealismo y fotografia de producto comercial.
- Diseno grafico y publicidad.
- Prompting estructurado, incluido prompting en JSON.
- Composicion compleja y seguimiento de instrucciones detalladas.
- Generacion acelerada en 12 pasos.
- Funcionalidad "Snapback" en los nodos personalizados (segun la model card).
- Tool calling / function calling: no disponible (no aplica a un modelo de imagen).
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de creatividades publicitarias: el modelo produce piezas con texto legible integrado gracias a su capacidad de tipografia avanzada, util para banners, carteles y anuncios donde el renderizado de texto es critico.
- Fotografia de producto comercial: genera imagenes fotorrealistas de producto con composicion controlada mediante prompts estructurados, adecuado para catalogos y e-commerce.
- Edicion de imagen con referencia: permite modificar una imagen existente o combinar multiples referencias (por ejemplo, cambiar el fondo de un producto manteniendo su identidad visual), usando los pesos de condicionamiento por referencia que se conservan en todas las cuantizaciones.
- Diseno grafico automatizado: creacion de plantillas, portadas y material de marca con composicion compleja e instrucciones detalladas en JSON, lo que facilita la integracion en pipelines programaticos.
- Prototipado rapido en estudio de diseno: iteracion de conceptos visuales en 12 pasos de inferencia, con la variante GGUF o W4A8 ejecutandose en GPU de consumo para reducir costes de iteracion.
- Despliegue en estaciones de trabajo con VRAM limitada: las cuantizaciones W4A8, W6A8 e INT8 ConvRot permiten ejecutar el modelo en equipos de consumo mediante ComfyUI, ampliando el acceso a usuarios sin GPUs de datacenter.
- Integracion en flujos ComfyUI existentes: los nodos personalizados Rebels-Ideogram46 permiten incorporar generacion y edicion de imagen en grafos ya construidos, con deteccion automatica del backend nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; el repositorio se presenta como solucion "low-VRAM" y ofrece variantes W4A8, W6A8, INT8 ConvRot y GGUF precisamente para reducir el consumo frente a BF16.
- El transformador tiene 9,28B parametros; en BF16 ocuparia aproximadamente 18,6 GB solo en pesos, a lo que se suma el codificador de texto Qwen3-VL-8B (unos 16 GB en BF16), por lo que la ejecucion sin cuantizar excede la VRAM de GPUs de consumo.
- GPU recomendadas: no especificadas en la informacion disponible; por el perfil del repositorio, orientado a hardware de consumo, las variantes cuantizadas estan pensadas para GPUs consumer, mientras que BF16 requeriria GPUs de datacenter (A100, H100) o similares.
- Cabe en GPU consumer: si, segun el proposito declarado del repositorio (cuantizaciones low-VRAM), aunque no se detallan modelos concretos ni VRAM minima por variante.
- Opciones de despliegue: ComfyUI (libreria declarada), con nodos personalizados Rebels-Ideogram46_GGUF; el formato GGUF es compatible con el ecosistema llama.cpp en general, aunque la model card solo documenta ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ideogram 4.6 Dev (cuantizado, este repo) | 9,28B (transformer) + Qwen3-VL-8B (text encoder) | no disponible | Generacion y edicion de imagen unificada | other | Hugging Face (realrebelai), ComfyUI |
| Ideogram 4.6 Dev (original) | 9,28B (transformer) | no disponible | Generacion y edicion de imagen unificada | other | Hugging Face (ideogram-ai) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos competidores comparables, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La licencia es "other": se trata de una licencia personalizada de Ideogram; es imprescindible revisar sus terminos antes de cualquier uso comercial, ya que no se detallan en la informacion disponible.
- El repositorio es una cuantizacion no oficial realizada por un tercero (Rebel AI); no procede del equipo de Ideogram y no cuenta con su soporte directo.
- La edicion de imagen requiere una implementacion de inferencia que soporte la ruta de condicionamiento por imagen de referencia de Ideogram 4.6; la disponibilidad de la edicion en ComfyUI depende de la version instalada, no del formato de cuantizacion.
- La cuantizacion cubre aproximadamente el 93,34% de los parametros (170 matrices), por lo que existe una perdida de precision respecto al modelo BF16 original cuyo impacto cualitativo no se cuantifica en la model card.
- Se documenta un conflicto previo con ComfyUI 0.48.0 (error `_image_position_ids`) que requeria actualizar los nodos personalizados; los usuarios de versiones antiguas o desactualizadas pueden encontrarse con errores.
- No hay informacion sobre sesgos, tasas de alucinacion visual, idiomas soportados ni limites de contexto.
- El repositorio ocupa 97,4 GB, lo que implica requisitos de almacenamiento considerables para descargar la escalera completa de cuantizaciones.
- No se han publicado benchmarks que permitan validar la calidad de las variantes cuantizadas frente al original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/realrebelai/Ideogram-4.6-Dev_GGUFs
- Modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- Nodos personalizados ComfyUI (GitHub): https://github.com/RealRebelAI/Rebels-Ideogram46_GGUF

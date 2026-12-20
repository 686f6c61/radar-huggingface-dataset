# ThalisAI/solstice-april-oneil-lora

## Resumen

Solstice April O'Neil LoRA es un adaptador LoRA de bajo rango para generación de imágenes de texto a imagen (text-to-image), desarrollado por ThalisAI sobre su modelo base Solstice 62M en estilo pixel art. El adaptador especializa al modelo base para generar sprites y retratos de 32×32 píxeles del personaje April O'Neil (de *Teenage Mutant Ninja Turtles*) en varios atuendos, vistas y poses, manteniendo el estilo pixel art del modelo subyacente.

El modelo resuelve un problema muy concreto: la generación consistente de un personaje concreto a resolución de sprite (32×32), algo difícil de lograr con modelos base genéricos sin un adaptador entrenado. Al ser un LoRA de rango 16 sobre un modelo de 62M de parámetros, el coste de inferencia y de almacenamiento es muy bajo, y el adaptador funciona tanto con el modo Regular como con el modo Turbo del modelo base.

Es relevante para desarrolladores de videojuegos indie, artistas de pixel art y creadores de contenido que necesiten assets de personaje reproducibles y controlables mediante prompts estructurados, con la ventaja de que el adaptador es ligero, abierto (Apache 2.0 sobre los pesos) y se integra en flujos de ComfyUI mediante nodos específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M pixel art; rank 16, alpha 16, aplicado a capas de atención y MLP |
| Parametros totales | No disponible (el adaptador LoRA es de bajo rango; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sobre los pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M pixel art. El entrenamiento se realizó con sprites sintéticos de Krea 2 (cuerpo completo y retratos), con un conjunto de validación reservado y un 50 % de preservación previa (prior preservation) para reducir el olvido catastrófico sobre prompts no relacionados. El entrenamiento se detuvo en el paso 1.750 de 2.000, con una pérdida de validación que descendió de 0,1334 a 0,0854. Sobre 256 sprites ordinarios sin el nombre del personaje, la pérdida cambió un +3,25 % respecto al modelo base, métrica que el autor presenta como medida de deriva y no de semejanza.

No se especifican detalles sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención o datos de entrenamiento originales). El adaptador no incluye ni fusiona los pesos de Krea 2 ni de los adaptadores de personaje comunitarios utilizados para generar las imágenes sintéticas de entrenamiento.

## Capacidades

- Generación de sprites de 32×32 píxeles y retratos del personaje April O'Neil en estilo pixel art.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza más grande, cuerpo más corto), `film proportions` (figura más alta) y sin modificador para retratos.
- Seis atuendos predefinidos mediante prompts: mono amarillo y botas blancas, gabardina beige y botas oscuras, blazer verde y pantalón negro, blusa blanca y falda lápiz azul marino, cazadora de cuero negra y medias oscuras, y vestido rojo de hombros descubiertos y tacones.
- Control de vista y pose: vista frontal, lateral, trasera, cuerpo completo, retrato de cabeza y hombros, de pie.
- Compatible con los modos Regular (normal) y Turbo del modelo base.
- Funciona con strength inicial de 1.0 y el nombre `April O'Neil` al principio del prompt.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo text-to-image).

## Casos de uso

- Generación de sprites para videojuegos 2D: el adaptador produce sprites de 32×32 en poses y vistas controladas (frontal, lateral, trasera), adecuados para hojas de sprites de un juego de acción o aventura con estética retro.
- Creación de retratos de personaje para diálogos e interfaces: con prompts de retrato de cabeza y hombros y los seis atuendos disponibles, se pueden generar avatares consistentes para pantallas de diálogo o fichas de personaje.
- Prototipado rápido de assets en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, un artista puede iterar prompts y semillas para explorar variantes de vestuario y pose antes de retocar manualmente.
- Generación reproducible con semilla fija: el flujo permite fijar la semilla y cambiar solo el atuendo o la vista, lo que facilita mantener consistencia entre variantes del mismo personaje.
- Contenido para fan art y proyectos personales: al ser un LoRA ligero y de código abierto en sus pesos, es adecuado para proyectos no comerciales o para experimentación con personajes de cultura pop, siempre respetando los derechos del personaje subyacente.
- Integración en pipelines de generación por lotes: el script `generate.py` del modelo base acepta `--lora` y `--seed`, lo que permite automatizar la generación de conjuntos de sprites con distintos atuendos y vistas mediante un bucle de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de entrenamiento: pérdida de validación de 0,1334 a 0,0854 entre el inicio y el paso 1.750 de 2.000, y un cambio de pérdida del +3,25 % sobre 256 sprites ordinarios sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 62M de parámetros, el requisito es el del modelo base, que es muy reducido.
- GPU recomendadas: no disponible; por el tamaño del modelo base (62M), cabe previsiblemente en GPUs de consumo, aunque el autor no especifica modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del modelo base; no se detallan modelos concretos.
- Opciones de despliegue: ComfyUI mediante el nodo LoRA de Pixel Art Nodes, o el script `generate.py` del repositorio del modelo base con el flag `--lora`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (LoRA de personaje sobre modelos text-to-image de pixel art) en la información disponible.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente para el personaje April O'Neil en estilo pixel art; no es un modelo generalista.
- La licencia Apache 2.0 cubre los pesos del adaptador, pero no otorga derechos sobre el personaje, el nombre ni la imagen de April O'Neil, propiedad de Nickelodeon/Paramount. El repositorio no está afiliado ni respaldado por estas empresas.
- Para uso comercial es necesario verificar las normas aplicables al personaje y a las herramientas utilizadas (Krea 2 y el LoRA de pixel art tienen sus propias licencias).
- El autor advierte de que la métrica de deriva (+3,25 %) mide olvido sobre prompts no relacionados, no la semejanza con el personaje.
- Limitaciones de generación observadas por el autor: el micrófono es más fácil de obtener que un gesto de saludo, y la vista trasera puede girar ligeramente hacia un lado.
- No se especifican sesgos conocidos ni riesgos de alucinación (no aplica en el sentido habitual de modelos de lenguaje).
- El adaptador se entrenó con imágenes sintéticas generadas por Krea 2 y adaptadores comunitarios; no se incluyen imágenes originales de juegos o películas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-april-oneil-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=april-oneil
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs

# ThalisAI/solstice-chloe-price-lora

## Resumen

Solstice Chloe Price LoRA es un adaptador LoRA de generación de imágenes de texto (text-to-image) desarrollado por ThalisAI sobre el modelo base Solstice 62M Pixel Art. Su propósito es especializar al modelo base en la generación de sprites y retratos en pixel art de 32×32 del personaje Chloe Price (de *Life is Strange*), con varias vistas, poses y conjuntos de ropa predefinidos.

El adaptador se entrenó con un rango y alpha de 16 sobre las capas de atención y MLP del modelo base, incluyendo los dos bloques de píxeles de 32×32, con un 50 % de preservación previa para limitar el olvido de las capacidades originales. Se encuentra en el paso 3.750 de 10.000 de entrenamiento, con una deriva de pérdida del +4,26 % en 256 sprites ordinarios sin el nombre del personaje respecto al modelo base.

Es relevante porque demuestra un flujo de personalización ligero (LoRA de pocos MB, compatible con los modos Regular y Turbo del modelo base) para generación de assets de pixel art en pipelines de desarrollo de videojuegos, con pesos publicados en safetensors fp32 y bf16 bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base de difusión Solstice 62M Pixel Art (rank y alpha 16; cubre capas de atención y MLP, incluidos los dos bloques de píxeles de 32×32) |
| Parametros totales | No disponible (el tamaño del repositorio figura como 0.0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; resolución de salida de 32×32 píxeles) |
| Tipos de cuantizacion | No disponible; pesos publicados en fp32 y bf16 |
| Idiomas soportados | No disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 (solo para los pesos del adaptador) |
| Formato de pesos | safetensors (`chloe-price.safetensors` en fp32 y `chloe-price.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado sobre el modelo base Solstice 62M Pixel Art, un modelo de difusión text-to-image de 62 millones de parámetros especializado en pixel art. El adaptador cubre las capas de atención y MLP del modelo base, incluyendo los dos bloques de píxeles de 32×32 (configuración `all+pix`), con un 50 % de preservación previa.

El entrenamiento se realizó con sprites sintéticos generados con Krea 2 y un conjunto de validación reservado. El adaptador se encuentra en el paso 3.750 de 10.000. A fuerza 0,75, la pérdida sobre 256 sprites ordinarios sin el nombre del personaje cambió un +4,26 % respecto al modelo base; según el autor, esta métrica mide deriva y no fidelidad al personaje. No se han publicado detalles sobre el número total de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de sprites y retratos en pixel art de 32×32 del personaje Chloe Price.
- Seis conjuntos de ropa predefinidos (chaqueta negra sobre camiseta de calavera, camiseta de calavera y vaqueros rotos, camisa de cuadros roja, chaqueta de campo oliva, vestido punk morado y bañador deportivo negro).
- Control de proporciones mediante los modificadores `game proportions` (cabeza más grande y cuerpo más corto) y `film proportions` (figura más alta), o ninguno para retratos.
- Control de vista, pose y expresión (vista frontal, lateral, cuerpo entero, retrato, sonriente, etc.).
- Compatible con los modos Regular (normal) y Turbo del modelo base.
- Fuerza recomendada de 0,75; el nombre `Chloe Price` debe ir primero en el prompt.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni capacidades multilingües documentadas.

## Casos de uso

- Generación de sprites de personaje para prototipos de videojuegos: el adaptador produce sprites de 32×32 con vistas y poses consistentes, lo que permite poblar rápidamente escenas de prueba sin trabajo de arte manual.
- Creación de retratos de diálogo: con el prompt de retrato y la vista frontal se obtienen bustos del personaje para interfaces de conversación en juegos de aventura.
- Variación de vestuario en un mismo personaje: los seis conjuntos de ropa predefinidos permiten generar al personaje con distintos atuendos manteniendo el pelo azul y el gorro como rasgos consistentes.
- Integración en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generación con otros nodos del flujo de trabajo para producir hojas de sprites por lotes.
- Exploración de prompts y embeddings: los enlaces a LoRA Atlas y Embedding Atlas permiten inspeccionar los pesos y los embeddings del adaptador antes de integrarlo en un pipeline.
- Generación por lotes con semillas fijas: el script `generate.py` del modelo base acepta `--lora`, `--lora-strength`, `--prompt` y `--seed`, lo que facilita la reproducibilidad de assets en un pipeline de CI o de generación de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo de rendimiento es la deriva de pérdida del +4,26 % en 256 sprites ordinarios sin el nombre del personaje a fuerza 0,75, que el autor indica que mide deriva y no fidelidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 62 millones de parámetros, el requisito dominante es el del modelo base, que no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño reducido del modelo base (62M) sugiere que podría ejecutarse en GPU de consumo, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, o el script `generate.py` del repositorio del modelo base con los parámetros `--lora` y `--lora-strength`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Chloe Price LoRA | LoRA sobre modelo de difusión text-to-image | No disponible (base de 62M) | 32×32 píxeles | Apache 2.0 (adaptador) | Hugging Face, 0 descargas |
| Solstice 62M Pixel Art (modelo base) | Modelo de difusión text-to-image | 62M | 32×32 píxeles | No disponible en la informacion proporcionada | Hugging Face |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art para Krea 2 | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está en el paso 3.750 de 10.000 de entrenamiento, por lo que puede no estar completamente convergido.
- La guitarra puede cambiar de forma entre generaciones y un retrato sonriente puede exagerar los dientes; el autor recomienda un busto serio para expresiones más contenidas.
- La métrica de deriva (+4,26 %) mide el cambio en la pérdida sobre sprites ordinarios, no la fidelidad al personaje.
- Chloe Price es un personaje de *Life is Strange*; el repositorio no está afiliado ni respaldado por Square Enix ni Dontnod Entertainment, y la licencia Apache 2.0 de los pesos no otorga derechos sobre el personaje, el nombre ni la imagen.
- El uso comercial debe revisar las normas aplicables, en particular las licencias de Krea 2 y del LoRA de pixel art, que se aplican por separado.
- No se incluyen fotogramas de juego, imágenes de películas ni otras imágenes fuente en el repositorio; todos los sprites de entrenamiento fueron sintéticos.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma más allá de que los prompts de ejemplo están en inglés.
- El repositorio figura con 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que puede indicar que los pesos no están subidos o que la métrica no se ha actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-chloe-price-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=chloe-price
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea-2-Pixel-Art-LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs

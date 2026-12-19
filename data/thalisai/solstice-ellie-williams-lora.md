# ThalisAI/solstice-ellie-williams-lora

## Resumen

Solstice Ellie Williams LoRA es un adaptador LoRA para generación de imágenes de pixel art, desarrollado por ThalisAI sobre el modelo base ThalisAI/solstice-62m-pixel-art (62 millones de parámetros). El adaptador está especializado en la representación del personaje Ellie Williams (de la franquicia The Last of Us) en formato de sprites y retratos de 32×32 píxeles, con seis conjuntos de vestuario distintos.

El LoRA se entrenó con sprites sintéticos generados mediante Krea 2 y adaptadores de personaje de la comunidad, con un conjunto de validación reservado. Funciona tanto con el sampler Regular (normal) como con Turbo, y se integra mediante el nodo LoRA de Pixel Art Nodes para ComfyUI o mediante el script `generate.py` del repositorio del modelo base.

Su relevancia radica en que demuestra un flujo de trabajo de ajuste fino de bajo coste (un adaptador de rango 16 sobre un modelo de 62M) para un dominio muy específico como es el pixel art de personajes, con control explícito de vestuario, proporciones y vistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusión text-to-image |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo pesos del adaptador) |
| Formato de pesos | safetensors (`ellie-williams.safetensors`, `ellie-williams.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M. El entrenamiento utilizó sprites sintéticos de Krea 2, tanto de cuerpo completo como retratos, con un conjunto de validación separado. Se aplicó un 50% de preservación previa (prior preservation) para reducir el olvido de las capacidades del modelo base.

El entrenamiento se detuvo en el paso 750 de 2.000. La pérdida de validación descendió de 0,1113 a 0,0731. Sobre 256 sprites ordinarios sin el nombre del personaje, la pérdida cambió un +2,69% respecto al modelo base, lo que mide deriva (drift) y no parecido. La configuración completa de entrenamiento está en `train-config.json`.

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles de cuerpo completo y retratos.
- Control de seis conjuntos de vestuario predefinidos mediante prompts (camisa vaquera, sudadera gris, abrigo verde de invierno, camiseta gris, chaqueta de cuadros rojos, camisa western bordada).
- Control de proporciones mediante palabras clave: `game proportions` (cabeza más grande y cuerpo más corto), `film proportions` (figura más alta) o ninguna para retratos.
- Control de vistas: frontal, lateral, tres cuartos, de espaldas.
- Control de poses: de pie, sentado (aunque las sentadas a veces salen de pie), tocando la guitarra acústica.
- Compatible con los samplers Regular y Turbo del modelo base.
- Funciona con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py`.
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Generación de sprites para videojuegos indie: el LoRA produce sprites de 32×32 con vistas y vestuarios consistentes, adecuados para prototipado rápido de personajes en juegos 2D de estilo pixel art.
- Creación de retratos de personaje para fichas o diálogos: los prompts de retrato con vistas de tres cuartos generan bustos coherentes con el estilo del modelo base.
- Variación de vestuario en un mismo personaje: los seis conjuntos de vestuario permiten generar al mismo personaje con distintas apariencias manteniendo la identidad visual, útil para sistemas de personalización o narrativa con cambios de ropa.
- Exploración de poses y animaciones: las vistas y poses controladas (frontal, lateral, tres cuartos, guitarra) sirven como base para hojas de sprites o referencia de animación.
- Integración en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros nodos de postprocesado o upscaling dentro de un flujo de generación por lotes.
- Evaluación de adaptadores LoRA: el repositorio incluye comparativas con el modelo base y con prompts sin el nombre del personaje, útil como ejemplo de metodología de validación de LoRA para investigadores.
- Generación de assets para prototipos de juego: el bajo coste del modelo base (62M) y del adaptador permite ejecutar la generación en hardware modesto para iterar rápidamente sobre diseños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son de entrenamiento: pérdida de validación de 0,1113 a 0,0731 en el paso 750 de 2.000, y un cambio de pérdida de +2,69% sobre 256 sprites sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un adaptador sobre un modelo base de 62M, el requisito vendrá determinado por el modelo base y el pipeline de difusión.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (el modelo base de 62M sugiere que debería caber en GPU de consumo, pero no se confirma en la información).
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI; script `generate.py` del repositorio del modelo base con el flag `--lora`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (LoRA de personaje para pixel art sobre modelos de difusión de 62M).

## Limitaciones y advertencias

- Las poses sentadas a veces se generan de pie, según advierte la propia model card.
- El entrenamiento se detuvo en el paso 750 de 2.000, por lo que el adaptador no está completamente entrenado.
- La licencia Apache 2.0 cubre únicamente los pesos del adaptador; no otorga derechos sobre el personaje Ellie Williams, que pertenece a Naughty Dog y Sony Interactive Entertainment. El repositorio no está afiliado ni respaldado por dichas empresas.
- El uso comercial requiere revisar las normas aplicables al personaje y las licencias de Krea 2 y del LoRA de pixel art, que se aplican por separado.
- No se incluyen fotogramas de juego, imágenes de película ni otras imágenes fuente en el repositorio; todo el entrenamiento usó sprites sintéticos.
- El cambio de pérdida de +2,69% sobre sprites sin el nombre mide deriva, no parecido, por lo que no garantiza la fidelidad del personaje.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma (el modelo no es de lenguaje).
- El repositorio tiene un tamaño de 0,0 GB y 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-ellie-williams-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=ellie-williams
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Licencia: https://huggingface.co/ThalisAI/solstice-ellie-williams-lora/blob/main/LICENSE

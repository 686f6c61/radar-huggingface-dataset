# ThalisAI/solstice-minthara-lora

## Resumen

Solstice Minthara LoRA es un adaptador LoRA para generación de imágenes de pixel art, desarrollado por ThalisAI, que se aplica sobre el modelo base ThalisAI/solstice-62m-pixel-art. Su propósito es especializar la generación hacia el personaje Minthara (de *Baldur's Gate 3*), produciendo sprites y retratos de 32×32 píxeles con varias vestimentas, vistas y poses.

El adaptador funciona tanto con el modo Regular (normal) como con Turbo del modelo base, y se activa colocando el nombre del personaje `Minthara` al inicio del prompt. Se entrenó en rango 16 y luego se redujo a rango 8, con preservación del conocimiento previo del modelo base mediante el 50 % de datos de retención para evitar deriva en prompts no relacionados.

Es relevante ahora por su enfoque de entrenamiento sobre un modelo base pequeño (62 millones de parámetros), su reproducibilidad documentada (configuración de entrenamiento, pérdidas de validación y comparativas visuales), y su publicación bajo licencia Apache 2.0, lo que facilita su estudio y reutilización en proyectos de generación de sprites retro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre un modelo de difusión de pixel art (base_model: ThalisAI/solstice-62m-pixel-art) |
| Parametros totales | No disponible (adaptador LoRA reducido a rango 8; el modelo base tiene 62 millones de parámetros) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen, sin ventana de contexto textual) |
| Tipos de cuantizacion | Pesos en fp32 y bf16 (minthara.safetensors y minthara.bf16.safetensors) |
| Idiomas soportados | No disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador sigue la arquitectura LoRA aplicada sobre las capas de atención y MLP del modelo base, incluyendo los dos bloques de píxeles de 32×32 (`all+pix`). La versión 1.0 (d62-1224) se entrenó en rango y alfa 16, con 50 % de preservación de conocimiento previo (sprites ordinarios generados por el modelo base sin el nombre), AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), tamaño de lote 16 y espejado activado. Posteriormente se redujo a rango 8 mediante el comando `reduce` del entrenador de publicación.

Los datos de entrenamiento son sprites sintéticos de Krea 2 (cuerpo completo y retratos) con aproximadamente uno de cada trece reservado para validación. Se completaron 5.000 pasos de 5.000; la pérdida de validación pasó de 0.1717 a 0.1037. En 156 sprites ordinarios retenidos generados por el modelo base 1.0 sin el nombre, la pérdida cambió un +0.5 % respecto al base. Existe además una versión beta (d62-1211) entrenada hasta el paso 5.000 de 10.000.

## Capacidades

- Generación de texto a imagen en estilo pixel art, con sprites y retratos de 32×32 píxeles.
- Especialización en un personaje concreto: Minthara, con rasgos consistentes (pelo blanco, armadura morada) entre semillas.
- Control de vestimenta mediante prompts (seis conjuntos documentados: armadura morada, túnica de campamento negra, armadura plateada con capa azul, abrigo de montar verde, vestido ciruela con collar dorado y corsé negro con pantalón oscuro).
- Control de proporciones (`game proportions` para cabeza grande y cuerpo corto, `film proportions` para figura más alta, o ninguna para retratos).
- Control de vistas y poses (cuerpo completo, busto, vista frontal, de lado, de espalda; pose de saludo con un brazo).
- Compatibilidad con los modos Regular y Turbo del modelo base; fuerza recomendada inicial de 1.0.
- Uso mediante nodo LoRA en Pixel Art Nodes o desde el script `generate.py` del modelo base.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio o visión.

## Casos de uso

- Generación de sprites para videojuegos independientes: el adaptador produce sprites consistentes de 32×32 píxeles de un personaje en varias vistas y poses, adecuado para hojas de sprites de juegos retro sin necesidad de dibujar cada fotograma.
- Creación de retratos pixel art para juegos de rol: los prompts de busto con vista frontal permiten obtener retratos de diálogo coherentes con el estilo del juego.
- Pruebas de concepto y prototipado rápido de personajes: cambiar de vestimenta con el mismo seed permite evaluar variantes de diseño de un personaje sin reentrenar el modelo.
- Investigación y educación sobre adaptadores LoRA: la documentación incluye configuración de entrenamiento, pérdidas y comparativas visuales, lo que sirve como estudio de caso reproducible en modelos pequeños de 62 millones de parámetros.
- Generación por lotes para redes sociales o colecciones: con dos seeds y varias variantes de prompt se pueden producir hojas de personajes para contenido retro, si la licencia del personaje lo permite en el caso concreto.
- Automatización de assets en pipelines creativos: la integración vía `generate.py` o Pixel Art Nodes permite incorporar la generación a un flujo de trabajo automatizado para materializar conceptos de personaje antes de un arte final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo se dispone de métricas de entrenamiento: pérdida de validación 0.1717 → 0.1037 y un cambio de pérdida de +0.5 % en 156 sprites ordinarios retenidos respecto al modelo base.

## Requisitos de hardware

- El adaptador LoRA es pequeño (rango 8, repo de 0.0 GB), pero la inferencia requiere cargar el modelo base de 62 millones de parámetros.
- VRAM estimada: no disponible en la información proporcionada; un modelo base de 62 millones de parámetros es ligero, pero no se especifica el consumo real en la model card.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible de forma explícita.
- Opciones de despliegue: nodo LoRA en Pixel Art Nodes (ComfyUI) o el script `generate.py` del modelo base (`pytorch/d62-1224/teacher.safetensors`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible, más allá del propio modelo base ThalisAI/solstice-62m-pixel-art, cuyas imágenes se incluyen a modo de comparación visual en el repositorio.

## Limitaciones y advertencias

- Licencia y derechos de propiedad intelectual: la licencia Apache 2.0 cubre los pesos del adaptador, pero Minthara es un personaje de *Baldur's Gate 3* de Larian Studios, en el mundo de *Dungeons & Dragons*. El repositorio no está afiliado ni respaldado por Larian Studios ni por Wizards of the Coast, y la licencia no otorga derechos sobre el personaje, el nombre ni la semejanza. Debe comprobarse la normativa aplicable, especialmente para uso comercial.
- Los sprites de entrenamiento fueron generados con Krea 2, su LoRA de pixel art y adaptadores de personaje comunitarios para Krea 2; las licencias de esas herramientas se aplican por separado. No se incluyen ni fusionan pesos de esos adaptadores.
- La semejanza visual del personaje no está garantizada en todos los seeds y prompts; la documentación indica que algunas vistas (como la espalda tres cuartos) pueden girar el rostro hacia el visor.
- Sin el nombre `Minthara` en el prompt, el control de arquero recoge el pelo blanco, mientras que el prompt de armadura sin nombre permanece cerca del modelo base.
- Riesgo de alucinación o artefactos propios de modelos de difusión pequeños: no se documentan métricas formales al respecto.
- No se especifican sesgos conocidos, idiomas soportados ni limitaciones de contexto, al tratarse de un modelo de texto a imagen.
- La versión beta (d62-1211) se detuvo en el paso 5.000 de 10.000 y no debe considerarse equivalente a la versión 1.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-minthara-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=minthara
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs

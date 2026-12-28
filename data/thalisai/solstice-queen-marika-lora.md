# ThalisAI/solstice-queen-marika-lora

## Resumen

Solstice Queen Marika LoRA es un adaptador LoRA de generación de imágenes texto-a-imagen desarrollado por ThalisAI, diseñado para añadir el personaje Queen Marika (de *Elden Ring*) al modelo base ThalisAI/solstice-62m-pixel-art. El LoRA produce sprites y retratos en pixel art de 32×32 píxeles con varias vistas, poses y seis conjuntos de vestuario definidos mediante prompts.

El adaptador se entrena sobre capas de atención y MLP del modelo base de 62 millones de parámetros, con preservación previa del 50 % para limitar la deriva en prompts no relacionados con el personaje. La versión 1.0 (d62-1224) se entrenó a rango y alpha 16 y se redujo posteriormente a rango 6. Es relevante porque muestra un flujo de entrenamiento de LoRA de personaje sobre un modelo de difusión pequeño y especializado en pixel art, con evaluación cuantitativa de deriva (+0,1 % de pérdida en sprites no condicionados) y pesos publicados bajo Apache 2.0.

El repositorio incluye pesos en safetensors (fp32 y bf16), configuración de entrenamiento, prompts de referencia y comparativas visuales con el modelo base. El uso previsto es la generación de sprites de personaje consistentes para videojuegos o prototipado visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión texto-a-imagen (base: ThalisAI/solstice-62m-pixel-art) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador) |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 (solo pesos del adaptador) |
| Formato de pesos | safetensors (`queen-marika.safetensors` fp32 y `queen-marika.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las capas de atención y MLP del modelo base Solstice 62M, un modelo de difusión texto-a-imagen especializado en pixel art de 32×32 píxeles. Se entrenó a rango y alpha 16 con AdamW a 2e-4 (100 pasos de warmup y tasa constante), batch 16, mirroring activado y un 50 % de preservación previa con sprites ordinarios generados por el modelo base sin el nombre del personaje. Tras 5.000 pasos se redujo a rango 6 mediante el comando `reduce` del entrenador de la release.

Los datos de entrenamiento son sprites sintéticos de cuerpo completo y retratos generados con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores de personaje de la comunidad para Krea 2; aproximadamente un octavo se reservó para validación. La pérdida de validación bajó de 0,1564 a 0,1088 (mínimo de 0,1030 en el paso 2.500). Sobre 156 sprites ordinarios no condicionados, la pérdida cambió un +0,1 % respecto al modelo base, lo que mide deriva y no similitud. Existe también una versión beta (d62-1211, paso 500 de 2.000) en el subdirectorio `d62-1211/`.

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles del personaje Queen Marika en cuerpo completo y retrato.
- Seis conjuntos de vestuario controlables por prompt (gown negro con ribete dorado, ropas azul marino con manto dorado, vestido blanco con faja dorada, armadura dorada con capa oscura, vestido dorado con abertura y brazaletes, vestido corsé negro con botas doradas).
- Control de proporciones mediante prompts: `game proportions` (cabeza más grande, cuerpo más corto), `film proportions` (figura más alta) o ninguna para retratos.
- Vistas y poses: frontal, lateral izquierdo, tres cuartos, trasera, de pie y sentada; el martillo dorado aparece en ambas semillas.
- Compatible con los modos Regular (normal) y Turbo del modelo base; fuerza recomendada inicial de 1.0.
- Integración con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- No dispone de tool calling, agentes, visión ni capacidades multilingües documentadas.

## Casos de uso

- Generación de sprites de personaje para prototipos de videojuego: el LoRA produce sprites de 32×32 con vistas frontales, laterales y traseras consistentes, adecuados para hojas de animación preliminares.
- Creación de retratos pixel art para fichas de personaje o diálogos: los prompts de retrato (por ejemplo, `black gown and gold collar, head-and-shoulders portrait`) generan bustos coherentes con el vestuario elegido.
- Exploración de variantes de vestuario en una misma identidad: los seis conjuntos de ropa permiten generar un catálogo visual del personaje manteniendo su silueta y trenza.
- Integración en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con el modelo base para generar lotes de sprites en flujos de trabajo existentes.
- Generación de material de referencia para artistas: las comparativas con el modelo base y los prompts documentados sirven para estudiar qué añade el adaptador y qué permanece igual.
- Evaluación de técnicas de LoRA de personaje: la configuración publicada (rango 16 reducido a 6, preservación previa del 50 %, métricas de deriva) sirve como referencia reproducible para experimentos similares.
- Creación de assets para mods o proyectos fan no comerciales, siempre que se respeten los derechos del personaje (ver limitaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida de validación de 0,1564 a 0,1088 (mínimo 0,1030 en el paso 2.500) y un cambio de pérdida del +0,1 % en 156 sprites no condicionados respecto al modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un LoRA sobre un modelo de 62 M de parámetros, el requisito dominante es el del modelo base, muy inferior al de modelos de difusión de miles de millones de parámetros.
- GPU recomendadas: no disponibles en la documentación; cualquier GPU capaz de ejecutar el modelo base de 62 M es suficiente.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPU de consumo actuales, aunque no hay cifras publicadas.
- Opciones de despliegue: ComfyUI mediante Pixel Art Nodes, o el script `generate.py` del repositorio del modelo base con el flag `--lora`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Queen Marika LoRA | LoRA texto-a-imagen sobre base de 62 M | Adaptador (base 62 M) | No aplica | Apache 2.0 (pesos del adaptador) | Hugging Face, 0 descargas, 0 likes |
| Solstice 62M pixel art (modelo base) | Modelo texto-a-imagen | 62 M | No aplica | No disponible en la información | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art para Krea 2 | No disponible | No aplica | No disponible en la información | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |
| Adaptadores de personaje de la comunidad para Krea 2 | LoRA de personaje | No disponible | No aplica | No disponible en la información | Comunidad |

La comparativa se limita a los modelos citados en la model card; no hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Queen Marika es un personaje de *Elden Ring* propiedad de FromSoftware y Bandai Namco Entertainment. El repositorio no está afiliado ni respaldado por ellos y la licencia Apache 2.0 de los pesos no concede derechos sobre el personaje, el nombre ni la imagen.
- Uso comercial: debe revisarse la normativa aplicable; la licencia del adaptador no cubre los derechos del personaje subyacente.
- La trenza dorada larga se lee mejor en vistas traseras; el aro fino es más pequeño que la corona del modelo base.
- En el vestido dorado, el pelo y el vestido se funden en una sola forma dorada.
- Las poses sentadas y el martillo dorado aparecen en ambas semillas, lo que sugiere poca variabilidad en esos atributos.
- El modelo base (62 M) es pequeño; la calidad y el detalle están limitados por la resolución de 32×32 píxeles.
- Los datos de entrenamiento son sintéticos (Krea 2 y adaptadores comunitarios); no se incluyen fotogramas de juego ni imágenes fuente.
- Las licencias de Krea 2 y del LoRA de pixel art se aplican por separado a esas herramientas.
- No hay datos de sesgos, alucinación ni evaluación multilingüe publicados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-queen-marika-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=queen-marika
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea-2-Pixel-Art-LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs

# ThalisAI/solstice-minthara-lora

## Resumen

Solstice Minthara LoRA es un adaptador LoRA de bajo rango para generación de imágenes de pixel art, desarrollado por ThalisAI y publicado bajo licencia Apache 2.0. Se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art (un modelo de difusión de 62 millones de parámetros especializado en sprites y retratos de pixel art) y añade la capacidad de generar representaciones consistentes del personaje Minthara, de *Baldur's Gate 3*, en formato 32×32 píxeles con varios atuendos, vistas y poses.

El adaptador se entrenó con sprites sintéticos generados mediante Krea 2 y adaptadores de personaje de la comunidad, con un rango y alpha de 16 aplicados a las capas de atención y MLP, y un 50 % de preservación previa. El repositorio incluye pesos en fp32 y bf16 en formato safetensors, y el adaptador funciona tanto con el modo Regular como con el modo Turbo del modelo base.

Su relevancia radica en que demuestra un flujo de trabajo completo de personalización de personajes sobre un modelo de difusión pequeño (62 M de parámetros), con documentación detallada de prompts, atuendos y controles de proporción, lo que facilita la reproducibilidad y el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 62 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imágenes) |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`minthara.safetensors` en fp32, `minthara.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M, un modelo de difusión text-to-image especializado en pixel art de 32×32 píxeles. El entrenamiento se realizó con sprites sintéticos generados con Krea 2 (cuerpo completo y retratos), incluyendo un conjunto de validación reservado, y con un 50 % de preservación previa para reducir el olvido de las capacidades originales del modelo base.

El proceso de entrenamiento alcanzó el paso 1.750 de 2.000, con una pérdida de validación que descendió de 0,1803 a 0,1163. Sobre 256 sprites ordinarios sin el nombre del personaje, la pérdida cambió un +3,48 % respecto al modelo base, una métrica que el autor indica explícitamente que mide deriva y no semejanza. La configuración completa de entrenamiento está disponible en `train-config.json` dentro del repositorio.

## Capacidades

- Generación de sprites y retratos de pixel art de 32×32 píxeles del personaje Minthara.
- Consistencia de personaje mediante la palabra clave `Minthara` al inicio del prompt.
- Seis atuendos predefinidos: armadura morada oscura con ribete plateado, túnica y pantalones negros de campamento, armadura plateada con capa azul, abrigo de montar verde, vestido ciruela con collar dorado, y corsé negro con pantalones oscuros.
- Control de proporciones mediante las etiquetas `game proportions` (cabeza más grande, cuerpo más corto), `film proportions` (figura más alta) o ninguna (para retratos).
- Vistas y poses: cuerpo completo, busto, vista frontal, vista lateral, vista de perfil y poses como saludar.
- Compatibilidad con los modos Regular (normal) y Turbo del modelo base.
- Fuerza de LoRA recomendada de 1.0 como punto de partida.
- Integración con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.

## Casos de uso

- Generación de sprites para videojuegos independientes: el adaptador produce sprites de 32×32 píxeles consistentes del personaje en múltiples atuendos y vistas, adecuados para prototipado rápido de assets en proyectos de pixel art con recursos limitados.
- Creación de hojas de personaje (character sheets): combinando las seis variantes de atuendo y las vistas frontal, lateral y de perfil se pueden generar hojas de referencia coherentes para animación o documentación de personajes.
- Retratos para diálogos e interfaces: el modo retrato (sin etiqueta de proporción) genera bustos de 32×32 píxeles utilizables en cajas de diálogo o menús de selección de personaje.
- Personalización de personajes en proyectos de fans y mods: al ser un LoRA entrenado sobre un personaje concreto, permite generar variaciones de vestuario no presentes en el material original (por ejemplo, el abrigo amarillo de lluvia mencionado en la model card) manteniendo el parecido.
- Integración en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros nodos de generación y postprocesado, facilitando la producción por lotes de sprites con semillas controladas.
- Evaluación y experimentación con modelos pequeños: al tratarse de un modelo base de 62 M de parámetros, sirve como banco de pruebas para estudiar el efecto de LoRA, la preservación previa y la deriva sobre modelos de difusión ligeros.
- Generación reproducible con semillas fijas: la documentación incluye prompts exactos y semillas 0 y 1 para cada columna de la galería, lo que permite reproducir resultados y comparar configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos proporcionados por el autor son métricas de entrenamiento: pérdida de validación de 0,1803 a 0,1163 en el paso 1.750 de 2.000, y un cambio de pérdida del +3,48 % sobre 256 sprites ordinarios sin el nombre del personaje respecto al modelo base (métrica de deriva, no de semejanza).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 62 M de parámetros, el requisito dominante es el del modelo base, que es muy reducido.
- GPU recomendadas: no disponible; por el tamaño del modelo base (62 M), es previsible que funcione en GPU consumer de gama baja, aunque el autor no publica requisitos concretos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna, dado el tamaño del modelo base; no se especifican modelos concretos.
- Opciones de despliegue: script `generate.py` del modelo base con el flag `--lora`, y nodo LoRA de Pixel Art Nodes para ComfyUI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información disponible.

## Limitaciones y advertencias

- El adaptador se entrenó hasta el paso 1.750 de 2.000, por lo que no completó el entrenamiento planificado.
- La consistencia no es perfecta: según la model card, un perfil puede girarse hacia el visor y pedir un saludo a veces levanta ambos brazos.
- El prompt de armadura sin nombre puede adquirir el tono de piel del personaje.
- El cambio de pérdida del +3,48 % sobre sprites sin el nombre mide deriva respecto al modelo base, no semejanza con el personaje.
- Minthara es un personaje de *Baldur's Gate 3* de Larian Studios, ambientado en el mundo de *Dungeons & Dragons*; el repositorio no está afiliado ni respaldado por Larian Studios ni por Wizards of the Coast.
- La licencia Apache 2.0 cubre únicamente los pesos del adaptador y no otorga derechos sobre el personaje, su nombre o su semejanza; es necesario revisar las normas aplicables, especialmente para uso comercial.
- Las licencias de Krea 2 y del LoRA de pixel art se aplican por separado a esas herramientas.
- No se incluyen fotogramas de juego, imágenes de películas ni otras imágenes fuente en el repositorio.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación en la documentación disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-minthara-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=minthara
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs

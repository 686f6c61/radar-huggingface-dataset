# wesjos/Anima-Genshin-TCG-Lora

## Resumen

Anima-Genshin-TCG-Lora es un adaptador LoRA de estilo para la familia de modelos de difusión Anima (CircleStone Labs y Comfy Org), orientado a la generación de ilustraciones con estética de carta coleccionable o gacha. El adaptador reproduce una dirección artística concreta: marcos de carta, cartas elementales flotantes y composición tipo banner, inspirada en el universo visual de Genshin Impact. Lo publica el usuario wesjos en Hugging Face, con 62 descargas y un tamaño de repositorio de 0,2 GB.

Se trata de un LoRA de tipo DiT-only (sin clave CLIP), pensado para cargarse sobre checkpoints de la familia Anima mediante `LoraLoaderModelOnly` en ComfyUI o `load_lora_weights` en diffusers. No es un modelo autónomo: requiere el checkpoint base `circlestone-labs/Anima` para funcionar. Su relevancia radica en que permite obtener un estilo muy específico de ilustración de cartas con un único adaptador ligero, sin reentrenar el modelo completo.

El adaptador está pensado para el pipeline text-to-image y se distribuye en formato safetensors. La model card indica que funciona sobre los tres checkpoints oficiales de la familia (Base, Aesthetic y Turbo), con mayor fidelidad sobre `anima-base-v1.0`, que es la variante con la que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión (DiT-only, sin clave CLIP) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos) |
| Licencia | other (no comercial, según la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre el bloque de difusión (DiT) del modelo Anima. La model card especifica que el fichero no contiene claves CLIP, por lo que debe cargarse con `LoraLoaderModelOnly` en ComfyUI (no con `LoraLoader`) o mediante `load_lora_weights` en diffusers. ComfyUI mapea el espacio de nombres `diffusion_model.*` a través de su ruta `diffusers2_lora`, de modo que el fichero carga sin conversión previa.

No se detallan en la información disponible el número de pasos de entrenamiento, el dataset utilizado, el rango del LoRA ni si hubo algún tipo de ajuste adicional. La model card describe el efecto como "activado por la descripción del prompt", con una palabra de activación opcional (`genshintcg_style`) que no es obligatoria. El adaptador se entrenó sobre `anima-base-v1.0` y, según el autor, transfiere limpiamente a `anima-aesthetic-v1.1` y `anima-turbo-v1.1` por herencia de linaje.

## Capacidades

- Generación de ilustraciones text-to-image con estética de carta coleccionable o gacha.
- Composición con marcos de carta, cartas elementales flotantes y dirección artística tipo banner.
- Estilización de personajes de franquicias como Genshin Impact, Honkai o Samurai Shodown (según los ejemplos de la galería).
- Funciona con palabra de activación opcional (`genshintcg_style`); el efecto se activa por la descripción del prompt.
- Compatible con apilado de otros LoRA de la misma familia (fuerza recomendada de 0,6 a 0,7 al combinar).
- Compatible con los checkpoints Base, Aesthetic y Turbo de Anima.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de imagen).
- Capacidades multilingües: no disponibles; los ejemplos de prompt están en inglés.

## Casos de uso

- Ilustración de cartas para juegos coleccionables: el adaptador genera composiciones con marco de carta y elementos flotantes, adecuado para prototipar arte de cartas de un TCG sin encargar ilustraciones individuales.
- Diseño de fan art de Genshin Impact: permite producir retratos estilizados de personajes como Furina, Hu Tao o Nahida con la estética de carta del juego, útil para comunidades y portfolios.
- Prototipado rápido de arte para gacha: equipos de diseño pueden generar variaciones de personajes con estética de carta para validar direcciones visuales antes de la producción final.
- Creación de banners y material promocional: la composición tipo banner del adaptador encaja en cabeceras de eventos, promociones o publicaciones en redes.
- Exploración de estilo con apilado de LoRA: combinado con otros adaptadores de la familia (fuerza 0,6-0,7), permite mezclar la estética de carta con otros estilos.
- Generación en local con ComfyUI: al ser un LoRA ligero (0,2 GB), se integra en flujos de trabajo existentes de ComfyUI con `LoraLoaderModelOnly` sobre Anima.
- Iteración con Turbo para previsualización: sobre `anima-turbo-v1.1` con 8-12 pasos y CFG 1, permite generar borradores rápidos antes de renderizar la versión final en Base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del checkpoint Anima base, no del LoRA (0,2 GB adicionales).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador en sí es ligero, pero el requisito real lo marca el checkpoint Anima.
- Opciones de despliegue: ComfyUI (con `LoraLoaderModelOnly`) y diffusers (`DiffusionPipeline` + `load_lora_weights`).
- Resoluciones soportadas: 512² a 1536² (768×1344, 832×1216, 1024×1024, 1920×1280).
- Ajustes de muestreo: sampler `er_sde` con scheduler `simple`, 30-40 pasos, CFG 4,0-4,5; en Turbo, 8-12 pasos con CFG 1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Anima-Genshin-TCG-Lora | LoRA de estilo (TCG) | circlestone-labs/Anima | other (no comercial) | Hugging Face, 62 descargas |
| Anima-PantyAndStocking-Lora | LoRA de estilo | circlestone-labs/Anima | no disponible | Hugging Face (mismo autor) |
| Anima-SexyFeet-Lora | LoRA de estilo | circlestone-labs/Anima | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks ni de otros adaptadores comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other" con restricción no comercial explícita en la model card; verificar los términos antes de cualquier uso en producción.
- Requiere el checkpoint base Anima; no es un modelo autónomo.
- Es un adaptador DiT-only: debe cargarse con `LoraLoaderModelOnly`, no con `LoraLoader`.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía, texto o detalles inconsistentes.
- Sesgos: no documentados en la información disponible; al estar orientado a personajes de franquicias, puede reproducir sesgos de representación de los datos de entrenamiento.
- La galería incluye una imagen generada con un prompt que contiene contenido explícito (`naked`), lo que indica que el adaptador puede producir contenido para adultos; requiere moderación en entornos públicos.
- No hay información sobre idiomas soportados; los ejemplos usan prompts en inglés.
- El efecto de estilo puede requerir ajuste de fuerza (0,8-1,0) y de prompt para evitar sobreestilización.
- No se documentan limitaciones de contexto ni de resolución más allá del rango 512²-1536².

## Enlaces

- [Hugging Face: wesjos/Anima-Genshin-TCG-Lora](https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora)
- [Modelo base: circlestone-labs/Anima](https://huggingface.co/circlestone-labs/Anima)
- [LoRA hermano: wesjos/Anima-PantyAndStocking-Lora](https://huggingface.co/wesjos/Anima-PantyAndStocking-Lora)
- [LoRA hermano: wesjos/Anima-SexyFeet-Lora](https://huggingface.co/wesjos/Anima-SexyFeet-Lora)
- [Demo 01 (Furina)](https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora/resolve/main/demo/genshintcg_01.png)
- [Demo 02 (Furina)](https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora/resolve/main/demo/genshintcg_02.png)
- [Demo 03 (Hu Tao)](https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora/resolve/main/demo/genshintcg_03.png)
- [Demo 04 (Nahida)](https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora/resolve/main/demo/genshintcg_04.png)
- [Demo 05 (Nakoruru)](https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora/resolve/main/demo/genshintcg_05.png)
- [Demo 06 (Silver Wolf)](https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora/resolve/main/demo/genshintcg_06.png)

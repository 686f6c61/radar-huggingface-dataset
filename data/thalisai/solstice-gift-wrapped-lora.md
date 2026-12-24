# ThalisAI/solstice-gift-wrapped-lora

## Resumen
Solstice Gift Wrapped LoRA es un adaptador de estilo LoRA para el modelo de generación de imágenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su función concreta es transformar la representación de cualquier sujeto en un regalo envuelto: al anteponer el disparador `gift wrapped` a una descripción, el modelo añade un lazo y un cordón rojos alrededor del sujeto y, en muchos casos, un paquete con cinta cruzada.

El adaptador se apoya en el modelo base Solstice 62M (release d62-1211) y se distribuye en formato safetensors con rango 16 y 2,5 millones de parámetros en fp32. La relevancia es acotada: no es un modelo generalista, sino una pieza de estilización estacional pensada para el ecosistema de Solstice (ComfyUI mediante Pixel Art Nodes, atlas de LoRAs y embeddings).

Técnicamente, la LoRA se entrena sobre pares de sprites pixel art de 32×32 redibujados como regalos, con un conjunto previo para preservar el comportamiento del modelo base cuando el disparador no aparece. Licencia Apache 2.0 y cero descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (loRA, rango 16); base: 62M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (`gift-wrapped.bf16.safetensors`) |
| Idiomas soportados | no disponible (prompts en inglés en la documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La LoRA actúa sobre todas las capas lineales de atención y MLP del modelo base, además de las capas de pixel, con rango 16. El entrenamiento emplea AdamW con tasa de aprendizaje 2e-4, batch 16, 1.500 pasos y aplicación de espejo (mirroring). Cada lote combina al 50% el conjunto objetivo (sprites redibujados como regalos) y un conjunto previo de 239 sprites planos con las mismas descripciones pero sin el disparador, mecanismo que mantiene el comportamiento del modelo base en prompts ordinarios.

Los datos de entrenamiento se generaron a partir de 239 sprites del propio modelo base, generados con descripciones planas y posteriormente ampliados y redibujados por Krea 2 con la LoRA de pixel art de ThalisAI (image-to-image a fuerza 0,9), pidiendo explícitamente regalo con cordón rojo y lazo grande, y reconvertidos a 32×32. Se reservaron 24 pares para validación. La pérdida de validación cayó de 0,1626 en el modelo base a 0,1270 a los 250 pasos, estabilizándose entre 0,122 y 0,125 hasta los 1.500; sobre 256 sprites ordinarios sin disparador, la pérdida del adaptador a 1.500 pasos es un 3,2% superior a la del base. El checkpoint de 1.500 pasos se eligió manualmente.

## Capacidades
- Estilización condicionada por texto: antepone `gift wrapped` y envuelve objetos, animales o personas con lazo y cordón rojos.
- Conversión de objetos de formas rectangulares en cajas de regalo con cinta cruzada.
- Añadió de lazo a animales y personas mantenimiento su silueta, o representarlos sosteniendo un regalo.
- Tratamiento de objetos largos y finos (por ejemplo una espada) con lazo en el extremo y cordón alrededor.
- Generación pixel art a 32×32 integrada con los prefijos automáticos de `generate.py`.
- Funcionamiento tanto sobre el modelo Regular como sobre los variantes Turbo (con fuerza ajustable si el efecto se excede).
- Integración en ComfyUI mediante Pixel Art Nodes.
- No es un modelo independiente: no realiza generación sin el modelo base ni el text encoder correspondiente.

## Casos de uso
- Ilustración estacional para tiendas o tarjetas: generar sprites de objetos a la venta envueltos como regalos mediante `gift wrapped, <objeto>` y usar la salida como actividad promocional de temporada.
- Assets de videojuego con temática navideña: producir variantes 32×32 de sprites existentes (armas, mascotas, decorados) coherentes con el estilo pixel art del proyecto.
- Prototipado rápido de escenas: combinar varias generaciones con el mismo seed y distintos sujetos para evaluar composiciones de escena con regalos antes del arte final.
- Interfaces o avatares personalizados: crear retratos pixel art de usuarios o mascotas con lazo, manteniendo la silueta original según el comportamiento documentado para animales y personas.
- Aplicaciones educativas o lúdicas: generar pistas visuales de regalos para juegos de adivinanza o actividades infantiles, donde la transformación de un objeto cotidiano en paquete facilita la mecánica.
- Experimentación en investigación sobre estilización con LoRA: el caso constituye un ejemplo reproducible de adaptación de un modelo de difusión pequeño con conjunto previo y validación documentada.
- Integración en pipelines de ComfyUI: incorporar el adaptador en flujos de trabajo existentes de Pixel Art Nodes para cubrir tareas de tematización bajo demanda.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar en la información disponible. La documentación sí ofrece métricas internas de entrenamiento:

| Metrica | Valor |
|---|---|
| Pérdida de validación (base, pares retenidos) | 0,1626 |
| Pérdida de validación (LoRA, 250 pasos) | 0,1270 |
| Pérdida de validación (LoRA, 500-1.500 pasos) | 0,122-0,125 |
| Pérdida en sprites ordinarios sin disparador (1.500 pasos) | +3,2% respecto al base |

## Requisitos de hardware
- VRAM para inferencia: 1,0 a 1,4 GB de memoria GPU si se usa el text encoder `prism-60m` (no sujeto a gating); el text encoder por defecto está restringido y puede requerir más memoria.
- GPU recomendadas: no hay recomendaciones oficiales; el tamaño reducido del modelo base (62M) permite ejecución en GPU de consumo.
- Cabe en GPU de consumo: el rango de 1,0-1,4 GB es compatible con tarjetas de 4 GB o superiores; no se proporción datos concretos por modelo.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M; ComfyUI a través de Pixel Art Nodes.
- Latencia y throughput: no disponibles.
- Configuración de muestreo documentada: 30 pasos Heun y guía 4.0; seeds 42 y 43 en los ejemplos.

## Comparativa con modelos similares
No disponible. En la información proporcionada no se listan adaptadores de estilización comparables ni versiones alternativas del mismo modelo con las que contrastarlo.

## Limitaciones y advertencias
- El adaptador solo encaja con los pesos del release d62-1211; no garantiza compatibilidad con otras versiones.
- El color del cordón y del lazo es siempre rojo, lo que reduce la visibilidad en sujetos rojos (manzana, cangrejo) frente a sujetos de otros colores.
- A fuerza 1,25 el efecto se intensifica y empieza a ocultar el sujeto; el rango documentado como óptimo es 0,75-1,0.
- Sin el disparador `gift wrapped`, los prompts quedan cerca del modelo base, aunque la pérdida sobre sprites ordinarios es un 3,2% superior, ligeramente degradada.
- En algunas semillas, objetos como sillas, botas o setas se convierten en paquetes cerrados y pierden su forma original.
- Funciona peor en Turbo si no se reduce la fuerza.
- No hay datos publicados sobre sesgos, alucinación en prompts anómalos ni comportamiento en idiomas distintos del inglés.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- Requiere descargar aparte el modelo base y, si no se opta por `prism-60m`, un text encoder con acceso restringido.
- Licencia Apache 2.0: no se documentan restricciones adicionales para uso comercial, pero conviene verificar los términos del modelo base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-gift-wrapped-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M (text encoder alternativo): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=gift-wrapped
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Perfil del autor: https://github.com/thalismind
- Otros LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art

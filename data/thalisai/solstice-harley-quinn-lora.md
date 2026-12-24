# ThalisAI/solstice-harley-quinn-lora

## Resumen
`ThalisAI/solstice-harley-quinn-lora` es un adaptador LoRA de tipo text-to-image desarrollado por ThalisAI que incorpora el personaje Harley Quinn al modelo base `ThalisAI/solstice-62m-pixel-art`, un generador de pixel art de 62 millones de parámetros. El adaptador se distribuye en formato safetensors y está pensado para generar sprites y retratos de 32x32 píxeles con seis atuendos distintos del personaje, tanto en proporciones de videojuego como de película.

El LoRA permite controlar el atuendo mediante descripciones textuales y posición del personaje mediante indicaciones de vista (frontal, tres cuartos, lateral), además de la proporción (game proportions o film proportions). Funciona tanto con el modo Regular como con el modo Turbo del modelo base, con una fuerza recomendada de 1.0 y el nombre del personaje al inicio del prompt.

Es relevante para desarrolladores de videojuegos indie, artistas de pixel art y quienes construyen pipelines de generación de sprites coherentes, ya que evita reentrenar el modelo base para obtener un personaje consistente en múltiples vistas y variantes de vestuario.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image (Solstice 62M) |
| Parametros totales | No disponible (el adaptador se distribuye con archivos fp32 y bf16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se ofrecen variantes fp32 y bf16 del adaptador) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M, un generador de pixel art de difusión de 62 millones de parámetros. El entrenamiento usó 288 sprites sintéticos generados con Krea 2, de los cuales 252 se destinaron a entrenamiento (incluidos 83 retratos) y 36 quedaron como conjunto de validación, con un 50% de preservación previa (prior preservation) para reducir la deriva sobre el modelo base.

El entrenamiento se detuvo en el paso 1.750 de 2.000. La pérdida de validación descendió de 0.1756 a 0.1102. Como medida de deriva, sobre 256 sprites genéricos sin el nombre del personaje en el prompt, la pérdida aumentó un 3.99% respecto al modelo base; el autor aclara que esta métrica mide deriva y no fidelidad al personaje.

## Capacidades
- Generación de sprites y retratos de pixel art de 32x32 píxeles del personaje Harley Quinn.
- Seis atuendos predefinidos: traje de arlequín rojo y negro con capucha de dos puntas, chaqueta roja y azul con camiseta blanca y coletas rubias, sudadera roja con coletas, corsé rojo y negro con coletas, top tipo bikini rojo y negro con pantalón corto y medias de rejilla, y top halter rojo con pantalón corto negro y medias de rejilla.
- Control de proporciones mediante indicaciones del prompt: `game proportions` (cabeza más grande y cuerpo más corto), `film proportions` (figura más alta) o ninguna para retratos.
- Control de vista: frontal, tres cuartos o lateral, y encuadre de cuerpo completo o de cabeza y hombros.
- Compatibilidad con los modos Regular y Turbo del modelo base.
- Integración mediante un nodo LoRA en Pixel Art Nodes (repositorio de ComfyUI del autor) o mediante el script `generate.py` del modelo base.
- Capacidad multilingüe: no disponible (los ejemplos de prompt están en inglés).

## Casos de uso
- Generación de sprites para videojuegos 2D: generar hojas de personaje en múltiples vistas y atuendos con un único LoRA, reduciendo el trabajo manual de pixel art para prototipos.
- Diseño de retratos de personaje para diálogos: usar los prompts de retrato de cabeza y hombros para producir avatares coherentes en distintas expresiones de vestuario.
- Creación de variantes de vestuario para skins: cambiar la descripción del atuendo en el prompt para obtener variantes estilísticas sin reentrenar el adaptador.
- Integración en pipelines de ComfyUI: usar el nodo LoRA de Pixel Art Nodes dentro de flujos existentes de generación de arte pixelado con control de seed y fuerza del adaptador.
- Generación por lotes mediante script: automatizar la producción de sprites con `generate.py` y distintos seeds para elegir la silueta más limpia.
- Trabajo de investigación sobre adaptadores LoRA en modelos de difusión pequeños: el modelo sirve como caso de estudio de bajo coste (62M de parámetros base) con métricas de deriva publicadas.
- Prototipado de conceptos para arte de fans o proyectos independientes, respetando las restricciones de derechos sobre el personaje que se detallan más abajo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de entrenamiento: pérdida de validación de 0.1756 a 0.1102 y un incremento del 3.99% en la pérdida sobre 256 sprites sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un LoRA sobre un modelo base de 62M de parámetros, la huella es reducida y el adaptador se ofrece en fp32 y bf16 (bf16 ocupa la mitad).
- GPU recomendadas: no disponibles (no se especifican requisitos en la model card).
- Compatibilidad con GPU de consumo: previsiblemente sí dado el tamaño del modelo base, aunque no se confirma en la información disponible.
- Opciones de despliegue: script `generate.py` del modelo base y nodo LoRA de Pixel Art Nodes para ComfyUI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de personaje sobre modelos de difusión pequeños de pixel art).

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: propio de los modelos de difusión; el autor advierte de que algunas vistas laterales o de tres cuartos pueden girar hacia el espectador y recomienda probar otro seed antes de aumentar la fuerza del LoRA.
- Limitaciones de contexto o idioma: los ejemplos de prompt están en inglés y no se declaran idiomas soportados.
- Restricciones de licencia: la licencia Apache 2.0 cubre los pesos del adaptador, pero no otorga derechos sobre el personaje, el nombre ni la imagen de Harley Quinn. El proyecto es independiente y no está respaldado por los titulares de derechos, por lo que el uso comercial del personaje puede requerir autorización adicional.
- Caveats para producción: el entrenamiento se detuvo en el paso 1.750 de 2.000; la métrica de deriva (+3.99%) no evalúa la fidelidad al personaje; el repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-harley-quinn-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Repositorio Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuración de entrenamiento: `train-config.json` en el repositorio del modelo
- Prompts de ejemplo: `prompts.txt` en el repositorio del modelo
- Licencia: `LICENSE` (Apache 2.0) en el repositorio del modelo

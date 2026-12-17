# ThalisAI/solstice-albedo-lora

## Resumen

Solstice Albedo LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo base ThalisAI/solstice-62m-pixel-art, un generador de texto a imagen especializado en pixel art de 32×32 píxeles. Lo desarrolla ThalisAI y su función es incorporar el personaje "Albedo" al modelo base, con cinco conjuntos de ropa predefinidos (vestido blanco con cuello dorado, armadura completa negra y violeta, chaqueta militar blanca, vestido de gala burdeos y vestido negro con corsé) y la capacidad de generar tanto sprites de cuerpo completo como retratos en proporciones de juego o de cine.

El adaptador se distribuye en formato safetensors en dos variantes (fp32 y bf16) y se activa mediante la palabra clave `Albedo` al inicio del prompt. Es relevante porque demuestra un flujo de trabajo completo de personalización de un modelo de difusión pequeño (62 millones de parámetros) para generación de sprites pixel art consistentes, con un coste de entrenamiento bajo (158 sprites sintéticos, 1.500 pasos) y licencia Apache 2.0 sobre los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image |
| Parametros totales | No disponible (adaptador; el modelo base tiene 62M) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de texto a imagen, no de lenguaje) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos) |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (`albedo.safetensors`, `albedo.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M, un modelo de difusión de texto a imagen orientado a pixel art de 32×32. El entrenamiento se realizó sobre 180 sprites sintéticos generados con Krea 2, de los cuales 158 se usaron para entrenamiento (incluyendo 41 retratos) y 22 quedaron como conjunto de validación. Se aplicó un 50% de preservación del prior para reducir el olvido del modelo base.

El entrenamiento se detuvo en el paso 1.500 de 2.000, con una pérdida de validación que descendió de 0,2443 a 0,1361. Sobre 256 sprites ordinarios sin la palabra clave, la pérdida cambió un +3,15% respecto al modelo base, una métrica que el autor presenta como medida de deriva y no de fidelidad al personaje. El adaptador funciona tanto con la variante Regular (normal) como con Turbo del modelo base.

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles del personaje Albedo.
- Generación de retratos de cabeza y hombros, además de figuras de cuerpo completo.
- Control de proporciones mediante las etiquetas `game proportions` (cabeza más grande, cuerpo más corto) y `film proportions` (figura más alta); sin ninguna de las dos se generan retratos.
- Cinco conjuntos de ropa predefinidos activables mediante descripción textual en el prompt.
- Vistas múltiples: frontal, trasera y tres cuartos, según los ejemplos de la model card.
- Compatibilidad con las variantes Regular y Turbo del modelo base.
- No dispone de tool calling, agentes, capacidades multilingües documentadas ni modos de razonamiento, al ser un modelo de texto a imagen.

## Casos de uso

- Generación de sprites para videojuegos 2D: el adaptador produce sprites de 32×32 del personaje en cinco atuendos y vistas frontal y trasera, listos para integrarse en hojas de sprites de un juego retro o roguelike.
- Creación de retratos para diálogos: con prompts de tipo `head-and-shoulders portrait, three-quarter view facing left` se obtienen retratos consistentes del personaje para cajas de diálogo o fichas de personaje.
- Prototipado rápido de personajes: al entrenarse sobre solo 158 sprites, el flujo completo (generación de datos sintéticos con Krea 2, entrenamiento LoRA y validación) es replicable para otros personajes con presupuesto de cómputo reducido.
- Comparación de proporciones game/film: las etiquetas `game proportions` y `film proportions` permiten generar el mismo personaje con dos estilos de cuerpo para evaluar cuál encaja mejor en un proyecto concreto.
- Pruebas de deriva del modelo base: el adaptador sirve como caso de estudio para medir cuánto afecta un LoRA de personaje a prompts no relacionados (+3,15% de pérdida en 256 sprites de control).
- Integración en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generación con el modelo base y automatizar lotes de sprites en un pipeline de arte.
- Evaluación de derechos de personaje: el caso ilustra cómo un adaptador Apache 2.0 no otorga derechos sobre el personaje o su imagen, útil como referencia para proyectos independientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida de validación de 0,2443 a 0,1361 en el paso 1.500 de 2.000, y un cambio de +3,15% en la pérdida sobre 256 sprites de control sin la palabra clave.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 62 millones de parámetros, por lo que la inferencia es viable en GPU de consumo, pero no se especifican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del modelo base (62M) es razonable esperar que quepa en GPU consumer, pero no hay datos confirmados.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y el nodo LoRA de Pixel Art Nodes para ComfyUI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de personaje para pixel art) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre únicamente los pesos del adaptador; no otorga derechos sobre el personaje, el nombre ni la imagen de Albedo.
- Proyecto independiente no respaldado por los titulares de derechos del personaje.
- El adaptador está entrenado sobre un conjunto muy pequeño (158 sprites sintéticos), lo que puede limitar la variedad de poses y expresiones.
- Solo se documentan prompts en inglés; no hay información sobre soporte multilingüe.
- El cambio de +3,15% en la pérdida sobre prompts no relacionados indica cierta deriva del modelo base, aunque el autor no la cuantifica en términos de calidad visual.
- No hay datos de benchmarks ni de calidad subjetiva más allá de las imágenes de muestra.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- El tamaño del repo aparece como 0.0 GB, lo que puede indicar que los pesos no estaban disponibles o no se habían subido en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-albedo-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Fichero de prompts de ejemplo: `prompts.txt` (referenciado en la model card)
- Configuración de entrenamiento: `train-config.json` (referenciado en la model card)
- Licencia: `LICENSE` (Apache 2.0, referenciado en la model card)

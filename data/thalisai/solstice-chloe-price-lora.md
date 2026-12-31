# ThalisAI/solstice-chloe-price-lora

## Resumen

Solstice Chloe Price LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de texto a imagen, desarrollado por ThalisAI sobre su modelo base Solstice 62M de pixel art. Su función concreta es reproducir al personaje Chloe Price en formato de sprites y retratos de 32×32 píxeles, con varias combinaciones de vestuario, proporciones y vistas (frontal, trasera y retrato). El adaptador se publica en formato safetensors y es compatible tanto con el modelo Regular como con la variante Turbo del modelo base.

La relevancia del adaptador está en que expone un caso de personalización de personaje con un modelo pequeño (62M de parámetros en la base), orientado a la generación de arte pixelado controlada mediante prompts estructurados. El autor documenta compatibilidad con tres codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B) y con ajustes de intensidad (recomienda partir de 1.0). El repositorio ocupa 0.0 GB y cuenta con 5 likes y 0 descargas en el momento de la consulta.

El modelo base es Solstice 62M, un modelo de difusión de texto a imagen de arquitectura no detallada en la información disponible. La licencia del adaptador es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base de difusión de texto a imagen (Solstice 62M) |
| Parametros totales | No disponible para el adaptador; el modelo base declara 62M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (según los archivos publicados: `chloe-price.safetensors` y `chloe-price.bf16.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango y alpha 16 aplicada sobre las capas de atención y MLP del modelo base, incluyendo los dos bloques de píxeles de 32×32 (configuración que el autor denomina `all+pix`). Se entrenó con preservación de conocimiento previo del 50 % (sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y después constante), tamaño de lote 16 y aumento de datos por espejo. El adaptador se publica con su rango completo de entrenamiento.

Los datos de entrenamiento son sprites sintéticos de Krea 2, de cuerpo completo y retratos, con aproximadamente un 10 % reservado para validación. Cada pie de imagen de entrenamiento se codificó con uno de tres codificadores de texto elegidos aleatoriamente: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto. El entrenamiento alcanzó el paso 5.000 de 5.000, con una pérdida de validación que descendió de 0.1288 a 0.0717 (mínimo en el paso 5.000) sobre 156 muestras retenidas. Esta es toda la información técnica de entrenamiento disponible; no se documenta el procedimiento de alineamiento (RLHF/DPO) ni la composición detallada del conjunto de datos.

## Capacidades

- Generación de texto a imagen orientada a sprites y retratos en pixel art de 32×32 píxeles.
- Personalización de personaje mediante la activación del nombre `Chloe Price` al inicio del prompt.
- Control de proporciones mediante las etiquetas `game proportions` (cabeza más grande y cuerpo más corto), `film proportions` (figura más alta) o ninguna de ellas para retratos.
- Seis combinaciones de vestuario documentadas: chaqueta negra sobre camiseta blanca de calavera y vaqueros azules; camiseta sin mangas blanca de calavera y vaqueros rotos; camisa de cuadros roja y pantalón negro; chaqueta de campo oliva y pantalón cargo; vestido punk morado y botas negras; bañador negro entero.
- Generación de vistas controladas: cuerpo completo frontal, cuerpo completo trasero, frontal cinematográfica, trasera cinematográfica y retrato.
- Compatibilidad con los modelos base Solstice Regular (normal) y Turbo, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- No se documenta soporte de tool calling, razonamiento agéntico, capacidades multilingües ni modos de audio o visión.

## Casos de uso

- Creación de sprites de personaje para videojuegos indie: el adaptador permite generar hojas de personaje en 32×32 con varias vistas (frontal, trasera y retrato) y distintos vestuarios, manteniendo rasgos consistentes como el pelo azul y la gorra.
- Generación de retratos para fichas de personaje: con la etiqueta de retrato y una descripción de vestuario se obtienen bustos coherentes que pueden usarse como avatares o ilustraciones de menú.
- Prototipado rápido de arte para juegos de rol o narrativos: la combinación de proporciones `game` y `film` permite comparar estilos de figura antes de comprometer recursos de arte final.
- Pruebas comparativas de estilos de vestuario: las seis combinaciones documentadas facilitan generar variantes de un mismo personaje para evaluar qué diseño encaja con la estética del proyecto.
- Integración en flujos de ComfyUI: el adaptador cuenta con un nodo LoRA específico (Pixel Art Nodes), lo que permite incorporarlo a pipelines de generación por lotes con semillas fijas.
- Evaluación de adaptadores LoRA en modelos pequeños: el caso sirve como referencia para estudiar cómo un adaptador de rango 16 sobre un modelo de 62M mantiene la coherencia del personaje con preservación del conocimiento previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador se publica en fp32 y bf16; el archivo bf16 ocupa la mitad que el fp32. El repositorio completo ocupa 0.0 GB.
- Al ser un adaptador sobre un modelo base de 62M, los requisitos de VRAM vienen determinados principalmente por el modelo base y el codificador de texto. No se dispone de medidas concretas de VRAM en la información proporcionada.
- El codificador T5Gemma 2B es una descarga con acceso restringido (gated), según el autor; el codificador Prism 60M es la opción por defecto.
- Opciones de despliegue documentadas: script `generate.py` del repositorio del modelo base y nodo LoRA en Pixel Art Nodes para ComfyUI.
- No se documentan latencia ni throughput estimados. El autor indica que la configuración Regular con T5Gemma 2B es más lenta que la Turbo de 20 pasos con Prism 60M.

## Comparativa con modelos similares

No disponible. No se han documentado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de personaje para modelos de pixel art) con especificaciones o resultados comparables.

## Limitaciones y advertencias

- Riesgo de alucinación y artefactos: el autor advierte de que la guitarra puede cambiar de forma y de que un retrato sonriente puede exagerar los dientes; recomienda un busto serio para expresiones más contenidas.
- Contaminación en prompts no activados: sin el nombre `Chloe Price` en el prompt, el adaptador puede introducir algunos mechones azules en personajes femeninos no relacionados y una forma similar a una gorra en personajes con camisa de cuadros.
- Limitaciones de estilo y resolución: el adaptador está entrenado específicamente para sprites de 32×32, con proporciones y vistas acotadas; no se documenta su comportamiento fuera de ese dominio.
- Idiomas: no se documentan idiomas soportados para los prompts.
- Licencia: Apache 2.0, sin restricciones comerciales conocidas, pero debe verificarse la licencia y las condiciones del modelo base Solstice 62M y de los codificadores de texto (T5Gemma 2B es un recurso con acceso restringido).
- Caveat de producción: el contador del repositorio indica 0 descargas, lo que sugiere un uso muy limitado y sin validación externa; no se han publicado benchmarks que respalden el rendimiento del adaptador en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-chloe-price-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=chloe-price
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes

# ThalisAI/solstice-judy-hopps-lora

## Resumen
Solstice Judy Hopps LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de texto a imagen, desarrollado por ThalisAI, especializado en la generación de sprites y retratos de pixel art del personaje Judy Hopps con múltiples atuendos. Se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de 62 millones de parámetros de la misma familia, y no modifica sus pesos originales.

El adaptador permite generar vistas de cuerpo entero y retratos a 32×32 píxeles con seis conjuntos de ropa distintos (uniforme policial, peto naranja, impermeable amarillo, chaqueta de deporte, camisa de cuadros y traje de baño), manteniendo el estilo de pixel art del modelo base. Su entrenamiento incluyó un 50 % de preservación de conocimiento previo para limitar el deriva («drift») sobre prompts no relacionados.

Resulta relevante porque demuestra un enfoque de ajuste fino ligero y reutilizable para activos de videojuego: un único archivo LoRA (fp32 o bf16) es compatible con las variantes Regular y Turbo del modelo base y con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B), lo que facilita su integración en pipelines de generación de sprites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible el detalle del adaptador; LoRA de rango 16 y alfa 16 sobre capas de atención y MLP del modelo base |
| Parametros totales | No disponible (repositorio de 0,1 GB; el modelo base tiene 62 millones de parámetros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión de texto a imagen) |
| Tipos de cuantizacion | fp32 y bf16 (archivos `judy-hopps.safetensors` y `judy-hopps.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El adaptador aplica un LoRA de rango 16 y alfa 16 sobre las capas de atención y MLP de la variante 1.0 del modelo base Solstice 62M (fecha de corte d62-1224). Se entrenó con 50 % de preservación de conocimiento previo, usando sprites ordinarios generados por el modelo base sin el nombre del personaje, con el objetivo de reducir el desplazamiento sobre prompts no relacionados. El optimizador fue AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y después constante), lote de 16 y aumento de datos por espejo. Se publicó con el rango completo de entrenamiento.

Los datos consisten en sprites sintéticos de cuerpo entero y retratos generados con Krea 2, con aproximadamente una décima parte reservada para validación. Cada pie de foto de entrenamiento se codificó con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para otra cuarta parte. Se completaron 5.000 pasos de 5.000; la pérdida de validación pasó de 0,1745 a 0,0727 (mínimo de 0,0722 en el paso 4.750). En 156 sprites ordinarios reservados generados por la base 1.0 sin el nombre, la pérdida cambió un +1,3 % respecto al modelo base (el umbral considerado bueno es inferior al 3 %), lo que mide deriva y no semejanza.

## Capacidades
- Generación de sprites de pixel art a 32×32 píxeles de Judy Hopps en cuerpo entero y en retrato.
- Seis atuendos controlables por prompt: uniforme policial azul con chaleco marino, peto naranja, impermeable amarillo, chaqueta de deporte verde, camisa de cuadros rosa y traje de baño de dos piezas.
- Control de proporciones mediante `game proportions` (cabeza mayor, cuerpo más corto), `film proportions` (figura más alta) o ninguna para retratos.
- Vistas frontales, laterales, traseras y poses como saludar, correr y sentarse; el hocico blanco se mantiene en todos los atuendos.
- Compatibilidad con dos modos del modelo base (Regular y Turbo) y tres codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B).
- Activación por palabra clave (`Judy Hopps` primero en el prompt) con fuerza recomendada de 1.0.
- No ofrece tool calling, agentes, razonamiento multimodal, audio ni capacidades específicas de lenguajes de programación.

## Casos de uso
- Generación rápida de sprites para videojuegos de 32×32: el LoRA produce vistas frontales y traseras coherentes del personaje con seis atuendos distintos, útiles como base para animaciones de personajes.
- Diseño de retratos para diálogos o interfaz: la variante de retrato a 32×32 permite generar caras del personaje para cuadros de diálogo o iconos de interfaz reutilizando los mismos prompts de atuendo.
- Prototipado de arte conceptual por lotes: usar el modo Turbo de 20 pasos con Prism 60M reduce el coste por imagen en una fase de exploración de proporciones (`game proportions` frente a `film proportions`).
- Evaluación de adaptadores LoRA en investigación: el adaptador se entrenó con tres codificadores de texto y sirve como caso de prueba de versatilidad de codificadores y de preservación de conocimiento previo.
- Integración en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes puede cargarse en flujos de trabajo existentes de la familia Solstice sin cambiar el modelo base.
- Catalogación y búsqueda de LoRA: el adaptador está publicado en el Solstice LoRA Atlas y en el Atlas de embeddings, lo que permite inspeccionarlo y comparar prompts directamente en entorno web.
- Pruebas de robustez sobre prompts no relacionados: el procedimiento de comparación del autor (generación con la base y con el adaptador sobre los mismos seeds sin el nombre) sirve como guía para medir deriva en otros adaptadores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Solo se reporta la métrica de validación del entrenamiento: pérdida de validación de 0,1745 a 0,0727 (mínimo 0,0722 en el paso 4.750) y un cambio de pérdida del +1,3 % sobre 156 sprites ordinarios reservados, medida de deriva y no de semejanza.

## Requisitos de hardware
- No se dispone de cifras de VRAM publicadas para el adaptador ni para el modelo base en la información proporcionada; el repositorio del adaptador ocupa 0,1 GB.
- El modelo base tiene 62 millones de parámetros; el adaptador debe cargarse junto con él, por lo que los requisitos reales de memoria los determina el modelo base más el codificador de texto seleccionado (Prism 60M o Prism 140M, o el T5Gemma 2B, este último con descarga restringida).
- GPU recomendadas: no disponible.
- No se indica si cabe en GPU de consumo; los datos de VRAM no están disponibles.
- Opciones de despliegue: el script `generate.py` del modelo base con la opción `--lora`, y el nodo LoRA de ComfyUI en el repositorio github.com/thalismind/comfyui-pixel-art-nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se indica que la configuración Turbo de 20 pasos con Prism 60M es el ajuste por defecto y que el modo Regular con T5Gemma 2B es más lento.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye adaptadores LoRA alternativos de pixel art ni modelos comparables de la misma categoría. Las únicas referencias disponibles son el propio modelo base y sus variantes de codificador.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Judy Hopps LoRA | no disponible (base 62M) | no aplica | Apache 2.0 | Hugging Face, 0 descargas, 10 likes |
| Solstice 62M pixel art (base) | 62M | no aplica | no disponible | Hugging Face |
| Otros adaptadores de personaje | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias
- El carrot pen suele representarse como una zanahoria de tamaño real, no como el bolígrafo del personaje.
- Los planos cerrados pueden recortar las orejas.
- Las vistas traseras, de cuerpo entero y de fila de juego y película se parecen entre sí, lo que limita la variedad de pose más allá de las indicadas (saludar, correr, sentarse y vistas de espaldas).
- El adaptador depende del modelo base y de un codificador de texto concreto; el modo Regular con T5Gemma 2B requiere una descarga con acceso restringido y es más lento.
- La métrica publicada (+1,3 % de cambio de pérdida) mide deriva sobre sprites ordinarios, no la fidelidad del parecido al personaje, por lo que no es un indicador de calidad de semejanza.
- Licencia Apache 2.0 en el adaptador; no se especifica la licencia del modelo base en la información disponible, lo que conviene comprobar antes de uso comercial.
- No se documentan sesgos, idiomas admitidos ni comportamiento fuera de los prompts en inglés de ejemplo.
- La versión beta (d62-121…) aparece truncada en la model card, por lo que no se pudo revisar su contenido completo.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-judy-hopps-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=judy-hopps
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes

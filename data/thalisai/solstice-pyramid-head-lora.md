# ThalisAI/solstice-pyramid-head-lora

## Resumen

Solstice Pyramid Head LoRA es un adaptador LoRA para generación de imágenes de pixel art que introduce al personaje Pyramid Head (de *Silent Hill 2*) en el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusión de 62 millones de parámetros especializado en sprites y retratos de 32×32 píxeles. Lo desarrolla ThalisAI y se publica bajo licencia Apache 2.0 en Hugging Face.

El adaptador resuelve un problema muy concreto: generar sprites coherentes de un personaje concreto con proporciones, vestuario y vistas controladas (cuerpo completo frontal y trasero, versión de videojuego y de película, y retrato). Se entrena con rank y alpha 16 sobre capas de atención y MLP, con preservación previa del 50 % para evitar que el modelo base pierda capacidad de generar sprites genéricos.

Es relevante ahora porque demuestra un flujo de trabajo completo y reproducible de ajuste fino ligero sobre un modelo de difusión pequeño (62 M de parámetros) que puede ejecutarse en hardware de consumo, con métricas de validación publicadas y una versión beta separada para una revisión anterior del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre el modelo base de 62 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible; pesos publicados en FP32 y BF16 |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`pyramid-head.safetensors` en FP32 y `pyramid-head.bf16.safetensors` en BF16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atención y MLP del modelo base Solstice 62M (versión `d62-1224`). Se publica al rango completo entrenado, sin recorte. El entrenamiento se realizó con AdamW a tasa de aprendizaje 2e-4 (100 pasos de calentamiento y después constante), batch de 16, mirroring activado y una preservación previa del 50 % (la mitad de cada lote son sprites ordinarios generados por el modelo base sin el nombre del personaje). Se ejecutaron 5.000 pasos de un total de 5.000, y el archivo publicado corresponde al último guardado.

Los datos de entrenamiento son sprites sintéticos generados con Krea 2, de cuerpo completo y retratos, con aproximadamente una séptima parte reservada para validación. Cada pie de imagen de entrenamiento se codificó con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto. La pérdida de validación pasó de 0,1148 (modelo base) a 0,0779 con el guardado publicado (mínimo de 0,0728 en el paso 2.500). Sobre 156 sprites ordinarios retenidos generados por el modelo base sin el nombre, la pérdida cambió un +1,3 % respecto al base (se considera bueno por debajo del 3 %), lo que mide deriva y no parecido. Existe además una versión beta en `d62-1211/` (paso 1.500 de 2.000) para la revisión anterior del modelo base.

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles con el personaje Pyramid Head.
- Control de proporciones mediante palabras clave en el prompt: `game proportions` para una figura más robusta y `film proportions` para una figura más alta.
- Control de vistas: cuerpo completo frontal, cuerpo completo trasero, y retrato (con o sin proporciones específicas).
- Tres vestuarios predefinidos: delantal de carnicero blanco roto sobre camisa de trabajo clara, mono de mecánico carbón y chaqueta de trabajo oliva.
- Compatibilidad con dos configuraciones del modelo base: Regular (mayor calidad, codificador T5Gemma 2B) y Turbo (20 pasos, codificador Prism 60M).
- Soporte de LoRA loader de Solstice, con soporte de Turbo sobre esta familia de modelos base.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni capacidades multilingües documentadas.

## Casos de uso

- Generación de hojas de sprites para videojuegos: el adaptador permite producir vistas frontales y traseras coherentes de un mismo personaje con un prompt fijo, lo que facilita montar animaciones o spritesheets sin redibujar cada frame a mano.
- Prototipado rápido de personajes en pixel art: con 62 M de parámetros y 20 pasos en modo Turbo, se pueden iterar decenas de variantes en una GPU de consumo antes de comprometerse a un diseño final.
- Creación de retratos para diálogos o interfaces de juego: el adaptador genera retratos del personaje con el casco ocupando buena parte del encuadre, útil para cajas de diálogo o fichas de personaje.
- Integración en pipelines de ComfyUI: al existir un nodo LoRA en Pixel Art Nodes, el adaptador se puede encadenar con otros nodos de pixel art para generar lotes automatizados de sprites con seeds fijas y prompts parametrizados.
- Pruebas de concepto de ajuste fino ligero: el adaptador sirve como referencia reproducible (configuración de entrenamiento, métricas de validación y scripts publicados) para quien quiera entrenar sus propios LoRA sobre Solstice 62M.
- Generación de material fan o prototipos de mods: al estar bajo Apache 2.0, se puede usar en proyectos personales o comerciales sin restricciones de licencia del adaptador (aunque el personaje en sí está sujeto a derechos de autor de terceros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí reporta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Guardado publicado | 5.000 pasos de una ejecución de 5.000 |
| Tamano del LoRA | rango 16, alpha 16 |
| Codificadores de texto en entrenamiento | T5Gemma 2B (mitad), Prism 60M (cuarto), Prism 140M (cuarto) |
| Tasa de aprendizaje, batch | 2e-4, batch 16 |
| Imágenes previas | 0,5 de cada lote (sprites ordinarios del mismo modelo base) |
| Pérdida de validación | 0,1148 (base) → 0,0779 (guardado publicado); mínimo 0,0728 en el paso 2.500 |
| Deriva sobre sprites ordinarios retenidos | +1,3 % respecto al modelo base |

## Requisitos de hardware

- VRAM estimada: no se indica en la model card, pero al tratarse de un adaptador LoRA de rango 16 sobre un modelo base de 62 M de parámetros, la huella es muy reducida; el cuello de botella real es el codificador de texto (Prism 60M o T5Gemma 2B).
- GPU recomendadas: no disponible explícitamente; por el tamaño del modelo base, cualquier GPU de consumo reciente debería ser suficiente.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas como RTX 3060, 4060, 4070 o 4090, aunque no hay cifras publicadas.
- Opciones de despliegue: script `generate.py` del modelo base, y nodo LoRA en Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image).
- Latencia y throughput: no disponibles; la model card indica que el modo Turbo usa 20 pasos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de pixel art sobre difusión de 62 M), por lo que no se puede construir una tabla comparativa con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con sprites sintéticos generados por Krea 2, hereda los sesgos de ese generador y del modelo base.
- Riesgo de alucinación: el casco del personaje sale de rojo oscuro a rojo óxido tanto de frente como de espaldas; en algunos retratos en tres cuartos la punta del casco se dobla hacia un lado.
- Limitaciones de prompt: la palabra `Pyramid Head` debe ir al principio del prompt y la fuerza del LoRA debe situarse entre 0,9 y 1,0. Sin el nombre del personaje, el delantal de carnicero genera una capucha puntiaguda oscura, y los demás vestuarios cambian poco.
- Compatibilidad de versión: el adaptador principal apunta a `d62-1224` (versión 1.0 del modelo base); para `d62-1211` hay que usar la versión beta en `d62-1211/`. Los sprites de ejemplo se generaron con la configuración Regular y el codificador Prism 60M.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el personaje Pyramid Head pertenece a una franquicia de terceros, por lo que el uso comercial del personaje en sí puede estar sujeto a derechos de autor ajenos a la licencia del modelo.
- Producción: el modelo no está pensado para tareas fuera de la generación de pixel art; no dispone de capacidades de texto, razonamiento ni tool calling.
- Idiomas: no hay información sobre soporte multilingüe; los ejemplos de la model card están en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-pyramid-head-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/

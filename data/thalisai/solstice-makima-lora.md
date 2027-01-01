# ThalisAI/solstice-makima-lora

## Resumen

Solstice Makima LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de pixel art, desarrollado por ThalisAI sobre su modelo base Solstice 62M Pixel Art. El adaptador incorpora el personaje Makima con seis conjuntos de ropa distintos y admite cinco encuadres (frontal de juego, trasero de juego, frontal de película, trasero de película y busto) a una resolución de 32×32 píxeles. Su objetivo es permitir la generación consistente de sprites y retratos del personaje sin reentrenar el modelo base.

El adaptador destaca por su compatibilidad cruzada: funciona tanto con la variante Regular como con la Turbo del modelo base, y puede emparejarse con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B). Se publica en formato safetensors con pesos en fp32 y bf16, y con licencia Apache 2.0. Es relevante para desarrolladores de videojuegos y artistas de pixel art que necesiten generar variantes de personaje de forma rápida y controlada en un modelo de solo 62 millones de parámetros, desplegable en hardware muy modesto.

El repositorio tiene un tamaño de 0,1 GB, 12 me gusta y 0 descargas en el momento de la consulta. La versión publicada es la 2 (identificador d62-1224), entrenada sobre el modelo base 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión de pixel art de 62M; rango 16 y alpha 16 en capas de atención y MLP |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 62M de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de generación de imágenes; ventana de texto no especificada, dependiente del codificador de texto) |
| Tipos de cuantizacion | Pesos en fp32 y bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`makima.safetensors` en fp32 y `makima.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atención y MLP del modelo base Solstice 62M Pixel Art (arquitectura de difusión para pixel art, no detallada en la información disponible). Se entrenó con AdamW a tasa 2e-4, 100 pasos de calentamiento seguidos de tasa constante, tamaño de lote 16, mirroring activado y un 50 % de preservación previa (sprites ordinarios generados por el modelo base sin la palabra clave del personaje). El conjunto de datos de entrenamiento consistió en sprites sintéticos Krea 2, con aproximadamente un octavo reservado para validación.

Cada subtítulo de entrenamiento se codificó con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. La versión publicada (d62-1224) corresponde al paso 5.000 de 5.000; la pérdida de validación descendió de 0,1187 a 0,0641 (mínimo de 0,0630 en el paso 4.000). En sprites ordinarios retenidos generados por el modelo base sin la palabra clave, la pérdida cambió un +1,2 % frente al base, lo que mide deriva y no parecido. Existe además una versión beta (d62-1211) en el subdirectorio `d62-1211/`, correspondiente al paso 1.750 de 2.000.

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles del personaje Makima en seis conjuntos de ropa predefinidos.
- Cinco encuadres: frontal de juego, trasero de juego, frontal de película, trasero de película y busto; además de palabras de encuadre como `portrait`, `bust`, `waist-up` y `full body`.
- Control de proporciones mediante `game proportions` (cabeza más grande, cuerpo más corto) o `film proportions` (figura más alta).
- Funciona con las variantes Regular (normal) y Turbo del modelo base, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Compatible con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingües documentadas (es un modelo de generación de imágenes).

## Casos de uso

- Generación de sprites para videojuegos 2D: el adaptador produce sprites frontales y traseros en 32×32 con proporciones de juego, listos para hojas de sprites de un RPG o juego de acción en desarrollo.
- Creación de retratos y bustos para diálogos: con los encuadres `bust` y `portrait` se obtienen retratos de personaje para cajas de diálogo o iconos de interfaz a baja resolución.
- Prototipado rápido de variantes de vestuario: los seis conjuntos de ropa permiten comparar estilos (camisa y corbata, gabardina, jersey, vestidos) sin reentrenar el modelo.
- Integración en flujos de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador en pipelines de generación por lotes con distintas semillas y encuadres.
- Generación en hardware modesto: al apoyarse en un modelo base de 62M y pesos bf16 de medio tamaño, puede ejecutarse en GPU de consumo para iteración rápida en local.
- Automatización de assets para mods o fan games: el script `generate.py` con `--lora` y `--seed` permite generar lotes reproducibles de sprites para proyectos comunitarios.
- Comparación de modelos de codificador de texto: al funcionar con tres codificadores distintos, sirve para evaluar el efecto del codificador de texto en la fidelidad del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de entrenamiento: pérdida de validación de 0,1187 a 0,0641 (mínimo 0,0630 en el paso 4.000) y un cambio del +1,2 % en la pérdida sobre sprites ordinarios retenidos frente al modelo base, valor que el autor considera bueno por debajo del 3 %.

## Requisitos de hardware

- El adaptador pesa 0,1 GB en el repositorio; los pesos bf16 ocupan la mitad que los fp32.
- El modelo base es de 62M de parámetros, por lo que la inferencia completa cabe con holgura en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y previsiblemente en GPU integradas o incluso CPU, aunque no se documentan cifras exactas de VRAM.
- Para la configuración de máxima calidad (modelo Regular con T5Gemma 2B) se requiere más memoria y una descarga con acceso restringido del codificador de texto.
- Opciones de despliegue: script `generate.py` del modelo base (PyTorch), nodo LoRA de Pixel Art Nodes para ComfyUI; no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Makima LoRA (este) | Adaptador LoRA sobre base de 62M | No aplica | Pérdida de validación 0,0641; deriva +1,2 % | Apache 2.0 | Hugging Face (ThalisAI) |
| Solstice 62M Pixel Art (base) | 62M | No aplica | No disponible | No disponible en la información | Hugging Face (ThalisAI) |
| Alternativas de LoRA de personaje para pixel art | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (LoRA de personaje para pixel art a 32×32) en la documentación proporcionada.

## Limitaciones y advertencias

- Los dos vestidos negros (columnas 4 y 5) resultan similares a escala de juego; el autor recomienda proporciones de película o un retrato para distinguir el escote.
- Sin la palabra clave `Makima`, la camisa blanca y la corbata negra pueden evocar el pelo rojo y los ojos amarillos del personaje, lo que puede producir activaciones no deseadas.
- El adaptador está entrenado sobre sprites sintéticos generados por Krea 2; la fidelidad al personaje original no está cuantificada (la métrica de deriva mide cambio en sprites ordinarios, no parecido).
- La resolución está limitada a 32×32 píxeles; no se documenta soporte para resoluciones mayores.
- Los idiomas soportados no están disponibles; las instrucciones de la model card están en inglés.
- La licencia Apache 2.0 permite uso comercial, pero el personaje Makima es propiedad intelectual de terceros, lo que puede restringir su uso comercial en la práctica.
- La versión beta (d62-1211) corresponde a un paso intermedio de entrenamiento (1.750 de 2.000) y no debe considerarse equivalente a la versión publicada.
- No hay datos de benchmarks ni de latencia, por lo que no es posible garantizar rendimiento en producción sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-makima-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes

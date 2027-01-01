# ThalisAI/solstice-catwoman-lora

## Resumen

Solstice Catwoman LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de texto a imagen, desarrollado por ThalisAI y publicado el 29 de diciembre de 2026. Se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de 62 millones de parámetros especializado en sprites de pixel art, y añade la capacidad de generar un personaje concreto, Catwoman, en estilo pixelado con capucha de orejas de gato y gafas rojas.

El adaptador está entrenado en rango y alpha 16 sobre capas de atención y MLP de todos los bloques. Se distribuye en formato safetensors, con variantes en fp32 y bf16, y es compatible con los modelos Regular y Turbo del base, así como con tres codificadores de texto distintos: Prism 60M, Prism 140M y T5Gemma 2B. Su relevancia actual reside en que demuestra un flujo de personalización ligero y reproducible sobre un modelo de difusión pequeño, con métricas de entrenamiento publicadas (pérdida de validación de 0,1181 a 0,0831 y una deriva de solo un 4,1 % sobre sprites no relacionados).

El repositorio tiene un tamaño declarado de 0,0 GB, 12 likes y 0 descargas en el momento de la consulta. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 16) sobre modelo de difusión de pixel art; aplicado a capas de atención y MLP de todos los bloques |
| Parametros totales | no disponible (el modelo base tiene 62 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (variantes del archivo de pesos); no se documentan cuantizaciones de 4 o 8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (catwoman.safetensors en fp32 y catwoman.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16, aplicado a las capas de atención y MLP de todos los bloques del modelo base Solstice 62M, un modelo de difusión de texto a imagen orientado a sprites de pixel art. Se publica en su rango completo de entrenamiento. Los datos de entrenamiento consisten en sprites sintéticos de Krea 2 (vistas de cuerpo entero, de cintura hacia arriba, busto y retrato), con aproximadamente una de cada diez muestras reservada para validación. Cada caption de entrenamiento se codificó mediante uno de tres codificadores de texto escogido al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto.

El entrenamiento usó AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), batch de 16, espejado activado y una preservación de priors del 50 %, es decir, la mitad de cada lote se generó con el propio modelo base a partir de los captions de entrenamiento sin el nombre del personaje. Se publica el paso 4.000 de una ejecución de 5.000 pasos, elegido tras una comparación lado a lado con T5Gemma 2B y Prism 60M. La pérdida de validación pasó de 0,1181 a 0,0831 (mínimo de 0,0830 en el paso 4.500). Sobre 256 sprites ordinarios no relacionados, generados por el modelo base 1.0 y sin el nombre, la pérdida cambió un +4,1 % respecto al base, un valor por debajo del umbral aceptable del 5 %; esta métrica mide deriva, no semejanza.

## Capacidades

- Generación de texto a imagen en estilo pixel art, con sprites de 32×32 y bustos.
- Generación de un personaje concreto, Catwoman, con capucha de orejas de gato y gafas rojas, en varias vistas: frontal de juego, trasera de juego, frontal de cine, trasera de cine y busto.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza más grande y cuerpo más corto), `film proportions` (figura más esbelta) o ninguna para bustos y retratos.
- Control de encuadre mediante palabras clave: `portrait`, `bust`, `waist-up` y `full body`.
- Variación de vestuario según el prompt: traje negro, traje morado, vestido negro, traje corporal negro y abrigo morado. Con un vestuario no visto, como un impermeable amarillo, la capucha se mantiene.
- Compatibilidad con los modelos Regular (normal) y Turbo del base y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- La capucha y las gafas rojas se conservan en todas las vistas, incluidas las traseras.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni generación de código.

## Casos de uso

- Generación de sprites para videojuegos: el adaptador produce sprites de 32×32 en vistas frontal y trasera de juego con proporciones ajustadas mediante `game proportions`, lo que permite integrar el personaje directamente en hojas de sprites de juegos 2D.
- Prototipado de personajes para juegos indie: con un único archivo safetensors y unos pocos pasos de inferencia sobre un modelo de 62 M, un equipo puede iterar el vestuario y las poses del personaje sin infraestructura de gran escala.
- Creación de retratos y bustos para interfaces o avatares: las palabras clave `portrait` y `bust` generan encuadres de cara y de hombros adecuados para avatares de perfil o elementos de interfaz.
- Ilustración de fichas de personaje y documentación: las seis combinaciones de vestuario documentadas en la model card permiten generar variantes consistentes de un mismo personaje para fichas de diseño o material de referencia.
- Pruebas de canalización de difusión en investigación: el adaptador sirve como caso de estudio reproducible de LoRA sobre un modelo pequeño, con configuración de entrenamiento y métricas de deriva publicadas.
- Evaluación de compatibilidad entre codificadores de texto: al funcionar con Prism 60M, Prism 140M y T5Gemma 2B, permite comparar el efecto del codificador en la fidelidad del personaje sobre los mismos prompts y semillas.
- Generación de arte promocional en pixel art: la variante Turbo de 20 pasos con Prism 60M permite obtener imágenes en menos pasos para prototipos rápidos de marketing o redes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Guardado publicado | 4.000 pasos de una ejecución de 5.000 |
| Rango y alpha del LoRA | 16 y 16 (rango completo entrenado) |
| Codificadores de texto en entrenamiento | T5Gemma 2B (mitad de las filas), Prism 60M (un cuarto), Prism 140M (un cuarto) |
| Tasa de aprendizaje y batch | 2e-4, batch 16 |
| Imágenes de prior | 0,5 de cada lote |
| Pérdida de validación | 0,1181 → 0,0831 (mínimo 0,0830 en el paso 4.500) |
| Deriva sobre 256 sprites no relacionados | +4,1 % frente al base |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un LoRA sobre un modelo base de 62 M, el consumo vendrá dominado por el modelo base y por el codificador de texto (Prism 60M, Prism 140M o T5Gemma 2B), no por el adaptador, cuyos archivos son de tamaño reducido (el repositorio declara 0,0 GB).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no documentada; por el tamaño del modelo base (62 M) es razonable esperar que quepa en GPU de consumo, pero no hay cifras publicadas que lo confirmen.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI (github.com/thalismind/comfyui-pixel-art-nodes) y el script `generate.py` del repositorio del modelo base, con los parámetros `--text-encoder` y `--lora`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración por defecto usa Turbo con 20 pasos y el codificador Prism 60M; la configuración de máxima calidad usa el modelo Regular con T5Gemma 2B, más lenta y con descarga restringida del codificador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Catwoman LoRA | LoRA sobre difusión de pixel art | Base de 62 M; rango 16 | no disponible | apache-2.0 | Hugging Face, 0 descargas, 12 likes |
| Solstice 62M Pixel Art (base) | Difusión de texto a imagen | 62 M | no disponible | no disponible en la información | Hugging Face |
| Prism 60M / Prism 140M | Codificadores de texto del ecosistema Solstice | 60 M / 140 M | no disponible | no disponible en la información | Hugging Face |
| T5Gemma 2B | Codificador de texto | 2 B | no disponible | no disponible en la información (descarga restringida) | Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables de la misma categoría fuera del ecosistema Solstice en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de deriva sobre prompts no relacionados: la model card documenta un cambio del +4,1 % en la pérdida sobre 256 sprites no relacionados; en las comparativas sin el nombre del personaje se observan efectos colaterales como un caballero que pierde su penacho rojo o una manzana que gana puntos oscuros.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento usa sprites sintéticos de Krea 2, lo que puede introducir sesgos propios de ese generador.
- Alucinación: al ser un modelo de difusión de 62 M, la fidelidad de detalles y la coherencia de anatomía en sprites pequeños está limitada por la resolución de 32×32.
- Idiomas: no hay información sobre el soporte multilingüe de los prompts; las palabras clave de control documentadas están en inglés.
- Restricciones de licencia: el adaptador es apache-2.0, pero el uso comercial depende también de la licencia del modelo base y del codificador T5Gemma 2B, que es una descarga restringida y cuya licencia no se detalla en la información proporcionada.
- Dependencia del ecosistema: requiere el modelo base Solstice 62M y, para el flujo con ComfyUI, el nodo Pixel Art Nodes; no se documenta compatibilidad con otras herramientas de difusión.
- Paso de entrenamiento: el archivo publicado corresponde al paso 4.000 de 5.000, no al modelo final de la ejecución.
- Repositorio con 0 descargas y tamaño declarado de 0,0 GB: conviene verificar la integridad y el contenido real de los archivos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-catwoman-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=catwoman
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes

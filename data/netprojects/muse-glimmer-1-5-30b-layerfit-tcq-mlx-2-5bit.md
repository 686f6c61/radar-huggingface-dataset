# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit

## Resumen
Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit es una cuantización de 2,5 bits del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects para ejecutarse en Macs con Apple Silicon mediante MLX. El modelo original es un transformer denso de 30.000 millones de parámetros orientado a programación y tareas de agente, con un límite de contexto de 1 millón de tokens y esfuerzo de razonamiento ajustable. Esta build concreta reduce el peso en disco a 10,8 GB aplicando cuantización trellis-coded (TCQ) sobre el formato LayerFit.

La relevancia de esta variante radica en que permite ejecutar un modelo de 30B en equipos Apple Silicon con 16-24 GB de memoria unificada, un rango en el que normalmente no cabría una versión de 8 bits (33,4 GB). Según los datos del autor, la build conserva el 89,0% de coincidencia en el siguiente token frente al modelo BF16 en respuestas propias y el 81,3% en documentos, con una KL de 0,207 y 192/200 aciertos en GSM8K.

Es una cuantización comunitaria, no oficial de Meta, que requiere cargar código personalizado (`glimmer_trellis.py`) mediante `trust_remote_code=True` en MLX-VLM u oMLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parámetros totales | 30B (según el nombre y la model card; recuento sin verificar) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | 2,5 bits por peso en capas de lenguaje (LayerFit TCQ); embeddings y cabeza de salida a 3 bits; encoder de visión con pesos 4-bit y 8-bit de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con decodificador personalizado `glimmer_trellis.py` |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 30B parámetros diseñado por Meta para programación y flujos de agente, con razonamiento de esfuerzo configurable (`low`, `medium`, `high`, `xhigh`) y ventana de contexto de 1M tokens. La model card no detalla la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO en el modelo original.

Esta build se generó a partir de la revisión `4bc2b40` de los pesos de Meta. LayerFit TCQ codifica conjuntamente los pesos de todas las capas de lenguaje a lo largo de una retícula (trellis) a 2,5 bits por peso y, a continuación, ajusta las escalas contra las respuestas del modelo original. El decodificador descomprime los pesos en la GPU durante la multiplicación: en Macs con chip M5 usa las unidades matriciales de la GPU y en el resto de Macs emplea una segunda ruta que produce las mismas puntuaciones. Los embeddings y la cabeza de salida se cuantizan a 3 bits, y el encoder de visión reutiliza los pesos 4-bit y 8-bit originales de Meta. El formato trellis y su herramienta de redondeo provienen del proyecto Sushi. Los detalles del procedimiento están en `layerfit-recipe.json`.

## Capacidades
- Generación de texto y razonamiento con esfuerzo ajustable (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Programación: el modelo base está orientado a código y tareas de agente.
- Visión: entrada de imagen y texto (pipeline `image-text-to-text`); el encoder de visión se carga desde un add-on de 1,7 GB al enviar la primera imagen.
- Tool calling / function calling, según las etiquetas y la model card.
- Flujos de agente y razonamiento multi-paso, con contexto de hasta 1M tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento controlable mediante el parámetro `reasoning_effort` en la plantilla de chat.

## Casos de uso
- Asistente de programación local en Mac: el modelo puede generar y revisar código en un flujo conversacional con tool calling, aprovechando la ventana de 1M tokens para incluir repositorios completos o documentación extensa en el contexto.
- Agente autónomo en equipo de escritorio: con 10,8 GB de descarga y 12,1 GB de memoria pico, cabe en Macs de 16 GB y permite ejecutar bucles de razonamiento multi-paso con esfuerzo `high` o `xhigh` sin depender de la nube.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens y el soporte de visión permiten procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Servidor local compatible con OpenAI: mediante `python -m mlx_vlm server --trust-remote-code` se expone una API compatible con OpenAI en el puerto 8000, útil para integrar el modelo en herramientas de desarrollo internas.
- Prototipado de pipelines de visión-lenguaje: el add-on de visión (1,7 GB) se descarga bajo demanda, lo que permite empezar con cargas solo de texto (builds text-only de 9,1 GB) y añadir imagen cuando se necesite.
- Evaluación de cuantizaciones en investigación: la tabla comparativa del autor con métricas de coincidencia de siguiente token, KL y GSM8K sirve como referencia para estudiar el compromiso entre tamaño y fidelidad en cuantización trellis.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos el 21 de diciembre de 2026 en un MacBook Pro M5 Max (128 GB) frente a la versión BF16 de Meta ejecutada en MLX. "Respuestas propias" son 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; "documentos" son 13.845 posiciones de tokens de prosa, código, matemáticas y otros idiomas no usados para construir la build. GSM8K con decodificación greedy y respuesta directa, sin razonamiento privado.

| Build | Tamaño | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1% | 95,4% | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0% | 88,4% | 0,086 | 193/200 | 18,8 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3% | 84,4% | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0% | 91,3% | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5% | 85,6% | 0,129 | 192/200 | 14,2 GB |
| **2,5-bit LayerFit TCQ (esta build)** | **10,8 GB** | **89,0%** | **81,3%** | **0,207** | **192/200** | **12,1 GB** |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5% | 76,6% | 0,322 | 187/200 | 10,6 GB |

El autor señala que esta build está cerca de la 3-bit LayerFit con 3,1 GB menos, y que con 1,9 GB más la 3-bit TCQ es bastante más fiel. También indica que con 24 GB o más, la 3-bit LayerFit es la opción más sencilla porque no requiere código adicional.

## Requisitos de hardware
- Memoria pico medida por el autor: 12,1 GB en inferencia con esta build (10,8 GB de descarga).
- Cabe en Macs con Apple Silicon de 16 GB de memoria unificada; también en equipos de 24 GB o más con margen amplio.
- Requiere Apple Silicon: es un formato MLX, no ejecutable en GPU NVIDIA o AMD.
- Despliegue: MLX-VLM (versión concreta del commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`), servidor compatible con OpenAI de `mlx_vlm`, y oMLX con la opción Trust Remote Code activada.
- Dependencias: `pip install "git+https://github.com/Blaizzy/mlx-vlm@fe418e09cfbade5e3629ef0c4b3961571c6c8ebf" torch torchvision`; PyTorch y torchvision solo se usan en el procesador de imagen.
- Latencia y throughput: no disponibles en la información proporcionada.
- En Macs con chip M5 el decodificador usa las unidades matriciales de la GPU; en otros Macs recurre a una ruta alternativa con las mismas puntuaciones.

## Comparativa con modelos similares

| Build | Tamaño | Coincidencia (respuestas propias) | KL (documentos) | GSM8K | Memoria pico | Código adicional |
|---|---|---|---|---|---|---|
| 2,5-bit LayerFit TCQ (esta build) | 10,8 GB | 89,0% | 0,207 | 192/200 | 12,1 GB | Sí (`trust_remote_code`) |
| 3-bit LayerFit | 13,9 GB | 88,2% | 0,220 | 195/200 | 15,3 GB | No |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5% | 0,129 | 192/200 | 14,2 GB | Sí (`trust_remote_code`) |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5% | 0,322 | 187/200 | 10,6 GB | Sí (`trust_remote_code`) |
| 4-bit INT4 de Meta | 16,5 GB | 93,3% | 0,133 | 194/200 | 17,9 GB | No |

Frente a la 3-bit LayerFit, esta build ocupa 3,1 GB menos y ofrece ligeramente mejor coincidencia en respuestas propias (89,0% frente a 88,2%), aunque peor KL en documentos (0,207 frente a 0,220) y peor GSM8K (192 frente a 195). La 3-bit TCQ, con 1,9 GB más, mejora la coincidencia hasta el 92,5% y reduce la KL a 0,129. La 2-bit TCQ, con 1,6 GB menos, cae al 83,5% de coincidencia y empeora la KL a 0,322. Comparativas con modelos de otros fabricantes o de tamaño similar no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Es una cuantización comunitaria de 2,5 bits: la fidelidad al modelo BF16 es parcial (89,0% de coincidencia en respuestas propias, 81,3% en documentos) y la KL de 0,207 en documentos indica degradación apreciable.
- Requiere `trust_remote_code=True` para cargar `glimmer_trellis.py`; esto implica ejecutar código del repositorio y debe revisarse antes de usarlo en producción.
- El formato trellis solo funciona en MLX-VLM y oMLX; no es portable a llama.cpp, vLLM ni TGI.
- Exclusivo para Apple Silicon: no hay soporte para GPU NVIDIA u otras plataformas en esta build.
- La model card no especifica los idiomas soportados; no se puede asumir cobertura multilingüe.
- El recuento de parámetros (30B) procede del nombre y la model card, no de una verificación independiente.
- Riesgo de alucinación y sesgos: no hay datos específicos en la información proporcionada para esta cuantización.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta.
- La build text-only (9,1 GB) reduce memoria si no se necesita visión; el add-on de visión añade 1,7 GB que se descargan al primer uso de imagen.
- El autor recomienda usar la 3-bit LayerFit si se dispone de 24 GB o más, por simplicidad y fidelidad.

## Enlaces
- Repositorio Hugging Face de esta build: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2,5-bit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Add-on de visión (1,7 GB): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

# nokkela-ai/Unlimited-SVG

## Resumen

Unlimited SVG Works (identificador en Hugging Face `nokkela-ai/Unlimited-SVG`, espejo del modelo `baidu/Unlimited-SVG`) es un modelo multimodal vision-lenguaje desarrollado por Baidu que convierte imágenes en gráficos vectoriales SVG estructurados y editables. El modelo aborda un cuello de botella concreto: la generación de un SVG completo para una imagen compleja suele superar los 10.000 tokens, un régimen de contexto largo en el que los modelos densos se vuelven lentos y costosos. Unlimited SVG lo resuelve comprimiendo la entrada visual y reduciendo el coste de decodificación.

La arquitectura se construye sobre DeepSeek-OCR y combina un codificador visual (DeepEncoder) que comprime una imagen de 2048 × 2048 en tan solo 1024 tokens visuales, con un transformer de mezcla de expertos (MoE) que activa aproximadamente 0.500 millones de parámetros por token. El resultado es un modelo de 3.340 millones de parámetros totales que puede mantener generación en tiempo real más allá de los 10.000 tokens, lo que hace viable la conversión de SVG complejos en hardware local en lugar de depender de APIs de frontera.

El modelo se publica con licencia MIT, en formato safetensors y con código personalizado (`trust_remote_code`), y está etiquetado para la región UE. Es relevante ahora porque demuestra que la conversión imagen-a-vector de alta fidelidad puede ejecutarse con un presupuesto de cómputo reducido, abriendo su uso en pipelines de diseño, CAD y documentación técnica que antes requerían modelos mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE basado en DeepSeek-OCR (DeepEncoder + decodificador MoE) |
| Parametros totales | 3.336.106.240 (3,34B) |
| Parametros activos | ~0,5B por token |
| Longitud de contexto | Generacion sostenida mas alla de 10.000 tokens; longitud maxima de contexto no disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Resolucion de entrada | 2048 × 2048 (inferencia global, sin tiling) |
| Tokens visuales por imagen | 1024 |
| Tamano del repositorio | 6,7 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema vision-lenguaje de dos etapas. En la entrada, DeepEncoder procesa la imagen completa a 2048 × 2048 y la comprime en 1024 tokens visuales, preservando detalles finos como texto pequeño, trazos delgados y coordenadas espaciales exactas. Esta compresión reduce drásticamente el prefijo visual antes de que empiece la decodificación. En la salida, un decodificador de mezcla de expertos activa solo alrededor de 0,5B parámetros por token, de modo que el coste por paso se mantiene bajo incluso en secuencias largas.

La combinación de un prefijo visual mínimo y un cómputo activo disperso permite sostener generación en tiempo real más allá de los 10.000 tokens, el régimen típico de los SVG complejos. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Conversión de imagen a SVG: redibuja cualquier imagen como un SVG estructurado y editable, incluyendo geometrías, trazos y texto.
- Alta fidelidad en detalles finos: preserva texto pequeño, líneas delgadas y coordenadas espaciales exactas gracias a la compresión visual de DeepEncoder.
- Generación de secuencias largas: mantiene la coherencia más allá de los 10.000 tokens, adecuado para ilustraciones y diagramas complejos.
- Entrada multimodal: procesa imágenes de hasta 2048 × 2048 en una sola pasada global, sin tiling.
- Control de muestreo por tipo de imagen: temperatura baja (0–0,3) para CAD, diagramas y gráficos; temperatura alta (0,5–0,8) para escenas naturales y fotos.
- Gestión de transparencias: compone píxeles alfa sobre blanco para evitar artefactos negros.
- Inferencia determinista opcional mediante decodificación greedy.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de planos CAD y diagramas técnicos: con temperatura baja (0–0,3) el modelo preserva geometría y texto exactos, lo que permite convertir esquemas en SVG editables para documentación de ingeniería.
- Vectorización de logotipos e iconos: a partir de una imagen rasterizada se obtiene un SVG editable que puede retocarse en herramientas de diseño, aprovechando la preservación de trazos delgados.
- Conversión de gráficos y tablas en documentación: el modelo reproduce texto pequeño y coordenadas con precisión, útil para transformar capturas de gráficos en figuras vectoriales publicables.
- Recreación de ilustraciones y escenas naturales: con temperatura de 0,5–0,8 se evitan bucles repetitivos y se generan trazos variados, adecuado para arte vectorial a partir de fotos.
- Pipelines de diseño automatizado: al ejecutarse en hardware local con BF16 y activar solo ~0,5B parámetros por token, puede integrarse en flujos por lotes de conversión de activos gráficos sin depender de APIs externas.
- Prototipado en herramientas de edición vectorial: la salida SVG estructurada se importa directamente en editores como Inkscape o Illustrator, reduciendo el trabajo manual de trazado.
- Procesamiento de imágenes con transparencia: la composición alfa sobre blanco permite vectorizar PNG con canal alfa sin artefactos, útil en catálogos de productos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 suman aproximadamente 6,7 GB, por lo que se requiere una GPU con al menos 8–10 GB de VRAM libre para cargar el modelo y procesar la entrada visual.
- GPU recomendadas: cualquier GPU NVIDIA compatible con BF16; el ejemplo oficial usa `torch_dtype=torch.bfloat16` y `.cuda()`.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM en BF16, aunque no se especifica el mínimo exacto en la información disponible.
- Opciones de despliegue: Transformers (versión 4.46.3 en el ejemplo oficial) y vLLM (el modelo documenta parámetros de muestreo para vLLM); otras opciones como llama.cpp, Ollama o TGI no están confirmadas.
- Latencia y throughput: el modelo declara generación en tiempo real más allá de 10.000 tokens, pero no se proporcionan cifras concretas de latencia ni tokens por segundo.
- Requisitos de entorno: x86-64 Linux, `uv`, driver NVIDIA compatible y GPU con soporte BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited SVG | 3,34B totales / ~0,5B activos | >10.000 tokens de generación | Imagen a SVG sobre DeepSeek-OCR | MIT | Hugging Face, ModelScope, demo en Spaces |
| DeepSeek-OCR | No disponible | No disponible | OCR y comprensión de documentos | No disponible | Hugging Face |
| Modelos de frontera tipo API (GPT, Claude) | No disponible | No disponible | Multimodal general | Propietaria | API |

La comparación con modelos de conversión imagen-a-SVG específicos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: como modelo generativo, puede producir trazos o texto inexistentes en la imagen original; se recomienda validación del SVG resultante.
- Bucles repetitivos: en escenas naturales con temperatura demasiado baja puede caer en repeticiones; el autor recomienda subir la temperatura a 0,5–0,8 en esos casos.
- Dependencia de código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del modelo.
- Resolución fija: la inferencia global está pensada para 2048 × 2048; imágenes mayores deben redimensionarse con `ImageOps.pad` preservando la relación de aspecto.
- Idiomas soportados: no disponible, lo que impide garantizar el tratamiento de texto en idiomas distintos del incluido en el entrenamiento.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantías; conviene revisar los términos exactos del repositorio.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el espejo `nokkela-ai/Unlimited-SVG` no incluye información sobre idiomas ni benchmarks.

## Enlaces

- Modelo en Hugging Face (espejo): https://huggingface.co/nokkela-ai/Unlimited-SVG
- Modelo original en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio en GitHub: https://github.com/baidu/Unlimited-SVG
- Modelo en ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Cuenta de Twitter de Baidu: https://x.com/Baidu_Inc

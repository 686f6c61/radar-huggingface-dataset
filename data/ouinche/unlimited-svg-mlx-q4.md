# Ouinche/Unlimited-SVG-MLX-q4

## Resumen

Unlimited-SVG MLX q4 es una conversión cuantizada a 4 bits en formato MLX del modelo `baidu/Unlimited-SVG`, un modelo de visión-lenguaje especializado en convertir imágenes raster en gráficos vectoriales SVG editables. Lo desarrolla el usuario Ouinche sobre la arquitectura DeepSeek-OCR de Baidu, y está pensado para ejecutarse en hardware de Apple Silicon mediante la librería mlx-vlm. El modelo resuelve el problema de la vectorización automática de imágenes: en lugar de generar descripciones textuales, produce directamente código SVG estructurado y válido como XML.

El modelo base emplea una arquitectura de visión-lenguaje basada en DeepSeek-OCR, con un codificador visual y un modelo de lenguaje que genera tokens SVG. Cuenta con 3.336 millones de parámetros totales y un repositorio de 2,5 GB, lo que lo sitúa en la gama de modelos compactos aptos para equipos de consumo. La cuantización affine de 4 bits con tamaño de grupo 64 reduce el peso del modelo a la mitad aproximadamente respecto a la versión bf16.

Su relevancia actual radica en que permite la vectorización de imágenes de forma local en Macs, sin depender de servicios en la nube, con velocidades de decodificación superiores a 230 tokens por segundo y un pico de memoria de unos 3,3 GB en un Apple M4 Pro con 16 GB de memoria unificada. La licencia MIT del modelo original facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en DeepSeek-OCR (codificador visual + modelo de lenguaje) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits affine, group size 64 (MLX); existe version bf16 de referencia |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, cuantizado 4 bits) |

## Arquitectura y entrenamiento

El modelo base `baidu/Unlimited-SVG` se construye sobre la arquitectura DeepSeek-OCR, un diseño de visión-lenguaje en el que un codificador visual procesa la imagen de entrada y un modelo de lenguaje autorregresivo genera la secuencia de tokens correspondiente al SVG. La conversión MLX cuantiza los tensores lineales y de embedding del modelo de lenguaje, así como el proyector lineal, mientras que los codificadores visuales permanecen sin cuantizar, según la inspección de pesos documentada por el autor de la conversión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La innovación técnica destacable es la propia tarea: la generación directa de SVG estructurado y editable a partir de imágenes raster, con un procesador que normaliza la entrada mediante un padding a 2048x2048 píxeles. El pipeline de inferencia utiliza decodificación greedy (temperatura 0.0) para preservar la exactitud geométrica y del texto.

## Capacidades

- Generación de SVG a partir de imágenes raster: convierte imágenes en gráficos vectoriales editables y válidos como XML.
- Reproducción de formas, colores y geometría de la imagen de entrada.
- Reproducción de texto presente en la imagen, incluido texto pequeño en gráficos y diagramas.
- Procesamiento de imágenes con canal alfa, aplanando la transparencia sobre fondo blanco.
- Normalización automática de orientación EXIF y padding a 2048x2048.
- Generación de secuencias largas: imágenes complejas pueden superar los 10.000 tokens de salida.
- Capacidad conversacional e image-text-to-text según el pipeline declarado.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Vectorización de logotipos: el modelo reproduce formas, colores y texto de un logo plano y genera un SVG editable, como demuestra la validación con el logo de prueba que reprodujo el texto "FLATLOGO" en 346 tokens.
- Digitalización de gráficos y diagramas: convierte capturas de gráficos con etiquetas pequeñas en SVG con geometría y texto preservados, útil para informes y publicaciones técnicas.
- Recreación de ilustraciones y paisajes: a partir de una imagen sintética genera un SVG con cielo, sol, montañas, árboles y agua, adecuado para ilustración vectorial ligera.
- Edición posterior de assets gráficos: al producir SVG válido, el resultado puede abrirse en Inkscape o Illustrator para retocar colores y trazos, algo imposible con una salida raster.
- Automatización de pipelines de diseño en Mac: integrable vía mlx-vlm en scripts locales para procesar lotes de imágenes sin conexión a la nube, con picos de memoria de 3,3 GB.
- Prototipado rápido de iconos y pictogramas: la velocidad de decodificación superior a 230 tok/s permite iterar sobre variaciones de un icono en segundos en un M4 Pro.
- Extracción de estructura de documentos visuales: la capacidad de reproducir geometría y etiquetas de un gráfico facilita convertir figuras de papers o presentaciones en vectores reutilizables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor documenta una validación cualitativa y de rendimiento en Apple Silicon con MLX 0.32.5 y mlx-vlm 0.8.2 sobre un Apple M4 Pro con 16 GB de memoria unificada:

| Entrada | Tokens generados | Velocidad de decodificacion | Memoria pico MLX | Resultado |
|---|---:|---:|---:|---|
| Logo plano | 346 | 235,2 tok/s | 3,31 GB | SVG valido; formas, colores y texto reproducidos |
| Paisaje sintetico | 1.357 | 230,5 tok/s | 3,32 GB | SVG valido; cielo, sol, montanas, arboles y agua reproducidos |
| Grafico con texto pequeno | 790 | 266,5 tok/s | 3,32 GB | SVG valido; geometria y etiquetas reproducidas |

Comparación con bf16 MLX en el gráfico: 781 tokens a 152,2 tok/s con 7,53 GB de pico de memoria. q4 y bf16 preservaron texto y geometría; q4 mostró solo diferencias menores de estilo y anotación.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 3,3 GB de pico en cuantización 4 bits (medido en M4 Pro con 16 GB); la versión bf16 requiere unos 7,5 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; la validación se realizó en M4 Pro.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada, aunque 16 GB es lo recomendado para margen.
- Opciones de despliegue: mlx-vlm (librería principal), MLX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI por tratarse de un formato MLX específico de Apple.
- Latencia y throughput: 230-266 tok/s de decodificación en M4 Pro; el tiempo total depende de la longitud del SVG generado (346 a 1.357 tokens en las pruebas).
- Nota: imágenes complejas requieren `max_tokens` alto (el autor sugiere hasta 30.000) para evitar SVG incompletos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG MLX q4 (este) | 3,34 B | no disponible | MLX safetensors 4 bits | MIT | Hugging Face, 14 descargas |
| baidu/Unlimited-SVG (base) | 3,34 B (estimado, mismo modelo) | no disponible | safetensors (bf16) | MIT | Hugging Face |
| Version bf16 MLX | 3,34 B | no disponible | MLX safetensors bf16 | MIT | Referenciada en la model card |

No se dispone de información sobre otros modelos comparables de vectorización imagen-a-SVG en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Riesgo de salida incompleta: si `max_tokens` es insuficiente, el SVG puede quedar truncado; el autor recomienda aumentarlo o inspeccionar la salida cruda.
- Necesidad de decodificación greedy: para preservar geometría y texto exactos se recomienda temperatura 0.0; otras configuraciones pueden degradar la fidelidad.
- Dependencia de hardware Apple: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA sin reconversión.
- Idiomas soportados no documentados: no hay información sobre el multilingüismo del modelo.
- Sesgos conocidos: no documentados en la información disponible.
- Alucinación: no se documenta una evaluación específica; al tratarse de generación de código SVG, existe riesgo de reproducir elementos inexistentes en la imagen.
- Licencia MIT: permite uso comercial, pero conviene revisar la model card del modelo base `baidu/Unlimited-SVG` para condiciones adicionales.
- Madurez: el repositorio tiene 14 descargas y 0 likes, con creación y actualización el mismo día (2026-12-02); es una conversión reciente con validación limitada a tres imágenes de prueba.
- Cuantización parcial: los codificadores visuales permanecen sin cuantizar, por lo que el ahorro de memoria respecto a bf16 es parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ouinche/Unlimited-SVG-MLX-q4
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- MLX: https://github.com/ml-explore/mlx
- DeepSeek-OCR (arquitectura de referencia): no disponible enlace directo en la información proporcionada

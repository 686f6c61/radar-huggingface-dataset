# ShadeEngine/bytegpt-hnet-100M

## Resumen

H-Net 100M es un modelo de lenguaje experimental desarrollado por ShadeEngine que elimina por completo el tokenizador: opera directamente sobre bytes UTF-8 en bruto y aprende por sí mismo dónde cortar la secuencia en fragmentos (chunks) de longitud variable. La arquitectura combina una red pequeña de tipo Mamba-2 que procesa cada byte individualmente con un Transformer de 12 capas que se ejecuta una sola vez por chunk, más un decodificador Mamba-2 que vuelve a proyectar la representación a predicciones de byte. El modelo tiene 99.765.120 parámetros y se distribuye en safetensors con un tamaño de repositorio de 0,4 GB.

Su relevancia es fundamentalmente de investigación: forma parte de un experimento controlado que compara, con el mismo presupuesto de cómputo (aproximadamente 1,0e19 FLOPs) y los mismos documentos, tres enfoques de modelado (Byte Transformer, BPE Transformer y H-Net). Los resultados muestran que el chunking aprendido iguala o supera ligeramente al BPE en bits por byte sobre FineWeb-Edu (0,913 frente a 0,922) y en HellaSwag (38,8 % frente a 38,7 %), aunque queda por detrás en código Python y en Wikipedia en francés.

Se entrenó sobre FineWeb-Edu `sample-10BT` en crudo, en ventanas de 8.192 bytes, durante 72.800 pasos con dos RTX 3090 en aproximadamente dos días y medio. No está pensado para uso en producción: el propio autor lo describe como un modelo pequeño de investigación que escribe inglés fluido pero a menudo factualmente incorrecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net de una etapa: layout `["m4", ["T12"], "m4"]` (encoder Mamba-2 de 4 capas, Transformer de 12 capas, decoder Mamba-2 de 4 capas) |
| Parametros totales | 99.765.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de entrenamiento de 8.192 bytes; contexto maximo de inferencia no disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en bfloat16/safetensors) |
| Idiomas soportados | Ingles (entrenado en FineWeb-Edu en ingles); evaluado tambien en frances y codigo Python |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`) mas `config.json` |
| Vocabulario | 256 valores de byte; el byte 254 marca el inicio de documento |
| Anchura del encoder/decoder | d_model 512 (Mamba-2, un paso por byte) |
| Anchura del Transformer principal | 768 (un paso por chunk) |
| Tamano de chunk aprendido | 3,8 bytes en la distribucion de entrenamiento; 2,3 en frances; 1,8 en codigo Python |

## Arquitectura y entrenamiento

El modelo implementa el esquema H-Net descrito en el paper arXiv 2507.07955. Una red Mamba-2 de 4 capas y anchura 512 lee cada byte de la entrada y emite una máscara de fronteras que segmenta la secuencia en chunks. El Transformer principal, de 12 capas y anchura 768, se ejecuta una sola vez por chunk, lo que reduce el coste computacional frente a un Transformer puro sobre bytes. Finalmente, un decoder Mamba-2 de 4 capas y anchura 512 convierte la representación de vuelta a predicciones de byte. El vocabulario es de 256 valores y el byte 254 señala el inicio de documento.

El entrenamiento usó FineWeb-Edu `sample-10BT` como bytes en crudo, en ventanas de 8.192 bytes, durante 72.800 pasos de 524.288 bytes cada uno: 38,2 GB de texto y aproximadamente 1,0e19 FLOPs. La función de pérdida es entropía cruzada de siguiente byte más 0,03 veces la ratio loss del paper, con objetivo de 4,6 bytes por chunk. Se optimizó con AdamW, learning rate pico de 6e-4 (duplicado para las redes a nivel de byte), 2.000 pasos de warmup, decaimiento coseno, weight decay 0,1, clipping de gradiente 1,0 y bfloat16, sobre dos RTX 3090 durante unos dos días y medio.

La innovación destacable es el chunking aprendido: el modelo decide dinámicamente la granularidad de procesamiento (3,8 bytes por chunk en la distribución de entrenamiento, 2,3 en francés y 1,8 en Python), lo que le permite adaptar el coste por byte según la entropía del texto. El chunking resultante quedó más corto que el del tokenizador BPE de referencia (4,6 bytes), de modo que su red principal ejecutó más pasos por byte y vio menos texto (38 GB frente a 60 GB del modelo BPE) con el mismo cómputo.

## Capacidades

- Generación de texto a nivel de byte en inglés, sin tokenizador externo.
- Modelado de lenguaje autorregresivo con predicción de siguiente byte.
- Segmentación aprendida de la entrada en chunks, expuesta como `boundary_mask` en la salida del modelo.
- Robustez relativa a errores tipográficos: penalización de 1,241 con un 1 % de typos frente a 1,280 del BPE.
- Manejo nativo de texto arbitrario UTF-8 sin problemas de vocabulario fuera de rango.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas; entrenado solo en inglés, con degradación notable en francés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre tokenización: comparar el comportamiento de modelos byte-level, BPE y H-Net bajo el mismo presupuesto de cómputo, usando este checkpoint como referencia reproducible del enfoque de chunking aprendido.
- Estudio de segmentación aprendida: analizar la `boundary_mask` que emite el modelo para entender qué unidades lingüísticas descubre sin supervisión (palabras, morfemas, signos de puntuación) en distintos dominios.
- Evaluación de robustez ante ruido: reproducir el experimento de penalización por typos para medir la resistencia de arquitecturas byte-level frente a BPE en entradas corruptas.
- Prototipado de pipelines sin tokenizador: experimentar con flujos de preprocesado que eliminen la dependencia de vocabularios fijos, útil en dominios con alfabetos o símbolos poco frecuentes.
- Análisis de eficiencia computacional: medir el coste real por byte de un esquema de dos niveles (red pequeña por byte, Transformer por chunk) frente a un Transformer denso sobre bytes.
- Docencia y divulgación: ilustrar de forma práctica cómo un modelo puede aprender su propia granularidad de representación, con código de inferencia mínimo y pesos de 0,4 GB que caben en una GPU de consumo.
- Estudio de multilingüismo emergente: evaluar la caída de rendimiento en francés y en código Python para caracterizar los límites de un modelo entrenado solo en inglés educativo.

## Benchmarks y rendimiento

Resultados publicados por el autor. Los tres modelos se entrenaron con el mismo presupuesto de cómputo (aproximadamente 1,0e19 FLOPs) y los mismos documentos. En todas las filas salvo HellaSwag, menor es mejor.

| Metrica | Byte Transformer (85M) | BPE Transformer (110M) | H-Net 100M (este modelo) |
|---|---:|---:|---:|
| FineWeb-Edu validacion, bits por byte | 1,036 | 0,922 | **0,913** |
| Wikipedia en ingles, bits por byte | 1,118 | 0,988 | **1,034** |
| Wikipedia en frances, bits por byte | 1,944 | 1,836 | **1,865** |
| Codigo Python, bits por byte | 1,329 | **1,382** | 1,521 |
| HellaSwag accuracy (1.000 preguntas, azar 25 %) | 35,7 % | 38,7 % | **38,8 %** |
| Penalizacion por typos (loss con 1 % typos / loss limpia) | 1,240 | 1,280 | **1,241** |

Cada conjunto de prueba son 5 MB de texto no visto en entrenamiento. Los bits por byte normalizan la pérdida por el número de bytes cubiertos, lo que permite comparar modelos con tokenizadores distintos en una misma escala.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 para los 99,8M de parámetros (el repositorio completo ocupa 0,4 GB); el pico real depende del estado de Mamba-2 y de la caché de atención.
- GPU recomendadas: cualquier GPU CUDA con soporte de `flash-attn` y `mamba-ssm`; el autor entrenó con dos RTX 3090.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y tarjetas con al menos 8 GB, aunque no se han publicado mediciones específicas.
- Opciones de despliegue: exclusivamente el código oficial de H-Net (`github.com/goombalab/hnet`, commit `3673fe1`), instalado con `pip install -e .`; requiere `mamba-ssm`, `flash-attn`, `safetensors` y `huggingface_hub`. No hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FineWeb-Edu (bits/byte) | HellaSwag | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| H-Net 100M (este modelo) | 99,8M | 8.192 bytes (entrenamiento) | 0,913 | 38,8 % | No disponible | Hugging Face, codigo oficial H-Net |
| Byte Transformer 85M | 85M (aprox.) | 8.192 bytes (entrenamiento) | 1,036 | 35,7 % | No disponible | Hugging Face (`ShadeEngine/bytegpt-byte-85M`) |
| BPE Transformer 110M | 110M (aprox.) | 8.192 bytes (entrenamiento) | 0,922 | 38,7 % | No disponible | Hugging Face (`ShadeEngine/bytegpt-bpe32k-110M`) |

Los tres modelos forman parte del mismo experimento controlado del autor, por lo que la comparación es directa en cómputo y datos. No se dispone de comparación con modelos de producción de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Una sola ejecución de entrenamiento por modelo: diferencias de uno o dos puntos porcentuales podrían ser ruido estadístico.
- Modelo pequeño de investigación entrenado con texto web educativo; escribe inglés fluido pero a menudo factualmente incorrecto. El autor desaconseja explícitamente su uso más allá del estudio del comportamiento de este tipo de modelos.
- El chunking aprendido se quedó en 3,7 bytes por chunk, por debajo de los 4,6 del tokenizador BPE; su red principal ejecutó más pasos por byte y vio menos texto (38 GB frente a 60 GB) con el mismo cómputo.
- Rendimiento notablemente peor en código Python (1,521 bits por byte frente a 1,329 del Byte Transformer) y en francés (1,865 frente a 1,836 del BPE).
- Entrenado solo en inglés; el multilingüismo no está soportado de forma fiable.
- Licencia no especificada: no hay garantía de uso comercial y conviene contactar con el autor antes de cualquier despliegue.
- Dependencia de código no publicado en PyPI y de extensiones CUDA (`mamba-ssm`, `flash-attn`), lo que complica la reproducibilidad y el despliegue.
- Riesgo de alucinación alto por tamaño y dominio de entrenamiento; sin ajuste por RLHF ni DPO documentado.
- Sesgos conocidos: no documentados por el autor, pero heredados de FineWeb-Edu (texto web educativo en inglés).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShadeEngine/bytegpt-hnet-100M
- Byte Transformer de referencia: https://huggingface.co/ShadeEngine/bytegpt-byte-85M
- BPE Transformer de referencia: https://huggingface.co/ShadeEngine/bytegpt-bpe32k-110M
- Paper H-Net: https://arxiv.org/abs/2507.07955
- Codigo de entrenamiento y evaluacion: https://github.com/Ganryuu/bytegpt
- Codigo oficial de H-Net: https://github.com/goombalab/hnet
- Dataset de entrenamiento (bytes): https://huggingface.co/datasets/ShadeEngine/fineweb-edu-bytes-10BT
- Dataset de entrenamiento (BPE 32k): https://huggingface.co/datasets/ShadeEngine/fineweb-edu-bpe32k-10BT
- Articulo divulgativo: https://claude.ai/artifact/AamTLQSJGp6uYueALTKjtm
- Posts de Cartesia "From Tokens to Bytes": https://www.cartesia.ai/blog/from-tokens-to-bytes-part-1

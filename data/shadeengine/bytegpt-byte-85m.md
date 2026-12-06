# ShadeEngine/bytegpt-byte-85M

## Resumen

ByteGPT-byte-85M es un modelo de lenguaje de 85,2 millones de parámetros desarrollado por ShadeEngine que opera directamente sobre bytes UTF-8 sin tokenizador. Cada byte del texto constituye un paso de inferencia, con un vocabulario de 256 valores y una ventana de contexto de 8.192 bytes. El modelo se presenta como la línea base de un experimento comparativo a cómputo igual entre tres aproximaciones: transformer a nivel de byte, transformer con tokenizador BPE y H-Net (red jerárquica que aprende sus propios segmentos).

La relevancia del modelo es fundamentalmente metodológica. Al no depender de un tokenizador, elimina el sesgo idiomático y de dominio que introducen los vocabularios BPE preentrenados, y permite comparar modelos con tokenizadores distintos sobre una misma escala de pérdida normalizada (bits por byte). El autor lo publica junto a sus dos alternativas (BPE de 110M y H-Net de 100M) y con el código de entrenamiento y evaluación, de modo que el conjunto sirve para estudiar cómo afecta la tokenización al rendimiento con un presupuesto de cómputo fijo de aproximadamente 1,0e19 FLOPs.

Arquitectónicamente es un transformer denso de 12 capas, 12 cabezas de atención y anchura 768, con RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU y embeddings de entrada y salida atados. No es un modelo destinado a producción: es una pieza de investigación sobre tokenización y robustez a nivel de byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only a nivel de byte (12 capas, 12 cabezas, anchura 768) |
| Parametros totales | 85.150.464 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (entrenado sobre texto educativo en ingles; el vocabulario de 256 bytes es universal pero el modelo no fue entrenado multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) con `config.json` y `model.py` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar de 12 capas y 12 cabezas con anchura 768, que incorpora RMSNorm, embeddings posicionales rotatorios, SwiGLU en el bloque feed-forward y atado de embeddings de entrada y salida (los pesos atados se almacenan una sola vez en el checkpoint). La particularidad es la entrada: el vocabulario son los 256 valores de byte, de modo que la secuencia de entrada es la representación UTF-8 cruda del texto. El byte 254 (0xFE) se usa como marcador de inicio de documento.

El entrenamiento se realizó sobre FineWeb-Edu `sample-10BT` tratado como bytes crudos, con 20.000 pasos de 524.288 bytes cada uno, lo que suma unos 10,5 GB de texto y aproximadamente 1,0e19 FLOPs. Se usó AdamW con learning rate máximo de 6e-4, 500 pasos de warmup, decaimiento coseno hasta 6e-5, weight decay 0,1, clipping de gradiente 1,0 y precisión bfloat16, sobre dos RTX 3090 durante aproximadamente un día. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo de modelado de lenguaje puro. El autor advierte que solo hay una ejecución de entrenamiento por modelo y que diferencias de uno o dos puntos porcentuales podrían ser ruido.

## Capacidades

- Modelado de lenguaje y generación de texto a nivel de byte, con salida decodificable directamente como UTF-8.
- Robustez relativamente alta frente a errores tipográficos: la penalización por tipografía (cociente entre pérdida con un 1 % de erratas y pérdida limpia) es de 1,240, la mejor de las tres variantes comparadas.
- Mejor rendimiento relativo en código Python que las alternativas BPE y H-Net (1,329 bits por byte frente a 1,382 y 1,521).
- Manejo nativo de cualquier secuencia de bytes, sin tokens fuera de vocabulario ni problemas de cobertura de caracteres.
- No dispone de soporte documentado de tool calling, function calling, agentes, modo de razonamiento, visión ni audio.
- Capacidad multilingüe muy limitada: aunque puede emitir bytes de cualquier idioma, solo fue entrenado con texto en inglés y su pérdida en francés es notablemente peor que la de las alternativas.

## Casos de uso

- Investigación sobre tokenización: servir como línea base byte-level para comparar, a cómputo igual, el efecto de BPE o de esquemas aprendidos como H-Net sobre la pérdida normalizada en bits por byte.
- Estudio de robustez a nivel de byte: analizar cómo se degrada el modelo ante erratas, ruido en la entrada o texto mal codificado, aprovechando que no hay tokenizador que oculte los errores.
- Experimentos de compresión y modelado de secuencias: usar la pérdida en bits por byte como referencia para evaluar codificadores o modelos probabilísticos de texto sobre los mismos conjuntos de validación.
- Docencia y reproducción de resultados: el repositorio incluye `model.py`, `config.json` y la lista completa de hiperparámetros, lo que permite reproducir el entrenamiento en dos GPU de consumo en torno a un día.
- Procesamiento de texto con codificaciones exóticas o no estándar: al operar sobre bytes crudos, puede aplicarse a flujos donde el texto no está limpio ni normalizado, como registros, volcados o contenido mixto.
- Evaluación de pipelines de inferencia byte-level: medir latencia y coste de generar secuencias largas byte a byte frente a enfoques con tokenizador, útil para dimensionar sistemas que necesiten este tipo de modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor, con el mismo presupuesto de cómputo (aprox. 1,0e19 FLOPs) y los mismos documentos. En todas las filas salvo HellaSwag, menor es mejor.

| Metrica | Byte Transformer (este modelo) | BPE Transformer (110M) | H-Net (100M) |
|---|---:|---:|---:|
| FineWeb-Edu validacion, bits por byte | 1,036 | 0,922 | 0,913 |
| Wikipedia en ingles, bits por byte | 1,118 | 0,988 | 1,034 |
| Wikipedia en frances, bits por byte | 1,944 | 1,836 | 1,865 |
| Codigo Python, bits por byte | 1,329 | 1,382 | 1,521 |
| HellaSwag, exactitud (1.000 preguntas, azar 25 %) | 35,7 % | 38,7 % | 38,8 % |
| Penalizacion por tipografia (perdida con 1 % erratas / perdida limpia) | 1,240 | 1,280 | 1,241 |

Cada conjunto de prueba son 5 MB de texto no visto durante el entrenamiento. La metrica de bits por byte normaliza la perdida por el numero de bytes, lo que permite comparar modelos con tokenizadores distintos en una sola escala.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,2 GB en bfloat16 para los pesos (85,2M parametros), mas el coste de la cache KV para hasta 8.192 bytes de contexto, que es reducido.
- GPU recomendadas: cualquier GPU con soporte de bfloat16; el autor entrenó en dos RTX 3090 y el ejemplo de uso ejecuta en una sola GPU con `model.eval().cuda()`.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el repositorio proporciona `model.py` con la clase `ByteGPT` y requiere `torch`, `safetensors` y `huggingface_hub`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, y al no haber tokenizador estándar estas herramientas no lo soportan de forma nativa.
- Latencia y throughput: no disponibles. Cabe esperar una latencia por token de salida mayor que en modelos con tokenizador, porque cada byte requiere un paso de decodificación y una secuencia de texto equivalente consume varias veces más pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | FineWeb-Edu (bits/byte) | HellaSwag | Licencia |
|---|---:|---|---:|---:|---:|---|
| ByteGPT-byte-85M (este) | 85,2M | 8.192 bytes | Byte-level, sin tokenizador | 1,036 | 35,7 % | no disponible |
| ByteGPT-bpe32k-110M | 110M (no confirmado en la informacion) | no disponible | BPE de 32k tokens | 0,922 | 38,7 % | no disponible |
| ByteGPT-hnet-100M | 100M (no confirmado en la informacion) | no disponible | H-Net con segmentacion aprendida | 0,913 | 38,8 % | no disponible |

Los tres modelos pertenecen al mismo autor, comparten presupuesto de cómputo y datos, y forman el conjunto de comparación del experimento. No se dispone de comparaciones con modelos byte-level de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que estos modelos son de investigación y que escriben inglés fluido pero a menudo factualmente incorrecto; no deben usarse más allá del estudio de su comportamiento.
- Riesgo alto de alucinación: es un modelo de 85M parámetros entrenado sobre unos 10,5 GB de texto, sin ajuste por instrucciones ni alineación.
- Solo una ejecución de entrenamiento por variante, por lo que diferencias de uno o dos puntos porcentuales podrían ser ruido estadístico.
- Rendimiento inferior a las alternativas BPE y H-Net en FineWeb-Edu, Wikipedia en inglés y francés, y HellaSwag; su ventaja se limita al código Python y a la robustez ante erratas.
- Capacidad multilingüe prácticamente inexistente: la pérdida en francés (1,944 bits por byte) es claramente peor que la de los modelos comparados.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- El contexto de 8.192 bytes equivale a bastante menos texto que 8.192 tokens de un tokenizador BPE, lo que reduce el alcance efectivo en tareas de contexto largo.
- La ausencia de tokenizador complica la integración con herramientas estándar de serving (vLLM, TGI, llama.cpp), que asumen un vocabulario de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShadeEngine/bytegpt-byte-85M
- Modelo BPE comparable: https://huggingface.co/ShadeEngine/bytegpt-bpe32k-110M
- Modelo H-Net comparable: https://huggingface.co/ShadeEngine/bytegpt-hnet-100M
- Dataset de entrenamiento (bytes): https://huggingface.co/datasets/ShadeEngine/fineweb-edu-bytes-10BT
- Dataset de entrenamiento (BPE 32k): https://huggingface.co/datasets/ShadeEngine/fineweb-edu-bpe32k-10BT
- Codigo de entrenamiento y evaluacion: https://github.com/Ganryuu/bytegpt
- Articulo del autor: https://claude.ai/artifact/AamTLQSJGp6uYueALTKjtm
- Paper H-Net: https://arxiv.org/abs/2507.07955
- Blog de Cartesia, From Tokens to Bytes: https://www.cartesia.ai/blog/from-tokens-to-bytes-part-1

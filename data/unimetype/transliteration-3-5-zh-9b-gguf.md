# UnimeType/Transliteration-3.5-zh-9B-GGUF

## Resumen

UnimeType Transliteration 3.5 `zh-en` 9B (GGUF) es un modelo especializado en transliteracion de pinyin a chino con terminos en ingles embebidos, disenado como motor de metodo de entrada (IME) on-device. Lo desarrolla UnimeType y parte de `Qwen/Qwen3.5-9B` en BF16, con ajuste fino supervisado de todos los parametros mas entrenamiento con reconocimiento de cuantizacion (QAT) de 6 bits.

El modelo resuelve un problema concreto de los usuarios bilingues: escribir en ASCII limpio (atajos, comandos LaTeX, codigo, URLs) y convertir borradores de pinyin a caracteres chinos sin cambiar de teclado ni romper identificadores en ingles. Segun la model card, alcanza un 87,2 % (231/265, sin variantes danadas) en el conjunto `product-v2/chinese`, por delante de DeepSeek V4.1 Flash en la nube (84,5 %), y un 89,2 % / 89,9 % en un holdout ciego de 268 frases.

Su relevancia actual es doble: por un lado, demuestra que un ajuste fino pequeno y determinista sobre un modelo generalista de 9B puede superar a un modelo en la nube en una tarea restringida; por otro, publica pesos GGUF (Q4_K_M y Q8_0) listos para `llama.cpp`, Ollama y LM Studio, con licencia Apache 2.0, lo que facilita el despliegue local en portatiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles internos de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4-bit k-quant) y Q8_0 (8-bit); el modelo base fue entrenado con QAT de 6 bits (`g=64`) sobre 248 capas lineales |
| Idiomas soportados | zh (chino simplificado) y en (terminos ingleses en linea) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 15,2 GB con dos ficheros: 5,29 GB en Q4_K_M y 8,87 GB en Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` sin cuantizar en BF16 y aplica un ajuste fino supervisado de todos los parametros orientado exclusivamente a la tarea de transliteracion zh-en. El protocolo de conversion es `unimetype-convert-short-v3`, con `0` tokens de prompt de sistema y soporte para entrada desnuda, segmentacion silabica y `v4` Chinese Bigram word-lattice. Tambien incorpora los modos `reconvert` y `lexicon` personal.

El entrenamiento incluye QAT de 6 bits con destilacion KL sobre las 248 capas lineales, de modo que las variantes cuantizadas preservan la fidelidad BF16 con un delta de NLL de `<= 0.0007`. Ademas se aplico un dropout de lattice del 31-34 % para que el modelo funcione tanto con pistas de lattice del cliente de escritorio como sin ellas (clientes moviles o personalizados). La model card menciona tambien una proteccion de estructura (`[[UNIMETYPE_PROTECTED_*]]`, URLs, `@handles`, rutas) y espaciado Pangu entre CJK y ASCII/numeros. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset, y no se menciona RLHF ni DPO.

## Capacidades

- Transliteracion de pinyin a chino simplificado con terminos en ingles embebidos sin alterarlos (identificadores de codigo, numeros, URLs).
- Cinco mejoras declaradas en v3.5-zh: especializacion bilingue al 100 %, espaciado Pangu y proteccion de estructura, `reconvert` y `lexicon` personal, QAT de 6 bits y funcionamiento con o sin pistas de lattice.
- Modo `reconvert`: permite rechazar una salida previa mediante `rejected_outputs` y devuelve `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan las alternativas.
- Soporte de `lexicon` por usuario para respetar terminologia personal.
- Manejo de pinyin difuso (nasales `n/ng`, retroflexion `z/zh`, transposiciones por tecleo rapido).
- Proteccion de Markdown (por ejemplo `1. 确认接口字段`) y de URLs, `@handles` y rutas.
- Pipeline `text-generation` y etiqueta `conversational` en el Hub; compatibilidad con endpoints indicada en las etiquetas (`endpoints_compatible`).
- No se describe vision, audio, razonamiento general ni tool calling/function calling; la model card no lo indica.

## Casos de uso

- Escritura bilingue en aplicaciones de mensajeria: el usuario teclea pinyin y el modelo convierte en chino manteniendo intactos hashtags, menciones y URLs, idoneo para chat multi-turno.
- Redaccion tecnica con comandos en LaTeX o identificadores de codigo: la proteccion de estructura evita que se alteren rutas y tokens ASCII mientras se escriben parrafos en chino.
- Atajos dentro de herramientas de diseno y 3D (Figma, Blender, Photoshop): el usuario permanece en ASCII para los atajos y convierte solo los textos descriptivos en chino.
- Entrada de texto en juegos con controles WASD: permite mantener las teclas de movimiento en ASCII y convertir los mensajes de chat a chino sin cambiar de teclado.
- Autocorreccion y seleccion de candidatos en un IME: el modo `reconvert` con `rejected_outputs` sirve para ciclar entre alternativas y devolver `UNIMETYPE_NO_ALTERNATIVE` cuando no quedan.
- Personalizacion por usuario: el `lexicon` permite fijar nombres propios, marcas o jerga tecnica para que no se transliteren de forma incorrecta.
- Integracion como motor local en clientes de escritorio o moviles: los GGUF Q4_K_M y Q8_0 permiten desplegar en `llama.cpp`, Ollama o LM Studio sin conexion a la nube.

## Benchmarks y rendimiento

| Suite | Resultado | Nota |
|---|---|---|
| `product-v2/chinese` | 87,2 % (231/265, 0 danadas) | Supera a DeepSeek V4.1 Flash (84,5 %) segun la model card |
| Holdout ciego (268 frases) | 89,2 % / 89,9 % | Dos cifras reportadas sin desglose |
| `reconvert` (frase completa) | 93,2 % | Modo de reconversion de frase completa |
| `lexicon` personal | 92,3 % | Con pistas de vocabulario por usuario |
| Latencia | P50 401 ms | Medida en Apple Silicon M5 Pro, variante MLX 6-bit |

Los datos provienen de la model card del autor. No se detalla la configuracion completa de evaluacion (`temperature = 0` segun el texto truncado) ni el detalle de las 6 suites mencionadas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,7-7,3 GB segun la model card (Q4_K_M ocupa 5,29 GB y Q8_0 ocupa 8,87 GB en disco, mas overhead de contexto).
- GPU recomendadas: no se especifican GPU de servidor; las metricas publicadas corresponden a Apple Silicon (M5 Pro, 401 ms P50). No hay cifras para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM usando Q4_K_M (por ejemplo RTX 3060/4060 de 8 GB o superiores con margen, y RTX 4090 con holgura).
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio (GGUF); MLX 6-bit en Apple Silicon y BF16 Safetensors para PyTorch/vLLM en repositorios hermanos.
- Latencia y throughput: P50 401 ms en M5 Pro con MLX 6-bit para la variante 9B; la variante 4B reporta P50 197 ms. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-3.5-zh-9B (este) | ~8,95 B | no disponible | 87,2 % en `product-v2/chinese`; 401 ms P50 | Apache 2.0 | GGUF, MLX 6-bit, BF16 Safetensors |
| Transliteration-3.5-zh-4B | no disponible | no disponible | 197 ms P50 en M5 Pro, "0 danadas" | Apache 2.0 | GGUF, MLX 6-bit, BF16 Safetensors |
| Transliteration-3.4-4B | no disponible | no disponible | 74,0 % (12 idiomas), "0 danadas" | Apache 2.0 | GGUF, MLX 6-bit, BF16 Safetensors |
| DeepSeek V4.1 Flash (nube) | no disponible | no disponible | 84,5 % en `product-v2/chinese` | no disponible | Servicio en la nube |

La comparativa se limita a datos de la model card; no hay resultados de MMLU, HumanEval ni GSM8K para este modelo, por lo que no se compara en tareas generalistas.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado solo para transliteracion pinyin-chino con ingles embebido; no es un modelo de proposito general y no se han publicado capacidades de razonamiento, codigo o tool calling.
- Cobertura de idiomas limitada a zh y en; la model card advierte explicitamente que evita derivas hacia caracteres tradicionales u otros scripts, lo que significa que no debe usarse para esos casos.
- Riesgo de alucinacion no evaluado fuera de los conjuntos de transliteracion; los benchmarks se centran en exactitud de conversion, no en robustez general.
- La cifra de benchmark mas alta (93,2 % en `reconvert` y 92,3 % en `lexicon`) proviene de modos especificos y no equivale al rendimiento en el uso general de transliteracion.
- Contexto maximo no documentado: no se puede asumir una ventana larga para entradas extensas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de la licencia del modelo base (`Qwen/Qwen3.5-9B`) antes de redistribuir.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad y la madurez del codigo cliente deben verificarse en el repositorio de GitHub.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 9B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Variante 9B BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Variante 4B (ruta MLX): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Variante 4B GGUF: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Variante 4B BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Familia 3.4 (12 idiomas) MLX: https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Familia 3.4 GGUF: https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Familia 3.4 BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Familia 3.0 2B MLX: https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Familia 3.0 2B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF
- Familia 3.0 2B BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors
- Familia 3.0 0.8B MLX: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Familia 3.0 0.8B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Familia 3.0 0.8B BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
- Repositorio GitHub (toolkit, Modelfiles de Ollama y spec short-v3): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descargas del cliente (macOS, Windows, iOS, Android): https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_3_5_zh

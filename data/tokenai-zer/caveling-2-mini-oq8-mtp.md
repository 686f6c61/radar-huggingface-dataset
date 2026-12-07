# TokenAI-zer/caveling-2-mini-oQ8-mtp

## Resumen
caveling-2-mini-oQ8-mtp es una cuantización no oficial en formato oMLX (oQ8) del modelo Caveling-2-Mini, un fine-tune de razonamiento conciso desarrollado por caveman-so sobre el modelo Inkling 2 Mini de Thinking Machines. El modelo original es un transformer multimodal de tipo mezcla de expertos (MoE) con 26.400 millones de parámetros totales y aproximadamente 3.400 millones activos, capaz de procesar texto e imágenes como entrada y con una ventana de contexto de hasta 1.048.576 tokens. Esta variante, publicada por TokenAI-zer, está empaquetada específicamente para Apple Silicon mediante la librería MLX y requiere oMLX 0.8.1 o superior.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE con capas repetidas (loop), cuantización mixta que preserva los expertos ya cuantizados del checkpoint fuente (NVFP4 y MXFP8) y decodificación especulativa mediante un borrador DSpark incluido en el repositorio. El resultado es un paquete de 17,49 GiB (18,78 GB) con un promedio de 5,494 bits por peso para el modelo de lenguaje y la visión, que se ejecuta de forma nativa en hardware Apple.

El fine-tune de caveman-so se centra en reducir la auto-verificación repetitiva y los bucles sin salida durante el razonamiento, un problema habitual en modelos con modo de pensamiento extendido. Esta cuantización concreta preserva intactos los expertos enrutados del checkpoint fuente y solo recodifica las proyecciones de atención afinadas, por lo que es la variante más fiel al modelo original dentro de la familia oQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (MoE con capas repetidas), 24 capas, hidden size 2304, 128 expertos enrutados con top-8 |
| Parametros totales | 26.388.646.400 (26,39B) |
| Parametros activos | Aproximadamente 3,4B |
| Longitud de contexto | 1.048.576 tokens en la configuracion; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oQ8 mixto: expertos NVFP4 (capas 0-19) y MXFP8 (capas 20-23) sin recodificar; atencion, embedding y cabeza de vocabulario en affine 8-bit con grupo de 64; vision encoder y borrador en BF16; router y controladores de bucle en FP32 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para MLX (no GGUF ni PyTorch), con `mtp.safetensors` para el borrador DSpark |

## Arquitectura y entrenamiento
El modelo base Inkling 2 Mini emplea una arquitectura MoE con bucle: de las 24 capas totales, las capas 6 a 17 se ejecutan tres veces por token, lo que incrementa la profundidad efectiva de cómputo sin aumentar el número de parámetros. Dispone de 128 expertos enrutados con activación top-8 y un tamaño oculto de 2304. El checkpoint fuente ya distribuye sus expertos en formatos cuantizados (NVFP4 en las capas 0 a 19 y MXFP8 en las 20 a 23), y esta cuantización oQ8 los conserva byte a byte, de modo que no añade error de cuantización sobre ellos.

El fine-tune de caveman-so entrenó únicamente los 168 tensores BF16 de proyección de atención, orientados a recortar la auto-verificación repetitiva y los bucles sin salida durante el razonamiento. MLX fusiona esos tensores en 56 matrices de atención que oQ8 almacena en affine 8-bit con grupo de 64; se trata de un redondeo pequeño pero no sin pérdida, a diferencia del GGUF oficial del autor que mantiene esas matrices en BF16. El paquete incluye además el borrador DSpark (MTP) de 3 capas y 54 tensores en BF16, copiado literalmente del fuente, que habilita la decodificación especulativa con profundidad adaptativa en oMLX Lightning MTP.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento conciso, optimizado para evitar bucles de auto-verificación.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión de 0,318B parámetros.
- Procesamiento de contexto muy largo, con hasta 1.048.576 tokens configurados, sujeto a la memoria disponible.
- Decodificación especulativa mediante el borrador DSpark incluido, con profundidad adaptativa.
- Razonamiento multi-paso y tareas de codificación, según los ejemplos de uso del autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso
- Asistentes de razonamiento en local sobre Mac: el modelo se ejecuta de forma nativa en Apple Silicon mediante oMLX, lo que permite desplegar un asistente multimodal sin conexión a servicios en la nube, aprovechando el formato MLX y el borrador especulativo para obtener velocidades de decodificación superiores a 100 tok/s en contexto corto.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens y el codificador de visión permiten procesar informes, contratos o artículos con figuras intercaladas en una sola pasada, siempre que la memoria unificada del equipo lo permita.
- Generación de código asistida: el modelo base está orientado a tareas de codificación (el autor reporta pruebas con prompts de código) y el modo de razonamiento conciso reduce las iteraciones improductivas, lo que lo hace adecuado para autocompletado y revisión de parches en entornos de desarrollo locales.
- Investigación sobre eficiencia de razonamiento: al ser un fine-tune específico contra bucles de auto-verificación, sirve como banco de pruebas para estudiar cómo varía la calidad y la latencia al ajustar `reasoning_effort`.
- Prototipado multimodal en estaciones de trabajo Apple: investigadores que necesiten evaluar un MoE multimodal de 26B sin GPU dedicada pueden usar esta cuantización como alternativa ligera al checkpoint fuente.
- Evaluación de decodificación especulativa: el paquete incluye el borrador DSpark y permite medir tasas de aceptación y ganancias de throughput en Lightning MTP, útil para estudiar técnicas de aceleración en MLX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una prueba de humo de velocidad de decodificación: 110,2 tok/s de media en tres ejecuciones sobre un Apple M5 Max de 128 GB con oMLX 0.8.4, Lightning MTP activado, un prompt de código de 49 tokens y entre 757 y 1.222 tokens generados con `reasoning_effort: low`, con una tasa de aceptación del borrador del 80% al 93%. El autor advierte que son ejecuciones de contexto corto y no un benchmark formal.

## Requisitos de hardware
- El directorio completo del modelo ocupa 17,49 GiB (18,78 GB), incluido el borrador DSpark de 0,59 GiB.
- Requiere hardware Apple Silicon y oMLX 0.8.1 o superior (la compilación se realizó con 0.8.4); no es compatible con llama.cpp, Ollama ni vLLM en este formato.
- La prueba de velocidad reportada se hizo en un Apple M5 Max con 128 GB de memoria unificada; se necesita memoria suficiente para los pesos más la caché KV, que crece con el contexto.
- No cabe en GPUs de consumo tipo RTX 4090 en este formato MLX; para CUDA existen los GGUF oficiales en el repositorio caveman-so/caveling-2-mini-GGUF.
- Throughput estimado en contexto corto: 110,2 tok/s en M5 Max de 128 GB con decodificación especulativa; la velocidad disminuye a medida que crece el contexto y varía según la tasa de aceptación del borrador.
- Opciones de despliegue: exclusivamente oMLX en macOS sobre Apple Silicon para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| caveling-2-mini-oQ8-mtp (esta ficha) | 26,39B totales, ~3,4B activos | 1.048.576 | MLX safetensors, 5,494 bits/peso efectivos | Apache-2.0 | Preserva expertos fuente; incluye borrador DSpark; 110,2 tok/s en M5 Max |
| caveling-2-mini-oQ4-mtp | 26,39B totales, ~3,4B activos | 1.048.576 | MLX safetensors, 4,915 bits/peso efectivos | Apache-2.0 | Expertos de capas 20-23 recodificados a affine 4-bit; 119,3 tok/s en la misma prueba |
| caveling-2-mini (checkpoint fuente) | 26,39B totales, ~3,4B activos | 1.048.576 | safetensors NVFP4/MXFP8/BF16 | Apache-2.0 | Atención en BF16; referencia de calidad del fine-tune |
| caveling-2-mini-GGUF (oficial) | 26,39B totales, ~3,4B activos | 1.048.576 | GGUF con atención BF16 | Apache-2.0 | Para llama.cpp, LM Studio y Ollama |
| Inkling-2-Mini-oQ4e-mtp (mlx-community) | 26,39B totales, ~3,4B activos | 1.048.576 | MLX safetensors | Apache-2.0 | Modelo original sin el fine-tune de razonamiento conciso |

## Limitaciones y advertencias
- La cuantización es con pérdida y esta variante no tiene resultados de benchmarks posteriores a la cuantización publicados; el autor lo indica explícitamente.
- Las 56 matrices de atención afinadas por caveman-so se almacenan en affine 8-bit, mientras que el GGUF oficial las mantiene en BF16; hay un redondeo adicional respecto al fine-tune original.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- El contexto configurado de 1M tokens es un límite teórico: el contexto usable depende de la memoria unificada disponible, y la velocidad de decodificación cae con contextos largos.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; se aplican los riesgos habituales de los modelos de lenguaje, agravados por la ausencia de benchmarks publicados.
- Solo funciona con oMLX 0.8.1 o superior en Apple Silicon; no es desplegable en CUDA, ROCm ni CPU con las herramientas habituales.
- Es una cuantización no oficial: el autor declara no estar afiliado a Thinking Machines ni a caveman-so, y la licencia Apache-2.0 se hereda del modelo base.
- Soporte de tool calling y de agentes: no documentado en la información disponible.

## Enlaces
- Repositorio de esta cuantización: https://huggingface.co/TokenAI-zer/caveling-2-mini-oQ8-mtp
- Variante oQ4: https://huggingface.co/TokenAI-zer/caveling-2-mini-oQ4-mtp
- Checkpoint fuente del fine-tune: https://huggingface.co/caveman-so/caveling-2-mini
- GGUF oficiales: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Modelo original en oMLX: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

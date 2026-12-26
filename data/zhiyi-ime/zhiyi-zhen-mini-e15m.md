# zhiyi-ime/zhiyi-zhen-mini-E15M

## Resumen

Zhiyi Mini-E15M (denominado internamente zhen-mini-1222) es un modelo de método de entrada (IME) para pinyin, zhuyin, jyutping y códigos de forma tradicional (Cangjie, Quick, Array 30, Dayi), desarrollado por zhiyi-ime como componente del proyecto Zhiyi IME para teléfonos. Resuelve tres tareas concretas de entrada de texto: selección de palabras (*word choice*), composición de frases completas a partir de sílabas tecleadas (*sentence composition*) y predicción de próximas palabras, puntuación y completado en mitad del texto (*next-word prediction*).

Su diseño prioriza tamaño y latencia sobre capacidad general. El componente que se ejecuta tiene unos 15 millones de parámetros efectivos (12.578.433 según los metadatos del Hub), formado por 4 capas de estilo ModernBERT de anchura 256 que se ejecutan dos veces con los mismos pesos (encoder en bucle), una tabla de memoria de n-gramas hasheada de 250.007 filas × 64 valores almacenada en cuantización por producto (4 MB) y un vocabulario compartido de 32.000 tokens. El repositorio ocupa unos 0,5 GB y el paquete de inferencia declarado ronda los 12 MB en ONNX con pesos en 4 bits.

La versión 1222 añade pinyin simplificado con tonos tecleados (tanto en cada sílaba como en parte de ellas) y dos códigos de forma tradicional nuevos (Array 30 y Dayi). El modelo mantiene compatibilidad de entradas y salidas con la versión 1212, de modo que actúa como reemplazo directo dentro del teclado, y se publica bajo licencia Apache 2.0 con pesos en safetensors y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT, 4 capas de anchura 256, ejecutadas dos veces con pesos compartidos (encoder en bucle); decoder de 2 capas con vectores de inicio separados para composición y predicción; tabla de memoria de n-gramas hasheada compartida |
| Parámetros totales | 12.578.433 parámetros de pesos (metadatos del Hub); el autor declara ~15 M efectivos (red que se ejecuta) más una tabla de n-gramas de 16 M valores consultados, ~31 M en total |
| Parámetros activos | No aplica (no es MoE); ~15 M efectivos en inferencia según el autor |
| Longitud de contexto | 32 tokens de contexto de lectura |
| Tipos de cuantización | Pesos en 4 bits (y etiqueta 8-bit en el Hub); tabla de n-gramas en cuantización por producto PQ16; ONNX y safetensors |
| Idiomas soportados | zh (simplificado y tradicional), en, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `jhu-clsp/mmBERT-small`. Sobre esa base se construye un encoder transformer de 4 capas y anchura 256 que se aplica dos veces con los mismos pesos, un patrón de tipo *looped encoder* que duplica la profundidad efectiva sin duplicar el coste de memoria. El vocabulario es de 32.000 tokens, compartido entre generación y re-clasificación. Complementa a la red una tabla de memoria de n-gramas hasheada de 250.007 filas × 64 valores, almacenada como cuantización por producto PQ16 (4 MB), que se consulta por posición con muy poco cómputo.

La composición de frases no usa una cabeza separada: el decoder de 2 capas dispone de un segundo vector de inicio y, al arrancar con él, lee las sílabas codificadas por el encoder y genera la frase token a token sobre el mismo vocabulario de 32.000 tokens, recibiendo en cada paso el estado del encoder correspondiente a la sílaba en la que se encuentra. Una restricción sobre los caracteres admitidos por cada sílaba garantiza que la salida siempre sea coherente con la entrada tecleada. Por su parte, la asignación de códigos de forma en el modo de composición ya existía en la versión 1212; ahora además las sílabas llevan identificador de unidad y tono (tono 1-4 o 5 para el neutro, codificado como unidad + 3833 × tono), lo que permite alimentar pinyin simplificado con tonos tecleados.

En entrenamiento, la versión 1222 no es un reentrenamiento desde cero: el autor indica que 1212 realizó una ronda adicional sobre su propia mezcla de datos más las filas nuevas (tonos de pinyin simplificado, Array 30 y Dayi), y luego se promedió 0,7 / 0,3 con 1212. La tabla de n-gramas se volvió a guardar como PQ16. No se publican en la información disponible detalles sobre número total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO. Los códigos de forma nuevos se introducen en el texto tecleado detrás de marcas dedicadas (`array:` y `dayi:`), configurables mediante `ml.shape_marks`; los tonos viven en la configuración bajo `ml.tones`. El conjunto de datos y los detalles completos de entrenamiento no están disponibles en la model card consultada.

## Capacidades

- Selección de palabras (*word choice*) con una puntuación por candidato para chino simplificado, pinyin completo con o sin tonos tecleados, inglés y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi.
- Composición de frases completas a partir de sílabas tecleadas: pinyin completo con o sin tonos, iniciales, pinyin tradicional, Zhuyin con tonos y Jyutping (por ejemplo, `qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`).
- Re-clasificación de las frases generadas como modelo de lenguaje (añadida en la versión 1203).
- Predicción de próximas palabras tras confirmar una palabra, con opción de caracteres sueltos (`是`, `我`, `的`) y de signos de puntuación contextuales (`，`, `。`, `？`, `》` tras una palabra china; `.`, `,`, `!` tras una palabra inglesa).
- Completado de palabras chinas empezadas por sus primeros caracteres.
- Relleno de huecos en mitad del texto: lee también el texto situado después del cursor (por ejemplo, `你的作业｜了吗`).
- Soporte de pinyin simplificado con tonos tecleados en todas las sílabas o solo en algunas (`shi4 jian4` → `事件`, `shi2 jian1` → `时间`).
- Capacidades multilingües en chino simplificado, chino tradicional, inglés y cantonés (yue).
- Integración como motor de método de entrada en teléfono dentro del proyecto Zhiyi IME.

## Casos de uso

- Teclado predictivo en teléfono: el modelo ocupa unos 12 MB en ONNX con pesos en 4 bits y un contexto de 32 tokens, lo que permite ejecutarlo en dispositivo sin GPU y con latencia de milisegundos por pulsación, algo crítico en un IME que debe responder a cada tecla.
- Reconocimiento de pinyin sin tonos para usuarios de mandarín: la selección de palabras cubre chino simplificado con pinyin completo o con iniciales; un teclado puede ofrecer los mejores candidatos por pulsación con una ventana de contexto de 32 tokens suficiente para desambiguar frases cortas.
- Entrada de chino tradicional mediante códigos de forma: los 86,5 % / 87,1 % de acierto en Array 30 y Dayi y el 93,4 % en Cangjie 5 permiten sugerir el primer candidato correcto en la mayoría de pulsaciones, reduciendo la necesidad de navegar listas de candidatos.
- Entrada en cantonés con Jyutping: el modelo lee sílabas Jyutping y compone frases enteras (`nei hou maa` → `你好嗎`), útil para teclados orientados a hablantes de yue.
- Escritura rápida de frases cortas: el decoder de composición escribe la frase completa desde las sílabas y luego la re-clasifica como modelo de lenguaje, cubriendo casos como mensajes de chat o búsquedas en los que escribir sílaba a sílaba resulta lento.
- Autocompletado en mitad de un texto ya escrito: al leer el texto posterior al cursor, el modelo puede predecir la palabra que falta en una frase en edición (`你的作业｜了吗`), lo que resulta aplicable a editores de notas y aplicaciones de mensajería en móvil.
- Predicción de puntuación y palabras siguientes en inglés: tras confirmar una palabra inglesa propone signos (`.`, `,`, `!`) y palabras siguientes, útil para teclados bilingües o modos de entrada en inglés.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a evaluación en PyTorch fp32 con la tabla de n-gramas almacenada como PQ16. No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Selección de palabras en pinyin simplificado completo:

| Prueba (PyTorch) | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|
| Palabras y pares de palabras (4.719): sin tonos / todas las sílabas con tono | 89,6 / 89,8 % | 90,0 / 90,2 % |
| Entrada larga (1.345): sin tonos / con tonos | 83,9 / 85,0 % | 83,6 / 84,5 % |
| Entrada larga con filtro de lectura (candidatos con tono discordante van al final): sin tonos / con tonos | 87,1 / 88,4 % | 87,0 / 87,5 % |
| Composición, pinyin largo (3.000), frase completa: sin tonos / todas las sílabas / aproximadamente la mitad | 50,3 / 55,9 / 52,5 % | 50,2 / 57,0 / 53,5 % |

Selección de palabras con códigos de forma (3.000 filas por código, extraídas de FineWeb-2 `cmn_Hani`, primer candidato correcto):

| Código | Orden de la tabla del código | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54,9 % | 82,0 % | 86,5 % |
| Dayi (大易) | 57,6 % | 84,7 % | 87,1 % |
| Cangjie 5 (comparación) | 67,4 % | 92,6 % | 93,4 % |
| Quick 3 (comparación) | 39,1 % | 72,1 % | 74,1 % |

Otras métricas frente a 1212 (PyTorch fp32, tabla PQ16):

| Prueba (PyTorch) | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|
| Selección de palabras, neutral v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84 % | 93,40 / 93,37 / 92,30 / 71,25 % |
| Composición re-clasificada, web neutral / chat | 47,2 / 38,7 % | 47,3 / 38,7 % |

El autor señala además que el modelo mini aprendió menos de los tonos que la variante Feather: el pinyin simplificado con tonos ayuda a la composición (+1,1 puntos con todas las sílabas acentuadas), mientras que en la selección de palabras apenas cambia respecto a 1212 (entrada larga −0,5). No se han publicado resultados de benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo está diseñado para ejecutarse en CPU; el paquete declarado es de unos 12 MB con pesos en 4 bits y la tabla de n-gramas ocupa 4 MB, por lo que la huella de memoria en CPU es del orden de decenas de MB una vez cargados el runtime ONNX y activaciones. No se dispone de cifras exactas de VRAM en la información disponible.
- GPU recomendadas: no son necesarias; el objetivo declarado es un teléfono. Cualquier GPU moderna (RTX 4090, A100, H100) ejecutaría el modelo con holgura, si bien no está optimizado para ellos.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual, aunque el caso de uso no lo requiere.
- Opciones de despliegue: ONNX Runtime (formato principal publicado y librería declarada `onnx`), safetensors en PyTorch. No se anuncia soporte específico de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de terceros sobre modelos equivalentes de IME en la información proporcionada; la comparación publicada es contra la versión anterior del mismo modelo, zhen-mini-1212, y contra los propios códigos de forma del diccionario.

| Modelo | Parámetros | Contexto | Ámbito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Mini-E15M (zhen-mini-1222) | 12.578.433 pesos (≈ 15 M efectivos + tabla de n-gramas) | 32 tokens | IME chino/inglés/cantonés con pinyin, zhuyin, jyutping, Cangjie, Quick, Array 30, Dayi | Apache 2.0 | Hugging Face (zhiyi-ime) |
| zhen-mini-1212 (versión anterior) | Misma estructura | 32 tokens | Sin tonos en pinyin simplificado ni Array 30/Dayi | Apache 2.0 | Reemplazada por Mini-E15M |
| Otros modelos de IME especializados | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo especializado en tareas de IME, no un modelo de lenguaje general: no debe emplearse para generación abierta, razonamiento ni tareas ajenas a la entrada de texto.
- La ventana de contexto es de solo 32 tokens; las dependencias textuales más allá de esa longitud no se capturan.
- Los resultados de composición de frases son modestos: 50,2 % sin tonos y 57,0 % con todas las sílabas acentuadas en pinyin largo, y 38,7 % en chat re-clasificado; el modelo depende de la re-clasificación y de la restricción de caracteres por sílaba para mantener la coherencia de la salida.
- Los tonos en pinyin simplificado no aportan apenas mejora en selección de palabras y en entrada larga dan resultados ligeramente inferiores a 1212 (−0,5 en el caso sin tonos y con tonos).
- Riesgo de alucinación en el sentido de candidatos incorrectos o poco frecuentes en especialidades como nombres propios o jerga fuera de la distribución de FineWeb-2; no hay evaluación de sesgos publicada en la información disponible.
- En Array 30 y Dayi, el acierto del primer candidato queda en el 86–87 %, por debajo de Cangjie 5 (93,4 %), por lo que la navegación por la lista de candidatos sigue siendo necesaria en una parte relevante de los casos.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y avisos de licencia; no impone restricciones adicionales conocidas en la información disponible.
- El modelo se apoya en el modelo base `jhu-clsp/mmBERT-small`, por lo que hereda los sesgos y limitaciones de sus datos de entrenamiento.
- Los datos de entrenamiento (tokens, composición exacta del dataset, uso de RLHF/DPO) no están publicados en la información disponible, lo que dificulta auditar la cobertura lingüística.
- La versión 1222 no ha sido evaluada en formato ONNX cuantizado en la model card: las cifras se refieren a PyTorch fp32 con tabla PQ16, por lo que pueden diferir ligeramente en producción con el grafo ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Proyecto Zhiyi IME (repositorio): https://github.com/dd1000001000/zhiyi_ime
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small (referencia de la model card)

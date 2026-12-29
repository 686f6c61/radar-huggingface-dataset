# pldeveloper/gemma-3-270m-shan-cleanup-GGUF

## Resumen

Gemma 3 270M Shan Dictation Cleanup es un ajuste fino de `google/gemma-3-270m-it` desarrollado por el usuario pldeveloper, orientado a la limpieza de transcripciones de dictado en shan (idioma tai de Birmania, código `shn`). El modelo recibe texto "escuchado" por un sistema de reconocimiento de voz (sin espacios entre palabras, con muletillas habladas, tartamudeos, autocorrecciones y falsos inicios) y devuelve texto shan limpio, con espacios entre palabras y puntuación restaurados (`။` y `၊`).

La relevancia del modelo radica en su nicho: el shan es un idioma de bajos recursos con ortografía compleja y convenciones de espaciado poco triviales, y este ajuste fino aborda un problema práctico concreto, el postprocesado de ASR, con un modelo de solo 435 millones de parámetros de pesos en el Hub (270M nominales) que puede ejecutarse en hardware muy modesto mediante llama.cpp. Se distribuye únicamente en formato GGUF, con cuantizaciones Q8_0 (unos 456 MB) y F16 (unos 846 MB).

El modelo está pensado para un único turno de usuario con decodificación voraz (`--temp 0`), y su autor advierte explícitamente de que el muestreo introduce ruido en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3; el autor no detalla capas ni dimensiones) |
| Parametros totales | 435.870.336 según metadatos del Hub (denominado "270M" por el autor y por el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de Python usa `n_ctx=1024`; el entrenamiento empleó longitud máxima de secuencia 320 |
| Tipos de cuantizacion | Q8_0 y F16 (solo GGUF) |
| Idiomas soportados | Shan (`shn`); el modelo base es multilingüe pero el ajuste se orienta exclusivamente al shan |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp); conversión desde pesos HF fusionados mediante `convert_hf_to_gguf.py` y `llama-quantize` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3, y se ha sometido a un ajuste fino completo de todos los pesos (no LoRA) con MLX sobre Apple Silicon, en precisión bf16, enmascarando los tokens del prompt en la función de pérdida. El entrenamiento se ha realizado en tres fases sucesivas: una fase inicial solo con diccionario (24.000 pares sintéticos derivados de *The Tai Learner's Dictionary*, 60.792 entradas convertidas en 46.396 frases limpias, 5.000 pasos con AdamW, LR 1e-5 y pulido a 8e-6, batch efectivo 8); una fase de refinamiento con diccionario más Wikipedia (2.500 pasos adicionales a LR 6e-6 sobre 60.000 pares construidos con 43.382 frases de diccionario y 17.791 de Wikipedia en shan); y una fase final con noticias y novelas (5.000 pasos a LR 6e-6 sobre 70.000 pares usando 43.382 frases de diccionario, 17.791 de Wikipedia y 7.388 de noticias y novelas, longitud máxima 320 y batch efectivo 8).

Las fuentes adicionales proceden de cinco conjuntos de datos de Hugging Face (`NorHsangPha/shan-news-shanhumanrights_org`, `shan-news-shannews_org`, `shan-news-taifreedom_com`, `shan-news-ssppssa_org` y `shan-novel-tainovel_com`), filtrados con reglas de frase limpia, deduplicados y divididos a nivel de artículo (7.388 de entrenamiento, 338 de desarrollo y 373 de prueba). Cada frase fuente se dividió de forma determinista y las frases retenidas nunca aparecen en el entrenamiento. Los datos de entrenamiento son pares sintéticos: la entrada contiene ruido controlado (espacios perdidos, espaciado incorrecto, muletillas como `ဢူမ်`, `ဢႃး`, `ဢႃႈ`, `မိုဝ်ႈ` y `ဢိုဝ်ႈ`, tartamudeos por repetición, autocorrecciones del tipo `X ဢမ်ႇၸႂ်ႈ W` → `W` y falsos inicios marcados con `ဢၼ်ၼႆ့ မွတ်ႇပႅတ်ႈ`) y la salida es la frase limpia. Como detalle técnico destacable, en la conversión a GGUF se corrigió en el convertidor el tipo de los tokens de reserva de bytes de Gemma 3 270M (marcando `<0xXX>` como `BYTE`), de modo que caracteres como `ႊ` se decodifican correctamente en llama.cpp. No hay información sobre RLHF, DPO u otros métodos de alineación posteriores al ajuste supervisado.

## Capacidades

- Limpieza de transcripciones de dictado en shan: restauración de espacios entre palabras a partir de texto sin espacios o mal espaciado.
- Restauración de puntuación shan: marca de fin de frase `။` y coma `၊`.
- Eliminación de muletillas habladas (`ဢူမ်`, `ဢႃး`, `ဢႃႈ`, `မိုဝ်ႈ`, `ဢိုဝ်ႈ`).
- Eliminación de tartamudeos (palabras repetidas).
- Aplicación de autocorrecciones habladas (`X ဢမ်ႇၸႂ်ႈ W` → `W`).
- Eliminación de falsos inicios marcados con `ဢၼ်ၼႆ့ မွတ်ႇပႅတ်ႈ`.
- Generación de texto e interacción conversacional básica heredada del modelo instruct base; la plantilla de chat de Gemma está incrustada en el GGUF (`tokenizer.chat_template`).
- Soporte de decodificación voraz recomendada (`temperature=0.0`); no se documentan capacidades de tool calling, agentes, visión ni audio.
- Tratamiento correcto de caracteres del bloque Shan Extended (U+AA60–U+AA7F) y de reserva de bytes tras la corrección del conversor.

## Casos de uso

- Postprocesado de ASR en shan: insertar el modelo detrás de cualquier reconocedor de voz que emita shan sin espaciado ni puntuación, pasando la transcripción bruta con la plantilla de chat de Gemma y obteniendo texto legible listo para publicación o almacenamiento.
- Subtitulado y transcripción de actas: limpiar dictados de reuniones o entrevistas en shan donde los hablantes usan muletillas y se autocorrigen, reduciendo el trabajo manual de edición posterior.
- Normalización de corpus shan: procesar texto no espaciado procedente de diccionarios o fuentes antiguas para generar versiones con espaciado y puntuación consistentes, útil como paso previo a la construcción de conjuntos de datos de entrenamiento.
- Aplicaciones de mensajería y entrada por voz en móvil: el tamaño de 456 MB en Q8_0 permite ejecutar el modelo en dispositivos con poca memoria o en CPU, limpiando dictados antes de enviarlos como mensaje.
- Sistemas de accesibilidad para hablantes de shan: conversión de voz a texto con formato correcto para usuarios con dificultades motoras o de escritura que dictan en lugar de teclear.
- Integración en pipelines de búsqueda o análisis: mejorar la calidad de transcripciones antes de indexarlas, ya que el espaciado correcto facilita la tokenización y la recuperación de documentos en shan.
- Prototipado rápido con llama.cpp o llama-cpp-python: el autor proporciona ejemplos listos para CLI y Python, lo que permite integrar el modelo en scripts de saneamiento por lotes con muy pocos requisitos de infraestructura.

## Benchmarks y rendimiento

El autor publica una evaluación con decodificación voraz comparando el checkpoint anterior (diccionario y Wikipedia) con el actual (diccionario, Wikipedia y noticias/novelas) sobre conjuntos sintéticos con ruido retenidos:

| Conjunto de evaluación | n | Exacto anterior | Exacto actual | Mismas palabras anterior | Mismas palabras actual |
|---|---:|---:|---:|---:|---:|
| Diccionario retenido | 1.855 | 304 (16,4 %) | 322 (17,4 %) | 1.532 (82,6 %) | 1.554 (83,8 %) |
| Wikipedia retenido | 1.000 | 141 (14,1 %) | 163 (16,3 %) | 762 (76,2 %) | 798 (79,8 %) |
| Noticias/novela retenido | 373 | 31 (8,3 %) | 40 (10,7 %) | 282 (75,6 %) | 306 (82,0 %) |
| Comprobaciones etiquetadas a mano | 29 | 4 (13,8 %) | 4 (13,8 %) | 22 (75,9 %) | 25 (86,2 %) |

"Exacto" exige coincidencia completa de la salida; "mismas palabras" ignora espacios y `၊။`. La mayoría de los errores restantes son de espaciado y de colocación de `၊`, no de palabras incorrectas. El autor indica que el GGUF Q8_0 se comprobó contra el modelo MLX con entradas de muestra y produjo salidas idénticas. No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB con Q8_0 (fichero de ~456 MB más overhead de contexto y KV cache) y menos de 1 GB con F16 (~846 MB).
- GPU recomendadas: cualquier GPU con 1 GB o más de VRAM es suficiente; no se requieren A100, H100 ni tarjetas de gama alta. El modelo se entrenó en Apple Silicon con MLX.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer (por ejemplo, RTX 3050, RTX 4060, RTX 4090) e incluso en ejecución íntegra en CPU.
- Opciones de despliegue: llama.cpp (CLI `llama-completion`, compilación reciente de 2026 probada por el autor) y `llama-cpp-python` (con `temperature=0.0`, `n_ctx` de 1024 en los ejemplos y `max_tokens` de 200).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Configuración recomendada: decodificación voraz (`--temp 0`), prompt con plantilla de chat de Gemma y un solo turno de usuario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| pldeveloper/gemma-3-270m-shan-cleanup-GGUF | 435,9 M (metadatos) | No especificada (ejemplo con 1024; entrenamiento con 320) | gemma | GGUF (Q8_0, F16) | Limpieza de dictado en shan |
| saturngod/gemma-3-270m-burmese-fix-GGUF | No disponible en la información | No disponible | No disponible | GGUF | Limpieza/corrección de dictado en birmano; referencia citada por el autor |
| google/gemma-3-270m-it (base) | Familia 270M | No disponible | gemma | HF / safetensors; convertible a GGUF | Modelo instruct generalista; sin ajuste específico de shan |

No se dispone de más alternativas comparables en la información proporcionada. La comparativa relevante es la que el propio autor ofrece frente a su checkpoint anterior, con las cifras de la sección de benchmarks.

## Limitaciones y advertencias

- Ortografía: el diccionario empleado usa una ortografía shan antigua (`ၼၼ့်`, `ယဝ့်`, `ႁွင့်`, etc.). El modelo tiende a reproducir esa convención en frases de estilo diccionario, mientras que las frases de Wikipedia aportan texto moderno con espaciado.
- Debilidades documentadas: nombres de marca en inglés, listas habladas convertidas en líneas numeradas y dígitos; no forman parte de los objetivos de entrenamiento.
- Tamaño reducido: 270M parámetros. El autor recomienda decodificación voraz y advierte de que el muestreo vuelve más ruidoso el modelo.
- Tasa de exactitud baja: el mejor conjunto alcanza un 17,4 % de coincidencia exacta y el conjunto de noticias/novelas un 10,7 %. Los errores residuales se concentran en espaciado y colocación de `၊`, por lo que el uso en producción debe contemplar revisión o corrección posterior.
- Alucinación: no se documentan tasas específicas, pero al ser un modelo pequeño ajustado con pares sintéticos existe riesgo de alterar palabras, especialmente fuera de la distribución de entrenamiento.
- Idioma: el ajuste está orientado solo al shan; no hay garantías de comportamiento en otros idiomas del modelo base.
- Licencia: se distribuye bajo la licencia Gemma; es necesario revisar las Gemma Terms of Use, que contemplan condiciones de uso y obligaciones de redistribución.
- Dependencia del formato de prompt: el modelo espera la plantilla de chat de Gemma con un único turno de usuario y sin texto adicional; desviarse de este formato puede degradar la salida.
- Build de llama.cpp: el autor pide una compilación reciente (probada con una versión de 2026) y la corrección de tokens de reserva de bytes fue añadida al conversor por el autor, por lo que builds antiguos pueden decodificar mal ciertos caracteres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pldeveloper/gemma-3-270m-shan-cleanup-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Copia MLX bf16 del base: https://huggingface.co/mlx-community/gemma-3-270m-it-bf16
- Modelo de referencia en birmano: https://huggingface.co/saturngod/gemma-3-270m-burmese-fix-GGUF
- Datasets citados en el entrenamiento: https://huggingface.co/NorHsangPha/shan-news-shanhumanrights_org, https://huggingface.co/shan-news-shannews_org, https://huggingface.co/shan-news-taifreedom_com, https://huggingface.co/shan-news-ssppssa_org, https://huggingface.co/shan-novel-tainovel_com

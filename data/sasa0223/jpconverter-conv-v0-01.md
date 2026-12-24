# Sasa0223/JPConverter-Conv-V0.01

## Resumen

JPConverter-Conv-V0.01 es un modelo de conversión para sistemas de entrada de teclado japoneses (IME), publicado por el usuario Sasa0223 el 24 de diciembre de 2026. No es un modelo de chat de propósito general, sino un motor especializado que recibe una lectura en kana junto con el contexto izquierdo, opcionalmente candidatos previos y entradas de diccionario de usuario, y devuelve la conversión a kanji y kana mixto, incluyendo la expansión de nombres propios registrados.

El modelo tiene 39.147.466 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en la categoría de modelos pequeños orientados a una única tarea. Su arquitectura es un Transformer ligero que integra memoria de N-gramas (n-gram memory), convoluciones locales, una conexión residual de atención entre capas y un mecanismo de bucle en el que seis bloques internos se recorren de forma equivalente a un modelo de doce capas. El contexto de entrenamiento y uso está pensado para ventanas muy cortas: el contexto izquierdo inmediatamente anterior al cursor más la lectura a convertir.

Es relevante porque propone un enfoque distinto al de los LLM generalistas para IME: un vocabulario de tokens estructurales (lctx, hyp, in, out, ent, yomi, sub, ex, cls, reserved_2 y reserved_3) que codifica explícitamente las secciones del prompt y del diccionario. La contrapartida es que no funciona con un runtime LLM estándar: requiere segment embeddings, memoria de n-gramas y un Transformer con bucles en la implementación de inferencia. La licencia es MIT y los pesos están publicados en formato GGUF, aunque el autor advierte explícitamente de que el GGUF no es utilizable tal cual en llama.cpp sin modificar el motor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ligero con memoria de N-gramas, convolución local, conexión residual de atención entre capas y 6 bloques en bucle equivalentes a 12 capas |
| Parámetros totales | 39.147.466 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el diseño usa contexto izquierdo inmediato al cursor, sin longitud máxima declarada |
| Tipos de cuantización | GGUF (cuantización concreta no disponible) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo se define como un Transformer ligero para conversión de texto japonés en IME. Integra tres mecanismos que se apartan del Transformer estándar: memoria de N-gramas («Engrams»), componentes de convolución local y una conexión residual de atención entre capas. La profundidad efectiva se obtiene recorriendo seis bloques internos en bucle, lo que equivale, según el autor, a un modelo de doce capas. Además de los token IDs, la capa de embeddings incorpora segment IDs que indican a qué sección pertenece cada posición (HEAD, LCTX, HYP, IN, OUT), de modo que el modelo no depende solo de la secuencia de tokens sino también de la estructura del prompt.

El formato de entrada es por caracteres (no por subpalabras convencionales) y usa tokens especiales como delimitadores: el segmento de entrada in admite además una entrada «soft-key» en la que, por cada carácter, se pueden combinar hasta tres candidatos de ID con una síntesis ponderada, pensado para corregir errores de flick input. El vocabulario define slots de diccionario de usuario ent y E1–E16 (IDs 25–40), etiquetas de lectura yomi, sub, ex y cls, modos de conversión reserved_2 (prefijo durante la escritura en curso) y reserved_3 (conversión al confirmar la entrada), y tokens adicionales var, cond:profile a cond:preference y score. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni las cantidades de datos por tarea.

## Capacidades

- Conversión de lectura en kana a texto japonés con kanji: transforma la lectura en katakana introducida tras el token in y genera la cadena convertida a continuación del token out.
- Conversión con contexto izquierdo: el segmento lctx aporta el texto inmediatamente anterior al cursor para desambiguar la segmentación y la selección de kanji.
- Reconversión y corrección: el segmento opcional hyp permite pasar candidatos de conversión ya existentes y solicitar una re-conversión.
- Dos modos de conversión: reserved_2 para conversión de prefijo mientras el usuario escribe (live conversion) y reserved_3 para la conversión normal al confirmar la entrada.
- Diccionario de usuario: hasta 16 entradas ent (E1–E16) con lectura, sinónimos (sub), frase de ejemplo (ex) y categoría gramatical o de entidad (cls: producto, nombre de empresa, nombre de persona, lugar, obra, servicio, término técnico u otro), y expansión del slot en la salida cuando aparece el token correspondiente.
- Entrada ambigua de teclado: el segmento in soporta candidatos alternativos por carácter combinados con pesos, orientado a errores de flick input.
- Generación autoregresiva limitada al segmento de salida, delimitado por los tokens BOS y EOS.
- No dispone de: capacidades de visión, audio, tool calling, razonamiento multi-paso, agentes, ni generación de texto libre en sentido general; los tokens cond:profile a cond:preference y score están definidos pero su función no se documenta.

## Casos de uso

- Motores IME de escritorio en japonés: el modelo se integra como motor de conversión entre la entrada de kana del teclado y la salida en kanji; el formato de prompt con lctx lo hace adecuado para desambiguar homófonos usando lo ya escrito en el editor.
- Conversión en vivo durante la escritura (live conversion): con el token reserved_2, el modelo convierte prefijos parciales mientras el usuario sigue tecleando, lo que permite mostrar la hipótesis de conversión antes de confirmar.
- Re-conversión de texto ya escrito: usando hyp, un editor puede pasar una cadena ya convertida como candidato y pedir una alternativa, útil para corregir conversiones erróneas sin reescribir la lectura.
- Diccionarios personalizados por dominio: productos, nombres de empresas, personas, lugares, obras y términos técnicos se inyectan como entradas ent con lectura y categoría, y el modelo los expande a partir de los tokens de slot en la salida, algo necesario en entornos como atención al cliente, medicina o documentación legal japonesa.
- Corrección de errores de flick input: la entrada soft-key con hasta tres candidatos por carácter combinados por pesos permite reconstruir carácteres mal tecleados antes de la conversión, reduciendo conversiones fallidas en móviles y teclados táctiles.
- Integración en teclados de navegador o móviles: al tratarse de un modelo de 39 millones de parámetros y repositorio de 0,2 GB, es candidato para ejecución local en el cliente donde el coste de un LLM generalista sería inviable, siempre que se implemente el runtime con segment IDs, Engrams y bloques en bucle.
- Buscadores y formularios en japonés: conversión de consultas introducidas en kana con contexto del campo anterior para mejorar la precisión de kanji en búsquedas y en formularios con etiquetas conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 39.147.466 parámetros, el peso en precisión completa ocuparía en torno a 78 GB solo en FP32 y no sería viable en GPUs de consumo; en FP16 serían aproximadamente 78 MB, en int8 unos 39 MB y en cuantizaciones GGUF de 4 bits alrededor de 20–25 MB. Los pesos en el Hub ocupan 0,2 GB, lo que apunta a un modelo pequeño que cabe holgadamente en memoria. El requisito real no es de memoria sino de soporte de runtime.
- GPU recomendadas: cualquier GPU con soporte para un modelo de este tamaño (RTX 3060, RTX 4090, A100, H100), y también CPU, dado el tamaño. La restricción principal es la implementación, no el hardware.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo contemporánea, por tamaño; la dudas están en si el runtime modificado del autor está optimizado para CUDA con el mecanismo de bucles y Engrams.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI no sirven tal cual. El propio autor indica que el modelo no funciona dentro de un motor de inferencia estándar y que hay que customizarlo, con la referencia al repositorio JpKeyboard en GitHub. Las razones declaradas son la necesidad de segment IDs en el embedding, la memoria de N-gramas (Engrams) y el Transformer con bucles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JPConverter-Conv-V0.01 | 39.147.466 | No disponible | Conversión IME japonés | MIT | GGUF en Hugging Face; requiere runtime modificado |
| Modelos IME convencionales (p. ej. Sudachi/KyTea + diccionario) | No aplica (basados en reglas/diccionarios) | No aplica | Conversión morfológica japonés | Varios (Apache, MIT, propietaria) | Bibliotecas software, sin pesos neuronales |
| LLM japoneses pequeños (p. ej. series de 1–7B como Sarashina, llm-jp, ELYZA) | 1.000–7.000 millones | 2.000–32.000 tokens típicos | Generación y chat | Apache, MIT o propia | GGUF/safetensors; funciona en llama.cpp |

La comparación directa con LLM generalistas no es homogénea: JPConverter-Conv-V0.01 hace una única tarea con un prompt estructurado de tokens especiales, mientras que los LLM japoneses pequeños cubren conversación y generación general. Frente a un analizador morfológico clásico, el modelo añade contexto izquierdo y diccionario de usuario dentro de un modelo neuronal, a cambio de exigir un motor de inferencia a medida. No hay datos de benchmarks que permitan comparar calidad. Modelos comparables en el mismo nicho, como Harawata/azooKey-Desktop o los motores de Mozc, no aparecen en la información proporcionada, por lo que se señala la comparación como no disponible en rendimiento.

## Limitaciones y advertencias

- No es un modelo generalista: no sirve para chat, resumen, código ni generación libre; su salida está restringida al segmento tras el token out y termina con el token EOS.
- No funciona en llama.cpp, Ollama, vLLM ni TGI por defecto. El autor advierte explícitamente de que un runtime estándar no puede ejecutarlo sin implementar segment embeddings, Engrams y bucles en el Transformer; el código de referencia está en el repositorio JpKeyboard de GitHub.
- El GGUF publicado no es directamente ejecutable en los motores habituales, por lo que el repositorio de 0,2 GB no implica uso inmediato con herramientas estándar.
- Solo soporta japonés, y la entrada está definida en katakana, lo que exige NFD o la conversión previa de hiragana a katakana por parte del cliente.
- El calendario del proyecto es incipiente: creado el 24 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la ficha, sin versión estable declarada (V0.01) ni documentación sobre el entrenamiento.
- Riesgo de alucinación: el modelo genera kanji y puede seleccionar lecturas incorrectas fuera de su dominio; no hay benchmarks publicados que acoten su precisión, y la conversión correcta depende del contexto izquierdo que se le pase.
- Sin datos de sesgo: no se informa de la composición del corpus, por lo que no se puede evaluar el sesgo lingüístico o de nombres propios.
- Los tokens reservados var, cond:profile a cond:preference y score están definidos en el vocabulario pero su comportamiento no está documentado; usarlos sin soporte puede producir salidas impredecibles.
- La licencia MIT permite uso comercial, pero cualquier producto que lo integre debe asumir la carga de mantener el runtime personalizado y el formato de prompt.
- Algunas definiciones de la model card contienen ejemplos en inglés mezclados con japonés, lo que sugiere documentación incompleta o traducción automática; conviene verificar cada token especial antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Sasa0223/JPConverter-Conv-V0.01
- Repositorio de referencia del runtime: https://github.com/kikiririkakabubuoobabakeke/JpKeyboard
- Contacto del autor: https://x.com/Sasa__0223

# shivsunder0006/edgelm-100m

## Resumen

EdgeLM-100M es un modelo de lenguaje causal de 100.687.104 parámetros entrenado desde cero por shivsunder0006 sobre el corpus TinyStories V2 (historias infantiles sintéticas generadas con GPT-4). Su propósito es la continuación de relatos cortos y sencillos en inglés, con un tamaño lo bastante reducido para ejecutarse íntegramente en un teléfono móvil sin conexión.

El modelo emplea una arquitectura LlamaForCausalLM convencional (RMSNorm, RoPE, SwiGLU, atención con query grouping y sin sesgos) con 15 capas, anchura de 768 y ventana de contexto de 512 tokens. Emplea un tokenizador BPE a nivel de byte de 8.192 entradas. Se distribuye en safetensors y en GGUF (F16, Q8_0 y Q4_K_M), lo que facilita su despliegue en llama.cpp.

Su relevancia radica en la documentación exhaustiva del entrenamiento y la evaluación: 2.141 millones de tokens procesados en dos NVIDIA T4 durante 14,27 horas de sesión, con pérdida de validación de 0,9946 y perplejidad de test de 2,5505, junto con mediciones de latencia y memoria en un Samsung Galaxy S24 FE. Es un caso de estudio útil para investigación docente sobre modelos pequeños y despliegue on-device, no un modelo para tareas de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only): RMSNorm, RoPE, SwiGLU, grouped-query attention, sin sesgos |
| Parametros totales | 100.687.104 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16, Q8_0 y Q4_K_M (GGUF); pesos safetensors en precisión completa |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

Detalles estructurales adicionales: 15 capas, anchura de 768, anchura de feed-forward de 2048, 12 cabezas de atención y 4 cabezas key-value. Tokenizador BPE a nivel de byte de 8.192 tokens, entrenado únicamente con el split de entrenamiento.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con atención grouped-query (12 cabezas de query frente a 4 de key-value), normalización RMSNorm, codificación rotacional de posiciones (RoPE), activación SwiGLU y ausencia de términos de sesgo en las capas lineales. Los embeddings de entrada y salida están atados. Las ablaciones con modelos proxy de una sola semilla no detectaron mejoras apreciables al usar atención multi-cabeza completa ni embeddings desatados, aunque el autor advierte que esos resultados a escala pequeña pueden no transferirse al modelo final.

El entrenamiento se realizó sobre TinyStories V2 (revisión f54c09fd23315a6f9c86f9dc80f725de7d8f9c64), del que se filtraron 2.745.125 historias hasta dejar 2.742.140, descartando las muy cortas, muy largas y las que contenían caracteres inusuales. El split de entrenamiento tiene 2.714.881 historias y 535.447.840 tokens; validación, 13.722 historias y 2.717.811 tokens; test, 13.537 historias y 2.671.990 tokens. Se procesaron 2.141.716.480 tokens (4,00 épocas) en 8.170 pasos de optimizador de 262.144 tokens cada uno, con tasa de aprendizaje máxima de 0,0006 descendiendo a 6e-05, sobre 2× NVIDIA T4 en FP16 con escalado de pérdida, en 14,27 horas de sesión con una reanudación planificada y una velocidad media de 42.377 tokens/s. No se aplicó RLHF, DPO ni ningún ajuste posterior de instrucciones o seguridad. La comprobación de contaminación no halló ninguna historia de validación o test con un 80 % o más de sus secuencias de 13 palabras en entrenamiento; de media, un 7,3 % de las secuencias de una historia de test aparece también en entrenamiento.

## Capacidades

- Generación de texto en inglés: continuación de historias infantiles cortas y sencillas, que es la única tarea para la que está entrenado.
- Ventana de contexto de 512 tokens, suficiente para relatos breves pero no para documentos.
- Capacidad multilingüe: ninguna; solo inglés.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso y agentes: no soportado; el modelo no sigue instrucciones ni responde preguntas.
- Modo de razonamiento explícito: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Generación GGUF compatible con llama.cpp para inferencia local en CPU.

## Casos de uso

- Investigación y docencia sobre modelos de lenguaje pequeños: su documentación completa de datos, hiperparámetros, ablaciones y curvas de perplejidad permite reproducir el entrenamiento y estudiar el efecto de la escala con un coste energético acotado (tope de 2,0 kWh para las GPU del tramo final).
- Inferencia on-device sin conexión: el modelo en Q8_0 ocupa 107,3 MB y, cargado en la app Android de referencia, consume 248 MB de memoria PSS en un Galaxy S24 FE, ejecutándose con llama.cpp sobre CPU en modo avión a 213-249,9 tokens/s de generación con 4 hilos.
- Generación de cuentos infantiles breves con fines educativos: con 512 tokens de contexto y un corpus exclusivamente de historias infantiles, produce relatos autocontenidos; el 92 % de las generaciones greedy y el 91 % de las muestreadas terminan por sí solas. Requiere revisión humana antes de mostrarlas a niños, dado que no hay filtro de seguridad.
- Banco de pruebas para técnicas de cuantización: el autor publica perplejidad, divergencia KL y coincidencia de token top frente a F16 para Q8_0 y Q4_K_M, lo que lo convierte en un sujeto de comparación reproducible y barato para evaluar pipelines de cuantización en llama.cpp.
- Evaluación de metodologías de detección de contaminación y análisis de errores: se documentan comprobaciones de solapamiento de n-gramas de 13 palabras y un análisis de errores con pruebas predefinidas (por ejemplo, 65,0 % de acierto en contextos de orden de palabras frente a un umbral del 70 %), útil para estudiar la fiabilidad de benchmarks en modelos pequeños.
- Prototipado de aplicaciones móviles de generación de texto local: la combinación de GGUF Q8_0, inferencia CPU y bajo consumo de memoria permite integrar generación de texto sin backend en apps Android con requisitos de hardware modestos.

## Benchmarks y rendimiento

Perplejidad medida historia a historia en FP32, con decisiones de entrenamiento tomadas solo sobre validación y una única evaluación final en test:

| Modelo / split | Perplejidad | Bits por byte |
|---|---|---|
| EdgeLM-100M (test) | 2,5505 | 0,3311 |
| EdgeLM-100M (validación) | 2,5500 | 0,3310 |
| Modelo piloto de 12.587.904 parámetros (test) | 3,7544 | 0,4679 |
| TinyStories-33M (test) | no comparable | 0,4750 |

Advertencias del autor: TinyStories-33M (68,5M parámetros tal como se carga) puede haber visto las historias de test en entrenamiento, por lo que la comparación no es limpia; el piloto se entrenó solo con 200M tokens, de modo que la diferencia refleja tanto tamaño como duración de entrenamiento.

Calidad de texto generado sobre 50 prompts:

| Metrica | Greedy | Muestreado | Historias reales de validación |
|---|---|---|---|
| Termina por sí solo | 92 % | 91 % | 100 % |
| Repite secuencias de 4 tokens | 2,6 % | 1,5 % | 0,8 % |

El muestreo usó temperatura 0,8, top-k 40 y top-p 0,95, con tres semillas por prompt.

Efecto de la cuantización (método de llama.cpp, que concatena historias; no comparable con la tabla anterior):

| Metrica | F16 | Q8_0 | Q4_K_M |
|---|---|---|---|
| Tamano (MB) | 201,7 | 107,3 | 61,8 |
| Perplejidad | 3,6773 | 3,6801 | 3,7157 |
| Cambio frente a F16 | referencia | +0,0028 | +0,0384 |
| Divergencia KL media frente a F16 | referencia | 0,000171 | 0,007969 |
| Mismo token top que F16 | referencia | 99,40 % | 96,09 % |
| Tokens hasta divergir de greedy F16 (media) | referencia | 101,8 | 24,4 |
| Mismo ganador en prueba de palabra que PyTorch FP32 | 100,00 % | 99,12 % | 97,10 % |

Rendimiento on-device en Samsung Galaxy S24 FE (SoC s5e9945, Android 17), Q8_0 con llama.cpp en CPU y modo avión, medianas de 5 ejecuciones en tokens/s:

| Hilos | Tokens de prompt | Prompt, frio | Generacion, frio | Prompt, caliente | Generacion, caliente |
|---|---|---|---|---|---|
| 2 | 12 | 1.411 | 239,8 | 1.381 | 232,6 |
| 2 | 128 | 818 | 191,4 | 780 | 185,7 |
| 4 | 12 | 1.838 | 249,9 | 1.678 | 230,3 |
| 4 | 128 | 1.236 | 213,0 | 916 | 142,6 |

Las ejecuciones en frío partieron de 33,5 °C de temperatura de batería y las calientes de 37,0 °C.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 202 MB en F16, 107 MB en Q8_0 y 62 MB en Q4_K_M, según los tamaños de fichero GGUF publicados; el consumo real de memoria de la app Android de referencia cargando el modelo es de 248 MB (PSS).
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA T4, lo que indica que cualquier GPU con al menos 16 GB (por ejemplo, T4, RTX 4080, RTX 4090, A100, H100) es sobrada para inferencia; no se publican mediciones específicas de inferencia en GPU.
- Cabe holgadamente en GPU de consumo y en dispositivos móviles: se ha medido en un Samsung Galaxy S24 FE con CPU y llama.cpp.
- Opciones de despliegue: llama.cpp (medido oficialmente, con ficheros GGUF F16, Q8_0 y Q4_K_M), transformers con safetensors y pipeline text-generation; los metadatos del Hub indican compatibilidad con text-generation-inference y endpoints. No hay ficheros de cuantización distintos de los GGUF indicados.
- Latencia y throughput: en móvil, 191,4-249,9 tokens/s en generación y 818-1.838 tokens/s en procesamiento de prompt con Q8_0 (detalle por hilos y estado térmico en la tabla de benchmarks). Thoroughput de entrenamiento: 42.377 tokens/s sobre 2× T4.

## Comparativa con modelos similares

| Modelo | Parametros (cargados) | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeLM-100M | 100,7M | 512 tokens | Perplejidad test 2,5505; 0,3311 bits/byte | Apache 2.0 | safetensors y GGUF en Hugging Face |
| TinyStories-33M | 68,5M (nominalmente 33M) | no disponible | 0,4750 bits/byte en el test del autor, con posible contaminación | no disponible en la informacion proporcionada | disponible en Hugging Face |
| Modelo piloto de edge (del propio autor) | 12,6M | no disponible | Perplejidad test 3,7544; 0,4679 bits/byte, con solo 200M tokens de entrenamiento | no disponible | no disponible |

No se han aportado en la informacion disponible datos de otros modelos comparables de la misma categoría (por ejemplo, otros SLM entrenados con TinyStories) distintos de los dos anteriores. La comparación de rendimiento con TinyStories-33M debe tratarse con cautela por la posible contaminación del test, y la del piloto por la diferencia en tokens de entrenamiento.

## Limitaciones y advertencias

- Datos sintéticos: todas las historias de entrenamiento fueron generadas por GPT-4, por lo que el modelo hereda su estilo, sus lagunas y sus sesgos.
- Coherencia débil: los personajes cambian, los eventos se contradicen y algunas historias se repiten o se cortan antes de tiempo.
- Debilidad en orden de palabras y negación: en una prueba fijada de antemano obtuvo el 65,0 % de acierto en contextos de orden de palabras, por debajo del umbral de aprobación del 70 %.
- Vocabulario estrecho: prompts fuera de historias infantiles sencillas producen resultados pobres; no sirve para chat, instrucciones, preguntas, datos factuales, textos largos ni idiomas distintos del inglés.
- Sin ajuste de seguridad: la model card indica que el modelo carece de filtro de seguridad (el texto disponible se corta en ese punto); el autor recomienda revisar la salida antes de mostrarla a niños.
- Contexto limitado a 512 tokens, insuficiente para documentos o conversaciones multi-turno.
- Licencia Apache 2.0 permisiva para uso comercial, pero los datos fuente (TinyStories) figuran en su data card con licencia CDLA-Sharing-1.0, lo que conviene verificar antes de usos comerciales del linaje de datos.
- Cuantización Q4_K_M: falló la comprobación de la prueba de palabra, que exigía al menos un 98 % de acierto (obtuvo 97,10 %); el autor recomienda Q8_0 salvo que el tamaño sea prioritario.
- Los resultados de ablación y las comparaciones de perplejidad cuantizada proceden de metodologías distintas (atención multi-cabeza y embedding desatado, y concatenación de historias en llama.cpp), por lo que no son directamente comparables con la evaluación principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivsunder0006/edgelm-100m
- Repositorio de código, informes y app Android: https://github.com/ShivSunder0006/SLM
- Data card: https://github.com/ShivSunder0006/SLM/blob/main/docs/data_card.md
- Informe de ablaciones: https://github.com/ShivSunder0006/SLM/blob/main/docs/ablation_report.md
- Analisis de errores: https://github.com/ShivSunder0006/SLM/blob/main/docs/error_analysis.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Articulo referenciado sobre TinyStories: arXiv:2305.07759

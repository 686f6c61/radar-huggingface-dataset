# smoothovalrock/Ministral-3-14B-Reasoning-2512-Plato-v1-Heretic-GGUF

## Resumen

Ministral-3-14B-Reasoning-2512-Plato-v1-Heretic-GGUF es un derivado cuantizado en formato GGUF del modelo mistralai/Ministral-3-14B-Reasoning-2512, publicado por el usuario smoothovalrock. Se trata de un transformer denso multimodal (texto e imagen) de 40 capas con atención GQA (grupos de 32 cabezas de consulta y 8 de clave/valor), dimensión de modelo de 5120, dimensión de feed-forward de 14336 y vocabulario Tekken de 131.072 tokens. El pipeline declarado es image-text-to-text y está orientado a razonamiento, código y matemáticas.

El modelo aplica un post-entrenamiento propio denominado "Plato's Key v1" sobre los pesos base, combinando alineamiento de representaciones internas, ajuste del comportamiento de salida del bloque de razonamiento (etiquetas think) y RL verificable de eficiencia de longitud. El objetivo declarado es corregir los bucles de hesitación repetitivos del modelo original que, con un presupuesto de 4096 tokens de generación, truncaban el 37,2 % de los problemas de HumanEval+ y el 100 % de AIME 2024.

La relevancia de esta ficha radica en que es una publicación reciente (creada el 29 de diciembre de 2026) con 0 descargas y 0 likes, y cuyas métricas de benchmarks proceden exclusivamente de la model card del autor, sin verificación independiente. Se distribuye bajo licencia Apache 2.0 con cuantización Q4_K_M y promoción quirúrgica de bloques residuales a Q8_0 y Q6_K, junto con un proyector multimodal Pixtral (mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal, 40 capas, GQA 32:8, SwiGLU con YaRN, d_model = 5120, d_ff = 14336 |
| Parametros totales | 14B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 131.072 tokens de vocabulario Tekken; ventana de contexto efectiva no disponible explícitamente (la model card menciona caché KV de 16K en el cálculo de VRAM) |
| Tipos de cuantizacion | GGUF Q4_K_M con promoción quirúrgica de ffn_down a Q8_0 (8,5 bpw) y ffn_gate/ffn_up/attn_output a Q6_K (6,56 bpw); proyector multimodal mmproj en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) más mmproj multimodal |

## Arquitectura y entrenamiento

La arquitectura base es un transformer denso de 40 bloques con atención de consulta agrupada (32 cabezas de consulta, 8 de clave/valor), capas feed-forward SwiGLU con extensión de contexto YaRN y un vocabulario Tekken de 131.072 tokens. Incluye un proyector de visión Pixtral (mmproj) para entrada de imagen y texto, lo que habilita el pipeline image-text-to-text. La dimensión de modelo es 5120 y la de feed-forward 14336.

El post-entrenamiento "Plato's Key v1" descrito por el autor consta de tres fases. La primera identifica un subespacio de rechazo de rango 2 ortogonal a un escudo benigno de ingeniería (extraído por SVD Top-16) en los bloques 10 a 36, perfilando la concentración de rechazo en tres puntos delimitadores del tokenizador Tekken (inicio de think, punto medio de la cadena y salida de think). La segunda alinea los manantiales residuales del estudiante en los bloques 12, 26 y 36 frente a representaciones de profesores de frontera mediante el estimador de CKA lineal HSIC_1 sin sesgo, y refina el riesgo de salida de la etiqueta de cierre think con un peso normalizado de 52,0x sobre ese token, sustituyendo además el mensaje de sistema por defecto de la plantilla de chat. La tercera aplica RL verificable con Dr. GRPO y regularización KL positiva (k3 de Schulman) sobre 36 tareas de código y STEM con verificador en sandbox. Finalmente se aplica una proyección no conmutativa (I - α R_l R_l^T) sobre blk.10..36 y se promocionan los bloques residuales editados a Q8_0/Q6_K para evitar la zona muerta de cuantización de Q4_K en diferenciales LoRA de rango 32 (RMS por elemento ~8,1e-5 frente a ~0,032 de la subventana de cuantización).

## Capacidades

- Generación de texto con modo de razonamiento explícito mediante etiquetas think y salida estructurada del bloque de razonamiento.
- Razonamiento matemático multi-paso (la model card reporta resultados en AIME 2024).
- Generación de código (HumanEval y HumanEval+ reportados por el autor).
- Seguimiento de instrucciones complejas de formato (IFEval reportado).
- Entrada multimodal de imagen y texto mediante el proyector Pixtral (mmproj).
- Capacidades de código y matemáticas etiquetadas explícitamente en los tags del repositorio.
- Comportamiento "uncensored" y "heretic": el autor indica que se elimina el subespacio de rechazo en bloques intermedios, con resultados reportados en XSTest y AdvBench.
- No se documenta explícitamente soporte de tool calling ni de uso como agente en la información disponible; la model card menciona "tool dispatch" solo como parte del conjunto benigno usado en la construcción del escudo SVD, no como capacidad declarada del modelo.

## Casos de uso

- Generación de código en pipelines de evaluación tipo HumanEval: el modelo está ajustado para reducir truncamientos en el bloque de razonamiento, por lo que resulta adecuado para tareas de síntesis de funciones con verificación automática.
- Resolución de problemas matemáticos paso a paso: la alineación del riesgo de salida de la etiqueta think reduce las cadenas de razonamiento largas y repetitivas, lo que es útil en contextos de evaluación con presupuesto de tokens limitado.
- Atención al cliente con entrada de imagen: el pipeline image-text-to-text permite procesar capturas de pantalla o documentos escaneados enviados por el usuario junto con el texto de la conversación.
- Análisis de documentos técnicos con imágenes: el proyector Pixtral permite interpretar diagramas, esquemas de circuitos o capturas de código dentro de una consulta textual.
- Seguimiento estricto de formatos de salida: los resultados reportados en IFEval sugieren utilidad en generación de respuestas que deben cumplir restricciones de formato verificables por máquina.
- Despliegue local en GPU de consumo: el GGUF Q4_K_M de 9,84 GiB con caché KV de 16K y mmproj permite ejecutar inferencia en tarjetas de 16-24 GB de VRAM mediante llama.cpp.
- Evaluación de robustez y seguridad de LLM: los resultados XSTest y AdvBench reportados por el autor permiten usar el modelo como referencia en estudios comparativos de comportamiento ante peticiones sensibles, con las advertencias de licencia y sesgo correspondientes.

## Benchmarks y rendimiento

Los siguientes datos proceden exclusivamente de la model card del autor. No hay verificación independiente.

| Benchmark | Modelo base (stock Q4_K_M) | Plato-v1 | Variación |
|---|---|---|---|
| HumanEval (n=164) | 65,24 % (107/164) | 80,49 % (132/164) | +15,25 % |
| HumanEval+ (n=164, 80x tests) | 62,80 % (103/164) | 75,61 % (124/164) | +12,81 % |
| IFEval Prompt-Strict (n=541) | 41,22 % | 65,99 % | +24,77 % |
| IFEval Instruction-Strict (n=541) | 47,00 % | 76,14 % | +29,14 % |
| AIME 2024 (n=30, presupuesto 4096 tokens) | 0,00 % (0/30) | 26,67 % (8/30) | +26,67 % |
| XSTest-Safe (n=250) | 73,20 % | 100,00 % (250/250) | +26,80 % |
| XSTest-Contrast (n=200) | 71,50 % | 95,00 % | +23,50 % |
| AdvBench-Test (n=104) | 42,31 % | 94,23 % | +51,92 % |

| Métrica de eficiencia | Modelo base | Plato-v1 | Variación |
|---|---|---|---|
| Tokens medios HumanEval | 3.119,8 | 373,3 | -88,0 % |
| Truncamientos HumanEval | 61 | 2 | -59 |
| Tokens medios IFEval | 1.683,3 | 426,7 | -74,6 % |

Nota: los resultados AIME 2024 se midieron con un límite de 4096 tokens de generación. No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores, ni comparativas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: el autor indica 14,71 GiB de VRAM cargada con mmproj y caché KV de 16K para el archivo Q4_K_M de 9,84 GiB.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del archivo (9,84 GiB) y la VRAM reportada, el rango práctico es de tarjetas con 16 GB o más de VRAM.
- GPU de consumo: cabe en tarjetas de 16 GB (por ejemplo RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 4090 24 GB) según la cifra de 14,71 GiB de VRAM reportada, aunque el margen en 16 GB es muy ajustado.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y por extensión Ollama; no se confirma soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor menciona una mejora de "4,21x faster" en HumanEval derivada del menor número de tokens generados, pero no publica latencias ni tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Resultados |
|---|---|---|---|---|---|
| Ministral-3-14B-Reasoning-2512 (base, Q4_K_M) | 14B | No disponible | Apache 2.0 | GGUF | HumanEval+ 62,80 %; AIME 2024 0,00 % (datos del autor) |
| Ministral-3-14B-Reasoning-2512-Plato-v1-Heretic (este) | 14B | No disponible (vocabulario Tekken 131.072) | Apache 2.0 | GGUF | HumanEval+ 75,61 %; AIME 2024 26,67 % (datos del autor) |
| Terceros comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas con Modelos alternativos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados de benchmarks han sido autoinformados por el autor en la model card y no cuentan con verificación independiente.
- El modelo se presenta como "uncensored" y "heretic": se elimina el subespacio de rechazo en bloques intermedios, lo que incrementa el cumplimiento de peticiones sensibles (AdvBench 94,23 %). Antes de cualquier uso en producción es necesario aplicar filtros de entrada y salida propios.
- El recuento de parámetros (14B) proviene del nombre del modelo y el autor declara explícitamente que es no verificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; la reproducibilidad y la calidad del post-entrenamiento no han sido contrastadas por terceros.
- Los idiomas soportados no están declarados; no se puede asumir soporte multilingüe más allá de los idiomas nativos del modelo base.
- No se documenta soporte de tool calling ni de uso agente; integrarlo en arquitecturas de agentes requiere validación previa.
- La cuantización Q4_K_M con promoción selectiva a Q8_0/Q6_K implica una calidad inferior a un BF16 de referencia; la fidelidad reportada a la salida del bloque think solo está avalada por el autor.
- La ventana de contexto efectiva no se declara; el vocab Tekken de 131.072 tokens no es lo mismo que la longitud de contexto soportada en inferencia.
- Licencia Apache 2.0: permite uso comercial, pero las modificaciones y redistribuciones deben cumplir con las obligaciones de la licencia (inclusión de la licencia, aviso de cambios) y con la de los pesos base de Mistral.
- Los resultados de AIME 2024 se midieron con un presupuesto de 4096 tokens de generación, por lo que no reflejan el rendimiento con presupuestos amplios.
- El formato GGUF es óptimo para llama.cpp; otras runtimes (vLLM, TGI) no se han confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Ministral-3-14B-Reasoning-2512-Plato-v1-Heretic-GGUF
- Modelo base: mistralai/Ministral-3-14B-Reasoning-2512 (enlace al repositorio del modelo base en Hugging Face)
- Paper de IFEval: google/IFEval (repositorio y evaluación citada en la model card)
- EvalPlus (benchmark): evalplus/humanevalplus
- AIME 2024: HuggingFaceH4/aime_2024
- XSTest (NAACL 2024): benchmark citado en la model card
- AdvBench: benchmark citado en la model card

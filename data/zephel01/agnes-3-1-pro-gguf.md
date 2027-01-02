# zephel01/Agnes-3.1-Pro-GGUF

## Resumen

Agnes-3.1-Pro-GGUF es una cuantización comunitaria en formato GGUF del modelo Agnes-3.1-Pro, desarrollado por Agnes-AI. Se trata de un modelo de mezcla de expertos (MoE) multimodal que procesa texto e imágenes y admite llamadas a herramientas, con aproximadamente 147.000 millones de parámetros totales y 8.300 millones activos por token, repartidos en 56 capas, más una tabla n-gram de 51.000 millones de parámetros. La arquitectura sigue el esquema de Qwen3.8-Flash-Next, con un bloque de cuatro capas aplicado tres veces.

Esta conversión, publicada por el usuario zephel01, parte del checkpoint oficial en BF16 y utiliza una matriz de importancia (imatrix) mayoritariamente en japonés. Está pensada para ejecutarse con 32 GB de VRAM en GPU y al menos 96 GB de RAM, repartiendo los expertos entre ambos. El objetivo es ofrecer una opción de máxima fidelidad respecto al original: según las mediciones del autor, su divergencia KL media frente a una conversión Q8_0 propia es de 0,043, frente a 0,090 de la alternativa de 67 GB de Me-Daniel.

Su relevancia actual radica en que permite ejecutar localmente un MoE multimodal de gran escala con 64K de contexto en hardware de consumo de gama alta (por ejemplo, una RTX 5090 junto a un Ryzen 9 9950X), manteniendo un rendimiento declarado de 89 a 156 tokens por segundo según la tarea y con decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (arquitectura `qwen4exp`, 56 capas, bloque de 4 capas repetido 3 veces) + tabla n-gram de 51B |
| Parametros totales | 197.682.708.160 (pesos del Hub); la model card indica ~147B de parámetros del modelo MoE más 51B de tabla n-gram |
| Parametros activos | 8,3B por token |
| Longitud de contexto | 64K (usado en las pruebas del autor); longitud máxima oficial no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (expertos gate/up Q4_K, down IQ4_NL; atención, expertos compartidos, hyper-connections, embeddings y salida Q8_0; tabla n-gram IQ4_NL; indexers y proyecciones de la tabla en BF16; normas y routers en F32); mmproj en BF16; también existe una conversión Q8_0 de referencia del autor |
| Idiomas soportados | Inglés, chino y japonés (el japonés no está destacado por el fabricante; prueba propia de 22/24 preguntas correctas) |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`, etiqueta `other`), con términos adicionales para grandes empresas y servicios de IA |
| Formato de pesos | GGUF (3 partes de 114,3 GB en total), mmproj GGUF BF16 (0,9 GB), imatrix GGUF (1,3 GB) |

## Arquitectura y entrenamiento

Agnes-3.1-Pro es un modelo de mezcla de expertos con estructura idéntica a Qwen3.8-Flash-Next: 56 capas organizadas como un bloque de cuatro capas aplicado tres veces (concretamente, las capas 20-31 comparten pesos entre bloques de cuatro, según la imatrix). Dispone de expertos compartidos, hyper-connections, indexers y una tabla n-gram de 51.000 millones de parámetros asociada al modelo; el checkpoint oficial no incluye capa MTP. El pipeline es `image-text-to-text`, con un codificador de imagen separado que la conversión distribuye como `mmproj` en BF16.

El proceso de cuantización de esta ficha, realizado por zephel01, consistió en convertir el safetensors oficial a GGUF BF16 y calcular una imatrix con 203 fragmentos de 2.048 tokens, mayoritariamente conversaciones en japonés, con texto adicional en inglés, chino, código y matemáticas. Las capas con pesos compartidos reciben la misma asignación de bytes. Los detalles de entrenamiento original (número de tokens, composición del dataset, RLHF o DPO, datos multimodales) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, chino y japonés.
- Comprensión de imágenes (entrada image-text-to-text; las imágenes se procesan en una GPU NVIDIA en el flujo de Abyss).
- Generación de código y tareas de ingeniería de software (DeepSWE 1.1: 79,6 según el fabricante).
- Razonamiento científico y preguntas de nivel avanzado (GPQA-Diamond: 94,4; HLE-Diamond: 40,7 según el fabricante).
- Tareas de oficina y documentos (OfficeQA Pro v2: 64,4).
- Llamadas a herramientas (tool calling) verificadas a través del servidor en las pruebas del autor.
- Razonamiento multietapa y modo de pensamiento con etiquetas think (desactivado en las pruebas de hechos y código).
- Recuperación de información en contextos largos: se encontró una palabra clave oculta en prompts de 5K, 36K y 56K tokens en 6 de 6 intentos.
- Decodificación especulativa compatible con el drafter DFlash 2 de Dyluhn (descarga separada, Apache-2.0).

## Casos de uso

- Asistencia de programación local: el modelo combina un rendimiento alto en DeepSWE 1.1 (79,6) con soporte de tool calling, por lo que puede integrarse en flujos de edición de código y revisión de ficheros en local con 64K de contexto.
- Atención al cliente en japonés o chino: su imatrix centrada en japonés y su capacidad conversacional multirruso permiten gestionar diálogos multi-turno con contexto largo en mercados de Asia Oriental.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, formularios escaneados o gráficas junto con texto en tareas de oficina (OfficeQA Pro v2: 64,4).
- Preguntas científicas y técnicas: con GPQA-Diamond en 94,4 según el fabricante, es adecuado para asistentes de investigación que requieran razonamiento experto con verificación posterior.
- Evaluación y comparación de cuantizaciones: el repositorio incluye imatrix, métricas KL y una alternativa de 67 GB, lo que lo convierte en un caso práctico para estudiar el impacto de la cuantización en MoE de gran escala.
- Despliegue en estación de trabajo con recursos mixtos: con 32 GB de VRAM y 96 GB de RAM se puede servir un MoE de ~147B activando solo 8,3B parámetros, útil para prototipos de agentes con llamadas a herramientas.
- Procesamiento de prompts largos con recuperación: la ventana de 64K y los resultados de recuperación en 56K tokens lo hacen apropiado para resúmenes y búsqueda sobre documentación extensa.

## Benchmarks y rendimiento

Datos publicados por el fabricante del modelo base (según la model card del autor de la conversión):

| Benchmark | Agnes 3.1 Pro | Agnes 3.1 Flash |
|---|---:|---:|
| DeepSWE 1.1 | 79,6 | 73,5 |
| OfficeQA Pro v2 | 64,4 | no disponible |
| GPQA-Diamond | 94,4 | no disponible |
| HLE-Diamond | 40,7 | 23,8 |
| Terminal-Bench 4.1 | 50,8 | 27,9 |
| AA-Omniscience (tasa de no alucinación) | 50,4 | 28,0 |

Calidad de la cuantización frente a la conversión Q8_0 del propio autor (tres textos de 1.199 tokens evaluados; KL más baja y top-1 más alto son mejores):

| Repositorio | Tamano | KL (ja / en / codigo) | KL media | Top-1 | Hechos | Codigo |
|---|---:|---|---:|---:|---:|---:|
| Este repositorio | 114,3 GB | 0,044 / 0,045 / 0,039 | 0,043 | 92,0% | 22 / 24 | 10 / 10 |
| Me-Daniel 67G | 96,7 GB | 0,106 / 0,085 / 0,078 | 0,090 | 87,8% | 23 / 24 | 10 / 10 |

Rendimiento medido con Abyss, RTX 5090, Ryzen 9 9950X, 192 GB DDR5-5200, contexto de 64K, decodificación greedy y hasta 512 tokens (tokens/s):

| Configuracion | Japones | Chat | Codigo | JSON | Reescritura de fichero | Prompt (5K / 36K) |
|---|---:|---:|---:|---:|---:|---:|
| Este repo, con drafts | 108-109 | 112 | 134 | 156 | 121 | 4.176 / 9.666 |
| Este repo, sin drafts | 93-98 | 89 | 90 | 100 | 122 | 4.278 / 9.718 |
| Este repo, con drafts y RAM limitada a 62 GB | 107 | 98 | 107 | 126 | 103 | 3.978 / 9.388 |
| 67G, con drafts | 127-131 | 144 | 183 | 206 | 155 | 5.107 / 10.308 |

## Requisitos de hardware

- VRAM estimada: 32 GB de GPU más al menos 96 GB de RAM, según el autor; los expertos se reparten entre GPU y memoria del sistema. En un PC de 96 GB se puede limitar la RAM dedicada a expertos a 62 GB con una ligera pérdida de velocidad.
- GPU recomendadas: NVIDIA con 32 GB de VRAM o más (RTX 5090 probada); no se ha probado en GPU AMD.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) siempre que se acompañe de 96 GB o más de RAM; no cabe íntegro en una GPU de consumo sin repartir expertos en RAM.
- Despliegue: servidor Abyss (autor de la conversión), con `--model agnes31-pro` a partir de la versión posterior a v1.3.335. El autor indica que no se ha probado con llama.cpp. Parámetros de muestreo recomendados: temperature 1,0, top_p 0,95, top_k 20.
- Latencia y throughput: 89-156 tokens/s según tarea (sin drafts) y 108-156 tokens/s con DFlash 2; el repositorio de 67 GB alcanza 127-206 tokens/s.
- Almacenamiento: 116,5 GB de repositorio; 28,8 GB corresponden a la tabla n-gram, que puede residir en un SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Pro-GGUF (este repo) | ~147B MoE + 51B n-gram, 8,3B activos | 64K (pruebas) | KL media 0,043; 92,0% top-1; hasta 156 tok/s | Qwen Community 1.0 | HF, ejecución con Abyss |
| Me-Daniel Agnes-3.1-Pro-GGUF 67G | Mismo modelo base | 64K (pruebas) | KL media 0,090; 87,8% top-1; hasta 206 tok/s | Qwen Community 1.0 | HF |
| Agnes 3.1 Flash | Menor (datos no disponibles) | no disponible | DeepSWE 1.1 73,5; HLE-Diamond 23,8; Terminal-Bench 27,9 | no disponible | Referenciado en la card del fabricante |
| Agnes-AI/Agnes-3.1-Pro (BF16 original) | ~147B MoE + 51B n-gram | no disponible | Referencia de calidad de las conversiones | Qwen Community 1.0 | HF |

Alternativas de la misma categoría (MoE multimodal de gran escala con cuantizaciones GGUF) no están disponibles en la información proporcionada más allá de las citadas.

## Limitaciones y advertencias

- Riesgo de alucinación: tasa de no alucinación de 50,4 en AA-Omniscience, superior a Flash (28,0) pero insuficiente para uso sin verificación; el autor recomienda comprobar hechos.
- Tareas de terminal de larga duración: Terminal-Bench 4.1 en 50,8, el peor resultado entre los seis modelos comparados por el fabricante.
- Japonés: no es un idioma destacado por el fabricante; la evaluación propia es una muestra pequeña (24 preguntas cortas, 22 correctas).
- Determinismo: al ejecutar expertos en la CPU, las respuestas pueden variar ligeramente entre ejecuciones.
- Compatibilidad: probado únicamente con Abyss, no con llama.cpp, y no se ha ejecutado en GPU AMD.
- Licencia: Qwen Community License 1.0 incluye términos adicionales para grandes empresas y para quienes ofrezcan el modelo como servicio o como asistente de trabajo de IA; es obligatorio leerla antes de cualquier uso comercial.
- Origen: es una conversión comunitaria de zephel01; no está hecha ni revisada por Agnes-AI, y el crédito del modelo corresponde a Agnes-AI.
- La calidad se ha medido frente a una conversión Q8_0 propia del autor, no frente al checkpoint BF16 original, por lo que las cifras de KL no son directamente extrapolables a la calidad del modelo oficial.
- Datos de entrenamiento del modelo base no disponibles, lo que limita la evaluación de sesgos conocidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zephel01/Agnes-3.1-Pro-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Conversión alternativa de 67G / 46G: https://huggingface.co/Me-Daniel/Agnes-3.1-Pro-GGUF
- Drafter DFlash 2 (Apache-2.0): https://huggingface.co/Dyluhn/Agnes-3.1-Pro-DFlash2
- Servidor Abyss: https://github.com/zephel01/Abyss
- Issues de Abyss: https://github.com/zephel01/Abyss/issues
- Licencia (Qwen Community License 1.0) y NOTICE: incluidos en el repositorio del modelo

# TernaryNet/T-DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

T-DeepSeek-V4.1-Flash-1214-GGUF es una version cuantizada en formato ternario del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por TernaryNet para su uso con llama.cpp mediante un fork propio de este runtime. La compresion reduce los pesos principales a 1,90 bits por peso: 131,3 GB de pesos nucleares, de los cuales el 89,5 % son ternarios, mas una tabla de consulta (lookup table) de 110,6 GB que puede residir en un SSD. El repositorio ocupa 251,4 GB en total y declara 748.644.156.528 parametros en los metadatos del Hub.

La relevancia del modelo radica en que consigue una precision practicamente identica a la del original (93,43 frente a 93,18 en la media de seis benchmarks de razonamiento, codigo y conocimiento; 93,22 frente a 93,01 con limite de salida de 64k) ocupando menos de la mitad de espacio en disco, y con mejor rendimiento en decodificacion de una sola peticion: 85 tokens/s en dos GPU RTX PRO 6000 frente a 66 tokens/s del original en cuatro GPU con vLLM.

Se distribuye bajo licencia MIT, con todos los ficheros en formato GGUF, y hereda del modelo base capacidades de razonamiento, generacion de codigo, tool calling y respuesta a preguntas sobre imagenes mediante el codificador visual original, que se distribuye en un fichero separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos enrutados almacenados en formato ternario y de nueve niveles, quantizado para llama.cpp |
| Parametros totales | 748.644.156.528 (748,6 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona hasta 131.072 tokens de salida por respuesta) |
| Tipos de cuantizacion | Ternaria (89,5 % de los pesos nucleares) y de nueve niveles empaquetada exacta; 1,90 bits por peso de media |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 251,4 GB (cinco ficheros) |
| Ficheros asociados | Codificador visual en fichero aparte; modelo draft `dspark-T-DeepSeek-V4.1-Flash-1214-BF16.gguf` de 8,5 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Runtime compatible | Fork TernaryNet de llama.cpp, release `t-ds4.1-v1-f2be5ff` (llama-server) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash-1214 original, un transformer MoE con expertos enrutados. TernaryNet no indica los detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset ni fases de RLHF o DPO); la informacion disponible se refiere exclusivamente al proceso de cuantizacion y compresion.

La innovacion tecnica principal es el esquema de compresion a 1,90 bits por peso: los expertos enrutados se almacenan como pesos ternarios y de nueve niveles en formatos empaquetados exactos, ejecutados por el fork de llama.cpp de TernaryNet. Ademas, la tabla de consulta de 110,6 GB se lee bajo demanda desde SSD unas pocas filas cada vez, lo que permite ejecutar el modelo con 40 GB de RAM del sistema sin perdida de rendimiento (83 tokens/s por peticion frente a los 336 tokens/s para 16 peticiones una vez caliente, igual que con la tabla completa en RAM). El modelo incluye ademas el modelo draft original, que habilita decodificacion especulativa con dos tokens draft por paso y una tasa de aceptacion del 55 %, multiplicando por 1,27 la velocidad de decodificacion con una sola peticion.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos con modo "thinking" activado por defecto (esfuerzo de razonamiento 75).
- Generacion de codigo de alto nivel, evaluada en LiveCodeBench v6 con un 91,29.
- Razonamiento matematico avanzado (AIME 2025: 99,17; HMMT febrero 2026: 95,64).
- Conocimiento cientifico y general (GPQA Diamond: 91,04; MMLU-Pro: 88,28).
- Seguimiento estricto de instrucciones a nivel de prompt (IFEval prompt-level strict: 95,19).
- Soporte de preguntas sobre imagenes mediante el codificador visual original, que se distribuye en un fichero separado (MMMU validation: 85,0 frente a 86,4 del original).
- Decodificacion especulativa integrada con el modelo draft original para acelerar inferencia en un solo hilo de peticion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente y conversaciones multi-turno: el modelo admite hasta 131.072 tokens de salida por respuesta y mantiene capacidades de seguimiento estricto de instrucciones, lo que lo hace adecuado para gestionar dialogos complejos sin perdida apreciable de calidad frente al modelo original.
- Asistente de programacion en produccion: con LiveCodeBench v6 en 91,29 y ejecucion via llama-server, puede integrarse en flujos de revision de codigo, generacion de tests o completado dentro de pipelines de CI/CD en entornos donde estos se ejecutan en GPU RTX PRO 6000 o similares.
- Analisis de documentos cientificos y tecnicos: la puntuacion en GPQA Diamond (91,04) y el razonamiento con think activado lo hacen util para responder preguntas expertas sobre articulos o manuales tecnicos.
- Resolucion de problemas matematicos y competiciones: los resultados de AIME 2025 (99,17) y HMMT (95,64) indican que puede emplearse en herramientas educativas o de apoyo a la investigacion matematica.
- Analisis de imagenes en ambitos tecnicos: mediante el codificador visual separado, puede responder preguntas sobre diagramas, graficos o capturas con una puntuacion MMMU de 85,0, adecuada para extraccion de informacion estructurada a partir de imagenes.
- Despliegue en entornos con recursos de GPU limitados: frente al modelo original, que necesita cuatro GPU RTX PRO 6000 con vLLM para un rendimiento aceptable, esta version funciona en dos GPU con mayores velocidades de peticion individual (85 frente a 66 tokens/s) y soporte para 32 peticiones concurrentes a 514 tokens/s, lo que reduce el coste de infraestructura.
- Ejecucion con GPU unica y memoria del sistema: el modo con expertos enrutados en RAM (6 GB de VRAM, 160 GB de RAM) permite desplegar el modelo en servidores con una sola GPU cuando la memoria de la placa es insuficiente.

## Benchmarks y rendimiento

Precision (hasta 131.072 tokens de salida; diferencias emparejadas por pregunta, error estandar entre parentesis):

| Benchmark | Muestras | T-DeepSeek | Original | Diferencia |
|---|---|---|---|---|
| AIME 2025 | 16 | 99,17 | 99,79 | -0,62 (0,46) |
| HMMT febrero 2026 | 16 | 95,64 | 93,37 | +2,27 (1,67) |
| GPQA Diamond | 4 | 91,04 | 91,79 | -0,76 (0,80) |
| LiveCodeBench v6 | 4 | 91,29 | 89,86 | +1,43 (0,97) |
| IFEval (prompt-level strict) | 1 | 95,19 | 95,38 | -0,18 (0,89) |
| MMLU-Pro (subconjunto de 1.203 preguntas) | 1 | 88,28 | 88,86 | -0,58 (0,59) |
| Media de los 6 | | 93,43 | 93,18 | +0,26 (0,40) |

Con limite de salida de 64k (toda respuesta de mas de 65.536 tokens cuenta como incorrecta) la media es 93,22 frente a 93,01 (-0,38 y error estandar 0,45 a limite de 32k, donde se invierte el orden).

Velocidad de decodificacion, tokens/s por peticion (total entre parentesis), con prompt de 512 tokens y 256 tokens generados:

| Peticiones simultaneas | 1 | 4 | 16 | 32 |
|---|---|---|---|---|
| T-DeepSeek, llama-server, 2 x RTX PRO 6000 | 85 | 56 (224) | 24 (379) | 16 (514) |
| Original, vLLM 0.35, 4 x RTX PRO 6000 | 66 | 61 (243) | 44 (710) | 37 (1.172) |

Procesamiento de prompt con `llama-batched-bench` (prompts de 512 tokens): 1.500 tokens/s con un prompt y 2.270 con 16 simultaneos. Con el modelo draft, la decodificacion de un solo hilo sube a una mediana de 108 tokens/s frente a 84 en 32 prompts reales.

## Requisitos de hardware

- Con dos GPU de gran tamano: 2 x 96 GB de VRAM (RTX PRO 6000), 40 GB de RAM del sistema y 242 GB de disco, idealmente NVMe local, para los cinco ficheros.
- Con una GPU y expertos enrutados en RAM: aproximadamente 6 GB de VRAM, 160 GB de RAM y el mismo espacio en disco; tambien es posible mantener los expertos en disco aunque el rendimiento cae drasticamente.
- La tabla de consulta se lee bajo demanda desde SSD, fila a fila.
- Con el modelo draft se anaden unos 8,5 GB de VRAM y la decodificacion de una peticion aumenta 1,27x (1,21x con 4 peticiones, sin mejora con 32).
- Despliegue mediante el fork TernaryNet de llama.cpp (release `t-ds4.1-v1-f2be5ff`) con llama-server; no se menciona compatibilidad con vLLM, TGI ni Ollama.
- Rendimiento: 85 tokens/s de decodificacion con una peticion en dos RTX PRO 6000, 514 tokens/s totales con 32 peticiones en las mismas dos GPU; 1.500 tokens/s de procesamiento de prompt. Los primeros prompts tras arranque en frio son mas lentos (unos 700 tokens/s de procesamiento de prompt).

## Comparativa con modelos similares

Comparativa frente al modelo original del cual deriva:

| Caracteristica | T-DeepSeek-V4.1-Flash-1214 (TernaryNet) | DeepSeek-V4.1-Flash-1214 (DeepSeek) |
|---|---|---|
| Pesos nucleares | 131,3 GB (1,90 bits/peso) | unos 307 GB |
| Tabla de consulta | 110,6 GB (SSD) | 202,8 GB |
| Precision media (6 benchmarks) | 93,43 | 93,18 |
| Decodificacion, 1 peticion | 85 tokens/s (2 GPU) | 66 tokens/s (4 GPU) |
| Decodificacion, 32 peticiones | 514 tokens/s (2 GPU) | 1.172 tokens/s (4 GPU) |
| MMMU validation | 85,0 | 86,4 |
| Runtime | llama-server (fork TernaryNet) | vLLM 0.35 |
| Licencia | MIT | MIT |
| Formato | GGUF cuantizado ternario | Pesos originales en BF16 |

No se dispone de datos sobre otros modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene un rendimiento por debajo del original en entorno concurrente: 514 tokens/s con 32 peticiones en dos GPU frente a 1.172 tokens/s del original en cuatro GPU; para cargas de alto throughput con batching masivo, el original con vLLM es claramente superior.
- El rendimiento en vision es ligeramente inferior al del original (85,0 frente a 86,4 en MMMU validation).
- Las respuestas son un 24 % mas largas que las del original, lo que penaliza en escenarios con limite estricto de tokens de salida: a 32k de salida la media se invierte (-0,38, error estandar 0,45).
- No se han publicado datos sobre sesgos conocidos ni sobre el riesgo de alucinacion en la informacion disponible.
- No se especifican los idiomas soportados; no hay informacion sobre el rendimiento en castellano ni en otros idiomas distintos del dominio de los benchmarks publicados.
- La ejecucion requerida depende de un fork no oficial de llama.cpp (TernaryNet); no hay compatibilidad confirmada con runtimes estandar como llama.cpp upstream, vLLM u Ollama.
- La licencia del modelo base es MIT, pero conviene verificar las condiciones de uso del modelo original de DeepSeek antes de desplegarlo en produccion, ya que la model card no detalla restricciones adicionales.
- Los primeros prompts tras un arranque en frio son mas lentos (unos 700 frente a 1.500 tokens/s de procesamiento de prompt) mientras se leen las filas necesarias desde SSD.
- El repo ocupa 251,4 GB y requiere un SSD NVMe local para un funcionamiento razonable; un disco de red o lento degradara gravemente el rendimiento.
- El estado de la pipeline en el Hub es "no disponible", lo que impide ejecutar el modelo directamente via Inference API.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TernaryNet/T-DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime: fork TernaryNet de llama.cpp, release `t-ds4.1-v1-f2be5ff` (enlace no disponible en la informacion proporcionada)
- Modelo draft: `dspark-T-DeepSeek-V4.1-Flash-1214-BF16.gguf` (enlace no disponible en la informacion proporcionada)

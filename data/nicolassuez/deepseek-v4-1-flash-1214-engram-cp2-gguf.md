# Nicolassuez/DeepSeek-V4.1-Flash-1214-Engram-CP2-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Engram-CP2-GGUF es una cuantizacion a 2 bits de las dos tablas de memoria n-grama (Engram) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Nicolassuez. No es un modelo completo: contiene unicamente los tensores `blk.1.engram_embd.weight` y `blk.14.engram_embd.weight` en formato GGUF, reduciendo su peso de 202,7 GB a 50,7 GB, de modo que debe combinarse con un GGUF del modelo base para funcionar.

La relevancia de esta publicacion es practica: las tablas Engram concentran una fraccion muy grande del peso del modelo base y limitan su despliegue en equipos con poca memoria. Este repositorio reempaqueta los codigos de cuantizacion CP2bit de Confidentialai en un contenedor GGUF optimizado para lectura secuencial desde disco (una fila por lectura de 66 bytes), manteniendo los mismos codigos bit a bit.

Los pesos completos del modelo base declaran 98.305.579.008 parametros en los metadatos del Hub, y el repositorio ocupa 50,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base DeepSeek-V4.1-Flash-1214) con tablas de memoria n-grama Engram en las capas 1 y 14 |
| Parametros totales | 98.305.579.008 (metadatos del Hub, pesos completos del modelo base; este repo contiene solo las tablas Engram cuantizadas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits por valor (codigos CP2bit, tensor type 1202 propietario de GGUF v3) |
| Idiomas soportados | no disponible (las pruebas de calidad mencionan ingles y frances) |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (tensor type 1202, no estandar de ggml) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de nuevo, sino una cuantizacion post-entrenamiento de las tablas Engram del modelo base. Cada tabla tiene 256 valores por fila: `blk.1.engram_embd.weight` con 384.006.168 filas (25,3 GB) y `blk.14.engram_embd.weight` con 384.016.682 filas (25,3 GB). Cada fila se almacena como 33 palabras de 16 bits en little-endian: una escala BF16 seguida de 512 bits de codigos. La decodificacion usa un codebook de 512 pares (`cp2_tlut.safetensors` del repositorio fuente) y una mezcla de estado de 16 bits que produce dos valores por par, con signo aplicado segun un bit del estado mezclado.

Los codigos son identicos, bit a bit, a los de Confidentialai/DeepSeek-V4.1-Flash-1214-Engram-CP2bit (revision `bf77bbca`); solo cambia el contenedor. El autor atribuye toda la labor de cuantizacion al repositorio fuente. La motivacion del reempaquetado es el acceso secuencial: al colocar escala y codigos contiguos en cada fila, un motor que mantiene la tabla en disco obtiene una fila completa en una sola lectura de 66 bytes.

## Capacidades

- Generacion de texto y respuesta a preguntas de dominio cerrado, segun las pruebas reportadas en la model card (preguntas de libros cerrados en ingles y frances).
- Modelado de lenguaje y evaluacion de perplejidad sobre codigo, documentos, prosa en ingles, otros idiomas y transcripciones de agentes.
- Memoria n-grama de gran capacidad integrada en el modelo base mediante las tablas Engram de las capas 1 y 14.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue del modelo base en equipos con memoria limitada: sustituir las tablas Engram originales (202,7 GB) por estas versiones de 2 bits reduce el requisito de almacenamiento a 50,7 GB, permitiendo ejecutar el modelo junto a un GGUF de 1,5 bits en maquinas donde las tablas sin cuantizar no caben.
- Inferencia con tablas respaldadas en disco: el diseno de fila contigua (escritura de 66 bytes) favorece motores que leen las tablas bajo demanda desde SSD, reduciendo la RAM necesaria para mantenerlas residentes y manteniendo la latencia de acceso acotada.
- Evaluacion de la perdida de calidad de la cuantizacion: el repositorio permite reproducir las mediciones del autor (preguntas de dominio cerrado y perplejidad) comparando las filas originales de DeepSeek con las filas de 2 bits sobre el mismo texto.
- Investigacion sobre memorizacion y cuantizacion extrema: el autor observa que el error relativo cuadratico medio de una fila es 0,071 y que el deterioro se concentra en texto memorizado, no tanto en respuestas; sirve como banco de pruebas para estudiar los efectos de cuantizar tablas de memoria.
- Experimentos con modelos de lengua en frances e ingles: las pruebas reportadas cubren ambos idiomas (250 preguntas de dominio cerrado en cada uno y paginas de Wikipedia en ingles y frances), lo que permite usar el repositorio para validar el comportamiento en esos idiomas.
- Desarrollo de herramientas de conversion/decodificacion GGUF: la model card incluye una funcion de decodificacion en Python completa que puede servir para implementar cargadores en motores de inferencia personalizados.

## Benchmarks y rendimiento

Evaluado con el GGUF de 1,5 bits del modelo (ISTA-DASLab, IQ1_S), comparando el mismo texto leido con las filas originales de DeepSeek y con las filas de 2 bits:

| Prueba | Filas de DeepSeek | Filas de 2 bits |
|---|---|---|
| Preguntas de dominio cerrado correctas, ingles (250) | 87 | 87 |
| Preguntas de dominio cerrado correctas, frances (las mismas 250) | 67 | 67 |
| Perplejidad: codigo, documentos, prosa inglesa, otros idiomas, transcripcion de agente (5 x 800 tokens) | 3,90 | 3,87 |
| Perplejidad: 6 paginas de Wikipedia en ingles (450 tokens cada una) | 2,20 | 2,36 |
| Perplejidad: 6 paginas de Wikipedia en frances (450 tokens cada una) | 4,13 | 4,27 |

Metrica adicional: error relativo cuadratico medio de una fila de 0,071. En el conjunto de 500 preguntas de dominio cerrado, 10 preguntas pasaron a ser incorrectas y otras 10 pasaron a ser correctas. Una pregunta cuenta como correcta cuando todos los tokens de la respuesta de referencia son la primera eleccion del modelo. No hay datos de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 50,7 GB para los dos archivos GGUF de las tablas Engram, mas el tamano del GGUF del modelo base que se use en paralelo (el autor menciona un GGUF de 1,5 bits como referencia).
- VRAM/RAM: no disponible de forma directa; el diseno permite mantener las tablas en disco y leer filas de 66 bytes, aunque no se especifican cifras de memoria residente.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Motores de despliegue: los archivos usan el tensor type 1202, un numero privado que no pertenece a los tipos de ggml, por lo que llama.cpp no los lee; se requiere un cargador que implemente la decodificacion descrita en la model card. Compatibilidad con vLLM, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nicolassuez/DeepSeek-V4.1-Flash-1214-Engram-CP2-GGUF (este) | Tablas Engram 2 bits en GGUF (requiere GGUF del modelo base) | 50,7 GB | no disponible | 87/250 y 67/250 en dominio cerrado; perplejidad 2,36/4,27 en Wikipedia ingles/frances | MIT | Hugging Face |
| Confidentialai/DeepSeek-V4.1-Flash-1214-Engram-CP2bit | Cuantizacion CP2bit original de las mismas tablas | no disponible | no disponible | Codigos identicos bit a bit a este repo | MIT (segun el autor) | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base sin cuantizar | ~98.305 millones de parametros; 202,7 GB las tablas Engram | no disponible | Referencia de calidad (87/250, 67/250, perplejidad 2,20/4,13) | MIT | Hugging Face |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (IQ1_S) | GGUF de 1,5 bits del modelo base | no disponible | no disponible | Usado como motor de evaluacion de las filas Engram | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: solo contiene dos tensores (tablas Engram de las capas 1 y 14). Sin un GGUF del modelo base no genera texto.
- Incompatible con llama.cpp y cualquier runtime que solo reconozca los tipos estandar de ggml, porque el tensor type 1202 es privado y requiere un decodificador propio.
- Perdida de calidad medible: la perplejidad empeora en Wikipedia ingles (2,20 a 2,36) y frances (4,13 a 4,27), y el error cuadratico relativo medio por fila es 0,071. El autor senala que el deterioro aparece en texto memorizado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible; el modelo base y la cuantizacion de 2 bits pueden ampliar este riesgo en contenido memorizado.
- Sesgos conocidos: no se han documentado en la informacion proporcionada.
- Idiomas: los unicos datos disponibles corresponden a ingles y frances; el soporte multilingue real no esta verificado.
- Licencia MIT, pero los pesos derivan del modelo base de DeepSeek; conviene revisar las condiciones del modelo base antes de un uso comercial en produccion.
- Contexto, parametros activos y arquitectura detallada del modelo base no estan documentados en este repositorio; deben consultarse en la model card de deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de soporte activo.
- Las cifras de calidad proceden del autor y se evaluan junto con un GGUF de 1,5 bits de terceros; no hay replicacion independiente publicada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Nicolassuez/DeepSeek-V4.1-Flash-1214-Engram-CP2-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion CP2bit original: https://huggingface.co/Confidentialai/DeepSeek-V4.1-Flash-1214-Engram-CP2bit (revision `bf77bbca`)
- GGUF de 1,5 bits (IQ1_S) usado en las evaluaciones: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

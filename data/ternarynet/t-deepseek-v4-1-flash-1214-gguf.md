# TernaryNet/T-DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

T-DeepSeek-V4.1-Flash-1214-GGUF es una version cuantizada en formato ternario del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por TernaryNet para su uso con llama.cpp. El modelo comprime los pesos del original a 1,90 bits por peso, almacenando el 89,5 % de los pesos nucleares en formato ternario y el resto en pesos de nueve niveles, lo que reduce el nucleo de pesos de unos 307 GB a 131,3 GB. La tabla de lookup de 110,6 GB puede mantenerse en SSD y leerse bajo demanda.

El modelo conserva un rendimiento practicamente identico al original: una media de 93,43 frente a 93,18 en seis benchmarks de razonamiento, codigo y conocimiento, y 93,22 frente a 93,01 con un limite de salida de 64k tokens. La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 748.644.156.528 parametros en dos GPU NVIDIA RTX PRO 6000 (96 GB) con una velocidad de decodificacion de 85 tokens/s por peticion, frente a los 66 tokens/s del original en cuatro GPU con vLLM. Ademas, incluye el codificador de vision del original en un fichero separado y un modelo draft que acelera la decodificacion en aproximadamente 1,27 veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con pesos ternarios y de nueve niveles en formatos empaquetados exactos |
| Parametros totales | 748.644.156.528 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan salidas de hasta 131.072 tokens por respuesta) |
| Tipos de cuantizacion | Ternaria (1,90 bits por peso) y pesos de nueve niveles; GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del DeepSeek-V4.1-Flash-1214 original, que emplea una arquitectura MoE. Los expertos enrutados se almacenan como pesos ternarios y de nueve niveles en formatos empaquetados exactos, ejecutados mediante el fork de llama.cpp de TernaryNet (release `t-ds4.1-v1-f2be5ff`). El nucleo de pesos ocupa 131,3 GB con 1,90 bits por peso, y la tabla de lookup de 110,6 GB puede residir en SSD y leerse bajo demanda unas pocas filas a la vez.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). El modelo incluye el codificador de vision del original en un fichero separado y un modelo draft (`dspark-T-DeepSeek-V4.1-Flash-1214-BF16.gguf`, 8,5 GB) que permite decodificacion especulativa con dos tokens draft por paso y una tasa de aceptacion del 55 %, logrando una aceleracion de aproximadamente 1,27 veces en decodificacion de una sola peticion.

## Capacidades

- Generacion de texto y razonamiento de nivel avanzado, con etiquetas think y esfuerzo de razonamiento configurable (valor por defecto 75 en la plantilla de chat).
- Razonamiento matematico: puntuaciones de 99,17 en AIME 2025 y 95,64 en HMMT February 2026.
- Generacion de codigo: 91,29 en LiveCodeBench v6.
- Conocimiento general y cientifico: 91,04 en GPQA Diamond y 88,28 en MMLU-Pro.
- Seguimiento de instrucciones: 95,19 en IFEval (prompt-level strict).
- Capacidades de vision: responde preguntas sobre imagenes con un 85,0 en MMMU (validacion), usando el codificador de vision del original en un fichero separado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento con thinking activado por defecto y salidas de hasta 131.072 tokens.

## Casos de uso

- Razonamiento matematico y competiciones: el modelo obtiene 99,17 en AIME 2025 y 95,64 en HMMT, por lo que es adecuado para resolver problemas matematicos complejos con cadenas de razonamiento largas de hasta 131.072 tokens de salida.
- Generacion de codigo en produccion: con 91,29 en LiveCodeBench v6, puede integrarse en pipelines de revision y generacion de codigo donde se requiera alta precision en problemas de programacion competitiva.
- Investigacion cientifica asistida: su puntuacion de 91,04 en GPQA Diamond lo hace util para responder preguntas de nivel doctoral en fisica, quimica y biologia.
- Analisis de imagenes y documentos tecnicos: el codificador de vision incluido permite responder preguntas sobre diagramas, graficos o capturas con un rendimiento de 85,0 en MMMU.
- Despliegue en infraestructura limitada: al ocupar 131,3 GB de nucleo de pesos y poder mantener la tabla de lookup en SSD, permite servir un modelo de 748.644 millones de parametros en dos GPU RTX PRO 6000 en lugar de requerir cuatro GPU como el original con vLLM.
- Servicio de inferencia de baja concurrencia: con 85 tokens/s por peticion en dos GPU, es adecuado para entornos de desarrollo, evaluacion o prototipado donde la latencia por peticion importa mas que el throughput agregado.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de la cuantizacion ternaria en modelos MoE de gran escala, dado que la media de seis benchmarks difiere del original en menos de 0,3 puntos.

## Benchmarks y rendimiento

Resultados de precision (hasta 131.072 tokens de salida por respuesta, diferencias emparejadas por pregunta con errores estandar agrupados por pregunta):

| Benchmark | Muestras | T-DeepSeek | Original | Diferencia |
|---|---|---|---|---|
| AIME 2025 | 16 | 99,17 | 99,79 | -0,62 (0,46) |
| HMMT February 2026 | 16 | 95,64 | 93,37 | +2,27 (1,67) |
| GPQA Diamond | 4 | 91,04 | 91,79 | -0,76 (0,80) |
| LiveCodeBench v6 | 4 | 91,29 | 89,86 | +1,43 (0,97) |
| IFEval (prompt-level strict) | 1 | 95,19 | 95,38 | -0,18 (0,89) |
| MMLU-Pro (subconjunto fijo de 1.203 preguntas) | 1 | 88,28 | 88,86 | -0,58 (0,59) |
| Media de los 6 | | 93,43 | 93,18 | +0,26 (0,40) |

Con limite de salida de 64k tokens:

| Benchmark | T-DeepSeek | Original | Diferencia |
|---|---|---|---|
| AIME 2025 | 99,17 | 99,79 | -0,62 (0,46) |
| HMMT February 2026 | 95,64 | 93,37 | +2,27 (1,67) |
| GPQA Diamond | 91,04 | 91,79 | -0,76 (0,80) |
| LiveCodeBench v6 | 90,00 | 88,86 | +1,14 (0,95) |
| IFEval (prompt-level strict) | 95,19 | 95,38 | -0,18 (0,89) |
| MMLU-Pro (subconjunto de 1.203 preguntas) | 88,28 | 88,86 | -0,58 (0,59) |
| Media de los 6 | 93,22 | 93,01 | +0,21 (0,40) |

Rendimiento de vision: MMMU (validacion) 85,0 para T-DeepSeek frente a 86,4 del original.

Velocidad de decodificacion (tokens/s por peticion, total entre parentesis; prompt de 512 tokens y 256 tokens generados):

| Peticiones simultaneas | 1 | 4 | 16 | 32 |
|---|---|---|---|---|
| T-DeepSeek, llama-server, 2 x RTX PRO 6000 | 85 | 56 (224) | 24 (379) | 16 (514) |
| Original, vLLM 0.35, 4 x RTX PRO 6000 | 66 | 61 (243) | 44 (710) | 37 (1.172) |

Procesamiento de prompt con `llama-batched-bench` y prompts de 512 tokens: 1.500 tokens/s para un prompt y 2.270 tokens/s para 16 simultaneos. Con el modelo draft, la decodificacion de una peticion mejora a una mediana de 108 frente a 84 tokens/s sobre 32 prompts reales (1,27x), con un coste adicional de 8,5 GB de VRAM.

## Requisitos de hardware

- VRAM estimada: 131,3 GB de nucleo de pesos mas contexto en dos GPU de 96 GB (configuracion de dos GPU grandes con tabla de lookup en SSD); aproximadamente 6 GB de VRAM en configuracion de una GPU con expertos enrutados en RAM del sistema.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB) en configuracion de dos tarjetas para el nucleo de pesos; configuracion alternativa con una GPU y 160 GB de RAM del sistema para los expertos enrutados.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada (el nucleo de pesos de 131,3 GB excede la VRAM de las GPU de consumo habituales).
- RAM del sistema: 40 GB suficientes en la configuracion de dos GPU con tabla de lookup en SSD; 160 GB en la configuracion de una GPU con expertos en RAM.
- Almacenamiento: 242 GB para los cinco ficheros, idealmente en unidad NVMe local.
- Opciones de despliegue: llama-server del fork TernaryNet/llama.cpp (release `t-ds4.1-v1-f2be5ff`); no se mencionan otras opciones de despliegue.
- Latencia y throughput: decodificacion de 85 tokens/s con una peticion en dos GPU; 514 tokens/s totales con 32 peticiones simultaneas en dos GPU; procesamiento de prompt de 1.500 tokens/s (un prompt) y 2.270 tokens/s (16 prompts). En arranque en frio, el procesamiento de prompt baja a unos 700 tokens/s mientras se leen las filas necesarias de la tabla de lookup.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-DeepSeek-V4.1-Flash-1214-GGUF | 748.644.156.528 | no disponible | 93,43 | MIT | GGUF en Hugging Face, llama.cpp |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | 93,18 | no disponible | Pesos publicados por DeepSeek, vLLM 0.35 |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es frente al modelo original del que deriva. No se dispone de datos de otros modelos de la misma categoria para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; se trata de un modelo de razonamiento de gran escala con salidas largas, por lo que conviene validar respuestas factuales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada; los idiomas soportados no estan disponibles. Las respuestas del modelo cuantizado son mas largas que las del original (1,24 veces mas tokens en los seis benchmarks), lo que puede afectar a escenarios con limite de salida estricto: a 32k tokens de limite, la diferencia media se invierte (-0,38, error estandar 0,45).
- Restricciones de licencia: licencia MIT, que permite uso comercial sin restricciones adicionales conocidas.
- Caveats para produccion: con alta concurrencia (32 peticiones simultaneas), el original con vLLM alcanza 1.172 tokens/s frente a 514 tokens/s de esta version en la mitad de GPU, por lo que para cargas de alta concurrencia el original sigue siendo preferible. El rendimiento depende del fork especifico de llama.cpp (release `t-ds4.1-v1-f2be5ff`). En arranque en frio, el procesamiento de prompt se degrada a unos 700 tokens/s. La configuracion con expertos en RAM del sistema depende del numero de nucleos de CPU. El modelo draft anade 8,5 GB de VRAM y solo aporta aceleracion con una peticion simultanea (1,21x a 4 peticiones y sin mejora a 32).
- La cuantizacion ternaria introduce una perdida de precision pequena pero medible: -0,76 en GPQA Diamond y -1,4 en MMMU (85,0 frente a 86,4).

## Enlaces

- Hugging Face: https://huggingface.co/TernaryNet/T-DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork de llama.cpp: TernaryNet/llama.cpp (release `t-ds4.1-v1-f2be5ff`, referenciado en la model card; no se proporciona URL directa)

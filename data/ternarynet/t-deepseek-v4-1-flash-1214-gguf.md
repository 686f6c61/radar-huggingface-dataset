# TernaryNet/T-DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

T-DeepSeek-V4.1-Flash-1214-GGUF es una cuantizacion ternaria del modelo DeepSeek-V4.1-Flash-1214 (DeepSeek) realizada por TernaryNet, empaquetada en formato GGUF para su uso con llama.cpp. El modelo comprime los pesos del original a 1,90 bits por peso: 131,3 GB de pesos nucleares, de los cuales el 89,5 % son ternarios, mas una tabla de consulta (lookup table) de 110,6 GB que puede residir en un SSD y leerse bajo demanda.

La propuesta es relevante porque permite ejecutar un modelo MoE de 748.644.156.528 parametros totales en dos GPU de 96 GB (RTX PRO 6000) manteniendo una precision practicamente identica al original: 93,43 de media en seis benchmarks frente a 93,18 del modelo sin cuantizar, con una decodificacion de 85 tokens/s por peticion frente a 66 del original en cuatro GPU con vLLM. Requiere el fork de llama.cpp de TernaryNet, que implementa kernels especificos para los formatos empaquetados ternarios y de nueve niveles de los expertos enrutados.

La licencia es MIT, lo que facilita el uso comercial, y el repositorio ocupa 241,9 GB repartidos en cinco ficheros. El modelo esta etiquetado como conversacional y compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer; expertos enrutados almacenados en formato ternario y de nueve niveles empaquetado |
| Parametros totales | 748.644.156.528 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa hasta 131.072 tokens de salida por respuesta) |
| Tipos de cuantizacion | Ternaria (89,5 % de los pesos nucleares) y de nueve niveles, a 1,90 bits por peso; GGUF |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (cinco ficheros, 241,9 GB en total) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un MoE de DeepSeek con 748.644.156.528 parametros totales. TernaryNet no reentrena el modelo: aplica un esquema de cuantizacion post-entrenamiento que convierte el 89,5 % de los pesos nucleares a ternario y el resto a pesos de nueve niveles, empaquetados en formatos exactos. Los pesos nucleares ocupan 131,3 GB (1,90 bits por peso) frente a los aproximadamente 307 GB del original; la tabla de consulta, de 110,6 GB frente a 202,8 GB del original, se lee del SSD unas pocas filas cada vez.

La innovacion tecnica principal es el soporte en llama.cpp mediante el fork de TernaryNet (releases `t-ds4.1-v1-f2be5ff` y `t-ds4.1-v1.1-e527761`), que incluye kernels de CPU nuevos para los expertos enrutados (con flag `--no-host` para usar el layout repackado) y una variante compilada solo para AVX2. No se dispone de informacion sobre datos de entrenamiento, tokens vistos ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de largo alcance: la evaluacion permite hasta 131.072 tokens de salida por respuesta con modo de pensamiento activado.
- Razonamiento matematico competitivo: AIME 2025 (99,17) y HMMT febrero 2026 (95,64).
- Conocimiento cientifico y general: GPQA Diamond (91,04) y MMLU-Pro sobre un subconjunto fijo de 1.203 preguntas (88,28).
- Generacion de codigo: LiveCodeBench v6 (91,29).
- Seguimiento de instrucciones estricto: IFEval a nivel de prompt (95,19).
- Modo conversacional con plantilla de chat y esfuerzo de razonamiento por defecto de 75, temperatura 1,0 y top-p 1,0 segun la recomendacion de DeepSeek.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico de alta dificultad en entornos de investigacion: con 99,17 en AIME 2025 y 95,64 en HMMT, el modelo es adecuado para generar y verificar soluciones de problemas competitivos, con hasta 131.072 tokens de salida para cadenas de razonamiento largas.
- Generacion de codigo en produccion: su 91,29 en LiveCodeBench v6 y el soporte de llama-server permiten integrarlo en pipelines de generacion y revision de codigo; el binario `llama-server` expone una API compatible con endpoints.
- Asistente conversacional autoalojado: la licencia MIT y la ejecucion en dos GPU de 96 GB permiten desplegar un asistente de proposito general sin dependencia de APIs externas, con 85 tokens/s en peticiones individuales.
- Evaluacion cientifica asistida: con 91,04 en GPQA Diamond, es util para responder preguntas de nivel doctoral en fisica, quimica y biologia dentro de un flujo humano-en-el-bucle.
- Servicio de inferencia por lotes en un solo servidor: con 514 tokens/s agregados a 32 peticiones simultaneas en dos GPU, es viable para procesar cargas de trabajo de evaluacion o generacion masiva en un nodo unico.
- Despliegue con presupuesto de VRAM reducido: la configuracion de una GPU con los expertos enrutados en RAM del sistema (unos 6 GB de VRAM y 160 GB de RAM) permite servir el modelo en una unica RTX PRO 6000 con un EPYC 9B45, a 34 tokens/s con 32 nucleos usando los kernels v1.1.
- Prototipado en estaciones de trabajo con almacenamiento NVMe: la tabla de consulta leida desde SSD mantiene el rendimiento en caliente (83 tokens/s con 40 GB de RAM), lo que facilita pruebas locales sin cargar los 242 GB en memoria.

## Benchmarks y rendimiento

Precision (diferencias emparejadas por pregunta, errores estandar agrupados por pregunta entre parentesis):

| Benchmark | Muestras | T-DeepSeek | Original | Diferencia |
|---|---|---|---|---|
| AIME 2025 | 16 | 99,17 | 99,79 | -0,62 (0,46) |
| HMMT febrero 2026 | 16 | 95,64 | 93,37 | +2,27 (1,67) |
| GPQA Diamond | 4 | 91,04 | 91,79 | -0,76 (0,80) |
| LiveCodeBench v6 | 4 | 91,29 | 89,86 | +1,43 (0,97) |
| IFEval (prompt-level strict) | 1 | 95,19 | 95,38 | -0,18 (0,89) |
| MMLU-Pro (subconjunto fijo de 1.203 preguntas) | 1 | 88,28 | 88,86 | -0,58 (0,59) |
| Media de los 6 | | 93,43 | 93,18 | +0,26 (0,40) |

Con limite de salida de 64k tokens (toda respuesta de mas de 65.536 tokens cuenta como incorrecta), la media es 93,22 frente a 93,01 (+0,21, error estandar 0,40). Con limite de 32k el orden se invierte (-0,38, error estandar 0,45). Las respuestas de este fichero son 1,24 veces mas largas que las del original en los seis benchmarks.

Velocidad de decodificacion (tokens/s por peticion, total entre parentesis; prompt de 512 tokens, 256 generados):

| Peticiones simultaneas | 1 | 4 | 16 | 32 |
|---|---|---|---|---|
| T-DeepSeek, llama-server, 2 x RTX PRO 6000 | 85 | 56 (224) | 24 (379) | 16 (514) |
| Original, vLLM 0.35, 4 x RTX PRO 6000 | 66 | 61 (243) | 44 (710) | 37 (1.172) |

Procesamiento de prompt con `llama-batched-bench` (prompts de 512 tokens): 1.500 tokens/s para un prompt y 2.270 para 16 simultaneos.

## Requisitos de hardware

- VRAM para inferencia: 131,3 GB de pesos nucleares mas contexto, en 2 x 96 GB (dos RTX PRO 6000). La tabla de consulta (110,6 GB) puede leerse desde SSD.
- Configuracion minima con una GPU: unos 6 GB de VRAM con los expertos enrutados en RAM del sistema (160 GB de RAM suficiente); los expertos tambien pueden residir en disco, mucho mas lento.
- RAM del sistema: 40 GB bastaron para la configuracion de dos GPU con la tabla en SSD (83 tokens/s en una peticion y 336 en 16 en caliente; el arranque en frio baja el procesamiento de prompt a unos 700 tokens/s).
- Disco: 242 GB para los cinco ficheros, idealmente en un NVMe local.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB). No se indica compatibilidad con otras GPU; el modelo no cabe en GPU de consumo.
- Despliegue: llama-server del fork TernaryNet/llama.cpp (release `t-ds4.1-v1-f2be5ff` y v1.1 `t-ds4.1-v1.1-e527761`), con flag `--no-host` para el layout repackado de expertos en CPU. El original se ejecuta en vLLM 0.35.
- Rendimiento en CPU para expertos (una RTX PRO 6000 y EPYC 9B45): v1.1 con 8, 16 y 32 nucleos da 18,0, 26,9 y 34,0 tokens/s; la compilacion solo AVX2 da 18,0 y 26,1 tokens/s con 8 y 16 nucleos. La v1 daba 4,7, 8,6 y 14,2 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (media 6 benchmarks) | Licencia | Formato |
|---|---|---|---|---|---|
| T-DeepSeek-V4.1-Flash-1214 (este) | 748.644.156.528 totales | no disponible (salida hasta 131.072) | 93,43 | MIT | GGUF ternario, 131,3 GB nucleares |
| DeepSeek-V4.1-Flash-1214 (original) | 748.644.156.528 totales | no disponible (salida hasta 131.072) | 93,18 | no disponible | pesos originales, ~307 GB nucleares |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion ternaria exige el fork de llama.cpp de TernaryNet; no funciona con llama.cpp estandar ni, presumiblemente, con vLLM sin adaptacion.
- Con muchas peticiones simultaneas el original con vLLM supera a este fichero (1.172 frente a 514 tokens/s a 32 peticiones), por lo que no es la mejor opcion para servir cargas concurrentes altas.
- Las respuestas son un 24 % mas largas que las del original en los seis benchmarks, lo que aumenta el coste por consulta y penaliza en limites de salida ajustados (a 32k el modelo queda por detras).
- El arranque en frio con la tabla en SSD reduce el procesamiento de prompt a unos 700 tokens/s hasta que se leen las filas necesarias.
- La ejecucion con expertos en RAM depende del numero de nucleos de CPU; con menos de 16 nucleos el rendimiento cae por debajo de 27 tokens/s.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni tool calling; deben evaluarse antes de un despliegue en produccion.
- La licencia MIT del repositorio de cuantizacion no implica necesariamente que los pesos del modelo base tengan la misma licencia; no se dispone de la licencia de DeepSeek-V4.1-Flash-1214.
- Los benchmarks se han medido con muestras pequenas (1 a 16 por benchmark) y diferencias dentro de 1,5 errores estandar, por lo que no se puede afirmar superioridad del modelo cuantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TernaryNet/T-DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork de llama.cpp (release v1.1): https://github.com/TernaryNet/llama.cpp/releases/tag/t-ds4.1-v1.1-e527761

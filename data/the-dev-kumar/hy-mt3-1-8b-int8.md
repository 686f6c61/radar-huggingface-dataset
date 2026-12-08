# the-dev-kumar/Hy-MT3-1.8B-INT8

## Resumen

Hy-MT3-1.8B-INT8 es una cuantizacion INT8 (W8A8) del modelo de traduccion tencent/Hy-MT3-1.8B, publicada por el usuario the-dev-kumar. El modelo original lo desarrolla Tencent y esta especializado en traduccion automatica, con enfasis en la conversion de comentarios de codigo entre chino, japones y coreano hacia el ingles. Esta version cuantizada no aporta pesos nuevos ni reentrenamiento: solo cambia el formato numerico de los pesos para reducir el consumo de memoria y acelerar la inferencia en hardware modesto.

La motivacion declarada es concreta: ejecutar la traduccion de comentarios de codigo mas rapido en una GPU Tesla T4. El resultado ocupa 2,04 GB frente a los 3,6 GB del original en BF16, una reduccion de aproximadamente el 43 % en peso en disco y en memoria. Los pesos se han generado con llmcompressor 0.15.0 aplicando SmoothQuant (fuerza 0,8) seguido de GPTQ, con calibracion sobre 256 pares de prompt y respuesta de traducciones reales de comentarios de codigo.

Es relevante para equipos que quieran desplegar traduccion de documentacion tecnica o comentarios de codigo en infraestructura de gama media, con licencia Apache-2.0 y compatibilidad con vLLM. La contrapartida es que la evaluacion publicada es limitada: solo mide velocidad y similitud de cadena sobre comentarios de codigo, sin metricas de calidad de traduccion como BLEU o COMET.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1ForCausalLM (transformer denso) |
| Parametros totales | 1.791.080.448 (1,8 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (valor usado en el ejemplo de despliegue; el maximo del modelo base no se especifica) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones int8), lm_head en 16 bits |
| Idiomas soportados | no disponible (la model card solo documenta traduccion de chino, japones y coreano a ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repositorio | 2,0 GB |
| Metodo de cuantizacion | SmoothQuant (strength 0,8) + GPTQ via llmcompressor 0.15.0 |
| Datos de calibracion | 256 pares prompt/respuesta de comentarios de codigo reales |
| Compatibilidad de despliegue | vLLM >= 0.34, transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia HunYuan (HunYuanDenseV1ForCausalLM) con 1,8 mil millones de parametros, orientado a traduccion automatica. Esta version no modifica la arquitectura ni realiza entrenamiento adicional: es una cuantizacion post-entrenamiento. El proceso aplica SmoothQuant con fuerza 0,8 para suavizar los valores atipicos de activacion antes de la cuantizacion, seguido de GPTQ para ajustar los pesos a 8 bits. El esquema es W8A8, es decir, tanto pesos como activaciones se almacenan en int8, mientras que la cabeza de salida (lm_head) se mantiene en 16 bits para preservar la calidad de la distribucion de logits.

La calibracion se hizo con 256 pares de prompt y respuesta generados por el propio modelo en fp16 sobre traducciones reales de comentarios de codigo. Esto es un detalle importante: el conjunto de calibracion es especifico de comentarios de codigo y no de texto general, por lo que la cuantizacion esta optimizada para ese dominio y no hay garantia de que el comportamiento se mantenga en otros tipos de texto. No se documentan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible.

## Capacidades

- Traduccion automatica de texto, con foco en la conversion de comentarios de codigo de chino, japones y coreano al ingles.
- Generacion de texto condicionada por prompt de instruccion con formato especifico de traduccion.
- Salida controlada: el prompt del modelo base exige que la respuesta contenga solo la traduccion, sin explicaciones adicionales.
- Compatibilidad con el backend Transformers de vLLM para servir el modelo en produccion.
- Soporte de peticiones concurrentes en vLLM (la medicion publicada usa 256 peticiones concurrentes).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de comentarios de codigo en repositorios multilingues: el modelo convierte comentarios en chino, japones o coreano a ingles dentro de pipelines de revision de codigo, con la ventaja de que la calibracion se hizo precisamente sobre ese tipo de contenido.
- Localizacion de documentacion tecnica: traduccion de README, notas de version y guias de API escritas en CJK al ingles, con la ventana de 4.096 tokens suficiente para secciones de documentacion de tamano medio.
- Procesamiento por lotes en GPU de gama media: al ocupar 2,04 GB, cabe en una T4 y permite procesar miles de comentarios en paralelo con vLLM, lo que lo hace adecuado para tareas de limpieza masiva de repositorios.
- Integracion en CI/CD: un paso de validacion que traduzca comentarios nuevos antes de fusionar una pull request, usando el endpoint compatible de vLLM y el formato de prompt del modelo base.
- Servicio interno de traduccion para equipos distribuidos: despliegue de un endpoint HTTP con vLLM que atienda peticiones de desarrolladores que necesitan entender codigo de colegas en otras regiones.
- Extraccion de conocimiento de bases de codigo heredadas: traduccion de comentarios antiguos en CJK a ingles para alimentar sistemas de busqueda o documentacion generada automaticamente.

## Benchmarks y rendimiento

La model card publica una unica medicion, realizada en una Tesla T4 con vLLM 0.34.0 sobre 2.000 comentarios de codigo reales (unos 132.000 caracteres) y 256 peticiones concurrentes:

| Metrica | BF16 original (ejecutado como fp16) | Hy-MT3-1.8B-INT8 |
|---|---|---|
| Comentarios por segundo | 26,0 | 30,4 |
| Tokens de salida por segundo | 892 | 1.042 |
| Salidas que pasan la comprobacion (sin CJK, mismo numero de lineas, sin cierre de comentario) | 1.897 de 2.000 | 1.899 de 2.000 |

Frente a las salidas en fp16, 806 de 2.000 son identicas palabra por palabra, con una similitud media de cadena de 0,93 y mediana de 0,97. No se ejecuto ninguna metrica de calidad de traduccion (BLEU, COMET, TransRubric) ni se probo nada fuera del dominio de comentarios de codigo. El resto de benchmarks (MMLU, HumanEval, GSM8K u otros) no esta disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-2,5 GB para los pesos en int8, mas memoria para el contexto y el estado de ejecucion de vLLM; una T4 de 16 GB es suficiente segun la medicion publicada.
- GPU recomendadas: Tesla T4 (validada en la model card), asi como cualquier GPU con soporte de kernels int8 de vLLM (A100, H100, L4, L40S). En T4, vLLM selecciono el kernel CutlassInt8ScaledMMLinearKernel.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070 y superiores), aunque no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: vLLM >= 0.34 con `--dtype float16 --max-model-len 4096`; tambien carga con transformers. No se documenta soporte de llama.cpp, Ollama ni TGI para este formato compressed-tensors.
- Latencia y throughput: 30,4 comentarios por segundo y 1.042 tokens de salida por segundo en T4 con 256 peticiones concurrentes, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-INT8 (este) | 1,8 B | 4.096 (usado en el ejemplo) | int8 W8A8, safetensors | Apache-2.0 | Hugging Face, 0 descargas |
| tencent/Hy-MT3-1.8B (base) | 1,8 B | no disponible | BF16, safetensors | Apache-2.0 | Hugging Face |
| Otros modelos de traduccion de 1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos concretos es frente al modelo base: el INT8 reduce el peso de 3,6 GB a 2,04 GB y mejora el throughput de 26,0 a 30,4 comentarios por segundo en T4, con una tasa de salidas validas practicamente identica (1.899 frente a 1.897 de 2.000). No se dispone de datos de benchmarks de calidad de traduccion para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La calidad de traduccion no esta verificada con metricas estandar (BLEU, COMET, TransRubric); la model card solo reporta similitud de cadena frente a las salidas fp16, lo que mide fidelidad al original cuantizado, no calidad absoluta.
- La calibracion se hizo exclusivamente con comentarios de codigo; el comportamiento en texto general, literatura o conversacion no esta probado y puede degradarse.
- Solo se documenta la traduccion de chino, japones y coreano al ingles; no hay informacion sobre otros pares de idiomas.
- El modelo esta pensado para una unica tarea (traduccion) y no se documentan capacidades de razonamiento, codigo, tool calling ni agentes.
- Riesgo de alucinacion y de reescritura parcial: la model card reconoce pequenas reformulaciones en las muestras revisadas a mano, aunque sin impacto aparente en la comprobacion automatica.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo cuantizado y remite al modelo base de Tencent para cualquier responsabilidad sobre los pesos originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad ni informes independientes de fallos.
- No se documenta soporte de llama.cpp, Ollama ni TGI; el formato compressed-tensors limita las opciones de despliegue a vLLM y transformers.

## Enlaces

- Modelo cuantizado: https://huggingface.co/the-dev-kumar/Hy-MT3-1.8B-INT8
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Licencia del modelo base: https://huggingface.co/the-dev-kumar/Hy-MT3-1.8B-INT8/blob/main/LICENSE.txt
- Receta de cuantizacion: https://huggingface.co/the-dev-kumar/Hy-MT3-1.8B-INT8/blob/main/recipe.yaml
- Herramienta de cuantizacion (llmcompressor): https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm

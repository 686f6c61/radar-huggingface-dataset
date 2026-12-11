# Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit

## Resumen

Llama-3.1-8B-Instruct-MLX-6bit es una cuantizacion en 6 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base es el transformer autoregresivo de 8.030 millones de parametros que Meta libero en julio de 2024, afinado con SFT y RLHF para uso conversacional, con una ventana de contexto de 128.000 tokens y soporte multilingue en ocho idiomas.

La aportacion de Xylolabs no es un modelo nuevo, sino un proceso de cuantizacion post-entrenamiento orientado a preservar la fidelidad respecto al original en BF16. Emplea calibracion con Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques, con un group_size de 64 y un resultado de 6,50 bits efectivos por peso. El artefacto pesa 6,525 GB y se distribuye en dos ficheros safetensors.

Es relevante para desarrolladores que quieran ejecutar un modelo de 8B con calidad cercana a la del original en un Mac con memoria unificada, sin depender de GPUs dedicadas. La perdida de fidelidad medida es muy baja (KL de 0,002071 en WikiText-2 frente a la referencia BF16), lo que lo convierte en una opcion practica para prototipado local y despliegue en estaciones de trabajo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo optimizado (Llama 3.1), con Grouped-Query Attention (GQA) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 6-bit affine con group_size=64 (6,50 bits efectivos por peso); normas en float16 |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors (MLX), 2 ficheros: model-00001-of-00002.safetensors y model-00002-of-00002.safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer denso autoregresivo con 32 capas, atencion con Grouped-Query Attention para mejorar la escalabilidad en inferencia y una ventana de contexto de 128.000 tokens. El modelo base fue preentrenado por Meta sobre mas de 15 billones de tokens de una mezcla de datos publicos en linea, con fecha de corte de conocimiento en diciembre de 2023, y posteriormente afinado con supervisicion (SFT) y aprendizaje por refuerzo con retroalimentacion humana (RLHF) para alinearlo con preferencias de utilidad y seguridad.

La version de Xylolabs aplica cuantizacion post-entrenamiento sobre los pesos BF16 originales (commit 0e9e39f249a1). El esquema asigna 6 bits afines con grupo de 64 a embed_tokens, lm_head, las proyecciones de atencion (q, k, v, o) en las 32 capas y las proyecciones MLP (gate, up, down) en las 32 capas; las capas de normalizacion se mantienen en float16. La calibracion combina Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques, una innovacion orientada a reducir el error de cuantizacion respecto a metodos de redondeo simple (RTN). El resultado son 6,50 bits efectivos por peso y un tamano de 6,525 GB.

## Capacidades

- Generacion de texto conversacional multi-turno con instrucciones en lenguaje natural.
- Razonamiento general, respuesta a preguntas y resumen de documentos largos gracias a la ventana de 128.000 tokens.
- Generacion de codigo y explicacion de fragmentos en multiples lenguajes de programacion.
- Matematicas basicas e intermedias y resolucion de problemas paso a paso.
- Capacidades multilingues en ingles, aleman, frances, italiano, portugues, hindi, espanol y thai.
- Soporte de tool calling y function calling heredado del modelo instruct original.
- Uso en flujos de agente y razonamiento multi-paso, encadenando llamadas a herramientas.
- Generacion de datos sinteticos y destilacion sobre otros modelos, segun los casos de uso previstos por Meta.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con mlx-lm sobre memoria unificada de Apple Silicon, lo que permite tener un chatbot de 8B con contexto de 128k tokens sin GPU dedicada ni conexion a la nube.
- Procesamiento de documentos largos: informes, contratos o expedientes de decenas de miles de tokens se pueden resumir o consultar en una sola pasada gracias a la ventana de 128.000 tokens, algo inviable en modelos con contexto de 8k o 32k.
- Generacion de codigo en estaciones de trabajo de desarrollo: el modelo completa funciones, explica APIs y sugiere correcciones dentro del editor o en scripts locales, con la ventaja de que los datos no salen del equipo.
- Automatizacion de atencion al cliente en prototipos: conversaciones multi-turno con historial largo y capacidad de invocar funciones (consultar pedidos, abrir incidencias) mediante tool calling.
- Investigacion y experimentacion con modelos cuantizados: sirve como referencia para comparar tecnicas de cuantizacion (GPTQ, Block-OBS, RTN) midiendo la degradacion de KL y top-1 frente al BF16 original.
- Generacion de datos sinteticos y aumento de datasets: el modelo puede producir pares instruccion-respuesta o reformulaciones multilingues para entrenar o evaluar otros sistemas.
- Despliegue en portatiles Apple para demos y pruebas de concepto: con 6,525 GB de pesos, cabe en equipos con 16 GB de memoria unificada o superior, lo que facilita llevar demos a reuniones sin infraestructura adicional.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la cuantizacion de 6 bits con otras precisiones de la misma familia, tomando como referencia el modelo BF16 original (bos=128000, step=256).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| Xylolabs MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta en la informacion disponible; los datos anteriores miden fidelidad respecto al BF16, no capacidad absoluta.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: aproximadamente 6,5 GB solo para los pesos; con cache KV para contexto largo, se recomienda al menos 12-16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y sus variantes Pro, Max y Ultra), ya que el formato MLX no se ejecuta en GPUs NVIDIA de forma nativa.
- Cabe en equipos consumer Apple con 16 GB de memoria unificada o superior; con 8 GB el margen es muy ajustado para contextos largos.
- Despliegue: mlx-lm (comando mlx_lm.generate o mlx_lm.server para API compatible con OpenAI). No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-MLX-6bit | 8,03B | 128k | 6-bit MLX (6,50 bits/peso) | Llama 3.1 Community | Hugging Face, formato MLX |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8,03B | 128k | BF16 | Llama 3.1 Community | Hugging Face, safetensors |
| Cuantizaciones GGUF de Llama 3.1 8B (por ejemplo Q6_K) | 8,03B | 128k | 6-bit GGUF | Llama 3.1 Community | Hugging Face, formato GGUF |
| Mistral 7B Instruct | 7,24B | 32k | Multiples | Apache 2.0 | Hugging Face |

El modelo de Xylolabs se distingue por su integracion con MLX y por la calibracion con Block-OBS y GPTQ, que en sus propias mediciones mantiene un KL muy bajo frente al BF16. Frente a las cuantizaciones GGUF, la diferencia practica es el ecosistema de ejecucion (Apple Silicon frente a llama.cpp multiplataforma); no se dispone de comparaciones de calidad cruzadas entre ambos formatos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion, introduce una degradacion medible respecto al BF16: KL de 0,002071 en WikiText-2 y top-1 del 98,00 %, con 6/7 aciertos en la comprobacion de respuestas.
- El formato MLX limita la ejecucion a hardware Apple Silicon; no es portable a GPUs NVIDIA o AMD sin conversion.
- Riesgo de alucinacion inherente al modelo base, especialmente en tareas factuales y con contextos muy largos.
- Sesgos conocidos del modelo original de Meta, derivados de los datos de preentrenamiento y del proceso de RLHF; no se han publicado evaluaciones de sesgo especificas para esta cuantizacion.
- La licencia Llama 3.1 Community impone restricciones de uso comercial (politica de uso aceptable, obligaciones de atribucion y umbral de 700 millones de usuarios mensuales para licencia adicional); revisar LICENSE y USE_POLICY.md antes de desplegar en produccion.
- El modelo tiene fecha de corte de conocimiento en diciembre de 2023 y no dispone de acceso a informacion posterior sin herramientas externas.
- No se han publicado evaluaciones independientes de esta cuantizacion; las metricas de fidelidad proceden del propio autor.
- El espanol esta entre los idiomas soportados, pero el rendimiento relativo frente al ingles no esta cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio del pipeline de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- README del modelo Llama 3.1 de Meta: https://github.com/meta-llama/llama3
- Recetas de uso de Llama 3.1: https://github.com/meta-llama/llama-recipes
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm

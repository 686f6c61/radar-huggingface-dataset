# Xylolabs/Qwen3-8B-MLX-8bit

## Resumen

Xylolabs/Qwen3-8B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen3-8B de Alibaba Qwen, empaquetada en formato MLX para su ejecucion nativa en hardware Apple Silicon. El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parametros (8,19 mil millones) con capacidades de generacion de texto, razonamiento, codigo y conversacion multilingue. Esta version concreta la publica Xylolabs, un tercero que se dedica a convertir y cuantizar pesos para el ecosistema MLX.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en Mac con una fidelidad numerica muy alta respecto al modelo original en BF16: la model card reporta una divergencia KL de 0,000602 en WikiText-2 y un acuerdo top-1 del 98,82%, con un tamano de repositorio de 8,70 GB. Para desarrolladores que trabajan en Mac Studio o MacBook con memoria unificada, esto permite ejecutar un modelo de 8B con calidad practicamente indistinguible del original sin necesidad de GPU dedicada.

El modelo conserva el modo de razonamiento (thinking) activado por defecto, tal como en Qwen3, y permite desactivarlo mediante configuracion de la plantilla de chat. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial. No obstante, la informacion publicada por el autor es limitada: no se detallan idiomas soportados ni resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe variante 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-8B original de Alibaba Qwen, un transformer denso con atencion por cabezas y las innovaciones propias de la familia Qwen3, que combina modos de razonamiento explicito (thinking) y respuesta directa. Xylolabs no entrena el modelo: convierte los pesos originales a formato MLX y los cuantiza a 8 bits, preservando la arquitectura y el comportamiento del modelo base. La model card no detalla el dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la documentacion de Qwen/Qwen3-8B.

La innovacion tecnica de esta publicacion es la fidelidad de la cuantizacion. Segun la model card, el 8-bit alcanza una KL de 0,000602 frente a BF16 en WikiText-2 (top-1 del 98,82%), 0,000565 en el conjunto de chat (top-1 del 99,10%) y 0,000502 en held-out (top-1 del 99,06%). La variante 4-bit del mismo autor baja a KL de 0,051408 y top-1 del 89,490% en WikiText-2, lo que ilustra el salto de calidad del 8-bit. El modelo mantiene el modo thinking por defecto y permite desactivarlo con `--chat-template-config '{"enable_thinking": false}'`.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-8B.
- Razonamiento explicito con modo thinking activado por defecto; se puede desactivar para respuestas directas.
- Generacion de codigo y matematicas, segun las capacidades del Qwen3-8B original (no verificadas en esta cuantizacion con benchmarks propios).
- Soporte multilingue: no disponible en la informacion proporcionada; depende del modelo base.
- Tool calling y function calling: no documentado en esta model card; corresponde al modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para esta cuantizacion.
- Ejecucion local en Apple Silicon mediante MLX, con integracion en `mlx-lm`.

## Casos de uso

- Asistente de desarrollo en Mac local: un desarrollador puede lanzar `mlx_lm.chat` con el modelo en un Mac Studio y mantener conversaciones de codigo sin enviar datos a la nube, gracias a los 8,70 GB de pesos y al contexto de 40K tokens.
- Prototipado de agentes en Apple Silicon: el modelo permite iterar sobre flujos de razonamiento multi-paso en local antes de desplegar en infraestructura mayor, aprovechando el modo thinking.
- Generacion de documentacion tecnica: con contexto de 40K tokens se pueden procesar ficheros y repositorios medianos para resumir o generar guias, manteniendo la fidelidad del 8-bit (top-1 del 98,82% en WikiText-2).
- Analisis de codigo en local: integracion en scripts de revision o refactorizacion sobre Mac, sin dependencia de API externa, adecuado por la licencia Apache 2.0 para uso comercial.
- Educacion e investigacion: servir el modelo en un laboratorio con Mac Studio para experimentos de prompting y evaluacion, con la ventaja de que la cuantizacion 8-bit apenas degrada la salida respecto a BF16.
- Chatbot interno con privacidad: despliegue en una maquina Apple con memoria unificada de 36 GB o mas, procesando conversaciones internas sin salida de datos, con contexto suficiente para hilos largos.
- Evaluacion comparativa de cuantizaciones: usar esta version 8-bit como referencia de alta fidelidad frente a la 4-bit del mismo autor para decidir el equilibrio calidad/memoria en produccion.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit |
|---|---:|---:|
| Tamano | 8,70 GB | 4,716887 GB |
| WikiText-2 KL | 0,000602 | 0,051408 |
| WikiText-2 top-1 | 98,82% | 89,490% |
| Chat KL | 0,000565 | 0,035699 |
| Chat top-1 | 99,10% | 93,127% |
| Held-out KL | 0,000502 | 0,041108 |
| Held-out top-1 | 99,06% | 91,873% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 8,70 GB de pesos en 8 bits; con contexto de 40K tokens se necesita margen adicional para KV cache, por lo que se recomienda al menos 16-24 GB de memoria unificada en la practica.
- Hardware objetivo segun la model card: Mac Studio M5 Max (32 o 40 nucleos de GPU), Mac Studio M5 Ultra (hasta 80 nucleos de GPU), con memoria unificada de 36 GB a 512 GB.
- Cabe en consumer GPU: no es el objetivo; esta empaquetado para MLX y Apple Silicon, no para CUDA. Para GPU NVIDIA habria que usar los pesos originales de Qwen3-8B en otro formato.
- Opciones de despliegue: `mlx-lm` version 0.32.2 o superior, con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-8bit | 8,19B | 40K | MLX safetensors 8-bit | Apache 2.0 | Fidelidad KL 0,000602 vs BF16 |
| Xylolabs/Qwen3-8B-MLX-4bit | 8,19B | 40K | MLX safetensors 4-bit | Apache 2.0 | 4,72 GB, KL 0,051408 |
| Qwen/Qwen3-8B (original) | 8,19B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Referencia de calidad completa |

La comparacion con modelos de otros fabricantes (Llama 3.1 8B, Mistral 7B, Gemma 2 9B) no esta disponible en la informacion proporcionada; los datos de rendimiento de tareas de Qwen3-8B deben consultarse en la model card oficial de Qwen.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se heredan los del modelo base Qwen3-8B.
- Riesgo de alucinacion inherente a los modelos de 8B; no hay evaluacion especifica en esta cuantizacion.
- Idiomas soportados no disponibles en la informacion; verificar en la model card de Qwen3-8B antes de desplegar en produccion multilingue.
- La cuantizacion 8-bit introduce una degradacion minima pero no nula (top-1 del 98,82% en WikiText-2); para tareas de altisima precision conviene validar contra BF16.
- Exclusivo para MLX y Apple Silicon; no es directamente usable en CUDA, vLLM o llama.cpp sin conversion.
- El modelo piensa por defecto; en produccion con latencia critica hay que desactivar el modo thinking explicitamente.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del autor.
- Repositorio con solo 100 descargas y 0 likes en el momento de la consulta; menor validacion comunitaria que el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa: BENCHMARKS.md en el repositorio del modelo
- CSV de precision por tamano: accuracy-by-size.csv en el repositorio del modelo

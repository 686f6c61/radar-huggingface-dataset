# Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La publica Xylolabs mediante su pipeline Tensix (GPTQ con informacion de Hessiano y calibracion OBS), empaquetada en formato MLX para su ejecucion nativa en chips de la serie M de Apple. El modelo base combina un transformer de lenguaje de 4.022 millones de parametros con un codificador visual, lo que le permite procesar imagenes y texto de forma conjunta.

El problema que resuelve esta variante es concreto: permitir desplegar un modelo vision-lenguaje de 4B en un MacBook o Mac mini con 16 GB de memoria unificada sin renunciar practicamente a la calidad del original en BF16. Segun la model card, la cuantizacion 8-bit (afin, grupo de 64, normas/escalas/sesgos en BF16) alcanza una divergencia KL media de 0,001803 frente a la referencia BF16 en WikiText-2, con un 97,83 % de coincidencia en el token top-1, y ocupa 4,27 GB en disco.

Es relevante ahora porque el ecosistema MLX esta madurando como via de inferencia local en hardware Apple, y las variantes cuantizadas bien calibradas son la diferencia entre poder o no ejecutar un VLM multimodal en un portatil de consumo. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL: torre visual + modelo de lenguaje) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 8-bit afin (grupo de 64, normas/escalas/sesgos en BF16); existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal que acopla un codificador de vision a un modelo de lenguaje de 4B parametros. Esta variante no reentrena el modelo: aplica cuantizacion post-entrenamiento de 8 bits con esquema afin y tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar precision. El autor indica que la calibracion 4-bit de su variante hermana usa OBS (Optimal Brain Surgeon) con informacion de Hessiano, y que la evaluacion se hace por divergencia KL frente a la referencia BF16.

No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni tecnicas de atencion alternativas en esta ficha.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct.
- Procesamiento de imagenes (comprension visual) gracias a la torre visual del modelo base Qwen3-VL.
- Razonamiento y respuesta a instrucciones en el estilo del modelo Instruct original.
- Capacidades multilingues heredadas del modelo base (idiomas exactos no disponibles).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Modo thinking explicito: no confirmado en la informacion disponible.
- Ejecucion local en Apple Silicon mediante la libreria MLX.

## Casos de uso

- Asistente de escritorio en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air de 16 GB para tareas de chat y analisis de imagenes sin conexion a la nube, aprovechando los 32K de contexto.
- Analisis de capturas y documentos escaneados: introducir imagenes junto con preguntas en lenguaje natural para extraer informacion, resumir pantallas o interpretar diagramas en local.
- Prototipado rapido de aplicaciones VLM: validar flujos de vision-lenguaje en hardware Apple antes de migrar a GPUs de servidor, con una perdida de calidad medida de solo 0,0018 de KL frente a BF16.
- Privacidad de datos sensibles: procesar imagenes medicas, financieras o internas en el propio dispositivo, sin enviar contenido a APIs externas.
- Educacion y demos: desplegar un VLM de 4B en aulas o talleres con Macs estandar, dado el ajuste en 16 GB de memoria unificada.
- Investigacion de cuantizacion: usar esta variante y la 4-bit del mismo autor como referencia para estudiar el impacto de la precision en tareas multimodales, con metricas KL y top-1 publicadas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afin g=64) | 4,27 GB | 0,001803 | 97,83 % | 0,001875 | 98,05 % |
| MLX 4-bit (OBS) | 2,32 GB | 0,057746 | 87,96 % | 0,051659 | 89,54 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 16 GB suficientes para la variante 8-bit con 32K de contexto segun la model card (MacBook Air, Mac mini).
- Configuraciones validadas: 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todas con contexto de 32K.
- GPU: exclusivamente Apple Silicon (serie M); no esta pensado para GPUs NVIDIA ni AMD.
- Tamano en disco: 4,3 GB de repositorio.
- Despliegue: libreria MLX (`mlx_lm.generate`); compatible con el ecosistema MLX, no con vLLM, llama.cpp, Ollama ni TGI de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | 4,02B | 32K | MLX safetensors 8-bit | Apache 2.0 | Cuantizacion 8-bit, KL 0,0018 |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4,02B | 32K | MLX safetensors 4-bit | Apache 2.0 | 2,32 GB, KL 0,0577, top-1 87,96 % |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4,02B | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Solo funciona en hardware Apple Silicon con MLX; no es portable a CUDA ni a CPU generica con los runners habituales.
- La cuantizacion introduce una degradacion medible aunque pequena (KL 0,0018, top-1 97,83 %); en tareas de vision o contextos largos el impacto puede ser mayor que en el texto de evaluacion.
- Riesgo de alucinacion inherente al modelo base de 4B, especialmente en razonamiento complejo y en la interpretacion de imagenes ambiguas.
- Idiomas soportados no documentados en esta variante; conviene validar el idioma objetivo antes de produccion.
- No se confirma soporte de tool calling ni modo thinking en esta cuantizacion; verificar contra el modelo base antes de disenar agentes.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base Qwen3-VL-4B-Instruct para condiciones adicionales.
- Repositorio con muy baja adopcion (60 descargas, 0 likes): menor validacion comunitaria y soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (comparativa completa): https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit/blob/main/BENCHMARKS.md

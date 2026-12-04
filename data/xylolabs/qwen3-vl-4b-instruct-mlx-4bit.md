# Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La publica Xylolabs, un tercero que aplica tecnicas de cuantizacion post-entrenamiento (OBS, Optimal Brain Surgeon, con calibracion basada en la matriz hessiana) para reducir el peso del modelo de aproximadamente 8 GB en BF16 a 2,32 GB, manteniendo una fidelidad alta respecto a la referencia. El modelo base combina un transformer de lenguaje de 4.022 millones de parametros con un codificador visual, lo que le permite procesar texto e imagenes dentro de la misma ventana de contexto.

El problema que resuelve es el despliegue de un modelo vision-lenguaje de 4B en hardware Apple Silicon con memoria unificada limitada. La cuantizacion 4-bit mixta (4/6/8 bits con grupo afin de 64 y normas, escalas y sesgos en BF16) permite ejecutar el modelo en equipos con 16 GB de memoria unificada con una ventana de contexto de 32K, algo inviable con los pesos originales. Frente a la variante 8-bit del mismo autor (4,27 GB), la version 4-bit reduce el peso casi a la mitad a costa de una divergencia KL media de 0,0577 en WikiText-2 y una coincidencia top-1 del 87,96%.

Es relevante ahora porque el ecosistema MLX esta consolidando la inferencia local de modelos multimodales en Mac, y esta ficha documenta con metricas objetivas (KL y top-1 frente a BF16) el coste real de la cuantizacion agresiva. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque conviene verificar la procedencia y el soporte del pipeline multimodal en MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + modelo de lenguaje Qwen3-VL) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K segun la model card del autor de la cuantizacion |
| Tipos de cuantizacion | 4-bit mixto (4/6/8 bits, afin por grupos de 64, normas/escalas/sesgos en BF16); variante 8-bit disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano del repo | 2,3 GB |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct (commit ebb281ec) |
| Pipeline | text-generation (con capacidades visuales del modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal que empareja un codificador de vision con un modelo de lenguaje de la familia Qwen3. La cuantizacion aqui publicada no reentrena el modelo: aplica cuantizacion post-entrenamiento con el metodo OBS (Optimal Brain Surgeon), que usa informacion de segundo orden (matriz hessiana) para decidir que pesos degradar y en que precision. El esquema es mixto: la mayoria de pesos quedan en 4 bits, pero algunas capas se mantienen en 6 u 8 bits, y las normas, escalas y sesgos se conservan en BF16. El grupo de cuantizacion afin es de 64.

El autor reporta la calibracion frente a la referencia BF16 usando divergencia KL y coincidencia top-1 sobre WikiText-2 y prosa reservada. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni innovaciones de arquitectura especificas mas alla de la propia familia Qwen3-VL. Tampoco se detalla el conjunto de calibracion empleado para la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Instruct.
- Procesamiento de imagenes y texto combinados (vision-lenguaje), segun la naturaleza del modelo base Qwen3-VL.
- Razonamiento y respuesta a instrucciones en modo Instruct.
- Generacion de codigo y matematicas (capacidades tipicas de la familia Qwen3, no verificadas en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la model card de la cuantizacion.
- Modo thinking: no documentado en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con 16 GB: ejecutar un modelo vision-lenguaje de 4B en un MacBook Air o Mac mini con memoria unificada de 16 GB, usando los 2,32 GB de pesos y una ventana de 32K, gracias a la cuantizacion 4-bit.
- Descripcion y analisis de imagenes en local: procesar capturas, diagramas o fotografias junto a instrucciones de texto sin enviar datos a la nube, aprovechando el codificador visual del modelo base.
- Asistentes de documentacion tecnica: resumir y responder preguntas sobre manuales con imagenes y tablas, apoyandose en el contexto de 32K para incluir varios documentos en una sola peticion.
- Prototipado rapido en Apple Silicon: validar flujos multimodales con `mlx_lm.generate` antes de migrar a un despliegue en servidor, dado el bajo coste de memoria del checkpoint 4-bit.
- Extraccion de informacion de capturas y formularios: transcribir y estructurar datos de imagenes en pipelines locales de automatizacion, con la ventaja de privacidad del despliegue on-device.
- Evaluacion comparativa de cuantizaciones: usar la variante 4-bit junto a la 8-bit del mismo autor para medir el impacto de la precision en tareas concretas, apoyandose en las metricas KL y top-1 publicadas.
- Educacion e investigacion: experimentar con modelos multimodales en equipos de sobremesa Apple sin GPU dedicada, con un consumo de memoria acotado.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afin g=64, BF16) | 4,27 GB | 0,001803 | 97,83% | 0,001875 | 98,05% |
| MLX 4-bit OBS (mixto 4/6/8, g=64, BF16) | 2,32 GB | 0,057746 | 87,96% | 0,051659 | 89,54% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint 4-bit ocupa 2,32 GB; con contexto de 32K el autor indica que cabe en equipos desde 16 GB de memoria unificada.
- Hardware Apple Silicon soportado segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra, desde 16 GB hasta 256 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX para Apple Silicon; para GPU NVIDIA habria que usar el modelo base o una cuantizacion GGUF/AWQ equivalente.
- Cabe en GPU de consumo: si, en equipos Apple con 16 GB o mas de memoria unificada; en GPUs NVIDIA consumer no se documenta soporte para este checkpoint.
- Despliegue: `mlx_lm.generate` segun la model card; otras herramientas MLX no se detallan.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4,02B | 32K | 4-bit mixto MLX (2,32 GB) | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | 4,02B | 32K | 8-bit MLX (4,27 GB) | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-VL-4B-Instruct | 4,02B | No disponible | BF16 | Apache 2.0 | Hugging Face (original) |

La comparativa con modelos de otros fabricantes (por ejemplo, variantes pequenas de Llama o Gemma con vision) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: KL media de 0,0577 y coincidencia top-1 de 87,96% en WikiText-2 frente a BF16, lo que puede traducirse en errores en tareas sensibles a la precision.
- No se documentan sesgos conocidos del modelo base ni de la cuantizacion; al ser un modelo de lenguaje, hereda los sesgos de sus datos de entrenamiento originales.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en esta ficha.
- Idiomas soportados no disponibles en la model card de la cuantizacion.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente usable en GPUs NVIDIA o entornos CUDA sin conversion.
- Licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantizacion por separado.
- Las capacidades de tool calling, agentes y modo thinking no estan confirmadas para esta cuantizacion concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su comportamiento en produccion.

## Enlaces

- Hugging Face (cuantizacion 4-bit): https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Hugging Face (variante 8-bit): https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq

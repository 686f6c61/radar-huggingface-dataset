# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit es una cuantizacion a 1,75 bits del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, distribuida por NetProjects en formato MLX para Macs con Apple Silicon. El modelo original es un mixture-of-experts (MoE) de 30.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, disenado por NVIDIA para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de 1 millon de tokens.

La relevancia de esta ficha radica en que reduce el peso en disco del modelo a 9,1 GB mediante una tecnica propia llamada LayerFit con cuantizacion trellis-coded (TCQ), lo que permite ejecutar un modelo de 30B en Macs de 16 GB de memoria con prompts cortos. El decodificador trellis se incluye en el propio repositorio (`cascade_trellis.py`) y requiere `--trust-remote-code` en mlx-lm.

La arquitectura subyacente combina capas de atencion, capas Mamba y capas de expertos (23 capas de expertos con 128 expertos cada una), lo que la situa en la familia de modelos hibridos Mamba-Transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts hibrida (atencion + Mamba), tipo `nemotron_h` |
| Parametros totales | 30B (segun nombre del modelo; no verificado en la ficha) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | 1,75 bits TCQ (LayerFit) en expertos; 8 bits en atencion, Mamba, expertos compartidos, embeddings y capa de salida; BF16 en routers y normas |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (heredada del modelo base de NVIDIA) |
| Formato de pesos | MLX safetensors con codigo personalizado (`cascade_trellis.py`) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de NVIDIA con 23 capas de expertos, 128 expertos por capa y unos 3B de parametros activos por token. Combina mecanismos de atencion con capas Mamba (state space models), lo que permite manejar contextos muy largos (hasta 1M de tokens) con un coste computacional menor que una atencion densa pura. El modelo esta orientado a tareas agenticas: codigo, tool calling y razonamiento multi-paso.

Esta version concreta es una cuantizacion post-entrenamiento realizada por NetProjects sobre la revision `69f8b672` de los pesos de NVIDIA. LayerFit TCQ codifica los pesos de cada experto de forma conjunta a lo largo de un trellis a 1,75 bits por peso, calibrado sobre el texto que efectivamente se enruta a ese experto. El decodificador desempaqueta en GPU solo los expertos que necesita cada prompt, dentro de la propia multiplicacion matricial; en Macs M5 usa las unidades matriciales de la GPU y en el resto de Macs emplea una ruta alternativa. El formato trellis y la herramienta de redondeo provienen de Sushi (MIT); el decodificador MLX y el texto de calibracion son de NetProjects, e incluyen el conjunto de calibracion de oMLX (Apache-2.0). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo de pensamiento activado por defecto: la respuesta comienza con razonamiento que termina en etiquetas think; se puede desactivar con `enable_thinking=False`.
- Generacion de codigo, incluida programacion agentica.
- Tool calling y function calling.
- Razonamiento matematico (evaluado en GSM8K).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de contexto largo de hasta 1M de tokens.
- Servidor compatible con OpenAI (`mlx_lm.server`) con soporte de tool calls.

## Casos de uso

- Programacion asistida en local en Mac: el modelo puede generar codigo y ejecutar razonamiento multi-paso en un portatil Apple Silicon de 16 GB o mas, sin depender de la nube, gracias a la cuantizacion a 1,75 bits.
- Agentes de codigo con tool calling: al soportar function calling y un servidor compatible con OpenAI, puede integrarse como backend de agentes que invocan herramientas (ejecucion de codigo, busqueda, APIs) en flujos de varios pasos.
- Asistencia sobre documentacion tecnica extensa: la ventana de 1M tokens permite cargar manuales o repositorios completos; el autor reporta una retencion del 82,4% de coincidencia en siguiente token sobre documentos frente a los pesos BF16.
- Razonamiento matematico en local: obtiene 186/200 en GSM8K segun el autor, util para tutoria o resolucion de problemas en entornos sin conexion.
- Prototipado de chatbots conversacionales en Mac: con `mlx_lm.chat` y el chat template del modelo se puede desplegar un asistente conversacional en minutos.
- Evaluacion de tecnicas de cuantizacion extrema: como referencia para investigadores que comparan formatos (2,5 bits, 2 bits, 1,75 bits) en calidad y tamano.
- Inferencia privada en dispositivo: para casos donde los datos no pueden salir del equipo, el modelo corre completamente en local en Apple Silicon.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a los pesos BF16 de NVIDIA ejecutados en MLX, medidas en un MacBook Pro M5 Max (128 GB) entre el 19 y el 21 de diciembre de 2026 sobre texto no usado en la calibracion:

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) |
|---|---|---|---|---|---|---|
| 2.5-bit LayerFit | 13,4 GB | 93,7% | 85,8% | 0,046 | 0,142 | 47/50 |
| 2.5-bit LayerFit TCQ | 11,4 GB | 94,1% | 86,8% | 0,036 | 0,114 | 47/50 |
| 2-bit LayerFit | 11,5 GB | 91,2% | 81,9% | 0,090 | 0,221 | 47/50 |
| 1.75-bit LayerFit TCQ (esta build) | 9,1 GB | 91,8% | 82,4% | 0,073 | 0,208 | 47/50 |

En 200 preguntas de GSM8K el autor reporta 186 aciertos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

Rendimiento de velocidad reportado en MacBook Pro M5 Max: aproximadamente 140 tokens por segundo en generacion y aproximadamente 3.500 tokens por segundo leyendo un prompt de 4.096 tokens.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,5 GB pico con prompt corto; 11,1 GB con 512 tokens; 12,6 GB con 4.096 tokens en M5. En Macs anteriores a M5 el pico puede llegar a unos 14 GB con prompts largos.
- Tamano en disco: 9,1 GB.
- GPU recomendadas: Apple Silicon (M5 Max medido por el autor); disenado para Macs con 16 GB de memoria y prompts cortos. Con 18 GB o mas el autor recomienda la build de 2,5 bits TCQ.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 16 GB o mas; no esta pensado para GPUs NVIDIA/AMD (formato MLX).
- Opciones de despliegue: `mlx-lm` (chat, generacion, servidor OpenAI-compatible) y oMLX, activando Trust Remote Code. No compatible con vLLM, llama.cpp ni Ollama en este formato.
- Latencia y throughput: aproximadamente 140 tokens/s de generacion y 3.500 tokens/s de prefill (prompt de 4.096 tokens) en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (BF16, NVIDIA) | 30B totales / ~3B activos | 1M | Safetensors BF16 | OpenMDW 1.1 | Referencia de calidad; mucho mayor peso en disco |
| Esta build (1,75-bit LayerFit TCQ) | 30B totales / ~3B activos | 1M | MLX safetensors | OpenMDW 1.1 | 9,1 GB, 91,8% coincidencia en respuestas propias |
| Build 2,5-bit LayerFit TCQ (NetProjects) | 30B totales / ~3B activos | 1M | MLX safetensors | OpenMDW 1.1 | 11,4 GB, 94,1% coincidencia; recomendada con 18 GB o mas |
| Build 2-bit LayerFit (NetProjects) | 30B totales / ~3B activos | 1M | MLX safetensors | OpenMDW 1.1 | 11,5 GB, 91,2% coincidencia |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,75 bits degrada la fidelidad: 91,8% de coincidencia en respuestas propias y 82,4% en documentos frente a BF16, con KL de 0,073 y 0,208 respectivamente.
- Requiere `--trust-remote-code` para cargar `cascade_trellis.py`; esto implica ejecutar codigo personalizado del repositorio, con el riesgo de seguridad asociado.
- Solo funciona en Apple Silicon con MLX; no es portable a GPUs NVIDIA ni a otros runtimes.
- Con prompts largos en Macs anteriores a M5 el pico de memoria puede alcanzar unos 14 GB, por encima de los 16 GB recomendados en configuraciones ajustadas.
- El modo de pensamiento esta activado por defecto y consume tokens adicionales; debe desactivarse explicitamente con `enable_thinking=False` si se buscan respuestas directas.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad especificas para esta cuantizacion.
- La licencia OpenMDW 1.1 incluye las notas de sesgo, explicabilidad, privacidad y seguridad de NVIDIA; deben revisarse antes de uso comercial.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de 30B proviene del nombre del modelo y de la model card.
- Idiomas soportados no disponibles en la informacion proporcionada.
- El autor no esta afiliado a NVIDIA ni a Sushi; la marca LayerFit es de NetProjects.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build 2,5-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Sushi (formato trellis): https://github.com/beamivalice/sushi
- oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com

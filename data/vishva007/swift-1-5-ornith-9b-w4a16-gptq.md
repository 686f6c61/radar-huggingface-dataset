# Vishva007/Swift-1.5-Ornith-9B-W4A16-GPTQ

## Resumen

Swift-1.5-Ornith-9B-W4A16-GPTQ es una version cuantizada a 4 bits del modelo multimodal ukisai/Swift-1.5-Ornith-9B, publicado por el usuario Vishva007. Se trata de un derivado de ornith-ai/Ornith-1.5-9B, un modelo de razonamiento eficiente desarrollado por UkisAI que reduce el consumo de tokens de pensamiento en aproximadamente un 33,1 % manteniendo e incluso mejorando la precision en tareas de razonamiento cientifico. La cuantizacion se ha realizado con Intel AutoRound (SignRound) sobre una GPU NVIDIA H200.

El modelo emplea la arquitectura hibrida Qwen3_5ForConditionalGeneration, que combina 24 bloques de atencion lineal GatedDeltaNet con 8 bloques de atencion completa, ademas de un codificador de vision y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. Con 4.108.213.488 parametros reales en safetensors y una ventana de contexto que el autor documenta en 200K tokens, esta pensado para cargas de trabajo de razonamiento, generacion de codigo y uso agentico con herramientas.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de 9B multimodal y con contexto largo en infraestructura de gama media, gracias a la preservacion selectiva en BF16 de las capas sensibles (atencion lineal, vision, MTP y lm_head) y a la exportacion simultanea en tres esquemas de serializacion (AutoRound, GPTQ y compressed-tensors) compatibles con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration hibrida (24 bloques GatedDeltaNet de atencion lineal + 8 bloques de atencion completa + codificador de vision + cabeza MTP) |
| Parametros totales | 4.108.213.488 (segun safetensors del repo cuantizado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 200K tokens (configuracion de servicio documentada por el autor) |
| Tipos de cuantizacion | W4A16 (4 bits en pesos, 16 bits en activaciones), group_size=32, simetrica, con capas sensibles preservadas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con esquema auto_gptq (variantes hermanas en auto_round y llm_compressor/compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido multimodal. El backbone de lenguaje alterna 24 bloques de atencion lineal GatedDeltaNet con 8 bloques de atencion completa, lo que reduce el coste computacional del contexto largo frente a un transformer denso clasico. Incorpora un codificador de vision con 27 bloques de vision transformer y un merger de parches, ademas de una cabeza de prediccion multi-token (MTP) de una capa que habilita decodificacion especulativa nativa. El modelo base Ornith-1.5-9B fue ajustado por UkisAI para reducir el uso de tokens de pensamiento en torno a un 33,1 % con una mejora de +1,52 puntos porcentuales en GPQA-Diamond respecto al modelo base.

La cuantizacion se realizo con Intel AutoRound (SignRoundConfig) sobre una GPU NVIDIA H200, con 1200 iteraciones por bloque, batch_size=2, acumulacion de gradiente de 4 pasos (batch global efectivo de 8), seqlen de 4096 y 512 muestras de calibracion. Se preservaron en BF16 231 modulos sensibles: todas las proyecciones de las capas GatedDeltaNet (in_proj_a, in_proj_b, in_proj_qkv, in_proj_z, out_proj), el codificador de vision y el merger, los 15 tensores de la cabeza MTP y el lm_head; los 128/359 restantes (proyecciones q/k/v/o y gate/up/down de los bloques de atencion completa y MLP) se cuantizaron a INT4. El conjunto de calibracion combino OpenThoughts3-1.2M (35,16 %), OpenCodeReasoning split_0 (21,48 %), UltraData-SFT-Agent-2609 (19,92 %), OpenCodeInstruct (13,67 %) y ultrachat_200k (9,77 %), con todas las secuencias por encima de 4096 tokens y plantillas de chat y trazas de razonamiento intactas.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento eficiente (etiquetas think) y conmutador de thinking mode.
- Razonamiento cientifico y matematico (el modelo base reporta mejoras en GPQA-Diamond).
- Generacion y razonamiento sobre codigo, incluido codigo competitivo con cadena de pensamiento.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) mediante el codificador de vision preservado en BF16.
- Soporte de tool calling y function calling, con parser de herramientas qwen3_xml en vLLM.
- Uso agentico multi-turno, entrenado con trayectorias agenticas y definiciones XML de herramientas.
- Decodificacion especulativa nativa gracias a la cabeza MTP preservada en BF16.
- Capacidades multilingues: no disponible (los idiomas no estan documentados).

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede resolver problemas de nivel GPQA-Diamond con trazas de pensamiento mas cortas, lo que reduce coste y latencia en pipelines de evaluacion cientifica.
- Generacion de codigo en produccion: al soportar tool calling y el parser qwen3_xml, se integra en flujos de CI/CD donde el modelo propone parches, invoca herramientas de compilacion y verifica resultados.
- Agentes autonomos multi-paso: entrenado con trayectorias agenticas y definiciones XML de herramientas, es adecuado para orquestar tareas que requieren varias llamadas encadenadas con contexto largo de hasta 200K tokens.
- Analisis de documentos e imagenes: al ser multimodal, puede extraer informacion de capturas, diagramas o documentos escaneados y razonar sobre ellos en una misma conversacion.
- Atencion al cliente tecnica: la ventana de 200K tokens permite mantener historiales largos y adjuntar documentacion o imagenes de errores en conversaciones multi-turno.
- Revision de codigo y explicacion de repositorios: con contexto largo puede ingerir fragmentos extensos de codigo y razonar sobre dependencias, aunque conviene trocear entradas muy grandes por el coste de atencion.
- Despliegue en infraestructura de gama media: la cuantizacion W4A16 con capas sensibles en BF16 permite servir el modelo en una sola GPU con vLLM, habilitando prototipos y entornos de staging con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible. El autor unicamente cita, para el modelo base ukisai/Swift-1.5-Ornith-9B, una reduccion de aproximadamente el 33,1 % en tokens de pensamiento y una mejora de +1,52 puntos porcentuales en GPQA-Diamond respecto a ornith-ai/Ornith-1.5-9B. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo cuantizado ocupa 11,8 GB; con cache KV en FP8 y contexto de 200K el autor configura gpu-memory-utilization de 0,80 y offloading de KV a CPU de 8 GB, lo que sugiere que en la practica se necesita una GPU con al menos 24-48 GB para contexto largo.
- GPU recomendadas: NVIDIA H200 (usada para la calibracion), A100 80 GB y H100 para despliegues de alta concurrencia con contexto largo; RTX 4090 (24 GB) puede servir para contexto moderado y baja concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090, siempre que se limite la longitud de contexto y se use offloading de KV; en tarjetas de 16 GB el margen es muy ajustado.
- Opciones de despliegue: vLLM >= 0.19.1 (con kernels GPTQ/Marlin o compressed-tensors) y Transformers >= 5.8.1; las variantes hermanas cubren AutoGPTQ y TGI. No se documenta soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible. La configuracion de referencia usa max-num-seqs 16, max-num-active-seqs 8, chunked prefill de 8K tokens y decodificacion especulativa via MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Ornith-9B-W4A16-GPTQ (este) | 4,1B en safetensors | 200K (documentado por el autor) | W4A16 GPTQ/AutoRound | Apache 2.0 | Hugging Face, vLLM |
| ukisai/Swift-1.5-Ornith-9B (base sin cuantizar) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| ornith-ai/Ornith-1.5-9B (modelo origen) | no disponible | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica referencia cuantitativa es la mejora de +1,52 pp en GPQA-Diamond y la reduccion del 33,1 % en tokens de pensamiento del modelo base frente a Ornith-1.5-9B.

## Limitaciones y advertencias

- La cuantizacion W4A16 puede degradar la precision respecto al modelo en BF16; el autor no publica evaluaciones del impacto de la cuantizacion en benchmarks.
- Riesgo de alucinacion inherente a los modelos de razonamiento, especialmente en dominios cientificos y en tool calling con argumentos inventados.
- El modo de pensamiento genera trazas internas que consumen tokens y latencia; el conmutador de thinking mode debe gestionarse en produccion.
- La longitud de contexto de 200K requiere configuracion especifica de vLLM y offloading de KV, lo que incrementa la complejidad operativa y el coste de memoria.
- No se documentan los idiomas soportados, por lo que el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del modelo origen, cuya licencia no se detalla en la informacion disponible.
- El numero de descargas (129) y de likes (1) es bajo, lo que sugiere poca validacion comunitaria del checkpoint cuantizado.
- El repo tiene un tamano de 11,8 GB y depende de versiones muy concretas de vLLM y Transformers; versiones anteriores pueden no cargar los kernels correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/Swift-1.5-Ornith-9B-W4A16-GPTQ
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B
- Modelo origen: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante AutoRound: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-AutoRound
- Variante GPTQ: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-GPTQ
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-LLM-Compressor
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B/blob/main/LICENSE

# OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-LLM-Compressor

## Resumen

Swift-1.5-Ornith-9B-W4A16-LLM-Compressor es una version cuantizada a 4 bits de pesos y 16 bits de activaciones (W4A16) del modelo multimodal ukisai/Swift-1.5-Ornith-9B, publicada por OpenTensorLab. El modelo base es un derivado de ornith-ai/Ornith-1.5-9B, desarrollado por UkisAI, que reduce el uso de tokens de razonamiento en aproximadamente un 33,1% manteniendo e incluso mejorando la precision en GPQA-Diamond (+1,52 puntos porcentuales sobre el modelo base). Se trata, por tanto, de un modelo orientado al razonamiento eficiente, con capacidad de procesamiento de imagen y texto, y con soporte nativo de decodificacion especulativa mediante cabecera MTP.

La cuantizacion se ha realizado con Intel AutoRound (SignRound) sobre una GPU NVIDIA H200, empleando una mezcla de calibracion de 512 muestras y 4096 tokens centrada en razonamiento STEM, codigo competitivo, trayectorias agenticas con herramientas y conversacion general. El resultado se serializa en formato `compressed-tensors`, pensado para su uso con vLLM (kernel Marlin W4A16) y con Transformers. La arquitectura subyacente es hibrida Qwen3.5, combinando atencion lineal GatedDeltaNet con atencion completa, un codificador visual y una cabecera de prediccion multi-token.

La relevancia actual de esta ficha radica en que permite desplegar un modelo de ~9B (4.936 millones de parametros reales en safetensors) con contexto de hasta 200K tokens, capacidades multimodales y razonamiento eficiente en hardware mas modesto que el modelo en BF16, gracias a la preservacion selectiva en BF16 de las capas sensibles (atencion lineal, vision, MTP y lm_head).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration hibrida (24 bloques GatedDeltaNet de atencion lineal + 8 bloques de atencion completa, codificador visual, cabecera MTP) |
| Parametros totales | 4.936.588.784 (~4,94B en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 200K tokens (configuracion de servicio vLLM) |
| Tipos de cuantizacion | W4A16, group_size=32, simetrica; 128/359 capas lineales en INT4, 231 modulos sensibles en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con esquema `compressed-tensors` (`llm_compressor`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida Qwen3.5 que combina 24 bloques de atencion lineal GatedDeltaNet con 8 bloques de atencion completa, ademas de un codificador visual con 27 bloques de vision transformer y un merger de parches, y una cabecera de prediccion multi-token (MTP) de una capa para decodificacion especulativa nativa. Esta mezcla busca reducir el coste computacional del contexto largo manteniendo la calidad de atencion global en las capas criticas.

La cuantizacion se realizo con Intel AutoRound (SignRoundConfig) con 1200 iteraciones por bloque, batch_size=2, acumulacion de gradiente de 4 pasos (batch global efectivo de 8), seqlen de 4096 y 512 muestras de calibracion. La mezcla de calibracion se compone de OpenThoughts3-1.2M (35,16%, razonamiento STEM/matematicas/codigo con etiquetas think), OpenCodeReasoning split_0 (21,48%, codigo competitivo con cadena de razonamiento), UltraData-SFT-Agent-2609 (19,92%, trayectorias agenticas multirretorno y definiciones de herramientas XML), OpenCodeInstruct (13,67%, generacion de codigo directa) y ultrachat_200k (9,77%, conversacion general). Para evitar degradacion, se mantienen en BF16 las proyecciones de atencion lineal GatedDeltaNet, el codificador visual y merger, la cabecera MTP y el lm_head.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento eficiente (etiquetas think), reduciendo el consumo de tokens de razonamiento en ~33,1% respecto al modelo base.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante codificador visual integrado.
- Generacion y razonamiento sobre codigo, incluyendo codigo competitivo y ejecucion guiada por instrucciones.
- Razonamiento matematico y STEM, calibrado sobre trazas de OpenThoughts3 y OpenCodeReasoning.
- Soporte de tool calling y function calling, con parser de herramientas qwen3_xml en vLLM y eleccion automatica de herramienta.
- Capacidades agenticas multirretorno y trayectorias de varios pasos, calibradas con UltraData-SFT-Agent.
- Decodificacion especulativa nativa mediante cabecera MTP preservada en BF16.
- Soporte de contexto largo de hasta 200K tokens con cache KV en FP8 y prefix caching.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multirretorno con contexto largo gracias a su ventana de hasta 200K tokens y a la cache KV en FP8, manteniendo el historial completo de la sesion sin truncamientos agresivos.
- Generacion de codigo en produccion: soporta tool calling con parser qwen3_xml y puede integrarse en pipelines de CI/CD para generar parches, explicar errores o proponer tests, aprovechando su calibracion sobre OpenCodeInstruct y OpenCodeReasoning.
- Asistente de razonamiento STEM: su modo de pensamiento eficiente reduce el coste por consulta en ~33,1% de tokens de razonamiento, lo que lo hace adecuado para tutoria matematica o resolucion de problemas cientificos a escala.
- Agentes autonomos multietapa: la cabecera MTP y el soporte de trayectorias agenticas permiten construir agentes que planifican, invocan herramientas y verifican resultados con menor latencia gracias a la decodificacion especulativa.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios y responder preguntas sobre ellos en un mismo flujo conversacional.
- Despliegue en infraestructura moderada: al estar cuantizado a W4A16 con capas sensibles en BF16, permite servir un modelo multimodal de ~9B en GPUs con menos VRAM que la version BF16, usando vLLM con kernels Marlin.
- Evaluacion de razonamiento con contexto largo: util para tareas de resumen o QA sobre documentos extensos (hasta 200K tokens) con chunked prefill y prefix caching habilitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona, respecto al modelo base, una reduccion de ~33,1% en tokens de pensamiento y una mejora de +1,52 puntos porcentuales en GPQA-Diamond, sin cifras absolutas ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 11,7 GB; con W4A16 y capas sensibles en BF16, se estima un uso de pesos en torno a 9-12 GB, mas cache KV (FP8) y overhead de runtime. Para contexto de 200K se recomienda reservar VRAM adicional o usar offloading de KV a CPU.
- GPU recomendadas: NVIDIA H200 (usada para la calibracion), A100 80GB, H100; para contexto reducido, GPU de 24 GB como RTX 4090 pueden ser suficientes con `--gpu-memory-utilization` ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con contexto corto y cuantizacion adicional, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM >= 0.19.1 (recomendado, con kernels compressed-tensors W4A16 Marlin), Transformers >= 5.8.1; el autor indica que esta variante esta pensada para vLLM. No se mencionan llama.cpp, Ollama ni TGI para este checkpoint concreto (TGI se cita para la variante GPTQ).
- Latencia y throughput: no disponibles. La configuracion de servicio sugerida incluye `--max-num-seqs 16`, `--max-num-active-seqs 8`, `--max-num-batched-tokens 8k`, `--async-scheduling` y `--max-cudagraph-capture-size 256`, orientada a alta concurrencia con contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Ornith-9B-W4A16-LLM-Compressor (este) | ~4,94B | 200K | compressed-tensors W4A16 | apache-2.0 | Multimodal, razonamiento eficiente, MTP |
| Swift-1.5-Ornith-9B-W4A16-AutoRound | mismo base | 200K | auto_round (auto-gptq) | apache-2.0 | Mismos pesos, distinto esquema de serializacion |
| Swift-1.5-Ornith-9B-W4A16-GPTQ | mismo base | 200K | auto_gptq | apache-2.0 | Compatible con vLLM GPTQ/Marlin, TGI y AutoGPTQ |
| ukisai/Swift-1.5-Ornith-9B (base) | ~9B (nominal) | no disponible | BF16 | apache-2.0 | Modelo sin cuantizar; mayor VRAM |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo entrenado con datos web y de codigo, es previsible que herede sesgos de esos corpus.
- Riesgo de alucinacion: no cuantificado; el modo de pensamiento eficiente reduce tokens de razonamiento, lo que podria afectar a la profundidad de verificacion en tareas complejas.
- Limitaciones de contexto o idioma: la ventana de 200K depende de la configuracion de vLLM y del uso de cache KV en FP8; los idiomas soportados no estan documentados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datasets de calibracion.
- Caveats para produccion: requiere vLLM >= 0.19.1 y Transformers >= 5.8.1; el uso de `--trust-remote-code` implica ejecutar codigo del repositorio; la cuantizacion W4A16 puede degradar ligeramente tareas fuera del dominio de calibracion (STEM, codigo, agentes, conversacion).
- El modelo tiene un volumen de descargas muy bajo (108) y un solo like, por lo que su validacion comunitaria es limitada.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-LLM-Compressor
- Variante AutoRound: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-AutoRound
- Variante GPTQ: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-GPTQ
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B/blob/main/LICENSE
- Dataset de calibracion OpenThoughts3: https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M
- Dataset de calibracion OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset de calibracion UltraData-SFT-Agent: https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
- Dataset de calibracion OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset de calibracion ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k

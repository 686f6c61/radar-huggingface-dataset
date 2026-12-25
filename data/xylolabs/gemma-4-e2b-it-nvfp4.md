# Xylolabs/gemma-4-E2B-it-NVFP4

## Resumen

Gemma 4 E2B-it NVFP4 es una version cuantizada en formato NVFP4 del modelo multimodal google/gemma-4-E2B-it, desarrollada por Xylolabs. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, disenada para ejecucion en dispositivos de borde (edge) con soporte nativo de texto, imagen y audio como entrada y texto como salida. La version NVFP4 reduce el tamano de los pesos a 5,79 GB, frente a los 8,01 GB de la version anterior, manteniendo una divergencia KL baja respecto al modelo BF16 (0,0219 en respuestas propias).

El modelo emplea una arquitectura hibrida que intercala atencion local de ventana deslizante con atencion global completa, lo que permite ventanas de contexto de 128K tokens en modelos pequenos de la familia. La cuantizacion NVFP4 aplica precisiones mixtas: nueve de las 35 capas MLP estan en NVFP4 (solo pesos), 26 en FP8, las atenciones y proyecciones por capa en FP8, la tabla de tokens por capa en INT8, y los embeddings principales, la cabeza LM y las torres de vision y audio en BF16.

Su relevancia radica en que representa un build cuantizado compatible con vLLM que conserva la capacidad multimodal (imagen y audio) a un tamano de pesos significativamente reducido, facilitando el despliegue en GPUs de consumo y entornos con restricciones de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion local de ventana deslizante + atencion global intercalada, capa final global) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se debe inferir el tamano de los pesos a partir de este dato) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens en el modelo base E2B (max-model-len configurado a 32.768 en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 (9/35 capas MLP, solo pesos), FP8 (26 capas MLP, atencion y proyecciones por capa), INT8 (tabla de tokens por capa), BF16 (embeddings, LM head, torres de vision y audio) |
| Idiomas soportados | No disponibles (el modelo base Gemma 4 soporta mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B-it emplea una arquitectura de transformer hibrida que intercala capas de atencion local con ventana deslizante y capas de atencion global completa, garantizando que la capa final sea siempre global. Esta diseno combina la eficiencia computacional y baja huella de memoria de un modelo ligero con la capacidad de razonamiento profundo necesaria para tareas complejas. La familia Gemma 4 incluye variantes densas y Mixture-of-Experts (MoE), con tamanos E2B, E4B, 12B, 26B A4B y 31B.

La cuantizacion NVFP4 realizada por Xylolabs aplica precisiones mixtas por capa: las capas MLP alternan entre NVFP4 (solo pesos) y FP8, las proyecciones de atencion y por capa usan FP8, la tabla de tokens por capa usa INT8, y los modulos criticos (embeddings, LM head, torres de vision y audio) permanecen en BF16 para preservar la fidelidad. No se dispone de informacion detallada sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking modes)
- Procesamiento multimodal: entrada de texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio (audio nativo en E2B, E4B y 12B)
- Generacion de codigo y capacidades agenticas mejoradas
- Soporte nativo de function calling / tool calling
- Soporte nativo de rol de sistema (system prompt)
- Capacidades multilingues (mas de 140 idiomas en el modelo base)
- Soporte de agentes autonomos y razonamiento multi-paso
- Compatibilidad con vLLM para inferencia de alto rendimiento

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens (32.768 configurado en el ejemplo de vLLM) e interpretar imagenes enviadas por el usuario, adecuado para soporte tecnico con capturas de pantalla.
- Asistentes de accesibilidad con audio: gracias a la torre de audio nativa en BF16, puede transcribir y comprender audio para aplicaciones de asistencia a personas con discapacidad visual o auditiva.
- Analisis de documentos con imagenes: procesa imagenes de documentos, graficos o diagramas junto con texto para extraer informacion estructurada en pipelines de automatizacion.
- Generacion de codigo en produccion: soporta function calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o sugerencias inline.
- Agentes autonomos en dispositivos de borde: su tamano reducido (5,79 GB) y arquitectura optimizada para edge permiten desplegar agentes multi-paso en laptops o dispositivos con VRAM limitada.
- Clasificacion y moderacion de contenido multimodal: puede analizar texto, imagen y audio para tareas de moderacion en plataformas con requisitos de baja latencia.
- Asistentes de video: el modelo base procesa video como entrada, adecuado para resumen de contenido audiovisual o generacion de descripciones.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL respecto al modelo BF16) y acuerdo top-1:

| Metrica | Valor |
|---|---|
| Tamano de pesos | 5,79 GB |
| KL divergencia (respuestas propias) | 0,0219 |
| KL divergencia (WikiText-2) | 0,0279 |
| KL divergencia (texto retenido, coreano y codigo) | 0,0293 |
| Acuerdo top-1 | 96,5% |
| Preguntas correctas (sobre 7) | 6/7 (BF16: 6/7) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para los pesos en NVFP4, mas overhead de activaciones y cache KV (el modelo base E2B esta disenado para ejecucion en dispositivos de borde)
- GPU recomendadas: NVIDIA H200 (probado por el autor en vLLM 0.35.0); compatible con GPUs que soporten FP8 y NVFP4
- Cabe en consumer GPU: si, en GPUs con al menos 8 GB de VRAM (el tamano de pesos es de 5,79 GB)
- Opciones de despliegue: vLLM (recomendado, deteccion automatica del formato de cuantizacion), transformers; no se menciona soporte de llama.cpp, Ollama o TGI en la informacion disponible
- Latencia y throughput estimados: no disponibles; el autor indica que en una H200 con vLLM 0.35.0 responde preguntas sobre texto, imagenes y sonido y acepta prompts de 20.000 tokens

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B-it NVFP4 (Xylolabs) | No disponible | 128K | Apache 2.0 | Safetensors NVFP4/FP8/INT8/BF16 | Hugging Face, vLLM |
| google/gemma-4-E2B-it (BF16) | No disponible | 128K | Apache 2.0 | Safetensors BF16 | Hugging Face |
| Gemma 4 E4B-it | No disponible | 128K | Apache 2.0 | Safetensors | Hugging Face |
| Gemma 4 12B | No disponible | 256K | Apache 2.0 | Safetensors | Hugging Face |

La comparativa con otros modelos cuantizados de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- La cuantizacion NVFP4 introduce divergencia respecto al modelo BF16 (KL de 0,0219 en respuestas propias, 0,0293 en texto retenido), lo que puede afectar a tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de tasas de alucinacion.
- Los idiomas soportados no estan verificados en esta version cuantizada; el modelo base soporta mas de 140 idiomas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de la licencia de Gemma 4 de Google para el modelo base.
- El despliegue requiere vLLM 0.35.0 o superior para la deteccion automatica del formato de cuantizacion; dejar `--quantization` sin especificar.
- La longitud de contexto maxima practica en el ejemplo de despliegue es de 32.768 tokens, inferior a los 128K del modelo base.
- No se han publicado benchmarks estandar de rendimiento (MMLU, HumanEval, GSM8K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4/blob/main/BENCHMARKS.md
- Precision por tamano (CSV): https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4/blob/main/accuracy-by-size.csv
- Grafico KL medio: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico acuerdo top-1: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4/resolve/main/accuracy-top1-dark.png

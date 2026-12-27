# prithivMLmods/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF

## Resumen
Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF es la distribucion cuantizada en formato GGUF del checkpoint multimodal unificado Uni-Merge-Qwen3.5-9B-DomainMix-16in1, desarrollado por InclusionAI y empaquetado por prithivMLmods. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9,2B) obtenido al fusionar 16 especialistas de codigo abierto (10 generales y 6 verticales, cubriendo tanto LLM como MLLM) sobre la base Qwen/Qwen3.5-9B mediante el metodo CalibFlow con cero reentrenamiento y sin sobrecoste de inferencia.

El modelo resuelve el problema de combinar capacidades muy dispares en un unico checkpoint de tamano manejable: codigo, matematicas, razonamiento, seguimiento de instrucciones, grounding de GUI, salidas estructuradas, OCR, razonamiento espacial, traduccion multilingue, lenguas africanas, VQA clinico, razonamiento espacial embodied y comercio electronico. Segun la model card, alcanza un 101,15% de retencion en Common-8 y absorbe el 99,33% de los especialistas a lo largo de 14 benchmarks.

Es relevante ahora porque ofrece una via practica para desplegar un modelo multimodal de 9B con ventana de contexto de hasta 20.480 tokens en vLLM en BF16, y porque las variantes GGUF con Multi-Token Prediction (MTP) integran decodificacion especulativa directamente en los pesos, acelerando la inferencia local sin necesidad de un modelo draft separado. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto) con soporte de Multi-Token Prediction (MTP); familia Qwen3.5 |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no aparece como MoE en la informacion; fusion de 16 especialistas densos) |
| Longitud de contexto | hasta 20.480 tokens (configuracion vLLM `--max-model-len 20480`); 16K documentados en el benchmark MATH-500 16K |
| Tipos de cuantizacion | GGUF: IQ3_S, IQ3_M, IQ4_NL, IQ4_XS, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_K_M (y variantes adicionales en el repo); checkpoint base en bfloat16 |
| Idiomas soportados | en, zh y multilingue (incluye lenguas africanas evaluadas en AfriMMLU y traduccion en FLORES-200) |
| Licencia | Apache 2.0 (sujeta a licencias upstream, incluidas MIT y CC-BY-4.0) |
| Formato de pesos | safetensors (base en bf16) y GGUF (repo cuantizado, tamano total 87,1 GB) |

## Arquitectura y entrenamiento
El modelo parte de una arquitectura transformer multimodal de la familia Qwen3.5-9B, con capacidad de procesamiento de imagen y texto (pipeline `image-text-to-text`) y una cabeza adicional de Multi-Token Prediction. El metodo de construccion es CalibFlow (`λ_gen=1.0`, esquema de 2 pases), un procedimiento de fusion de modelos que combina 16 especialistas (10 generales y 6 verticales, tanto LLM como MLLM) en un unico checkpoint sin reentrenamiento y sin anadir coste computacional en inferencia. La fusion se apoya en matrices de importancia (imatrix) para calibrar la combinacion de pesos.

La variante GGUF utiliza "MTP repacking": incorpora cabezas de prediccion de multiples tokens futuros en la propia arquitectura del archivo, de modo que la decodificacion especulativa queda integrada en los pesos principales. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento de los especialistas originales, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento general, con mejoras documentadas en BBH y MMLU.
- Generacion y evaluacion de codigo (LiveCodeBench).
- Resolucion de problemas matematicos (GSM8K, MATH-500 a 16K).
- Capacidades de vision: comprension de imagen-texto, VQA, OCR y parsing de documentos (olmOCR-Bench, HR-Bench-4K).
- Grounding de interfaz grafica (ScreenSpot-Pro) y comprension de pantallas.
- Salidas estructuradas: generacion de SQL y datos estructurados.
- Razonamiento espacial y "embodied AI" (EmbSpatial, ZoomBench).
- Razonamiento medico y sanitario con VQA clinico (PathVQA).
- Traduccion multilingue (FLORES-200) y cobertura de lenguas africanas (AfriMMLU).
- Razonamiento de dominio de comercio electronico (Chinese-EcomQA).
- Etiquetas think para modo de razonamiento reflexivo (segun la model card del modelo base, no disponible en la informacion como capacidad confirmada).
- Decodificacion especulativa integrada via MTP en los GGUF.
- Compatibilidad con tool calling / function calling: no disponible de forma explicita en la informacion, aunque la etiqueta `endpoints_compatible` y el uso en vLLM/Transformers sugieren compatibilidad con formatos conversacionales estandar.

## Casos de uso
- Atencion al cliente multimodal: el modelo puede procesar conversaciones multi-turno con contexto de hasta 20.480 tokens y adjuntos de imagen, adecuado para soportes que requieren interpretar capturas o documentos del usuario junto con texto.
- Generacion de codigo asistida en IDE y pipelines CI/CD: soporta generacion de codigo y se integra en vLLM o llama.cpp para autocompletado y revision automatica, con LiveCodeBench como referencia de calidad (38,29 tras la fusion).
- Tutorizacion matematica: el salto documentado en GSM8K (69,75 a 95,38) y MATH-500 16K (51,20 a 81,00) lo hace apto para resolver y explicar problemas paso a paso en contextos escolares o de formacion tecnica.
- Automatizacion de agentes de escritorio: el grounding de GUI (ScreenSpot-Pro: 46,87) permite interpretar capturas de pantalla y decidir acciones de clic o navegacion en entornos controlados.
- Procesado documental y OCR: con olmOCR-Bench en 50,40 y HR-Bench-4K en 78,63, sirve para extraer texto, tablas y diagramas de PDFs e imagenes escaneadas en flujos de digitalizacion.
- Traduccion multilingue en produccion: FLORES-200 en 62,13 y cobertura de lenguas africanas (AfriMMLU 50,00) permiten construir servicios de traduccion de bajo coste con un unico modelo.
- Analisis de imagenes medicas de apoyo: PathVQA 37,30 y etiquetas de dominio clinico/healthcare permiten prototipar asistentes de revision de imagenes de patologia, siempre con supervision humana.
- Consultas analiticas sobre comercio electronico: Chinese-EcomQA (77,46) y generacion SQL lo hacen util para extraer informacion de catalogos y productos multilingues.
- Razonamiento espacial en robots o simuladores: EmbSpatial (81,60) y ZoomBench (51,66) habilitan tareas de navegacion y comprension del entorno en agentes embodied.
- Despliegue local en portatiles o estaciones de trabajo con GPU consumer: las cuantizaciones IQ4_XS (5,4 GB) y Q4_K_M (5,83 GB) caben en GPUs de 8-12 GB de VRAM y permiten ejecutar el modelo via llama.cpp u Ollama.

## Benchmarks y rendimiento

| Benchmark | Base (antes de fusion) | Uni-Merge-16in1 | Diferencia |
|---|---|---|---|
| MMStar | 67,53 | 70,53 | +3,00 |
| MMMU | 57,78 | 60,33 | +2,55 |
| BBH | 52,44 | 53,78 | +1,34 |
| MMBench-EN | 89,90 | 90,60 | +0,70 |
| C-Eval | 77,27 | 77,86 | +0,59 |
| MATH-500 16K | 51,20 | 81,00 | +29,80 |
| GSM8K | 69,75 | 95,38 | +25,63 |
| MMLU | 67,23 | 84,63 | +17,40 |
| LiveCodeBench | 26,86 | 38,29 | +11,43 |
| EmbSpatial | 70,40 | 81,60 | +11,20 |
| Jev-Decisions | 55,40 | 66,50 | +11,10 |
| AfriMMLU | 41,80 | 50,00 | +8,20 |
| HR-Bench-4K | 72,62 | 78,63 | +6,01 |
| ScreenSpot-Pro | 41,75 | 46,87 | +5,12 |
| ZoomBench | 48,70 | 51,66 | +2,96 |
| Chinese-EcomQA | 74,57 | 77,46 | +2,89 |
| FLORES-200 | 60,55 | 62,13 | +1,58 |
| olmOCR-Bench | 49,62 | 50,40 | +0,78 |
| PathVQA | 36,90 | 37,30 | +0,40 |

Nota: los resultados corresponden al checkpoint base en bfloat16; no se han publicado metricas especificas para las variantes GGUF cuantizadas en la informacion disponible. Los agregados reportados son 101,15% de retencion en Common-8 y 99,33% de absorcion global de especialistas.

## Requisitos de hardware
- VRAM estimada en BF16 (checkpoint base): aproximadamente 18,4 GB solo para pesos (9,197B x 2 bytes), mas overhead de KV cache y activaciones; se recomienda una GPU de 24 GB o superior para contexto completo de 20K.
- VRAM estimada en cuantizaciones GGUF:
  - IQ3_S (4,56 GB) / IQ3_M (4,61 GB): cabe en GPUs de 8 GB.
  - Q3_K_M (4,8 GB) / Q3_K_L (5,15 GB): cabe en GPUs de 8 GB.
  - IQ4_XS (5,4 GB) / Q4_K_S (5,49 GB) / IQ4_NL (5,61 GB) / Q4_K_M (5,83 GB): ideal para GPUs de 8-12 GB, recomendado para uso general.
  - Q4_K_XL (7,11 GB): GPU de 12 GB o superior.
  - Q5_K_M (6,67 GB): GPU de 12 GB en adelante.
  - En todos los casos, sumar 1-3 GB para KV cache segun longitud de contexto.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para BF16 y contextos largos; RTX 4090 (24 GB) para BF16 con contexto moderado o GGUF en Q5/Q8; RTX 3080/4070 (10-12 GB) para IQ4_XS/Q4_K_M; RTX 3060 12 GB y GPUs de 8 GB para IQ3/IQ4 de baja calidad.
- Compatibilidad con GPU consumer: si, siempre que se use GGUF cuantizado; el modelo en BF16 cabe en una RTX 4090 solo con contexto reducido.
- Opciones de despliegue: vLLM (BF16, `--max-model-len 20480`), Transformers (`AutoModelForImageTextToText` / `AutoProcessor`), llama.cpp (`llama-cli`), Text Generation Inference, y preset compatible con Ollama al ser GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada. Los GGUF con MTP habilitan decodificacion especulativa integrada, que el autor presenta como aceleracion significativa frente a la decodificacion autoregresiva tradicional, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (este) | 9,2B | 20.480 tokens | Si (imagen-texto) | Apache 2.0 | Fusion de 16 especialistas; MMLU 84,63, GSM8K 95,38, MMStar 70,53 |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Si | Apache 2.0 (segun la base) | Checkpoint base sobre el que se fusiona; cifras de partida en la tabla de benchmarks |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9,2B | 20.480 tokens | Si | Apache 2.0 | Checkpoint BF16 del que deriva esta version GGUF; mismo rendimiento |
| Otras variantes Qwen3.5 cuantizadas en GGUF | ~9B | depende del fork | Si | Apache 2.0 | Alternativas comunitarias sin fusion de 16 especialistas; no disponibles en la informacion |

No se dispone de datos comparativos con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo es una fusion de especialistas; los resultados publicados son del checkpoint base en bfloat16, no de las variantes GGUF cuantizadas. Las cuantizaciones IQ3 y Q3 pueden degradar de forma notable tareas sensibles (matematicas, OCR, VQA clinico).
- Los datos de benchmarks provienen de la model card del autor y no se han verificado de forma independiente en la informacion disponible.
- Riesgo de alucinacion habitual en LLM de 9B, especialmente en dominios verticales (medico, legal, financiero); no debe usarse como sustituto de diagnostico profesional.
- La fusion multilingue del modelo base esta orientada a en y zh; el soporte real en castellano y otras lenguas europeas no esta cuantificado en la informacion.
- Licencia Apache 2.0, pero sujeta a licencias upstream (MIT y CC-BY-4.0) de los especialistas fusionados; es necesario revisar los terminos de cada uno para uso comercial.
- La variante MTP GGUF requiere un runtime de llama.cpp que soporte MTP; en versiones sin soporte se comporta como un GGUF estandar y se pierde la ventaja de decodificacion especulativa.
- El contexto maximo documentado es de 20.480 tokens; a ese tamano el KV cache puede consumir varios GB adicionales y limitar el despliegue en GPUs de 8-12 GB.
- La etiqueta `endpoints_compatible` indica compatibilidad con endpoints conversacionales, pero no se documenta de forma explicita el soporte de tool calling ni de agentes multi-paso; conviene validarlo antes de usarlo en produccion.
- El modelo se ha evaluado en 14 benchmarks, pero no se reportan metricas de seguridad, sesgo o robustez adversarial; en dominios medicos o de comercio electronico se recomienda revision humana.

## Enlaces
- Hugging Face (repo GGUF): https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Hugging Face (checkpoint base BF16): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Paper (arXiv): https://arxiv.org/abs/2612.38977
- Modelo base de la familia: https://huggingface.co/Qwen/Qwen3.5-9B (referencia indirecta en la model card)

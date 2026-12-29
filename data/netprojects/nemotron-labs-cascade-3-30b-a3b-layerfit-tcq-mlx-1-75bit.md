# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit

## Resumen
Este repositorio contiene una cuantización de 1,75 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, orientada a Macs con Apple Silicon. Lo publica el usuario netprojects y emplea la técnica LayerFit TCQ (trellis-coded quantization) para comprimir los pesos de los expertos MoE, reduciendo el tamaño de descarga a 9,1 GB. El modelo base es un mixture-of-experts de 30B parámetros totales con unos 3B activos por token, diseñado por NVIDIA para coding agéntico, uso de herramientas y razonamiento, con una ventana de contexto de 1M de tokens.

La relevancia de esta build radica en que permite ejecutar un modelo de 30B en Macs de 16 GB de memoria con prompts cortos, algo impracticable con pesos en BF16 o cuantizaciones de mayor precisión. La decodificación TCQ empaqueta varios pesos por trellis en lugar de cuantizarlos individualmente, de modo que a 1,75 bits por peso se mantiene una fidelidad alta frente al original: según el autor, coincide en el 91,8% de los siguientes tokens en respuestas propias y obtiene 186 aciertos sobre 200 preguntas de GSM8K. El repositorio incluye el decodificador `cascade_trellis.py`, por lo que requiere `--trust-remote-code` en mlx-lm u oMLX.

La build está pensada para inferencia local en Apple Silicon exclusivamente: no funciona en GPU NVIDIA, AMD, LM Studio, Ollama ni llama.cpp. Para esas plataformas el autor publica ficheros GGUF alternativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida `nemotron_h` (atención + capas Mamba + capas expertas); 128 expertos en cada una de las 23 capas expertas |
| Parámetros totales | 30B (modelo base Nemotron-Labs-Cascade-3-30B-A3B) |
| Parámetros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | 1,75 bits por peso en capas expertas mediante LayerFit TCQ (trellis-coded quantization); 8 bits en atención, Mamba, expertos compartidos, embeddings y capa de salida; BF16 en routers y normalizaciones |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (licencia `other` en el campo de Hugging Face) |
| Formato de pesos | MLX safetensors con decodificador personalizado (`cascade_trellis.py`), formato STQ |
| Tamaño del repositorio | 9,1 GB |
| Librería | mlx / mlx-lm |
| Hardware objetivo | Apple Silicon (macOS) |
| Revisiones del modelo base | `69f8b672` |

## Arquitectura y entrenamiento
El modelo base Cascade 3 de NVIDIA es un transformer mixture-of-experts con capas Mamba intercaladas, 30B parámetros totales y aproximadamente 3B activos por token. Cada una de las 23 capas expertas contiene 128 expertos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si hubo etapas de RLHF o DPO en la model card disponible.

La cuantización de este repositorio aplica LayerFit TCQ: los pesos de cada experto se codifican conjuntamente a lo largo de un trellis a 1,75 bits por peso, usando el texto que realmente se enruta a ese experto durante la calibración. El decodificador desempaqueta únicamente los expertos que necesita cada prompt dentro de la propia multiplicación, aprovechando las unidades matriciales de la GPU en chips M5 y una ruta alternativa en Macs anteriores. Atención, Mamba, expertos compartidos, embeddings y capa de salida se mantienen a 8 bits; routers y normalizaciones en BF16. El formato STQ y la herramienta de redondeo provienen del proyecto Sushi (MIT). La receta completa está en `layerfit-recipe.json`.

## Capacidades
- Generación de texto conversacional con plantilla de chat y modo de razonamiento activado por defecto (etiquetas think); puede desactivarse con `enable_thinking=False`.
- Razonamiento multi-paso y resolución de problemas matemáticos (verificado en GSM8K).
- Generación de código y tareas de coding agéntico.
- Tool calling y function calling, compatible con el servidor OpenAI de mlx-lm (`mlx_lm.server`).
- Soporte de agentes y razonamiento multi-paso según el diseño del modelo base.
- Capacidades multilingües: no disponible en la información proporcionada.
- Inferencia local en Apple Silicon mediante mlx-lm y oMLX, con servidor compatible con la API de OpenAI.

## Casos de uso
- Asistente de programación local en Mac: el modelo genera código y mantiene conversaciones multi-turno con hasta 1M tokens de contexto, adecuado para revisar repositorios completos sin salir del equipo.
- Agentes de tool calling en local: a través de `mlx_lm.server` y su API compatible con OpenAI, se puede conectar a clientes que usen function calling para tareas como consultas a bases de datos o automatización de APIs.
- Desarrollo con privacidad de datos: al ejecutarse en Apple Silicon sin salida a la nube, encaja en flujos donde el código o los documentos no pueden abandonar el equipo.
- Prototipado experimental en equipos de 16 GB: permite probar un modelo MoE de 30B en Macs modestas con prompts cortos, cómodo para validar ideas antes de escalar a hardware mayor.
- Razonamiento matemático asistido: los resultados en GSM8K (186/200) lo hacen útil para resolver problemas escolares o de ingeniería con traza de razonamiento visible.
- Documentación técnica y resúmenes: la ventana de 1M tokens permite procesar manuales extensos o documentación de APIs en una única pasada.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir el impacto de TCQ frente a las builds de 2,5 bits del mismo autor en tareas de texto, código y matemáticas.

## Benchmarks y rendimiento

| Métrica | 1,75-bit LayerFit TCQ (esta build) | 2-bit LayerFit | 2,5-bit LayerFit TCQ | 2,5-bit LayerFit |
|---|---|---|---|---|
| Tamaño | 9,1 GB | 11,5 GB | 11,4 GB | 13,4 GB |
| Coincidencia de siguiente token (respuestas propias) | 91,8% | 91,2% | 94,1% | 93,7% |
| Coincidencia de siguiente token (documentos) | 82,4% | 81,9% | 86,8% | 85,8% |
| KL en respuestas propias | 0,073 | 0,090 | 0,036 | 0,046 |
| KL en documentos | 0,208 | 0,221 | 0,114 | 0,142 |
| GSM8K (50 preguntas) | 47/50 | 47/50 | 47/50 | 47/50 |

Mediciones del autor en un MacBook Pro M5 Max (128 GB) del 19 al 21 de diciembre de 2026 frente a los pesos BF16 de NVIDIA en MLX. En 200 preguntas de GSM8K la build de 1,75 bits obtiene 186 aciertos. No se han publicado resultados de benchmarks del modelo base frente a terceros en la información disponible.

## Requisitos de hardware
- Memoria pico del autor: 9,5 GB con prompt corto, 11,1 GB con 512 tokens y 12,6 GB con 4096 tokens en un M5 Max; Macs anteriores a M5 suben hasta aproximadamente 14 GB con prompts largos.
- Pensado para Macs con Apple Silicon a partir de 16 GB de memoria; con 18 GB o más el autor recomienda la build de 2,5 bits LayerFit TCQ.
- Velocidad reportada: aproximadamente 140 tokens por segundo generando y 3.500 tokens por segundo leyendo un prompt de 4.096 tokens en un MacBook Pro M5 Max.
- No funciona en GPU NVIDIA, AMD, LM Studio, Ollama ni llama.cpp; para esas plataformas el autor ofrece ficheros GGUF.
- Despliegue con mlx-lm (`mlx_lm.chat` o `mlx_lm.server`) u oMLX, ambos con Trust Remote Code activado.
- No se dispone de estimaciones de VRAM en GPUs discretas porque el formato no es ejecutable en ellas.

## Comparativa con modelos similares

| Build | Tamaño | Bits | Coincidencia de token (propia) | KL (propia) | Requiere código remoto | Licencia |
|---|---|---|---|---|---|---|
| 1,75-bit LayerFit TCQ (esta) | 9,1 GB | 1,75 | 91,8% | 0,073 | Sí | OpenMDW 1.1 |
| 2-bit LayerFit | 11,5 GB | 2 | 91,2% | 0,090 | No | OpenMDW 1.1 |
| 2,5-bit LayerFit TCQ | 11,4 GB | 2,5 | 94,1% | 0,036 | Sí | OpenMDW 1.1 |
| 2,5-bit LayerFit | 13,4 GB | 2,5 | 93,7% | 0,046 | No | OpenMDW 1.1 |
| GGUF del mismo autor (para llama.cpp/Ollama/LM Studio) | No disponible | No disponible | No disponible | No disponible | No disponible | OpenMDW 1.1 |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias
- Solo ejecutable en Apple Silicon; las builds GGUF del mismo autor cubren NVIDIA, AMD y el ecosistema llama.cpp, pero no este repositorio.
- Requiere `--trust-remote-code` en mlx-lm u oMLX, porque el decodificador `cascade_trellis.py` no está integrado en la librería estándar; esto implica ejecutar código del repositorio.
- Con 1,75 bits es la build menos fiel de la familia: la coincidencia en documentos baja al 82,4% y el KL en documentos es 0,208, notablemente peor que en la versión de 2,5 bits (0,114).
- Con 18 GB de memoria o más, el autor recomienda usar la build de 2,5 bits para mayor fidelidad.
- La ventana de 1M tokens es teórica; en Macs de 16 GB el consumo crece con la longitud del prompt y el modelo está destinado a prompts cortos.
- Riesgo de alucinación inherente al modelo base; no se documentan en la información disponible sesgos específicos ni evaluaciones de seguridad más allá de las notas de NVIDIA incluidas en la licencia.
- Idiomas soportados no verificados en la model card; los benchmarks se limitan a inglés.
- La licencia OpenMDW 1.1 permite redistribución bajo los mismos términos, pero conviene revisar `LICENSE` y `NOTICE` para condiciones de uso comercial y las notas de sesgo, explicabilidad, privacidad y seguridad de NVIDIA.
- LayerFit es marca registrada de NetProjects; el autor del repositorio no es NVIDIA.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Revisiones del modelo base usadas en la build: `69f8b672` y commit [39e6b2a](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/commit/39e6b2a13da5389420ba7d3f1c2eb7200c2f1a1f)
- Proyecto LayerFit (receta y créditos): https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Proyecto Sushi (formato STQ): https://github.com/beamivalice/sushi
- oMLX: https://github.com/jundot/omlx
- Builds hermanas: [2,5-bit LayerFit](https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit), [2,5-bit LayerFit TCQ](https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit), [2-bit LayerFit](https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit), [GGUF](https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF)

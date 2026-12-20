# Xylolabs/GLM-4.7-Flash-MLX-8bit

## Resumen
GLM-4.7-Flash-MLX-8bit es una cuantización en 8 bits del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería MLX (mlx-lm). Se trata de un modelo de generación de texto de tipo Mixture-of-Experts (la tag `glm4_moe_lite` indica arquitectura MoE variante "lite" de la familia GLM-4), cuantizado con cuantización afín de 8 bits con grupo de 64 y normas/escalas/sesgos en BF16.

El modelo base pertenece a la familia GLM-4.7 de Zhipu AI (zai-org), orientada a conversación y generación de texto, y esta versión cuantizada reduce el peso a 31,8 GB para hacer viable la inferencia en equipos con memoria unificada de 48 GB en adelante, con una ventana de contexto operativa de 32K según la tabla de hardware del autor. La relevancia actual radica en que permite ejecutar localmente en Mac un modelo MoE grande con pérdida de calidad muy contenida: KL media de 0,0307 y acuerdo top-1 del 93,69% en WikiText-2 frente a la referencia BF16.

La ficha se basa en la información pública de la model card; los datos no publicados (idiomas, parámetros exactos, benchmarks de tareas) se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `glm4_moe_lite` (familia GLM-4.7 de zai-org) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit affine, grupo g=64, normas/escalas/sesgos en BF16; existe versión 4-bit (OBS) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo es una cuantización del checkpoint `zai-org/GLM-4.7-Flash` (revisión `7dd20894`), identificado en las etiquetas como `glm4_moe_lite`, lo que apunta a una arquitectura Mixture-of-Experts de la familia GLM-4. No se dispone de detalles sobre el número de expertos, la dimensión de las capas, el número total de tokens de entrenamiento ni la composición del dataset, ya que la model card de esta cuantización no los incluye.

El proceso de cuantización aplica cuantización afín de 8 bits con tamaño de grupo 64 y mantiene las normas, escalas y sesgos en BF16. El autor reporta métricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,030652 y acuerdo top-1 del 93,69% en WikiText-2, y KL de 0,051276 con acuerdo top-1 del 94,25% en prosa reservada (held-out). La versión 4-bit (OBS) del mismo autor obtiene KL de 0,0585 y 91,48% top-1 en WikiText-2, y 0,0625 y 92,36% en held-out.

## Capacidades
- Generación de texto y conversación (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: capacidad esperable por la familia GLM-4.7, aunque no se documenta en esta model card (no disponible).
- Generación de código: no documentada en esta ficha (no disponible).
- Tool calling / function calling: no documentado en esta model card (no disponible).
- Soporte de agentes y razonamiento multi-paso: no documentado en esta model card (no disponible).
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no documentadas en esta model card (no disponible).
- Ejecución local en Apple Silicon vía MLX (`mlx_lm.generate`).

## Casos de uso
- Asistente local en Mac con 48 GB o más de memoria unificada: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.chat` para conversación general sin depender de la nube, aprovechando que el peso de 31,82 GB cabe en 48 GB con contexto de 32K.
- Desarrollo y pruebas offline en portátiles Apple Silicon: usar el modelo como banco de pruebas para prompts, evaluación de respuestas y prototipos de aplicaciones conversacionales antes de desplegar en servidor.
- Generación de texto en documentos largos: la ventana de 32K permite resumir, reescribir o analizar documentos de decenas de miles de tokens en una sola pasada.
- Evaluación de cuantizaciones: comparar la salida del 8-bit (KL 0,0307) frente al 4-bit (KL 0,0585) para elegir el equilibrio calidad/memoria en un pipeline concreto.
- Investigación en privacidad y confidencialidad de datos: al ejecutarse localmente, permite procesar texto sensible sin enviarlo a servicios externos.
- Integración en herramientas de línea de comandos y scripts: la API de mlx-lm permite invocar el modelo desde scripts Python para tareas de generación por lotes.

## Benchmarks y rendimiento
El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Modelo | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (este modelo) | 31,82 GB | 0,030652 | 93,69% | 0,051276 | 94,25% |
| Xylolabs MLX 4-bit (OBS) | 18,38 GB | 0,058462 | 91,48% | 0,062533 | 92,36% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 31,82 GB de pesos; el autor indica que cabe en equipos con 48 GB de memoria unificada en adelante.
- GPU recomendadas: Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra); no es un formato para GPU NVIDIA/AMD.
- Cabe en consumer GPU: no aplica; está pensado para Apple Silicon con memoria unificada de 48 GB o más.
- Opciones de despliegue: `mlx_lm` (ml-explore/mlx-lm); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles.
- Tabla de hardware del autor:

| Hardware | Memoria unificada | Modelo | Contexto |
|---|---:|---|---:|
| MacBook Pro / Mac mini | 48 GB | GLM-4.7-Flash-MLX-8bit | 32K |
| MacBook Pro / Mac Studio | 64 GB | GLM-4.7-Flash-MLX-8bit | 32K |
| Mac Studio | 128 GB | GLM-4.7-Flash-MLX-8bit | 32K |
| Mac Studio Ultra | 256 GB | GLM-4.7-Flash-MLX-8bit | 32K |

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | KL WikiText-2 | Top-1 WikiText-2 | Licencia | Plataforma |
|---|---:|---|---:|---:|---|---|
| GLM-4.7-Flash-MLX-8bit (este) | 31,82 GB | 8-bit affine g=64 | 0,0307 | 93,69% | MIT | Apple Silicon (MLX) |
| GLM-4.7-Flash-MLX-4bit (Xylolabs) | 18,38 GB | 4-bit OBS | 0,0585 | 91,48% | MIT | Apple Silicon (MLX) |
| zai-org/GLM-4.7-Flash (BF16) | no disponible | BF16 | referencia | referencia | no disponible en esta ficha | multiplataforma |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al ser una cuantización del modelo base, hereda los sesgos de zai-org/GLM-4.7-Flash, que no se detallan aquí.
- Riesgo de alucinación: no evaluado en la información disponible; la cuantización introduce una pérdida medible (KL 0,0307 en WikiText-2) que puede afectar a tareas sensibles a la precisión.
- Limitaciones de contexto o idioma: contexto operativo de 32K según el autor; los idiomas soportados no están especificados.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; conviene verificar la licencia del modelo base zai-org/GLM-4.7-Flash, no incluida en esta ficha.
- Caveats para producción: formato MLX exclusivo para Apple Silicon; no hay soporte documentado para vLLM, llama.cpp ni TGI. El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La model card no documenta capacidades de tool calling, agentes, visión ni modo thinking; no asumirlas sin verificar el modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Versión 4-bit: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/glm-4.7-flash-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq

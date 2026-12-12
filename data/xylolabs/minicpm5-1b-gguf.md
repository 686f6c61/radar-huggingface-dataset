# Xylolabs/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es la versión cuantizada en formato GGUF del modelo MiniCPM5-1B, desarrollado originalmente por OpenBMB y empaquetado por Xylolabs para su uso con llama.cpp. Se trata de un modelo de lenguaje conversacional de aproximadamente 1.080 millones de parámetros (1,08 B), lo que lo sitúa en la categoría de modelos ultraligeros diseñados para ejecutarse en hardware de consumo, incluso en dispositivos con recursos muy limitados.

El modelo resuelve el problema de desplegar capacidades conversacionales en entornos donde no hay acceso a GPU de datacenter: portátiles, mini-PC, sistemas embebidos o despliegues de borde. Al ofrecer cuantizaciones que van desde BF16 (2,17 GB) hasta IQ2_XXS (0,39 GB), permite elegir el equilibrio entre calidad y huella de memoria según el hardware disponible.

La relevancia actual del modelo radica en su licencia Apache-2.0, que permite uso comercial sin restricciones, y en la disponibilidad de una amplia matriz de cuantizaciones con métricas de fidelidad publicadas (KL divergence, top-1 agreement) frente al modelo BF16 de referencia. El repositorio acumula cerca de 9.900 descargas, lo que indica una adopción significativa en la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles específicos no disponibles en la información proporcionada) |
| Parámetros totales | 1.080.632.832 (1,08 B) |
| Parámetros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de ejecución con `-c 32768`) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, Q3_K_S, IQ3_XS, IQ3_XXS, IQ3_M, IQ3_S, IQ2_M, IQ2_XXS, IQ2_S, IQ2_XS |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base MiniCPM5-1B más allá de que se trata de un transformer de 1,08 B de parámetros. El repositorio GGUF incluye referencias a cuatro artículos en arXiv (2506.07900, 2602.09003, 2512.16649, 2604.13016), lo que sugiere que el modelo base se apoya en innovaciones técnicas publicadas, pero los detalles concretos de dichos papers no están disponibles en la información proporcionada.

Respecto al entrenamiento, no se especifican el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es `openbmb/MiniCPM5-1B`, y la versión GGUF es una cuantización del mismo realizada por Xylolabs, que aplica su propia metodología de cuantización mixta (etiquetada como "MIX") para preservar la fidelidad respecto a los logits BF16. La model card documenta métricas de divergencia KL y acuerdo top-1 por cada cuantización, lo que constituye una innovación destacable en transparencia de cuantización.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- Ejecución con llama.cpp a partir de la versión b12847, con soporte de decodificación con `--min-p 0`.
- Capacidad de operar con ventanas de contexto de hasta 32.768 tokens según el ejemplo de ejecución documentado.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local en portátil: con la cuantización MIX-Q4_K_M (0,688 GB), el modelo cabe holgadamente en la RAM de cualquier portátil moderno y permite mantener conversaciones multi-turno con contexto de hasta 32.768 tokens sin conexión a internet.

- Despliegue en dispositivos de borde: las cuantizaciones IQ2_XXS (0,389 GB) e IQ2_M (0,460 GB) permiten ejecutar el modelo en Raspberry Pi, routers o mini-PC con menos de 1 GB de RAM disponible, habilitando asistentes de voz o texto en entornos sin conectividad.

- Prototipado rápido de aplicaciones de chat: gracias a su licencia Apache-2.0 y a la compatibilidad con endpoints, se puede desplegar como servicio de inferencia en un contenedor Docker con llama.cpp server para validar flujos conversacionales antes de escalar a modelos mayores.

- Filtrado y clasificación de texto en pipelines: el modelo puede utilizarse para tareas de moderación, etiquetado o resumen de textos cortos en entornos con restricciones de memoria, donde un modelo de 1 B es suficiente y un modelo de 7 B no cabría.

- Generación de texto en herramientas de escritorio: integración en editores, clientes de correo o asistentes de productividad que necesiten sugerencias de texto sin enviar datos a la nube, preservando la privacidad del usuario.

- Educación e investigación: el modelo sirve como banco de pruebas para estudiar el impacto de distintas cuantizaciones en la calidad de salida, ya que la model card publica métricas de KL y top-1 para cada nivel de cuantización, permitiendo reproducir experimentos de compresión.

- Chatbot embebido en aplicaciones móviles: con cuantizaciones de 0,4-0,7 GB, es viable incluirlo en apps Android o iOS mediante bindings de llama.cpp, ofreciendo asistencia conversacional offline.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar como MMLU, HumanEval o GSM8K. Sin embargo, sí incluye una tabla de fidelidad de cuantización frente al modelo BF16, que se reproduce parcialmente a continuación:

| Cuantización | Tamaño (bytes) | KL media | Wiki top-1 | Chat top-1 | Retención ítems BF16 |
|---|---|---|---|---|---|
| BF16 | 2.166.553.216 | 0,0000 | 100,000 % | 100,000 % | 2/2 |
| Q8_0 | 1.153.137.728 | 0,0013 | 97,270 % | 98,235 % | 2/2 |
| MIX-Q6_K | 891.833.408 | 0,0042 | 95,471 % | 96,594 % | 2/2 |
| MIX-Q4_K_M | 688.061.504 | 0,0314 | 89,108 % | 91,393 % | 2/2 |
| MIX-IQ4_NL | 666.133.568 | 0,0425 | 87,735 % | 89,680 % | 2/2 |
| MIX-IQ4_XS | 638.927.936 | 0,0469 | 86,696 % | 89,350 % | 2/2 |
| MIX-Q3_K_M | 582.894.400 | 0,1620 | 76,706 % | 79,828 % | 2/2 |
| MIX-IQ3_XS | 533.401.408 | 0,2858 | 70,108 % | 74,363 % | 2/2 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde ~0,4 GB (IQ2_XXS) hasta ~2,2 GB (BF16), incluyendo overhead del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; para cuantizaciones Q4 o inferiores, una GPU integrada o incluso CPU es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (versión b12847 o superior), y por compatibilidad de formato GGUF, también Ollama, llama-cpp-python y otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño reducido (1,08 B parámetros), se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad que permitan una comparación rigurosa con modelos de la misma categoría. A continuación se ofrece una comparación basada en características estructurales conocidas:

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B (este) | 1,08 B | 32.768 tokens | Apache-2.0 | GGUF, safetensors | Hugging Face |
| Qwen2.5-1.5B | 1,5 B | 32.768 tokens | Apache-2.0 | GGUF, safetensors | Hugging Face |
| Llama 3.2-1B | 1,24 B | 128.000 tokens | Llama 3.2 Community | GGUF, safetensors | Hugging Face |
| SmolLM2-1.7B | 1,7 B | 8.192 tokens | Apache-2.0 | GGUF, safetensors | Hugging Face |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: como todo modelo de lenguaje de 1 B de parámetros, la tasa de alucinación es previsiblemente alta en tareas que requieren conocimiento factual extenso; no se han publicado evaluaciones específicas de fidelidad factual.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo en la información proporcionada; se recomienda auditar el modelo antes de usarlo en producción con poblaciones diversas.
- Limitaciones de idioma: los idiomas soportados no están especificados; la ausencia de esta información impide garantizar un rendimiento adecuado fuera del inglés o el chino.
- Contexto: aunque se documenta un contexto de 32.768 tokens en el ejemplo de ejecución, no se especifica si el modelo base fue entrenado con esa longitud o si se trata de una extensión; la calidad en contextos largos no está evaluada.
- Cuantizaciones por debajo de 4,5 bits por peso: la propia model card advierte que estas versiones (Q3, IQ3, IQ2) están pensadas para entornos con memoria muy limitada y pierden fidelidad de forma notable (KL media de 0,16 a 0,29 frente a 0,03 en Q4_K_M).
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero el usuario debe verificar que el modelo base `openbmb/MiniCPM5-1B` mantiene la misma licencia y que no existen restricciones adicionales en los papers referenciados.
- Producción: no se han publicado evaluaciones de robustez, seguridad ni jailbreak; se recomienda implementar filtros de salida y monitorización antes de desplegar en aplicaciones de cara al usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de la metodología de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper arXiv 2506.07900: https://arxiv.org/abs/2506.07900
- Paper arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- Paper arXiv 2512.16649: https://arxiv.org/abs/2512.16649
- Paper arXiv 2604.13016: https://arxiv.org/abs/2604.13016

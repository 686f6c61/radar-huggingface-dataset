# sankesshu/Qwen2.5-1.5B-Instruct-GGUF

## Resumen

Qwen2.5-1.5B-Instruct-GGUF es una cuantización en formato GGUF del modelo Qwen2.5-1.5B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y empaquetado por el usuario sankesshu. Se trata de un modelo de lenguaje causal de 1.540 millones de parámetros (1.310 millones sin contar los embeddings) afinado por instrucciones, pensado para generación de texto conversacional y despliegue local en hardware modesto gracias al formato GGUF y a sus múltiples niveles de cuantización.

El modelo base pertenece a la familia Qwen2.5, que cubre desde 0,5 hasta 72 mil millones de parámetros. Esta variante de 1,5B incorpora mejoras en conocimiento, código, matemáticas, seguimiento de instrucciones y generación de salidas estructuradas (JSON) respecto a Qwen2. La ventana de contexto completa es de 32.768 tokens con generación de hasta 8.192 tokens, y el modelo declara soporte para más de 29 idiomas, aunque la model card de esta cuantización solo etiqueta el inglés.

Es relevante ahora porque permite ejecutar un modelo conversacional con contexto largo en CPU o en GPUs de consumo mediante llama.cpp, con licencia Apache 2.0 que facilita el uso comercial. El repositorio ocupa 13,3 GB e incluye varias cuantizaciones (q2_K a q8_0), lo que ofrece un abanico amplio de compromisos entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV en atención y embeddings ligados (tied word embeddings) |
| Parametros totales | 1.540 millones (1.777.088.000 segun safetensors); 1.310 millones sin embeddings |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens completos; generacion de hasta 8.192 tokens |
| Tipos de cuantizacion | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0 |
| Idiomas soportados | La familia Qwen2.5 declara mas de 29 idiomas; esta cuantizacion solo etiqueta "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 28 capas, atención con Grouped Query Attention (12 cabezas para Q y 2 para KV), RoPE para codificación posicional, activación SwiGLU, normalización RMSNorm y sesgos en las proyecciones QKV. Los embeddings de entrada y salida están ligados, lo que reduce el recuento de parámetros efectivos a 1.310 millones excluyendo la matriz de embeddings.

El modelo base pasó por pretraining y post-training (afinado por instrucciones). La familia Qwen2.5 declara mejoras específicas en conocimiento, código y matemáticas gracias a modelos expertos especializados en esos dominios, además de mejor seguimiento de instrucciones, generación de textos largos (más de 8K tokens), comprensión de datos estructurados y generación de JSON. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO de forma explícita. Esta cuantización concreta no introduce cambios arquitectónicos: solo convierte los pesos a GGUF en distintos niveles de precisión.

## Capacidades

- Generación de texto conversacional multi-turno con rol de asistente.
- Razonamiento y respuesta a instrucciones, con mejor seguimiento que Qwen2.
- Generación de código y resolución de problemas matemáticos (mejorados en la familia Qwen2.5).
- Generación de salidas estructuradas, especialmente JSON, y comprensión de tablas y datos estructurados.
- Generación de textos largos de más de 8K tokens.
- Soporte multilingüe declarado a nivel de familia (más de 29 idiomas, incluidos chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, entre otros); esta cuantización solo etiqueta inglés.
- Mayor robustez frente a diversidad de system prompts, útil para role-play y configuración de condiciones en chatbots.
- Compatible con endpoints (tag `endpoints_compatible`) y con el modo conversacional de llama.cpp.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Chatbot local en hardware de consumo: con cuantizaciones q4_K_M o q5_K_M el modelo cabe en GPUs de 4-8 GB de VRAM o incluso en CPU, permitiendo asistentes conversacionales sin conexión gracias a sus 32K tokens de contexto.
- Asistente de documentación técnica: la ventana de 32.768 tokens permite introducir manuales extensos y formular preguntas sobre ellos en una sola pasada.
- Generación de JSON para pipelines: su capacidad declarada de producir salidas estructuradas lo hace adecuado para extraer campos de texto libre y alimentar APIs o bases de datos.
- Prototipado rápido de aplicaciones LLM: al ser un modelo pequeño con licencia Apache 2.0, sirve para validar flujos de agentes y prompts antes de escalar a modelos mayores.
- Educación y demos interactivas: ejecutable en portátiles mediante llama.cpp u Ollama, permite desplegar tutores conversacionales o demos en ferias sin infraestructura cloud.
- Preprocesamiento y clasificación de texto: tareas de resumen, etiquetado y reescritura en lote donde el coste por token importa y la latencia no es crítica.
- Role-play y configuración de personajes: la robustez frente a system prompts diversos facilita implementar chatbots con personalidad definida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 y a la documentación de cuantización de Qwen para consultar evaluaciones detalladas, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otras) para esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,2 GB con q2_K, 1,2-1,6 GB con q4_K_M, 1,5-2 GB con q5_K_M, 1,8-2,2 GB con q6_K y 2-2,5 GB con q8_0, sumando overhead de contexto KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque las GPUs de gama alta quedan sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU discretas modernas e incluso en iGPUs con memoria unificada; también es viable en CPU pura.
- Opciones de despliegue: llama.cpp (recomendado por la model card), Ollama, LM Studio, y servidores compatibles con endpoints; vLLM y TGI no consumen GGUF de forma nativa sin conversión.
- Latencia y throughput: no se proporcionan cifras concretas en la información disponible; la model card remite a la tabla de speed benchmark de Qwen para datos de referencia del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (este, GGUF) | 1,54B | 32.768 | Apache 2.0 | GGUF | Cuantizaciones q2_K a q8_0; orientado a despliegue local |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Menor calidad pero aún más ligero; misma familia |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 | safetensors, GGUF | Mayor calidad a costa de más VRAM; misma familia |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Contexto mayor pero licencia con restricciones comerciales |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos de 1,5B: la capacidad de conocimiento factual es limitada y puede inventar datos con seguridad aparente.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el modelo hereda los del corpus de entrenamiento de Qwen2.5, con posible sesgo cultural y lingüístico hacia el chino y el inglés.
- Limitación de idioma en esta cuantización: aunque la familia declara más de 29 idiomas, la model card de este repositorio solo etiqueta inglés, por lo que el rendimiento en castellano no está garantizado.
- Contexto efectivo: aunque soporta 32.768 tokens, la calidad en contextos muy largos puede degradarse en un modelo de este tamaño.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene conservar los avisos de licencia y citar el trabajo original.
- Repositorio de terceros: la cuantización la mantiene el usuario sankesshu, no el equipo Qwen; no hay garantías de mantenimiento ni verificación oficial de los pesos.
- Sin soporte documentado de tool calling ni de modo de razonamiento extendido, lo que limita su uso en pipelines de agentes complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sankesshu/Qwen2.5-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Cuantización oficial GGUF de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Guía de llama.cpp para Qwen: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Benchmarks de cuantización: https://qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp

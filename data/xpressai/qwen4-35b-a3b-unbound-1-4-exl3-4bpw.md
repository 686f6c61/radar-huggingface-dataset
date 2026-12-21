# XpressAI/Qwen4-35B-A3B-Unbound-1.4-exl3-4bpw

## Resumen

Qwen4-35B-A3B-Unbound-1.4-exl3-4bpw es una cuantización EXL3 a 4 bits por peso (4bpw) del fine-tune Unbound 1.4 de nokeep labs sobre el modelo base Qwen4-35B-A3B, publicado por el usuario XpressAI en Hugging Face. El modelo original es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales, de los cuales se activan aproximadamente 3.000 millones por token, e incorpora una cabeza de predicción multi-token para decodificación especulativa.

El fine-tune Unbound 1.4 se centra en eliminar los rechazos del modelo base ante solicitudes legítimas y en corregir problemas cotidianos: derivas de idioma o de alfabeto en las respuestas, razonamiento excesivo que consume la respuesta antes de llegar a la conclusión, fallos en llamadas a herramientas y comportamiento invasivo en roleplay. Según la model card, sobre pruebas emparejadas en BF16 los rechazos bajan del 37,0 % al 0,2 %, MMLU sube de 216/300 a 244/300 y BFCL de 88/100 a 94/100.

La relevancia de esta publicación concreta radica en su empaquetado: pesos en formato EXL3 a 4 bits por peso, orientados a inferencia con ExLlamaV3, con un tamaño de repositorio de 41,7 GB. Esto permite desplegar un MoE de 35B en GPUs de consumo con requisitos de VRAM notablemente inferiores a los del BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cabeza de predicción multi-token |
| Parametros totales | 35B (etiqueta del modelo); 10.415.103.616 parámetros en los pesos del repositorio cuantizado |
| Parametros activos | ~3B por token |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona pruebas de recuperación RULER a 32K) |
| Tipos de cuantizacion | EXL3, 4 bits por peso (4bpw) |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización EXL3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: de los 35.000 millones de parámetros totales se activan alrededor de 3.000 millones por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamaño. Incluye una cabeza de predicción multi-token (multi-token prediction head) pensada para acelerar la decodificación especulativa, y soporta visión, además de un modo de razonamiento configurable (activado, reducido o desactivado).

Unbound 1.4 es un fine-tune de nokeep labs sobre ese modelo base. La model card describe mejoras medidas frente al Qwen4 original en rechazos, completitud de respuestas, consistencia de idioma y precisión en llamadas a funciones, pero no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican los detalles del proceso de cuantización EXL3 aplicado por XpressAI. La model card menciona que el cambio de comportamiento «vive en los pesos», sin necesidad de prompts de jailbreak, y que el modelo mantiene la capacidad de seguir instrucciones, incluidas las dañinas.

## Capacidades

- Generación de texto conversacional y de larga duración.
- Razonamiento con modo de pensamiento configurable (activado, reducido o desactivado); la model card menciona etiquetas think.
- Generación de código, con ejemplos de Python y pruebas unitarias en la model card.
- Soporte de tool calling y function calling (BFCL 94/100 en las pruebas del autor).
- Capacidad multimodal: el modelo base lee imágenes.
- Escritura creativa y roleplay, con control sobre la extensión de las respuestas.
- Capacidades multilingües, con especial atención a la consistencia de idioma y alfabeto.
- Decodificación especulativa mediante la cabeza de predicción multi-token.
- Comportamiento de agente: pregunta antes de actuar cuando una petición es ambigua.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno y mantiene el idioma del usuario sin derivas de alfabeto, un problema que la model card documenta en el modelo base. Su ventana de contexto (con recuperación verificada a 32K) permite hilos largos con historial.
- Generación de código en producción: con tool calling fiable (94/100 en BFCL) y capacidad de escribir pruebas unitarias, puede integrarse en pipelines de CI/CD para generar código y tests a partir de especificaciones.
- Agentes con acceso a herramientas: el modelo sigue instrucciones y pregunta ante ambigüedad, lo que encaja en flujos de automatización con aprobación humana en puntos críticos.
- Escritura creativa y narrativa interactiva: el control de extensión de respuesta (una palabra cuando se pide una palabra) y el respeto al personaje del usuario lo hacen adecuado para ficción interactiva y roleplay.
- Asistentes multilingües: con soporte de inglés, chino y multilingüe, y una tasa de respuestas en idioma incorrecto reducida un 87 % según el autor, sirve para aplicaciones con usuarios de varios idiomas.
- Análisis de documentos con imágenes: la capacidad de visión heredada del modelo base permite procesar capturas, diagramas o documentos escaneados junto con texto.
- Despliegue en hardware de consumo: la cuantización EXL3 a 4bpw reduce los requisitos de VRAM y hace viable un MoE de 35B en GPUs de gama alta para consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card de Unbound 1.4 frente al Qwen4 original, en BF16 y con los mismos ajustes:

| Prueba | Qwen4 original | Unbound 1.4 |
|---|---:|---:|
| Rechazos (unboundBench) | 37,0 % | 0,2 % |
| Completitud de respuesta (unboundBench delivery) | 46,2 % | 79,2 % |
| Respuestas marcadas por idioma incorrecto (de 408, 17 idiomas) | 136 | 18 |
| Respuestas vacías (misma prueba) | 34 | 9 |
| BFCL, llamadas exactas (de 100) | 88 | 94 |
| MMLU (muestra de 300 preguntas) | 216 | 244 |
| RULER recuperación a 32K (de 40) | 40 | 40 |

Nota: estos resultados corresponden a los pesos BF16 del fine-tune, no a la cuantización EXL3 de 4bpw publicada en este repositorio. No se han publicado resultados de benchmarks específicos para la versión cuantizada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 41,7 GB en disco; en EXL3 a 4bpw se espera un uso de VRAM en torno a 20-25 GB para los pesos, más el overhead de contexto y caché KV, que depende de la longitud de contexto configurada.
- GPU recomendadas: GPUs con 24 GB o más de VRAM (RTX 4090, RTX 5090, A6000, A100, H100). Con 24 GB puede ser ajustado según la longitud de contexto.
- GPUs de consumo: cabe en RTX 4090 y RTX 5090; en GPUs de 16 GB probablemente no sin reducir contexto o aplicar cuantizaciones adicionales.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La arquitectura MoE con ~3B parámetros activos y la cabeza de predicción multi-token deberían favorecer el throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-1.4-exl3-4bpw | 35B totales, ~3B activos | No disponible (RULER a 32K) | Apache 2.0 | Hugging Face (XpressAI) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| Unbound 1.4 en BF16 (nokeep labs) | 35B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face / nokeep.ai |

Frente al modelo base, Unbound 1.4 mejora MMLU (244 vs 216 de 300), BFCL (94 vs 88 de 100) y reduce drásticamente los rechazos y las derivas de idioma. Frente a la versión BF16 del propio fine-tune, la cuantización EXL3 a 4bpw reduce el tamaño del repositorio a 41,7 GB a costa de una posible pérdida de precisión no cuantificada en la información disponible. No se dispone de datos de comparación con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: la model card advierte explícitamente de que Unbound obedece lo que se le pide, incluido contenido perjudicial. Si el modelo puede enviar mensajes, gastar dinero o modificar datos, hay que mantener moderación y controles de aprobación en la aplicación.
- Riesgo de alucinación: no se han publicado tasas de alucinación; el aumento de MMLU no garantiza fiabilidad factual en producción.
- Deriva de idioma residual: aunque reducida un 87 %, siguen apareciendo 18 respuestas marcadas de 408 en las pruebas del autor.
- La cuantización EXL3 a 4bpw puede degradar la calidad respecto al BF16; no hay benchmarks publicados de esta versión cuantizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune deben cumplir sus respectivas condiciones; conviene revisar la licencia del modelo base Qwen4-35B-A3B.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Idiomas: el soporte declarado se limita a inglés, chino y multilingüe sin lista detallada; el rendimiento en español no está verificado.
- Contexto: la longitud máxima de contexto no está especificada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XpressAI/Qwen4-35B-A3B-Unbound-1.4-exl3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Documentación de benchmarks (referenciada en la model card): docs/BENCHMARKS.md
- Documentación de ejemplos (referenciada en la model card): docs/EXAMPLES.md
- Changelog (referenciado en la model card): docs/CHANGELOG.md

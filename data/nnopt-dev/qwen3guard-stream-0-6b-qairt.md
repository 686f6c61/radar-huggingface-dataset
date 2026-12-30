# nnopt-dev/Qwen3Guard-Stream-0.6B-QAIRT

## Resumen

Qwen3Guard-Stream-0.6B-QAIRT es un port del modelo de seguridad Qwen3Guard-Stream-0.6B (desarrollado por el equipo Qwen de Alibaba) compilado por nnopt para ejecutarse en la NPU Hexagon v81 del Snapdragon 8 Elite Gen 5 (SM8850) mediante Qualcomm QAIRT 2.50.0.260828. Se trata de un clasificador de seguridad en streaming de 0,6B parámetros en FP16 que evalúa el prompt del usuario y, a continuación, puntúa cada token de la respuesta del asistente conforme se genera, de modo que la respuesta puede cortarse en el primer token inseguro.

El modelo resuelve el problema de moderación en tiempo real en dispositivos móviles sin depender de la nube: con 14,2-16,4 ms por token de respuesta hasta 512 tokens de contexto y 20,1 ms cerca de 1.024 tokens, mantiene el ritmo de una generación a 40 tokens/s. La relevancia actual reside en que permite integrar guardrails deterministas directamente en el dispositivo, junto al modelo de chat, con una latencia y un consumo de memoria (513 MB de pico) compatibles con un teléfono de gama alta.

El repositorio incluye los grafos QNN compilados (`guard_a.bin`, `guard_b.bin`, 1,03 GB en FP16), la tabla de embeddings en FP16 (311 MB), el tokenizer original y un runner C++ propio de nnopt, verificado contra el código de referencia del modelo original con un 100 % de acuerdo en etiquetas de riesgo y categoría sobre 4.042 posiciones evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3Guard-Stream-0.6B), 28 capas decoder compiladas para NPU Hexagon HTP v81; cabezas de guarda finales |
| Parametros totales | 0,6B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.280 tokens (prompt + respuesta); entradas mas largas se rechazan con un mensaje |
| Tipos de cuantizacion | FP16 (pesos, activaciones y KV cache; sin cuantizacion) |
| Idiomas soportados | no disponible (la model card muestra ejemplos en ingles y castellano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (`model/guard_a.bin`, `model/guard_b.bin`), embeddings `model/embed.f16`, `model/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3Guard-Stream-0.6B es un transformer decoder de 0,6B parámetros con dos cabezas de guarda (riesgo y categoría) que emiten veredictos sobre el prompt y sobre cada token generado. El port de nnopt compila las 28 capas decoder, la normalización final y ambas cabezas de guarda para la NPU Hexagon HTP v81; la CPU solo aplica la plantilla de chat, tokeniza, resuelve las filas de embeddings, construye las filas de RoPE y máscara y gestiona el KV cache. La inferencia se ejecuta con el backend QNN HTP de Qualcomm QAIRT 2.50.0.260828 mediante binarios de contexto y un runner C++ propio (sin llama.cpp, LiteRT ni ONNX Runtime), con fallback a CPU desactivado.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens, la composición del corpus ni si se emplearon técnicas de RLHF o DPO. La verificación del port reporta un acuerdo top-1 del 100 % en etiquetas de riesgo y categoría con el modelo original sobre 4.042 posiciones, un coseno mínimo por posición de 0,998 y una divergencia KL media de 0,00009; los ids de token coinciden con el original en 3.315 de 3.315 cadenas de prueba.

## Capacidades

- Clasificación de seguridad de texto conversacional con salida de riesgo (Safe, Unsafe, Controversial) y categoría para el prompt y para cada token de la respuesta.
- Detección de contenido violento, no ético y de riesgo en tiempo real token a token, con corte de la respuesta en el primer token inseguro.
- Evaluación en streaming: la comprobación del prompt tarda 81,5 ms para 256 tokens y 444 ms para 1.024 tokens.
- Soporte multilingüe parcial evidenciado en la model card con casos en inglés y en castellano (la lista oficial de idiomas no está disponible).
- Ejecución íntegra en NPU de dispositivo móvil, sin dependencia de red, con carga en 1,82 s y 513 MB de memoria pico.
- Tokenización en el dispositivo compatible con el tokenizer original de Qwen.

## Casos de uso

- Moderación de asistentes de chat en el móvil: el modelo se ejecuta junto al modelo de chat y puntúa cada prompt y cada token de respuesta, permitiendo abortar una generación peligrosa en el primer token inseguro (por ejemplo, el caso de la model card que corta la respuesta en el token 46 de 64).
- Cumplimiento de políticas en aplicaciones infantiles o educativas: al funcionar sin conexión y con una latencia de 14,2-16,4 ms por token hasta 512 tokens de contexto, mantiene el filtrado activo aunque el usuario esté sin cobertura.
- Filtrado de contenidos en foros y comentarios en dispositivos: la clasificación de riesgo y categoría sobre texto conversacional permite marcar mensajes antes de publicarlos cuando no hay backend disponible.
- Guardrails para agentes embebidos: el modelo puede actuar como capa de seguridad entre el usuario y un agente local de chat, evaluando tanto la petición inicial como la salida token a token con un coste de memoria de 513 MB.
- Investigación en seguridad de LLM sobre hardware móvil: el port sirve como banco de pruebas reproducible (16 casos, 4.042 posiciones evaluadas, coseno 0,998) para comparar implementaciones en NPU frente a la referencia.
- Inferencia privada sin nube: aplicaciones que no pueden enviar conversaciones a servidores externos encuentran en este port una opción de moderación local compatible con Android 16 y el Snapdragon 8 Elite Gen 5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de referencia estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos medidos del port en un Galaxy S26+ son los siguientes:

| Metrica | Valor |
|---|---|
| Tiempo por token de respuesta, contexto hasta 512 | 14,2-16,4 ms |
| Tiempo por token de respuesta, contexto 768-800 | 18,6 ms |
| Tiempo por token de respuesta, contexto 1.024-1.254 | 20,1 ms (peor token 21,8 ms) |
| Comprobacion de prompt, 256 / 1.024 tokens | 81,5 ms / 444 ms |
| Comprobacion completa de conversacion (prompt + todos los tokens) | 874 ms; 1,47 s desde texto bruto |
| Tiempo de carga | 1,82 s |
| Memoria pico | 513 MB |
| Plantilla de chat y tokenizer en dispositivo | 0,02-0,4 ms por conversacion |
| Precisión | FP16 (sin cuantizacion) |

| Criterio de verificacion | Resultado |
|---|---|
| Acuerdo top-1 de riesgo y categoria con el original | 100 % sobre 4.042 posiciones (16 casos) |
| Cosas minimo por posicion | 0,998 |
| Divergencia KL media | 0,00009 |
| Coseno de salida con texto bruto | 0,9997 |

## Requisitos de hardware

- Diseñado para la NPU Hexagon HTP v81 del Qualcomm Snapdragon 8 Elite Gen 5 (SM8850), en un Samsung Galaxy S26+ con Android 16.
- Memoria pico de 513 MB; los binarios del modelo suman 1,3 GB en el repositorio (1,03 GB de grafos QNN + 311 MB de embeddings FP16).
- Requiere Qualcomm QAIRT 2.50.0.260828 y el Android NDK r27d para compilar el runner C++.
- No hay soporte de llama.cpp, LiteRT ni ONNX Runtime; no se ofrecen variantes GGUF ni cuantizaciones más allá de FP16.
- La inferencia en CPU está desactivada (fallback a CPU off), por lo que el dispositivo debe disponer de la NPU compatible.
- No se proporcionan estimaciones de VRAM para GPU de escritorio ni datos de despliegue en A100, H100 o RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3Guard-Stream-0.6B-QAIRT (este) | 0,6B | 1.280 tokens | FP16 | Apache 2.0 | NPU Hexagon v81 (SM8850), Android 16 |
| Qwen3Guard-Stream-0.6B (original) | 0,6B | no disponible | no disponible | no disponible | Referencia en GPU/CPU |
| Otros modelos de guardrails móviles | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar el port con su modelo base: ambos producen etiquetas idénticas en los 16 casos analizados, aunque el port añade latencias medidas en NPU (14,2-16,4 ms por token) que la model card no reporta para el original.

## Limitaciones y advertencias

- No se dispone de lista de idiomas oficiales; los ejemplos de la model card cubren inglés y castellano, pero no se garantiza el rendimiento en otros idiomas.
- Ventana máxima de 1.280 tokens entre prompt y respuesta; las entradas más largas se rechazan con un mensaje y no se truncan.
- La inferencia depende exclusivamente de la NPU Hexagon v81 del SM8850; no funciona en dispositivos sin esa NPU ni con fallback a CPU.
- Los sesgos y riesgos de alucinación del modelo base no se documentan en la información proporcionada.
- El port es trabajo de nnopt (job NN-FC215B) y ha sido verificado en un Galaxy S26+; no hay datos de rendimiento en otros dispositivos Android.
- Aunque la licencia es Apache 2.0, el uso comercial de los binarios QNN está sujeto a las condiciones de Qualcomm QAIRT y del SDK correspondiente.
- Los datos de descargas y likes del repositorio son cero, lo que indica una adopción mínima y ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/Qwen3Guard-Stream-0.6B-QAIRT
- Carpeta de binarios SM8850 NPU FP16: https://huggingface.co/nnopt-dev/Qwen3Guard-Stream-0.6B-QAIRT/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Stream-0.6B
- Sitio del autor del port: https://nnopt.dev
- Resultado de búsqueda web sin relación con el modelo (descartado): https://www.techjunkie.com/10-settings-that-will-boost-your-xbox-cloud-gaming/

# nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C1-95B-A7B es una recuantización GGUF de precisión mixta, no oficial, del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, desarrollada por Nived Rajendran (@nivhypyr). El objetivo del proyecto es reducir el tamaño de descarga y el consumo de memoria del modelo base hasta 37,5 GB para que pueda ejecutarse completamente residente en un Mac Apple Silicon de 64 GB, sin streaming desde SSD ni crecimiento de swap.

La ficha corresponde a un research preview (v0.1) publicado el 18 de diciembre de 2026, con más de 10.500 descargas en el Hub. El modelo almacena 98.492.739.295 parámetros (98,49B) y activa 6,76B por token, con una arquitectura MoE de 28 capas de expertos enrutados más una capa MTP (multi-token prediction) incluida en el mismo archivo GGUF.

Su relevancia radica en la técnica de cuantización guiada por sensibilidad: los expertos enrutados se comprimen a unos 2,7 bits por peso (formatos Q2_K y MXFP4), mientras que atención, expertos compartidos, embeddings y cabecera de salida se conservan en Q8_0/F32, logrando un promedio de 3,05 bits por peso con una degradación medida mínima frente a la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa MTP, cuantizado en precisión mixta |
| Parametros totales | 98.492.739.295 (98,49B) almacenados |
| Parametros activos | 6,76B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, MXFP4, Q8_0, F32 (media de 3,05 bits por peso; 2,74 en expertos enrutados) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (tipo `other`) |
| Formato de pesos | GGUF (variantes para llama.cpp y ds4) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral AI, preentrenado conjuntamente con NVIDIA en el marco de la Nemotron Coalition, con 28 capas de expertos enrutados, capas de atención convencional y lineal, expertos compartidos, 4 capas densas y una capa de multi-token prediction (MTP). El proyecto Contour no reentrena el modelo: aplica una recuantización GGUF de precisión mixta guiada por sensibilidad y basada en activaciones medidas sobre el propio modelo.

La distribución de precisión es asimétrica: el 92,9% de los expertos enrutados (lado *up* en las 28 capas y lado *down* en 24, más los expertos de la capa MTP) se comprime a Q2_K (28,54 GB); el 7,1% restante (lado *down* en 4 capas: 10, 12, 13 y 14 en numeración llama.cpp) conserva el formato nativo MXFP4 (3,42 GB); y todo lo que queda fuera de los expertos enrutados —embeddings, cabecera de salida, atención, expertos compartidos, capas densas, routers y proyecciones— permanece en Q8_0/F32 (5,53 GB combinados). El resultado son dos ficheros (para llama.cpp y para ds4) con bloques de pesos idénticos byte a byte; la divergencia KL de siguiente token entre ambos es de 0,0075 (wiki) y 0,0026 (código), con coincidencia top-1 del 98,7% y 99,7%. El código de construcción y el texto de calibración no están publicados, por lo que no es posible reconstruir los ficheros bit a bit.

## Capacidades

- Generación de texto autoregresiva con el pipeline `text-generation` indicado en el Hub.
- Razonamiento y decodificación multi-token gracias a la capa MTP incluida en el mismo fichero GGUF.
- Enrutamiento eficiente de expertos: solo 6,76B de parámetros activos por token sobre 98,49B almacenados, lo que reduce el coste de cómputo por token.
- Inferencia local en Apple Silicon con llama.cpp (soporte NemoChonk introducido en el PR #35028, fusionado el 17 de diciembre de 2026) y con ds4 (DwarfStar).
- Compatibilidad con `endpoints_compatible`, según los metadatos del Hub.
- Capacidades de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac Apple Silicon de 64 GB: con 37,5 GB el modelo queda completamente residente en memoria unificada, sin streaming desde SSD ni swap, lo que permite ejecutarlo de forma interactiva en equipos como el M5 Max (donde el autor reporta 66,3 tokens/s).
- Experimentación en investigación sobre cuantización de MoE: el papel técnico documenta la metodología de cuantización guiada por sensibilidad y activaciones, útil como referencia para proyectos de compresión de modelos dispersos.
- Evaluación de calidad frente al modelo base: los ficheros están pensados para comparar la degradación de precisión mixta (2,74 bits en expertos) frente a `NemoChonk-Nano-95B-A7B-Preview` en tareas de generación de texto y código.
- Despliegue en entornos con presupuesto de memoria ajustado: al reducir la huella de 98,5B parámetros a 37,5 GB, el modelo puede servirse en nodos donde una versión en fp16/bf16 no cabría.
- Prototipado de aplicaciones de texto con llama.cpp: cualquier pipeline compatible con GGUF y soporte NemoChonk (inferencia local, scripts de evaluación, generación de documentación técnica) puede cargar el modelo directamente.
- Investigación sobre formatos híbridos de cuantización: la combinación Q2_K + MXFP4 + Q8_0 + F32 en un solo fichero sirve de banco de pruebas para estudiar el impacto de la precisión selectiva en expertos.
- Ejecución con ds4 (DwarfStar): la variante específica del motor ds4 permite comparar el rendimiento entre ambos runtimes con pesos idénticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor advierte que es un research preview v0.1 y que los resultados proceden de una única máquina, con conjuntos de evaluación pequeños o ejecuciones únicas de benchmarks completos. El único dato de rendimiento citado es la velocidad de generación de 66,3 tokens/s en Apple M5 Max, junto con las métricas de similitud entre los dos ficheros (divergencia KL de 0,0075 en wiki y 0,0026 en código; top-1 del 98,7% y 99,7% en 1.024 posiciones reservadas).

## Requisitos de hardware

- VRAM/RAM: 37,5 GB para el fichero GGUF completo; el autor indica que cabe completamente en un Mac Apple Silicon de 64 GB sin streaming ni swap.
- GPU recomendadas: no disponible de forma explícita; el caso de referencia es Apple M5 Max con 66,3 tokens/s.
- Compatibilidad con GPU de consumidor: no se documenta para NVIDIA/AMD, pero el tamaño de 37,5 GB encaja en tarjetas de 48 GB o superiores, y no en tarjetas de 24 GB sin offload. El README se centra en Apple Silicon.
- Opciones de despliegue: llama.cpp (build con soporte NemoChonk, PR #35028 o posterior; probado en el commit `3ea58b1`) y ds4 (DwarfStar).
- Latencia y throughput: 66,3 tokens/s en M5 Max; el resto de medidas no disponibles.
- Almacenamiento: 75 GB de tamaño total del repositorio, con dos ficheros GGUF de 37,5 GB cada uno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Contour C1-95B-A7B (este) | 98,49B totales, 6,76B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en HF (75 GB de repo) | Cuantización GGUF de precisión mixta, 37,5 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 98,49B totales, 6,76B activos | No disponible | Licencia del modelo base (no especificada en la información) | HF, revisión `9cd610c3` | Modelo base oficial, sin cuantizar |
| Otros MoE GGUF de la familia Mistral | No disponible | No disponible | No disponible | No disponible | No se han encontrado comparables concretos en la información proporcionada |

## Limitaciones y advertencias

- Research preview v0.1: los resultados son preliminares, obtenidos en una sola máquina y con conjuntos de evaluación pequeños o ejecuciones únicas; no deben tratarse como definitivos.
- Cuantización agresiva: el 92,9% de los expertos enrutados está en Q2_K (unos 2,7 bits por peso), lo que puede degradar tareas sensibles a la precisión más allá de lo medido en las pruebas de divergencia KL.
- No reproducible bit a bit: el código de construcción y el texto de calibración no están publicados, por lo que los ficheros no se pueden regenerar de forma determinista.
- Licencia restrictiva: la licencia `mistral-5-ecosystem-open-weight-license` condiciona el uso comercial; conviene revisar sus términos completos antes de producción.
- Proyecto no afiliado: no está afiliado ni respaldado por Mistral AI ni NVIDIA, y es una requantización no oficial del modelo base.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto en la información proporcionada.
- Integración con llama.cpp: requiere un build con soporte NemoChonk (PR #35028, fusionado el 17 de diciembre de 2026, o posterior); versiones antiguas no cargarán el modelo.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paper técnico (PDF): https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.pdf
- Fuente LaTeX del paper: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.tex
- DOI: https://doi.org/10.5281/zenodo.25513484
- Repositorio ds4: https://github.com/devteapot/ds4
- Perfil del autor: https://huggingface.co/nivhypyr

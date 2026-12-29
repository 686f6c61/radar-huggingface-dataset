# nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF

## Resumen
Contour C2 Regular es una cuantización mixta en formato GGUF del modelo MoE (mezcla de expertos) NemoChonk Nano 95B-A7B Preview, publicada por el usuario nivhypyr el 21 de diciembre de 2026. Se trata de un trabajo de cuantización independiente, con calibración propia a partir de los pesos MXFP4 originales y una asignación de precisión por capas que se apoya en el esquema DMix de Me-Daniel. El objetivo es reducir el modelo base de 95B-A7B a un único archivo GGUF de 38,78 GB sin perder fidelidad respecto a la fuente en texto y código.

Es relevante ahora porque permite desplegar modelos de gran escala en hardware de consumo y Apple Silicon, en concreto en un Apple M5 Max con 64 GB de memoria unificada, con velocidades de generación cercanas a los 71,59-77,61 tokens por segundo en prompts cortos. Además, el archivo integra la cabeza MTP (multi-token prediction) nativa de 27 tensores, lo que habilita decodificación especulativa en herramienta como llama.cpp y mejora el throughput sin necesidad de un modelo draft externo.

La ficha se centra en esta cuantización, no en el modelo original de Mistral; los datos disponibles provienen de la model card y del material que acompana al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (denso parcial: 4 capas densas y 28 capas de expertos, segun la model card) |
| Parametros totales | 95B (según nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 7B (según nomenclatura del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla de IQ2_XS, Q2_K, IQ3_XXS, Q6_K, Q8_0 y F32 (precisión mixta) |
| Idiomas soportados | no disponible (la model card no explicita la lista) |
| Licencia | mistral-5-ecosystem-open-weight-license (vía LICENSE.md) |
| Formato de pesos | GGUF (un solo archivo: Contour-C2-95B-A7B-DMix-MTP.gguf) |

Tamaño del repositorio: 39,0 GB. Descargas: 8147; likes: 2. Fecha de creación: 2026-12-21; última actualización: 2026-12-27.

## Arquitectura y entrenamiento
El modelo base es un MoE tipo transformer con 4 capas densas y 28 capas de expertos, además de una cabeza MTP nativa de 27 tensores integrada en el archivo GGUF. La model card indica que el modelo se derivó de pesos originales en formato MXFP4, pero no proporciona datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o SFT. Tampoco se detalla la longitud de contexto operativa.

La contribución técnica principal de esta ficha es el esquema de cuantización mixta: 5,25 GB en 2-bit (IQ2_XS y Q2_K) cubriendo el 16,1% de los expertos, 28,98 GB en 3-bit (IQ3_XXS) cubriendo el 83,9% de los expertos, 3,32 GB en 6-bit (Q6_K) para atención, expertos compartidos, las cuatro capas densas, salida y gran parte de la capa MTP, 1,04 GB en 8-bit (Q8_0) para embeddings, proyecciones de expertos y claves/valores en las ocho capas de atención completa, y 0,19 GB en F32 para normas, router y tablas pequeñas. La asignación busca acercarse más que la variante C2 Lite a la fuente MXFP4 en prosa y código, con una divergencia menor en los 16 bloques emparejados de un conjunto sellado, a cambio de 9,40 GB adicionales.

## Capacidades
- Generación de texto conversacional en modo base (pipeline text-generation, tag conversational).
- Razonamiento de varios pasos y uso como agente de programación: la model card muestra la construcción autónoma de una hoja de cálculo y de un lenguaje de programación empaquetado, con pruebas ocultas superadas.
- Generación de código: 153 de 164 en HumanEval+ según la propia model card.
- Depuración de código: identificó los cinco bugs plantados en una librería pequeña, aunque falló dos casos adicionales (3 de 5 pruebas ocultas).
- Decodificación especulativa mediante la cabeza MTP incluida en el archivo (27 tensores nativos).
- Integración con llama.cpp y ecosistema GGUF.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y visión: no disponibles en la información proporcionada.

## Casos de uso
- Agente de programación autónomo en local: usar el GGUF con llama.cpp u OpenCode para tareas de construcción de software desde una especificación escrita, aprovechando la ventana amplia del MoE y la cabeza MTP para acelerar pasos iterativos.
- Generación de código en estaciones de trabajo Apple Silicon: el archivo de 38,78 GB cabe en un M5 Max de 64 GB y sostiene 71,6-77,6 tokens/s en prompts cortos, una combinación útil para asistentes de código interactivos sin GPU dedicada.
- Depuración y revisión de librerías: los resultados de la model card (identificación de 5 bugs plantados) sugieren un uso razonable en pipelines internos de revisión con verificación humana de los casos residuales.
- Educación y prototipado de lenguajes o DSL: la demostración de creación de un lenguaje de programación con 16 de 16 pruebas ocultas es representativa de tareas de diseño de gramáticas y generadores.
- Investigación de cuantización: el repositorio publica paper, DOI y resultados completos, por lo que sirve como referencia reproducible para estudiar asignaciones de precisión mixta en MoE.
- Despliegue de chat conversacional con contexto largo: si el modelo base soporta ventanas amplias (dato no verificado en esta ficha), podría gestionar sesiones multi-turno, pero conviene validar la longitud de contexto real antes de producción.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| HumanEval+ (completo) | 153 / 164 |
| Librería con 5 bugs plantados | 3 / 5 pruebas ocultas |
| Construcción de hoja de cálculo (agente) | 9 / 9 pruebas ocultas; 16 minutos; 31 094 tokens generados |
| Lenguaje de programación pequeño | 16 / 16 pruebas ocultas |
| Divergencia frente a MXFP4 (conjunto sellado) | menor en los 16 bloques emparejados frente a C2 Lite |
| Throughput M5 Max 64 GB, prompts cortos, sin draft | 71,59 tokens/s |
| Throughput M5 Max 64 GB, prompts cortos, 1 token draft | 77,61 tokens/s |
| Demo de agujero negro (1 000 000 cubos) | 60 fps en Chromium sobre M5 Max a 64 GB |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks generales en la información disponible.

## Requisitos de hardware
- Espacio en disco o memoria para el archivo GGUF: 38,78 GB (repositorio de 39,0 GB).
- Memoria unificada recomendada: 64 GB en Apple Silicon; el autor confirma ejecución en un Apple M5 Max de 64 GB.
- GPU recomendadas: no disponibles en la información proporcionada para NVIDIA/AMD; el foco de la model card está en Apple Silicon.
- Cabe en consumer GPU: no disponible; 38,78 GB de pesos no cabe en tarjetas de 24 GB (RTX 4090) sin técnicas de offload por capas en llama.cpp, que no se documentan en la ficha original.
- Opciones de despliegue: llama.cpp (formato GGUF), endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: 71,59 tokens/s (sin draft) y 77,61 tokens/s (con 1 token draft) en prompts cortos sobre M5 Max de 64 GB; la velocidad varía con la longitud del prompt.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Tamano en disco | Throughput reportado | Licencia | Notas |
|---|---|---|---|---|---|---|
| Contour C2 Regular 95B-A7B (este) | GGUF cuantizado mixto | 95B totales / 7B activos | 38,78 GB | 71,59 / 77,61 tok/s (M5 Max 64 GB) | mistral-5-ecosystem-open-weight-license | Incluye cabeza MTP nativa |
| Contour C2 Lite 95B-A7B | GGUF cuantizado mixto | 95B totales / 7B activos | 29,40 GB | no disponible | misma licencia | Menor fidelidad que Regular |
| Contour C1 95B-A7B | GGUF cuantizado | 95B totales / 7B activos | no disponible | no disponible | misma licencia | Versión anterior del mismo autor |
| NemoChonk Nano 95B-A7B Preview (base) | Modelo original | 95B totales / 7B activos | no disponible | no disponible | licencia Mistral | Fuente MXFP4 |

No se han encontrado en la información proporcionada comparativas frente a otros GGUF de terceros (por ejemplo, conversiones estándar Q4_K_M o Q5_K_M del modelo base), porque no se documentan.

## Limitaciones y advertencias
- El recuento de parámetros (95B totales, 7B activos) es nomenclatura del modelo base y no está verificado; no se debe inferir el tamaño real de los pesos ni los requisitos de VRAM a partir de él.
- La model card no detalla número de tokens de entrenamiento, composición del dataset ni refuerzo por preferencias, lo que limita la evaluación de riesgos de sesgo y alucinación.
- La lista de idiomas soportados no está publicada; conviene probar en idiomas concretos antes de producción, especialmente en castellano.
- La longitud de contexto no está publicada en la ficha.
- La cuantización mixta introduce degradación respecto a la fuente; aunque la card reporta menor divergencia que C2 Lite, no se publican curvas de degradación por tarea.
- El modelo base se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license, con condiciones específicas (vía LICENSE.md) que pueden restringir el uso comercial; es obligatorio revisar el texto antes de integrarlo.
- La cabeza MTP integrada requiere soporte específico en llama.cpp; sin él, el modelo puede cargar pero pierde la aceleración especulativa.
- Los resultados de HumanEval+ y de las demos provienen del propio autor y no de una evaluación independiente; hay que tratarlos como autoinformados.
- Las demos muestran que el modelo puede fallar en casos análogos (2 de 5 pruebas ocultas fallidas en la librería con bugs), por lo que conviene supervisión humana en tareas de código.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante C2 Lite: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF
- Variante C1: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF
- Paper técnico: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C2-Regular.pdf
- DOI: https://doi.org/10.5281/zenodo.25513541
- Descarga directa GGUF: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/resolve/main/Contour-C2-95B-A7B-DMix-MTP.gguf?download=true
- Resultados: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/tree/main/results
- Listado de videos de demos: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/blob/main/demos/VIDEOS.md
- Perfil del autor: https://huggingface.co/nivhypyr

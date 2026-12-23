# SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16

## Resumen
Mako Pro-Qwen4-35B-A3B-BF16 es un ajuste fino experimental del modelo base Qwen/Qwen4-35B-A3B, publicado por SharkQuant bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de imagen-a-texto, distribuido en pesos BF16 con safetensors y librería transformers. El autor lo presenta como una fusión de tres adaptadores de código (Fable 5, DeepSeek V4.1 Flash y Kimi K3) integrados de forma permanente en las proyecciones Gated DeltaNet del checkpoint Swift.

La relevancia de este lanzamiento es principalmente experimental: el autor compara Mako Pro con su variante Speed y con el baseline Swift en cuantización EXL3 de 4.17 bpw sobre una única Intel Arc Pro B70, reportando mejoras relativas del 3.45% en precisión de código y del 2.70% en depuración multiarchivo, con una reducción del 7.45% en tokens de razonamiento. No obstante, la inferencia en BF16 no ha sido evaluada por el autor, y el modelo se marca explícitamente como experimental y de investigación (v1.1-rc1).

El tamaño del repositorio es de 113.7 GB y el recuento de parámetros no está verificado, por lo que no deben inferirse tamaños de pesos ni requisitos de VRAM a partir del nombre del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas Gated DeltaNet y atención dispersa; modelo base qwen4_moe |
| Parametros totales | No disponible (recuento sin verificar) |
| Parametros activos | No disponible (el nombre sugiere 3B activos de 35B, pero el recuento no está verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este checkpoint); EXL3 4.17 bpw (variante separada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.463 tensores BF16 y 3 tensores enteros) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B y se construye sobre el checkpoint Swift-Qwen4-35B-A3B. La arquitectura es MoE con enrutamiento de 8 de 256 expertos por token más un experto compartido. Cada grupo de cuatro capas decodificadoras contiene tres capas Gated DeltaNet y una capa de atención dispersa. El autor auditó 1.466 tensores indexados entre el Qwen4 original y Swift, encontrando diferencias en 90 proyecciones GDN y 40 proyecciones de atención dispersa.

Para Mako Pro se conservaron las 40 proyecciones de atención de Swift y se aplicó una fusión de tres adaptadores de código con igual peso (Fable 5, DeepSeek V4.1 Flash y Kimi K3) sobre las 90 proyecciones GDN. La fusión tuvo rango 64, fuerza uniforme 1.00 y aritmética FP32 con un único redondeo a BF16. Los objetivos fueron `in_proj_qkv`, `in_proj_z` y `out_proj` en 30 capas GDN. El resultado deja 1.336 tensores idénticos en los tres checkpoints, incluidos los expertos enrutados. La fusión es permanente, por lo que no requiere descargar Swift ni configurar adaptadores. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento, con modo de razonamiento medible mediante tokens de razonamiento.
- Capacidades de código y depuración multiarchivo, con mejoras reportadas frente a Swift en el test del autor.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de visión incluido en el checkpoint BF16.
- Predicción multi-token nativa (pesos incluidos en el checkpoint).
- Tabla completa de embeddings n-gram incluida en el checkpoint.
- Uso de herramientas (tool calling) evaluado en el test del autor, con una caída relativa del 1.07% frente a Swift.
- Capacidades multilingües: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explícita, aunque el test incluye planificación.

## Casos de uso
- Asistente de código en local: el modelo puede integrarse en entornos de desarrollo para autocompletado y revisión de código, aprovechando la mejora reportada del 3.45% en precisión de código frente a Swift en cuantización EXL3.
- Depuración multiarchivo: adecuado para analizar errores que abarcan varios ficheros, con una mejora relativa del 2.70% en el test del autor frente a Swift.
- Inferencia en hardware de consumo o estación de trabajo con GPU Intel Arc: el autor validó la variante EXL3 de 4.17 bpw en una única Intel Arc Pro B70, lo que facilita despliegues en equipos con VRAM limitada.
- Flujos con restricción energética: el autor reporta un 6.51% menos de energía de GPU por respuesta correcta frente a Swift, útil en despliegues con presupuesto energético ajustado.
- Aplicaciones con presupuesto de tokens de razonamiento: la reducción del 7.45% en tokens de razonamiento permite acortar respuestas en pipelines con límites de coste o latencia.
- Tareas de visión y texto: al incluir codificador de visión, puede emplearse en descripción de imágenes, extracción de información de documentos escaneados o preguntas sobre imágenes.
- Uso de herramientas en agentes: el modelo soporta tool calling, aunque con una ligera caída relativa del 1.07% frente a Swift en el test del autor; es adecuado para agentes con llamadas a funciones en entornos controlados.
- Base para cuantizaciones propias: al incluir el checkpoint BF16 completo con visión, predicción multi-token y embeddings n-gram, sirve como punto de partida para generar cuantizaciones propias sin depender de Swift ni de adaptadores.

## Benchmarks y rendimiento
El autor publica resultados comparativos en cuantización EXL3 de 4.17 bpw sobre una Intel Arc Pro B70, con cambios relativos frente a Swift EXL3. La inferencia en BF16 no ha sido evaluada.

| Metrica (relativo a Swift EXL3) | Mako Pro | Mako Speed |
|---|---:|---:|
| Respuestas correctas por minuto | +7.16% | +9.13% |
| Energía de GPU por respuesta correcta | −6.51% | −8.26% |
| Tokens de razonamiento | −7.45% | −9.53% |
| Precisión de código y depuración | +3.03% | 0.00% |
| Precisión global | −0.17% | −1.11% |

| Precisión relativa por dominio vs. Swift | Mako Pro | Mako Speed |
|---|---:|---:|
| Código | +3.45% | −1.38% |
| Depuración multiarchivo | +2.70% | +1.08% |
| Matemáticas | −1.70% | −3.41% |
| Ciencia | 0.00% | +3.85% |
| Finanzas cuantitativas | −2.52% | −1.68% |
| Planificación | −2.31% | −3.47% |
| Uso exacto de herramientas | −1.07% | −3.21% |

El autor indica que la caída relativa del 0.17% en precisión global equivale a −0.14 puntos porcentuales. Los tokens de razonamiento se contaron con el tokenizador local; la salida total proviene del uso de API. Pro y Speed generaron un 7.0% y un 9.4% menos de tokens de salida totales respectivamente, y la velocidad de decodificación aumentó menos del 1% en cada caso. El test empleó prompts sintéticos nuevos e idénticos en siete dominios de igual peso con xe-serve.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: no disponible. El tamaño del repositorio es de 113.7 GB, pero el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- VRAM estimada para la variante EXL3 de 4.17 bpw: no disponible de forma numérica; el autor la ejecutó en una única Intel Arc Pro B70.
- GPU recomendadas: no disponibles. El único hardware reportado en la información es Intel Arc Pro B70.
- GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags; el autor menciona xe-serve para el test. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en valores absolutos; el autor reporta un aumento de velocidad de decodificación inferior al 1% frente a Swift en EXL3 y un +7.16% en respuestas correctas por minuto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mako Pro-Qwen4-35B-A3B-BF16 | No verificado (nombre sugiere 35B totales, 3B activos) | No disponible | +3.45% código, −0.17% global vs. Swift (EXL3) | Apache 2.0 | Hugging Face, 60 descargas, 1 like |
| Swift-Qwen4-35B-A3B | No verificado | No disponible | Baseline del test del autor | No disponible | Hugging Face (enlace en la model card) |
| Mako Speed-Qwen4-35B-A3B-BF16 | No verificado | No disponible | +9.13% respuestas correctas/min, −1.11% global vs. Swift (EXL3) | No disponible | Hugging Face (enlace en la model card) |
| Qwen/Qwen4-35B-A3B (base) | No verificado | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Modelo marcado como experimental y de investigación (v1.1-rc1); no hay evidencia de validación en producción.
- La inferencia en BF16 no ha sido evaluada por el autor; todos los resultados publicados corresponden a EXL3 de 4.17 bpw.
- El recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir del nombre.
- La precisión global cae un 0.17% en términos relativos frente a Swift, y dominios como matemáticas, finanzas cuantitativas, planificación y uso de herramientas también empeoran.
- El test se basa en prompts sintéticos nuevos en siete dominios; no hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K, etc.).
- Idiomas soportados no disponibles; riesgo de comportamiento deficiente en idiomas distintos del inglés.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el carácter experimental y la ausencia de evaluación en BF16 desaconsejan su uso en producción sin validación propia.
- La fusión de adaptadores es permanente; no se puede revertir a Swift sin descargar el checkpoint original.
- El único hardware validado es Intel Arc Pro B70; el comportamiento en otras GPU no está documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Variante EXL3: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw
- Mako Speed: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16
- Baseline Swift: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw
- Colección SharkQuant Mako Qwen4 Fusion Series: https://huggingface.co/collections/SharkQuant/sharkquant-mako-qwen4-fusion-series-6b254d8cd4b4c1d0ded8c41c
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Swift-Qwen4-35B-A3B (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Provenance Integration.json: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16/blob/main/provenance/Integration.json
- Provenance Sources.json: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16/blob/main/provenance/Sources.json
- Índice de tensores: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16/blob/main/model.safetensors.index.json
- Atribución: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16/blob/main/NOTICE.md

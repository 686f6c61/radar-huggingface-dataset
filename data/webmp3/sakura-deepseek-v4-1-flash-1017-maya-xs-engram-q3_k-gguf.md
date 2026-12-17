# webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-XS-Engram-Q3_K-GGUF

## Resumen

Sakura-DeepSeek-V4.1-Flash-1017-Maya-XS-Engram-Q3_K-GGUF es un repack cuantizado en formato GGUF de un modelo derivado de DeepSeek-V4.1-Flash-1017, publicado por el usuario webmp3. Se trata de una variante de la familia "Maya" que combina un backbone MoE (mixture-of-experts) con tablas de búsqueda Engram, un mecanismo de memoria asociativa por hash. El paquete completo pesa 199,824 GB (186,101 GiB) repartidos en cinco ficheros GGUF numerados, frente a los 276,626 GB del conjunto upstream equivalente, lo que supone un ahorro del 27,76 %.

El cambio respecto al modelo base es acotado: el backbone Maya-XS-IQ1_S se copia sin modificar y solo se sustituyen los ficheros de tablas Engram por una cuantización Q3_K (tipo GGML 11, 110 bytes por fila de 256 valores). Los expertos enrutados no se podan ni se recuantizan. El autor advierte explícitamente de que no se ha realizado ninguna prueba de inferencia completa sobre este paquete exacto: las verificaciones cubren integridad, formato, direccionamiento y rutas aisladas del decodificador, pero no calidad de generación, perplejidad, velocidad ni ajuste a hardware concreto.

Los metadatos del Hub indican 748.494.643.824 parámetros totales, licencia MIT e idiomas inglés y chino. La relevancia de este lanzamiento es logística más que algorítmica: permite cargar un modelo de gran tamaño en entornos con menos memoria que el checkpoint original, a costa de una cuantización más agresiva en las tablas Engram y de la necesidad de un runtime parcheado específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con tablas de búsqueda Engram en capas 1 y 14 |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone IQ1_S/IQ1_M (etiqueta Maya-XS); tablas Engram Q3_K (GGML tipo 11, 110 bytes por fila de 256 valores) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (5 ficheros numerados, 199,824 GB / 186,101 GiB en total) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts del linaje DeepSeek-V4.1-Flash-1017. Sobre ese backbone se añade un componente Engram: dos tablas de búsqueda independientes (capas 1 y 14) con 384.006.168 y 384.016.682 filas respectivamente, 768.022.850 filas en total y 256 valores por fila. El payload Q3_K ocupa 84.482.513.500 bytes. El mapeo de tokens derivado del tokenizador, las constantes de hash, los tamaños de bucket y los metadatos de direccionamiento se compararon con el layout de origen.

La receta Maya-XS-IQ1_S corresponde al backbone y procede del repositorio peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF (revisión c273fcbdda76a1db074c2f414cb70edbfca2f2ef). Las tablas Q3_K se reutilizan de la variante Sakura Maya-S Engram Q3_K (revisión 4a701f59f623b08a859368926cd9a210ab446941), cuantizada a su vez desde las tablas Q6_K de Maya-S con GGML c7fc5094179bf8a9c73c18593db714f8da41a402. Este repack no recuantiza las tablas IQ4_NL, Q5_K, Q6_K ni MXFP8 del upstream: solo ajusta la cabecera GGUF donde es necesario. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino (pipeline text-generation, etiqueta conversational).
- Razonamiento y generación de código: capacidades heredadas del backbone DeepSeek-V4.1-Flash-1017, aunque no verificadas en este paquete concreto.
- Soporte de mezcla de expertos con enrutamiento; los expertos se conservan íntegros respecto al upstream.
- Memoria asociativa mediante tablas Engram con direccionamiento por hash, orientada a recuperación de conocimiento factual.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito para este paquete.

## Casos de uso

- Evaluación de cuantizaciones de gran tamaño en investigación: el paquete permite estudiar el impacto de sustituir tablas Engram Q6_K por Q3_K manteniendo el backbone intacto, con un ahorro de 76,802 GB respecto al upstream equivalente.
- Despliegue en servidores con memoria limitada: al reducir el conjunto principal a 186,101 GiB, puede cargarse en nodos que no admiten los 276,626 GB del conjunto original, siempre que el runtime soporte IQ1_S/IQ1_M.
- Experimentación con arquitecturas Engram: las dos tablas de búsqueda con más de 768 millones de filas permiten investigar recuperación factual por hash en modelos MoE de gran escala.
- Reproducción de pipelines de cuantización GGUF: el repositorio incluye manifiestos de build, parches de runtime y registros de compatibilidad útiles para validar flujos de repack.
- Inferencia conversacional en inglés y chino: adecuado para prototipos de chat multilingüe (en/zh) en entornos de investigación, con la cautela de que la calidad no está verificada.
- Base para modelos derivados: al ser MIT y estar en GGUF, sirve como punto de partida para fine-tuning o para generar cuantizaciones adicionales de las tablas Engram.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se han realizado pruebas de inferencia completa, calidad de generación, perplejidad ni velocidad sobre este paquete exacto, y que los benchmarks del upstream u otras variantes Sakura no son mediciones de este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño de fichero (186,101 GiB) no equivale a consumo de RAM/VRAM y no prueba que el paquete quepa en una máquina concreta.
- GPU recomendadas: no disponible. El autor no ha realizado cualificación de ejecución en GPU.
- GPU de consumo: no disponible; el volumen de pesos hace improbable su ajuste en GPU consumer, pero no hay medición que lo confirme.
- Opciones de despliegue: runtime Project Maya en la revisión ffe2e5e53fd5254e7f3492a20e8ad2b51b26a197, con el parche runtime/maya-v1.1.22-q3.patch aplicado sobre esa revisión exacta y compilación con las instrucciones CUDA o HIP del proyecto. Ollama, llama.cpp, vLLM y TGI no están documentados para este paquete.
- Latencia y throughput: no disponibles. La compilación HIP, el funcionamiento en Windows y la carga completa del modelo no se han probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-DeepSeek-V4.1-Flash-1017-Maya-XS-Engram-Q3_K (este) | 748.494.643.824 | no disponible | MIT | GGUF, 199,824 GB | Backbone IQ1_S/IQ1_M + Engram Q3_K |
| peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF | no disponible | no disponible | no disponible | GGUF | Upstream directo; conjunto equivalente de 276,626 GB |
| Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF | no disponible | no disponible | no disponible | GGUF | Variante Maya-S; fuente del payload Q3_K reutilizado |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | safetensors (~510,297 GB como paquete) | Checkpoint oficial de origen |

## Limitaciones y advertencias

- No se ha probado la inferencia completa de este paquete: no hay garantía de calidad de generación, perplejidad ni velocidad.
- La etiqueta Q3_K se refiere únicamente a las tablas Engram, no al modelo completo; el backbone usa IQ1_S/IQ1_M, una cuantización muy agresiva con pérdida esperable.
- Requiere un runtime específico (Project Maya en una revisión concreta) con un parche aplicado; no funciona con runtimes GGUF estándar sin adaptación.
- Compilación HIP, ejecución en Windows y cualificación en AMD no verificadas.
- Idiomas limitados a inglés y chino según los metadatos; no hay evaluación en castellano.
- Riesgo de alucinación no cuantificado; la reconstrucción de filas no equivale a calidad del modelo.
- El tamaño de fichero no implica que quepa en un hardware determinado; el consumo real de memoria no está medido.
- Licencia MIT, sin restricciones comerciales conocidas, pero la ausencia de pruebas de calidad desaconseja su uso directo en producción sin evaluación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-XS-Engram-Q3_K-GGUF
- Modelo base directo: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF/tree/c273fcbdda76a1db074c2f414cb70edbfca2f2ef
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante Sakura Maya-S Engram Q3_K: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF
- Runtime Project Maya: https://github.com/mw00/project-maya/tree/ffe2e5e53fd5254e7f3492a20e8ad2b51b26a197

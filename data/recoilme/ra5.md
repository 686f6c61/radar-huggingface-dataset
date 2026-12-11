# recoilme/ra5

## Resumen

ra5 es un modelo de difusión text-to-image desarrollado por el usuario recoilme, publicado en Hugging Face bajo licencia MIT. Se trata de una implementación experimental de una UDiT (U-Net con arquitectura transformer) que opera sobre los latentes de FLUX.2 y que destaca por usar self-attention completa en todos los niveles de la pirámide, sin skips entre encoder y decoder, y con un mecanismo de transformer con bucles (looped transformer) en el núcleo de cada nivel. El modelo tiene 398,3 millones de parámetros, de los cuales 13,8 millones corresponden a las compuertas de los bucles.

El modelo resuelve el problema de generación de imágenes a partir de descripciones textuales en una resolución de 256 píxeles, usando latentes de 32×32×32. Su relevancia radica en la exploración arquitectónica: sustituye la U-Net clásica con skips por una pirámide pura donde la información fluye únicamente a través de los niveles, y aplica atención completa en cada uno de ellos. La caption se procesa con un CLIP-L/14 congelado y se inyecta mediante cross-attention en todos los bloques, sin adaptadores ni pooling intermedio.

El repositorio ocupa 6,2 GB y contiene pesos en formato safetensors compatibles con la librería diffusers. El modelo fue creado el 7 de diciembre de 2026 y actualizado dos días después. Cuenta con 6 descargas y 0 likes en el momento de la consulta. La información disponible sobre datos de entrenamiento, benchmarks y capacidades multilingües es muy limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UDiT (U-Net transformer) con self-attention completa en todos los niveles, sin skips enc→dec, con bucles (looped transformer) en el nucleo de cada nivel |
| Parametros totales | 398.266.470 (398,3 M) |
| Parametros activos | No aplica (no es MoE); 13,8 M corresponden a compuertas de bucle |
| Longitud de contexto | No disponible (la caption se procesa con CLIP-L/14, 248 tokens incluyendo el token de inicio) |
| Tipos de cuantizacion | No disponible (la model card menciona fp32 y fp16; fp16 produce NaN en MPS segun el autor) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

La arquitectura de ra5 es una UDiT de tres niveles que opera sobre latentes de 32×32×32 (equivalente a 256 px). El nivel L0 tiene 1024 tokens con anchura 448 y 7 cabezas de atención; L1 tiene anchura 896 y 14 cabezas; L2 tiene anchura 1792 y 28 cabezas. El downsampling y upsampling se realizan con operaciones lineales 2×2 (space-to-depth y pixel-shuffle). Los skips entre encoder y decoder están desactivados: el flujo de información pasa únicamente por la pirámide. El modelo tiene 30 bloques únicos pero ejecuta 66 bloques-paso por forward, ya que el núcleo del bucle se evalúa tres veces (loop_passes=3, loop_blocks=(5,3,1)). Cada bloque incluye FiLM condicionado por el paso de ruido t (adaLN-zero no nulo), self-attention con qk-norm y RoPE 2D, cross-attention hacia la caption, y un MLP con GELU y factor de expansión 2×.

La caption se procesa con un CLIP-L/14 congelado (hidden_states[-2] más final_layer_norm, 768 dimensiones, 248 tokens incluyendo el token de inicio) y se inyecta directamente en la cross-attention de todos los bloques mediante una proyección lineal 768→2c propia de cada bloque. No hay adaptador, pooling ni flujo de texto entre niveles. La model card indica que el modelo fue entrenado sobre un caché combinado de 2,39 millones de pares imagen-texto, con pesos correspondientes al paso 640.000. No se especifica el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación de decodificación especulativa ni attention linear.

## Capacidades

- Generación de imágenes text-to-image a 256 px a partir de descripciones textuales, usando latentes de FLUX.2.
- Condicionamiento por paso de ruido t mediante FiLM en cada bloque.
- Cross-attention hacia la caption en todos los bloques, con máscara de padding para la caption.
- Self-attention completa con qk-norm y RoPE 2D en todos los niveles.
- Arquitectura con bucles (looped transformer) que reutiliza el núcleo de cada nivel tres veces.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No se documentan capacidades multilingües; la model card está redactada en ruso y no especifica idiomas de las captions de entrenamiento.

## Casos de uso

- Generación de imágenes de referencia rápida: el modelo produce imágenes de 256 px a partir de captions en 30 pasos de Euler con cfg 2.0 y shift 2.0, adecuado para prototipado visual y exploración conceptual.
- Investigación en arquitecturas de difusión: al eliminar los skips y usar atención completa con bucles, sirve como banco de pruebas para estudiar el efecto de la topología en la calidad de generación.
- Experimentación con latentes de FLUX.2: permite reutilizar el espacio latente de FLUX.2 en una arquitectura alternativa de menor tamaño (398 M de parámetros) para comparar dinámicas de entrenamiento.
- Docencia y divulgación: su estructura modular (tres niveles, bloques repetidos, FiLM por t) facilita explicar el funcionamiento interno de un transformer de difusión sin la complejidad de una U-Net con skips.
- Generación de datasets sintéticos a pequeña escala: con 2,39 millones de pares de entrenamiento y una resolución de 256 px, puede emplearse para aumentar datos en tareas de visión con requisitos de resolución moderados.
- Pruebas de robustez numérica: la model card documenta que fp16 en MPS produce NaN en algunas captions, lo que lo convierte en un caso de estudio para evaluar estabilidad numérica en distintos backends.
- Reproducción de experimentos: al ser la arquitectura por defecto del código (use_skip=0, loop_passes=3, loop_blocks=(5,3,1), t_dim=256), permite replicar los resultados del autor sin ajustes adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta 143,7 GFLOP por paso a 256 px y el número de parámetros (398,3 M, de los cuales 13,8 M son compuertas de bucle). No se incluyen métricas como FID, CLIP score, MMLU, HumanEval ni GSM8K, que por otra parte no aplican a un modelo text-to-image.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 398,3 M de parámetros, los pesos en fp32 ocupan aproximadamente 1,6 GB y en fp16 unos 0,8 GB; a ello hay que sumar activaciones y el codificador CLIP-L/14 congelado.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPUs de consumo, pero la model card advierte que en MPS con fp16 se producen NaN, por lo que se recomienda fp32 en ese backend.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de parámetros, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería diffusers (pipeline text-to-image). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión.
- Latencia y throughput estimados: no disponibles. Solo se indica que la generación de muestra usa 30 pasos de Euler con cfg 2.0 y shift 2.0.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (text-to-image sobre latentes de FLUX.2 con arquitectura UDiT sin skips). No se dispone de datos de rendimiento, contexto ni licencia de alternativas para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Resolución limitada: el modelo genera imágenes de 256 px (latentes 32×32×32), inferior a los estándares actuales de text-to-image.
- Estabilidad numérica: la model card advierte que en MPS con fp16 se producen NaN en parte de las captions, generando teselas negras; se recomienda fp32 en ese backend.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un caché de 2,39 millones de pares, es probable que herede sesgos del dataset, pero no se especifica su composición.
- Riesgo de alucinación visual: la model card compara las imágenes generadas con los originales del dataset y reconoce que el modelo "doscocina" (reconstruye de forma inventada) parte del contenido, lo que implica divergencia respecto a la caption.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni la longitud máxima de caption más allá de los 248 tokens de CLIP-L/14.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantías. No se documentan restricciones adicionales.
- Caveats para producción: con 6 descargas y 0 likes, el modelo tiene muy poca validación comunitaria; la información sobre entrenamiento (número de tokens, composición del dataset, RLHF/DPO) es incompleta, lo que dificulta evaluar su robustez en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/recoilme/ra5
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

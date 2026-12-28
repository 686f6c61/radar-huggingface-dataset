# NeuralNotwerk/Intern-Decision-2B-Glint-d1q

## Resumen

Intern-Decision-2B-Glint-d1q es una conversión cuantizada a 8 bits del modelo internlm/Intern-Decision-2B, publicada por NeuralNotwerk para su uso exclusivo en el Glint Decision Server (gds), un servidor ligero de decisión tipada. El modelo original es un transformer híbrido de 2.000 millones de parámetros con arquitectura gated-delta-net más atención, orientado a emitir respuestas tipadas (preguntas de tipo noul, choice y score) sobre un estado dado en lugar de generar texto libre.

La ficha publicada pesa 4,8 GB e incluye dos variantes: w8a8 (pesos de 8 bits con activaciones de 8 bits) y w8a8e (la misma, partiendo de un modelo ecualizado). Se han cuantificado 150 matrices del tronco (almacenadas como 156 lineales enteras) de las 24 capas mediante GPTQ contra estadísticas de activación extraídas de 226 peticiones reales de decisión; los embeddings, normas, convolución, puertas y recurrencia del gated-delta-net y los productos de atención permanecen en coma flotante. La torre de visión y el proyector se eliminan: es una build solo de texto.

Su relevancia es limitada y específica: no es un modelo de propósito general, sino un artefacto de despliegue para un servidor concreto (Glint), que ejecuta la decisión sobre matrices enteras en hardware de Intel, AMD y NVIDIA o en CPU. El modelo no corre fuera de Glint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con gated-delta-net y atención (no disponible el número exacto de capas en la ficha; el proceso de cuantización menciona 24 capas) |
| Parametros totales | 2B (según el nombre del modelo base; no se especifica cifra exacta) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (se han medido peticiones de hasta 7.903 tokens) |
| Tipos de cuantizacion | int8, w8a8 y w8a8e (pesos y activaciones de 8 bits, formato d1q) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato d1q de Glint) |

## Arquitectura y entrenamiento

El modelo base Intern-Decision-2B combina capas de gated-delta-net con bloques de atención y feed-forward, según la descripción de las matrices cuantificadas en la ficha. En esta conversión, las proyecciones de gated-delta-net, atención y feed-forward de las 24 capas están en enteros de 8 bits, mientras que embeddings (que también son matriz de salida), normas, convolución del gated-delta-net, puertas, recurrencia y normas de salida, así como los productos de atención, permanecen en coma flotante.

La cuantización se realizó con GPTQ: cada código se resolvió contra estadísticas de activación de 226 peticiones reales de decisión (639 preguntas, 253.769 tokens), sin redondeo directo de pesos. La variante w8a8e añade un paso de ecualización (script eq.py) que escala los canales de entrada de cada matriz entera frente a sus pesos antes de la resolución, de modo que los canales pequeños pierden menos por el escalón de 8 bits sin cambiar la función que computa el modelo. No se dispone de información sobre los datos de entrenamiento del modelo base, ni sobre si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión tipada: responde preguntas de tipo noul, choice y score sobre un estado dado.
- Salida estructurada: el pipeline es text-classification y las respuestas son opciones tipadas, no texto libre.
- Procesamiento de peticiones con contexto largo: se han medido peticiones de hasta 7.903 tokens.
- Ejecución en matrices enteras de 8 bits sobre CPU y GPU (backends CPU, SYCL, HIP, CUDA y Vulkan).
- Solo texto: la torre de visión y el proyector se han eliminado.
- No se dispone de información sobre tool calling, agentes, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Toma de decisiones determinista en un servidor: el modelo responde preguntas tipadas (noul, choice, score) sobre un estado en el servidor Glint, adecuado porque el formato d1q está diseñado para esa API y para hardware entero.
- Enrutamiento o clasificación de peticiones: usar preguntas de tipo choice para seleccionar entre opciones con el estado de la conversación como entrada, aprovechando la ventana de contexto verificada de hasta 7.903 tokens.
- Puntuación de candidatos (score): evaluar alternativas generadas por otro sistema; la ficha advierte que esta capacidad no se ha validado con tráfico real (solo con 40 peticiones inventadas).
- Despliegue en CPU sin GPU: el backend CPU ejecuta sumas enteras bit a bit idénticas a la simulación Python, útil para entornos donde no hay aceleradores.
- Despliegue en GPU de escritorio o estación de trabajo: la build w8a8e, con menos cambios de decisión, se ejecutó en una Radeon AI PRO R9700 con backends SYCL/HIP/Vulkan disponibles.
- Sistemas de decisión con margen grande: las decisiones con un margen de 0,10 o más entre las dos mejores opciones no cambiaron en ninguna de las dos builds (189 de 189 respuestas), por lo que es fiable en escenarios donde las opciones no están empatadas.
- Flujos de bajo volumen y latencia baja: mediana de 57 ms por petición de menos de 1.500 tokens en la Radeon AI PRO R9700, adecuado para decisiones en línea secuenciales.

## Benchmarks y rendimiento

| Run | Diferencia media | Percentil 99 | Mayor | Decisiones cambiadas |
|---|---|---|---|---|
| HIP (Radeon AI PRO R9700), w8a8 | 0,0098 | 0,040 | 0,052 | 9 (3,4%), fuera de límites |
| Simulación entera exacta (38 peticiones), w8a8 | 0,0084 | 0,037 | 0,050 | 3 (2,2%), fuera de límites |
| HIP (Radeon AI PRO R9700), w8a8e | 0,0077 | 0,034 | 0,043 | 4 (1,5%), fuera de límites |
| Simulación entera exacta (38 peticiones), w8a8e | 0,0071 | 0,036 | 0,036 | 3 (2,2%), fuera de límites |

Evaluado sobre 87 peticiones reales (264 respuestas: 205 noul y 59 choice; 219.943 tokens) reservadas para validación y comparadas contra el modelo original en float32. Los límites por defecto de `gds check` para backend float32 son: media 0,01, percentil 99 0,06, mayor 0,15 y 1,5% de decisiones cambiadas; ambas builds superan el umbral de decisiones cambiadas.

Distribución de cambios por margen del original (run HIP, w8a8): 6 de 22 en margen menor de 0,03; 2 de 20 entre 0,03 y 0,05; 1 de 33 entre 0,05 y 0,10; 0 de 189 con 0,10 o más. En w8a8e: 4 de 22, 0 de 20, 0 de 33 y 0 de 189. Concordancia con el original: w8a8 96,1% en noul y 98,3% en choice; w8a8e 98,0% en noul y 100,0% en choice.

Para score, con 40 peticiones inventadas (120 respuestas): w8a8 media 0,0119, mayor 0,074 y 5 cambios; w8a8e media 0,0092, mayor 0,034 y 2 cambios.

Rendimiento (w8a8, una petición a la vez, Radeon AI PRO R9700): 87 peticiones en 17,1 s, 12.889 tokens/s, mediana de 57 ms por petición de menos de 1.500 tokens y 620 ms para la más larga (7.903 tokens).

## Requisitos de hardware

- Tamaño en disco: 2,4 GB por archivo safetensors w8a8/w8a8e (requiere 4,8 GB para el repo completo).
- VRAM estimada: no se indica explícitamente; con pesos de 8 bits de 2B parámetros el requisito base ronda los 2,5-3 GB, pero no hay cifra medida.
- Backends implementados: CPU y SYCL, HIP, CUDA y Vulkan (este último, no medido). Medidos: CPU (simulación bit a bit) y HIP en Radeon AI PRO R9700.
- GPU investigadas pero no medidas: Arc Pro B70 (SYCL y Vulkan), RTX 4090 (CUDA y Vulkan), R9700 (Vulkan) y Metal.
- Conversión: compilación con `cargo build --release` y `make -C kernels/cpu`; los backends de dispositivo se compilan desde `kernels/<nombre>/`.
- Despliegue: exclusivamente en Glint Decision Server (gds). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 57 ms de mediana, 620 ms máximo (7.903 tokens), 12.889 tokens/s, en una Radeon AI PRO R9700 con tráfico secuencial.

## Comparativa con modelos similares

No hay datos de benchmarks publicados en la información disponible que permitan comparar con alternativas; la ficha solo compara consigo misma (float32 de referencia). Tampoco se describen modelos comparables de la misma categoría en la documentación disponible. La diferencia principal con el modelo original internlm/Intern-Decision-2B es el formato: el original está en coma flotante y es multimodal (incluye torre de visión), mientras que esta build es de 8 bits y solo texto.

## Limitaciones y advertencias

- Solo funciona dentro de Glint Decision Server; no es un modelo utilizable en otros frameworks.
- Ambas builds están "fuera de límites": superan el umbral del 1,5% de decisiones cambiadas (3,4% en w8a8 y 1,5% en w8a8e).
- Las decisiones con márgenes pequeños entre las dos mejores opciones son inestables: en menos de 0,03 cambiaron 6 de 22 (w8a8) y 4 de 22 (w8a8e). Los autores recomiendan tratar como indecidida cualquier respuesta cercana a un empate.
- No se ha medido en SYCL, CUDA, Vulkan (B70, R9700, RTX 4090) ni Metal; tampoco con preguntas con respuesta conocida, ni con contextos superiores a 7.903 tokens, ni con tráfico fuera de su propio conjunto.
- La capacidad score no se ha validado con tráfico real: solo con 40 peticiones inventadas.
- Dos ejecuciones correctas del mismo archivo (HIP y simulación) difieren entre sí con media de 0,009 (w8a8) y 0,008 (w8a8e), con 3 decisiones distintas en ambas.
- Sin torre de visión: cualquier entrada multimodal queda descartada.
- Licencia Apache 2.0, permisiva para uso comercial, pero condicionada por la dependencia técnica del servidor Glint.
- Sesgos conocidos, riesgo de alucinación y cobertura de idiomas: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/Intern-Decision-2B-Glint-d1q
- Modelo base: https://huggingface.co/internlm/Intern-Decision-2B
- Repositorio del servidor Glint: https://github.com/NeuralNotwerk/Glint-Decision-Server

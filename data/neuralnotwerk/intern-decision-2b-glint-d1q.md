# NeuralNotwerk/Intern-Decision-2B-Glint-d1q

## Resumen
NeuralNotwerk/Intern-Decision-2B-Glint-d1q es una conversión cuantizada del modelo base internlm/Intern-Decision-2B, orientada a clasificación de texto y a la generación de respuestas estructuradas tipadas (`noul`, `choice`, `score`) sobre un estado, según la especificación del servidor Glint Decision Server (`gds`). El repositorio incluye pesos re-codificados en formatos enteros y de coma flotante de pequeño tamaño (d1q), calibrados con GPTQ a partir de estadísticas de activación reales, y únicamente soporta peticiones de texto: la torre de visión y el proyector del modelo original quedan excluidos.

El modelo base procede de InternLM (referencia: internlm/Intern-Decision-2B) y aquí se ha reorganizado para ejecutarse en las rutas nativas de multiplicación de matrices enteras de Intel (SYCL), AMD (HIP), NVIDIA (CUDA hasta Ada) y CPU, además de rutas Vulkan y Metal en estado experimental. El repositorio ocupa 23,9 GB en total y cada fichero de pesos individual pesa entre 1,71 GB y 2,40 GB, lo que permite desplegar el modelo en GPUs de consumo y hardware acelerado de baja potencia.

Es relevante ahora porque propone un formato de despliegue específico (`d1q`) con tolerancia de error declarada explícitamente sobre un conjunto de 264 peticiones de prueba, lo que facilita evaluar el compromiso entre fidelidad numérica y rendimiento según la plataforma objetivo. El autor advierte, no obstante, que varios de los formatos incluidos quedan "fuera de los límites" de calidad aceptados por ellos mismos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con secciones "gdn" (trunk modificado del Intern-Decision-2B original); no se detalla en la información disponible la estructura exacta de capas ni el tipo de atención |
| Parametros totales | No disponibles (el nombre indica 2B; el modelo base es Intern-Decision-2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 x int8 (w8a8 y w8a8e igualado), int4 x int8 (w4a8), int4 x int4 mixto con secciones críticas en int8 (int4), int4 x int4 completo (int4-all), fp8 (d1q), además de otros formatos de número listados en la tabla del autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`.d1q.safetensors`), con `tokenizer.json`, `config.json` y `RECIPE.md` |

## Arquitectura y entrenamiento
El modelo se presenta como una conversión cuantizada de internlm/Intern-Decision-2B modificada para el servidor Glint Decision Server (`gds`), un servidor ligero cuyo único propósito es responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. En la conversión se re-codifican 150 matrices del trunk (almacenadas como 156 lineales enteras) en códigos de 8 y 4 bits, enteros o de coma flotante. La torre de visión y el proyector del modelo original se eliminan, por lo que el modelo resultante es exclusivamente de texto.

La cuantización está calibrada: GPTQ resuelve cada código de peso frente a estadísticas de activación procedentes de peticiones reales, y las escalas de peso provienen de una búsqueda sobre esas mismas estadísticas, de modo que ningún peso se redondea sin más. Para las entradas, los ficheros enteros usan un factor de paso calibrado por matriz; los ficheros de coma flotante toman el paso de cada fila a partir de su valor máximo en tiempo de ejecución, y los pesos se resuelven contabilizando el ruido que esto introduce. La variante `w8a8e` parte de un modelo igualado (equalised). No se especifican los datos de entrenamiento originales, el número de tokens, la composición del dataset ni si el modelo base concreto recibió RLHF o DPO.

## Capacidades
- Generación de respuestas de clasificación y decisión tipadas: `noul`, `choice` y `score` sobre un estado, según el formato de petición del servidor Glint Decision Server (`gds`).
- Clasificación de texto, conforme a la etiqueta de pipeline `text-classification`.
- Ejecución nativa de multiplicaciones enteras en CPU, Intel (SYCL), AMD (HIP) y NVIDIA (CUDA hasta Ada); rutas Vulkan (Intel, AMD, NVIDIA) y Metal (Apple) indicadas como disponibles o experimentales según el caso.
- Posee únicamente capacidades de texto: la torre de visión y el proyector originales no están presentes.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no indicados).
- La variante NVFP4 está declarada como nativa solo en NVIDIA Blackwell y nunca fue ejecutada en ese hardware por el autor.

## Casos de uso
- Clasificación de texto en producción: el modelo responde peticiones `choice` y `score` sobre un estado, por lo que puede usarse como clasificador de una etiqueta contenida en un conjunto cerrado dentro de un servicio de decisión ligero (el Glint Decision Server).
- Enrutado de consultas en un sistema de atención: dado un texto de entrada, obtener una respuesta `choice` que seleccione el flujo de atención o el departamento correspondiente, con la ventaja de ejecutarse en hardware de bajo consumo mediante los formatos int8 o int4.
- Evaluación de estados y umbrales: con la pregunta `score` y la variante `w8a8e` (9 respuestas cambiadas de 264 en la peor ejecución), construir un clasificador binario o de puntuación con degradación controlada frente al modelo float32.
- Despliegue en CPU: la variante `w8a8` ejecuta nativo en CPU a 209 tokens/s (174 tokens/s en `w8a8e`), lo que permite servir el modelo en servidores sin GPU cuando el volumen de peticiones es moderado.
- Inferencia en GPU de consumo o centros de datos con aceleración entera: las rutas SYCL/HIP/CUDA nativas reportan entre 11.852 y 19.051 tokens/s en `w8a8e`, adecuadas para servicios de clasificación con peticiones cortas y alta concurrencia.
- Despliegue en dispositivos embebidos con aceleradores: la ruta Metal (Apple) reporta 6.414 tokens/s en `w8a8e`, y existe ruta para la NPU Rockchip RK3588 (sin probar, según el autor) para ejecutar clasificación local.
- Selección de formato según plataforma: dado que el autor documenta el número de respuestas modificadas por formato y hardware (por ejemplo, 9 de 264 en `w8a8e` frente a 55 en `int4-all`), el modelo permite negociar el tamaño del fichero (1,71 GB a 2,40 GB) frente a la fidelidad de la decisión en cada destino.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una tabla de fidelidad y rendimiento sobre 264 peticiones de prueba en distintos formatos y plataformas:

| Formato | Tamano | Peor ejecucion (media / p99 / max; respuestas cambiadas de 264) | CPU | SYCL (Intel) | HIP (AMD) | CUDA (NVIDIA hasta Ada) |
|---|---|---|---|---|---|---|
| w8a8 | 2,40 GB | 0,0106 / 0,040 / 0,052; 13 cambiadas (4,9 %); fuera de limites | 209 tokens/s, 9 cambiadas | 11.929 tokens/s, 9 cambiadas | 12.825 tokens/s, 9 cambiadas | 19.025 tokens/s, 9 cambiadas |
| w8a8e | 2,40 GB | 0,0083 / 0,037 / 0,044; 9 cambiadas (3,4 %); fuera de limites | 174 tokens/s, 9 cambiadas | 11.852 tokens/s, 7 cambiadas | 12.820 tokens/s, 4 cambiadas | 19.051 tokens/s, 6 cambiadas |
| w4a8 | 1,71 GB | 0,0382 / 0,146 / 0,174; 29 cambiadas (11,0 %); no recomendado | ejecuta, no evaluado | 29 cambiadas | sin probar | sin probar |
| int4 (mixto) | 2,33 GB | 0,0111 / 0,042 / 0,062; 10 cambiadas (3,8 %); fuera de limites | ejecuta, no evaluado | 10 cambiadas | sin probar | sin probar |
| int4-all | 1,71 GB | 0,0939 / 0,275 / 0,396; 55 cambiadas (20,8 %); no recomendado | ejecuta, no evaluado | 55 cambiadas | sin probar | sin probar |
| fp8 | no indicado | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |
| w8a8 / w8a8e (Vulkan Intel / AMD / NVIDIA y Metal) | 2,40 GB | Las mismas metricas de la fila correspondiente | - | 5.691 / 5.707 tokens/s (Intel) | 5.288 / 5.280 tokens/s (AMD) | 6.370 / 6.414 tokens/s (NVIDIA) |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente el tamano del fichero de pesos, entre 1,71 GB (formatos int4) y 2,40 GB (int8 y fp8), más el overhead de activaciones y del runtime. No se publican cifras de VRAM pico exactas.
- GPU recomendadas: rutas nativas documentadas para Intel (SYCL), AMD (HIP) y NVIDIA (CUDA hasta Ada, con volúmenes de memoria del orden de 4 GB o más dado el tamano de los ficheros). La ruta NVFP4 requiere NVIDIA Blackwell, no probada por el autor.
- Cabe en GPU de consumo: sí, los ficheros de 1,71-2,40 GB son compatibles con GPUs de consumo actuales; también ejecuta en CPU (209 tokens/s en w8a8).
- Opciones de despliegue: exclusivamente en el servidor Glint Decision Server (`gds`) según la model card; no hay referencias a vLLM, llama.cpp, Ollama ni TGI. Plataformas soportadas: CPU, SYCL (Intel), HIP (AMD), CUDA (NVIDIA), Vulkan (Intel, AMD, NVIDIA), Metal (Apple) y Rockchip RK3588 (NPU, no probada).
- Latencia y throughput estimados: CPU 209 tokens/s (w8a8) y 174 tokens/s (w8a8e); SYCL 11.929-11.852 tokens/s; HIP 12.825-12.820 tokens/s; CUDA hasta Ada 19.025-19.051 tokens/s; Vulkan Intel 5.691-5.707 tokens/s, AMD 5.288-5.280 tokens/s, NVIDIA 6.370-6.414 tokens/s. Las cifras corresponden a los formatos int8 indicados; los formatos int4 están en su mayoría sin probar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralNotwerk/Intern-Decision-2B-Glint-d1q | No disponibles (base 2B) | No disponible | No hay benchmarks estándar; fidelidad declarada sobre 264 peticiones | Apache 2.0 | Hugging Face (0 descargas, 1 like en la fecha de consulta); solo ejecutable en Glint (`gds`) |
| internlm/Intern-Decision-2B (modelo base) | No disponibles | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face |
| Otros modelos de clasificación de tamano 2B cuantizados | No disponibles | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos alternativos comparables en la documentación consultada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de internlm/Intern-Decision-2B, el modelo hereda los sesgos del base, que no se detallan.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos abiertos, pero todos los formatos incluidos pueden producir respuestas de decisión incorrectas: incluso el mejor formato (`w8a8e`) cambia 9 de 264 respuestas en la peor ejecución frente a float32; `w4a8` (11,0 %) e `int4-all` (20,8 %) están explícitamente no recomendados, y el propio autor marca todos los formatos como "fuera de sus límites" de calidad.
- Limitaciones de contexto e idioma: ni la longitud de contexto ni los idiomas soportados están indicados; el modelo funciona solo con texto (sin torre de visión ni proyector).
- Restricciones de licencia: Apache 2.0, sin restricciones para uso comercial conocidas, aunque deben verificarse los términos del modelo base internlm/Intern-Decision-2B.
- Dependencia de plataforma: el modelo solo se ejecuta dentro del Glint Decision Server (`gds`); no es utilizable en runtimes convencionales. Las rutas NVFP4 (Blackwell), Rockchip NK3588 y Metal están declaradas sin probar, y la mayoría de las combinaciones int4 en HIP, CUDA o Vulkan no se han validado.
- El fichero fp8 aparece truncado en la documentación disponible, por lo que sus métricas de fidelidad y rendimiento no pueden confirmarse.
- El modelo no dispone de descargas ni adopción verificable (0 descargas, 1 like) y fue creado y actualizado en diciembre de 2026, por lo que carece de historial de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/NeuralNotwerk/Intern-Decision-2B-Glint-d1q
- Modelo base: https://huggingface.co/internlm/Intern-Decision-2B
- Servidor Glint Decision Server (`gds`): https://github.com/NeuralNotwerk/Glint-Decision-Server

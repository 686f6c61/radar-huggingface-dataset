# NeuralNotwerk/Decider-4B-Glint-d1q

## Resumen

Decider-4B-Glint-d1q es una familia de buildes cuantizados del modelo base roudone/Decider-4B, publicada por NeuralNotwerk el 26 de diciembre de 2026. Se trata de un modelo de decisión y clasificación de 4.000 millones de parámetros orientado a responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado, y empaquetado en los formatos propietarios `d1q` del servidor Glint (`gds`), un servidor pequeño que ejecuta la inferencia sobre hardware de matrices enteras de Intel, AMD y NVIDIA o sobre CPU.

La relevancia de esta publicación no está en el modelo base, sino en la ingeniería de cuantización: los pesos de 208 matrices del tronco se recodifican en códigos de 8 y 4 bits, enteros o de coma flotante pequeña, calibrados con GPTQ contra estadísticas de activación de peticiones reales, en lugar de un redondeo directo. El repositorio incluye seis variantes (`w8a8`, `w8a8e`, `w4a8`, `int4`, `int4-all`, `fp8`) con métricas de divergencia frente al modelo en float32 medidas sobre 853 respuestas, lo que convierte al repositorio en un caso de estudio de cuantización con benchmarking por formato y por plataforma.

El punto de entrada recomendado por el autor es `decider-4b-w8a8e.d1q.safetensors` (4,87 GB, 8 bits con ecualización de canales), que solo cambia 26 de 853 respuestas (3,0 %) en la peor ejecución registrada. El repositorio completo ocupa 46,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base roudone/Decider-4B; la model card menciona bloques gdn y atención en capas concretas, sin especificar la arquitectura completa) |
| Parametros totales | 4B (4.000 millones, segun el nombre del modelo base) |
| Parametros activos | no disponible (no MoE) |
| Longitud de contexto | no disponible (el mayor lote medido en la tabla de rendimiento es de 7.966 tokens, sin indicar si es el limite del contexto) |
| Tipos de cuantizacion | int8 x int8 (w8a8), int8 x int8 con ecualizacion de canales (w8a8e), int4 x int8 (w4a8), int4 x int4 con secciones criticas en int8 (int4), int4 x int4 en todas las matrices (int4-all), FP8 E4M3 x FP8 (fp8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con sufijo `.d1q` (formato propietario del servidor Glint); tokenizer en `release/tokenizer/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4.000 millones de parámetros del que esta publicación no detalla la arquitectura interna. La model card sí revela parte de la nomenclatura de capas al describir el reparto de precisión de las variantes `int4`: hay bloques identificados como `gdn_out`, `gdn_in`, `feed-forward input`, `feed-forward output`, `attention input` y `attention output`, distribuidos en capas L0 a L31, lo que indica un tronco de 32 capas con módulos diferenciados de feed-forward y atención.

El proceso de conversión es el elemento técnico diferencial. Según el autor, todas las variantes están calibradas: GPTQ resolvió cada código de peso contra estadísticas de activación extraídas de peticiones reales y las escalas de peso provienen de una búsqueda sobre esas mismas estadísticas. En los ficheros enteros se aplica además un factor de paso calibrado por matriz para las entradas; en los de coma flotante, el paso de cada fila se toma en tiempo de ejecución a partir de su valor máximo, y los pesos se resolvieron contabilizando el ruido que esto introduce. La variante `w8a8e` añade ecualización de canales antes de codificar a 8 bits. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La métrica de control es la divergencia frente al modelo en float32 sobre un conjunto de 853 respuestas, expresada como media, percentil 99 y máximo, junto con el número de respuestas cambiadas.

| Variante | Tamaño | Media / p99 / max | Respuestas cambiadas | Valoración del autor |
|---|---|---|---|---|
| `w8a8e` (8 bits + ecualizacion) | 4,87 GB | 0,0141 / 0,061 / 0,137 | 26 (3,0 %) | Recomendada |
| `w8a8` (8 bits) | 4,86 GB | 0,0211 / 0,091 / 0,131 | 28 (3,3 %) | Aceptable |
| `int4` (int4 con secciones criticas en int8) | 4,30 GB | 0,0229 / 0,086 / 0,131 | 36 (4,2 %) | Aceptable; 32 % del trabajo de multiplicacion en int4 |
| `fp8` (E4M3) | 4,86 GB | 0,0272 / 0,123 / 0,351 | 41 (4,8 %) | Fuera de los limites declarados |
| `w4a8` (int4 x int8) | 3,08 GB | 0,0585 / 0,269 / 0,601 | 86 (10,1 %) | Fuera de limites; no recomendada |
| `int4-all` (int4 en todas las matrices) | 3,08 GB | 0,1362 / 0,551 / 0,705 | 152 (17,8 %) | Fuera de limites; no recomendada |

En la variante `int4`, el reparto es explícito: las matrices `feed-forward input` y `feed-forward output` de L15-L30 concentran el 32 % del trabajo de multiplicación y el 13 % del tamaño del fichero en int4 x int4; el resto (bloques gdn, feed-forward de L0-L14 y L31, y atención en las capas L3, L7, L11, L15, L19, L23, L27 y L31) se mantiene en int8 x int8 y supone el 68 % del trabajo de multiplicación y el 57 % del fichero.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado, con tres tipos declarados: `noul`, `choice` y `score`. Es la función principal y la única documentada.
- Clasificación y decisión puntuada, coherente con los tags `decision-model` y `classification` del repositorio.
- Ejecución sobre matrices enteras nativas en GPU Intel (SYCL), AMD (HIP), NVIDIA (CUDA) y sobre CPU, según la matriz de compatibilidad de la model card.
- Soporte opcional de descodificación en portátiles y placas embebidas mediante Vulkan, Metal y la NPU del Rockchip RK3588, aunque el autor marca estas rutas como no probadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible. El servidor `gds` descrito hace una única tarea, responder preguntas tipadas sobre un estado.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades multimodales (visión, audio) o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Enrutado de peticiones en un servidor de decisión: usando el formato de preguntas `choice`, el modelo elige entre alternativas discretas sobre un estado, que es exactamente la interfaz que expone el servidor Glint; `w8a8e` es la variante adecuada porque solo altera el 3,0 % de las respuestas.
- Clasificación con umbral en pipelines de datos: la interfaz `score` permite obtener una puntuación y decidir con un umbral propio, lo que encaja en tareas de filtrado o moderación donde la precisión en 8 bits con ecualización de canales es suficiente.
- Despliegue en CPU sin GPU: la variante `w8a8e` "runs, slow, native" sobre CPU con 25 respuestas cambiadas de 853, lo que permite servir el modelo en máquinas sin acelerador dedicado.
- Inferencia en GPU de consumo o embebida: las variantes `w8a8` y `w8a8e` ocupan 4,86-4,87 GB y corren en rutas Vulkan y Metal, además de la NPU del RK3588 (aunque esta última está sin probar), lo que abre el despliegue en placas como el RK3588.
- Evaluación de cuantización como referencia metodológica: el repositorio publica, para seis formatos, la divergencia media, percentil 99 y máximo frente a float32 sobre 853 respuestas, lo que sirve para calibrar expectativas sobre el impacto real de int4 e int8 en este tipo de modelos.
- Selección de precisión por secciones críticas: la variante `int4` demuestra una estrategia concreta de precisión mixta (int4 solo donde reduce el trabajo de multiplicación sin degradar la salida, 4,2 % de respuestas cambiadas frente al 17,8 % de `int4-all`) aplicable a otros modelos de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes). Únicamente se ofrecen métricas de fidelidad frente a float32 y medidas de latencia por plataforma:

| Variante | Divergencia media / p99 / max | Respuestas cambiadas (de 853) |
|---|---|---|
| `w8a8e` | 0,0141 / 0,061 / 0,137 | 26 (3,0 %) |
| `w8a8` | 0,0211 / 0,091 / 0,131 | 28 (3,3 %) |
| `int4` | 0,0229 / 0,086 / 0,131 | 36 (4,2 %) |
| `fp8` | 0,0272 / 0,123 / 0,351 | 41 (4,8 %) |
| `w4a8` | 0,0585 / 0,269 / 0,601 | 86 (10,1 %) |
| `int4-all` | 0,1362 / 0,551 / 0,705 | 152 (17,8 %) |

| Plataforma | Medición declarada |
|---|---|
| HIP (AMD), `w8a8` | 35 / 329 / 1.160 ms para 161 / 2.326 / 7.966 tokens |
| CUDA (NVIDIA hasta Ada), `w8a8` | 25 / 213 / 868 ms para 150 / 2.230 / 7.780 tokens |
| CUDA (NVIDIA hasta Ada), `w8a8e` | 20,0 s para las 204 peticiones (178.326 tokens) |
| Vulkan Intel, `w8a8` | 1,3 s para 2.230 tokens |
| Vulkan AMD, `w8a8` | 0,76 s para 2.230 tokens |
| Vulkan NVIDIA, `w8a8` | 0,67 s para 2.230 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,08 GB y 4,87 GB según variante (`w4a8` e `int4-all` 3,08 GB; `int4` 4,30 GB; `w8a8`, `w8a8e` y `fp8` en torno a 4,86-4,87 GB). El repositorio completo ocupa 46,6 GB.
- GPUs recomendadas: rutas validadas con Intel (SYCL y Vulkan), AMD (HIP y Vulkan) y NVIDIA (CUDA hasta Ada, y Vulkan). NVFP4 es nativo solo en NVIDIA Blackwell y el autor declara explícitamente que nunca lo ha ejecutado allí.
- Cabe en GPU de consumo: sí. Con 3-5 GB de pesos, cualquier GPU con al menos 6 GB de VRAM puede alojar la variante recomendada; CUDA hasta Ada y Vulkan en NVIDIA están medidos. Apple Metal y Rokchip RK3588 aparecen como rutas no probadas.
- Opciones de despliegue: el modelo "runs only in Glint" según el autor; el servidor de referencia es Glint Decision Server (`gds`), disponible en GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y los ficheros `.d1q` no son formatos estándar de esos motores.
- Latencia y throughput: en CUDA (hasta Ada), 150 tokens en 25 ms y 7.780 tokens en 868 ms con `w8a8`; en HIP, 161 tokens en 35 ms y 7.966 tokens en 1.160 ms; en Vulkan, 0,67 s (NVIDIA), 0,76 s (AMD) y 1,3 s (Intel) para 2.230 tokens. Sobre CPU el autor lo describe como "slow" sin cifras.
- En SYCL (Intel), HIP (AMD), CUDA (NVIDIA), Vulkan y CPU, el formato se ejecuta de forma nativa; en varias combinaciones de Vulkan y en `fp8` sobre CUDA/HIP el autor indica que se ensancha a float16, float32 o int8 antes de multiplicar, con pérdida de exactitud o rendimiento.

## Comparativa con modelos similares

No hay en la información proporcionada modelos comparables de la misma categoría con datos de parámetros, contexto o rendimiento. La única comparación disponible es interna, entre las seis variantes de cuantización del mismo modelo base (ver tabla de benchmarks). Frente al modelo base roudone/Decider-4B en su formato original, las variantes aquí publicadas trades aproximadamente 3-18 % de respuestas alteradas por reducciones de tamaño de entre 3 y 5 GB respecto a un peso de 4B en 16 bits, pero no se dispone de especificaciones del repositorio base.

## Limitaciones y advertencias

- El autor marca dos variantes (`w4a8` e `int4-all`) como "fuera de nuestros límites" y "no recomendadas": cambian 86 (10,1 %) y 152 (17,8 %) de 853 respuestas en la peor ejecución. No deben usarse en producción sin validación propia.
- La variante `fp8` también queda "fuera de nuestros límites" con 41 respuestas cambiadas (4,8 %) y un máximo de divergencia de 0,351, notablemente superior al de las variantes enteras de 8 bits.
- Los ficheros solo se ejecutan en Glint (`gds`); no son cargables en vLLM, llama.cpp, Ollama, TGI ni transformers estándar. Esto implica dependencia de un servidor con un único mantenedor.
- La model card advierte de que NVFP4 es nativo solo en NVIDIA Blackwell y que nunca se ha probado en esa plataforma; la NPU del RK3588 y Apple Metal aparecen sin probar.
- Varias rutas de Vulkan no disponen de driver o instrucción nativa para las operaciones int4, por lo que se ensanchan a int8 o float16; el rendimiento en esas rutas no está medido.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de robustez. Al ser un modelo de decisión con interfaz de clasificación, los errores se manifiestan como respuestas cambiadas frente a float32, cuantificadas pero no caracterizadas por tipo de error.
- Idiomas soportados: no declarados. No hay garantía de comportamiento multilingüe.
- Contexto máximo: no declarado; el mayor lote medido es de 7.966 tokens, pero no se afirma que sea el límite de la ventana.
- Licencia Apache 2.0: permite uso comercial, pero la obra derivada debe conservar los avisos correspondientes; el autor pide además una relación de modificación declarada en la model card.
- El repositorio no registra descargas ni likes en el momento de la consulta y fue creado tres días antes de la última actualización, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NeuralNotwerk/Decider-4B-Glint-d1q
- Modelo base: https://huggingface.co/roudone/Decider-4B
- Servidor Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Paper, blog o demos adicionales: no disponibles en la información proporcionada.

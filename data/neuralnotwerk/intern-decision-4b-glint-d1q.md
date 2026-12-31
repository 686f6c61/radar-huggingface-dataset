# NeuralNotwerk/Intern-Decision-4B-Glint-d1q

## Resumen

Intern-Decision-4B-Glint-d1q es una conversión cuantizada del modelo base internlm/Intern-Decision-4B, publicada por NeuralNotwerk el 28 de diciembre de 2026. Se trata de un modelo de decisión orientado a clasificación de texto que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado, y que ha sido reencodado al formato propietario `d1q` (integer y small float) para ejecutarse exclusivamente en el Glint Decision Server (`gds`), un servidor ligero que aprovecha las unidades matriciales enteras de GPUs Intel, AMD y NVIDIA, o bien CPU.

La conversión afecta a 200 matrices del tronco (almacenadas como 208 lineales enteras), que se recodifican en códigos de 8 y 4 bits, enteros o flotantes. Es un build **solo texto**: la torre de visión y el proyector del modelo original se han eliminado. El repositorio ocupa 47,0 GB e incluye múltiples variantes de precisión (w8a8, w8a8e, w4a8, int4, int4-all, fp8) con calibración GPTQ sobre estadísticas de activación reales.

Su relevancia actual radica en que demuestra una vía de despliegue de modelos de decisión de 4B parámetros sobre hardware muy heterogéneo (incluido Rockchip RK3588 NPU), con throughput de hasta 9.107 tokens/s en CUDA y 84 tokens/s en CPU, a costa de aceptar desviaciones frente al modelo float32 que el propio autor reconoce como "fuera de nuestros límites" en varios formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Intern-Decision-4B (arquitectura interna no detallada en la información disponible); tronco con atenciones y secciones gdn/feed-forward |
| Parametros totales | 4B (según el nombre del modelo base); número exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 x int8 (w8a8, w8a8e), int4 x int8 (w4a8), int4 x int4 mixto (int4), int4 x int4 completo (int4-all), FP8 E4M3 (fp8); todos en formato d1q |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `d1q.safetensors` (safetensors con codificación d1q propietaria de Glint Decision Server); incluye `release/tokenizer.json` y `release/config.json` |

## Arquitectura y entrenamiento

El modelo deriva de internlm/Intern-Decision-4B, un modelo de decisión de 4.000 millones de parámetros. La conversión reencodifica 200 matrices del tronco (208 lineales enteras) con GPTQ: cada código de peso se resuelve frente a estadísticas de activación obtenidas de peticiones reales, y las escalas de peso provienen de una búsqueda sobre esas mismas estadísticas, de modo que ningún peso se redondea directamente. En los ficheros enteros, el factor de paso de las entradas se calibra por matriz; en los ficheros flotantes, el paso de cada fila se toma en tiempo de ejecución de su valor máximo.

La variante `int4` mantiene las secciones críticas en 8 bits x 8 bits (91 % del trabajo de multiplicación y 69 % del fichero: `gdn_out`, `gdn_in`, entradas y salidas de feed-forward y de atención en las capas 0-31) y solo aplica int4 x int4 al 9 % restante del cómputo (4 % del fichero: feed-forward input L26-L30 y feed-forward output L27-L30). La variante `w8a8e` parte de un modelo "equalizado" para reducir el error de cuantización. No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Responde preguntas tipadas sobre un estado: `noul`, `choice` y `score`, orientadas a toma de decisiones y clasificación de texto.
- Clasificación de texto (`pipeline_tag: text-classification`).
- Ejecución nativa en unidades matriciales enteras de CPU, SYCL (Intel), HIP (AMD), CUDA (NVIDIA hasta Ada), Vulkan (Intel, AMD, NVIDIA) y Metal (Apple); soporte experimental en NPU Rockchip RK3588.
- Ejecución exclusivamente dentro de Glint Decision Server (`gds`); no es un modelo de generación libre.
- Solo texto: la torre de visión y el proyector del modelo base han sido eliminados en esta conversión.
- No se documenta soporte de tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Enrutamiento de peticiones en un servidor de decisión: el modelo responde preguntas `choice` sobre el estado recibido, lo que permite clasificar solicitudes entrantes y dirigirlas al servicio adecuado dentro de un pipeline con `gds`.
- Puntuación de candidatos en sistemas de ranking: mediante preguntas `score`, se asigna una puntuación a cada estado o elemento y se ordena la lista resultante.
- Clasificación de texto en producción sobre hardware mixto: al ejecutarse en CPU, SYCL, HIP, CUDA y Vulkan, permite desplegar en parques heterogéneos (servidores Intel, AMD y NVIDIA) sin recompilar el modelo por plataforma.
- Despliegue en dispositivos edge: la variante nativa para NPU Rockchip RK3588 (no probada) abre la puerta a inferencia en placas embebidas, aunque el autor no ha validado esa ruta.
- Validación de decisiones en tiempo real en CPU: con 84 tokens/s en CPU para w8a8 y w8a8e, es viable para cargas moderadas sin GPU dedicada.
- Servicios de alto throughput en GPU: con hasta 9.107 tokens/s en CUDA (w8a8) y 7.163 tokens/s en HIP, adecuado para clasificación masiva por lotes.
- Experimentación con cuantización de precisión mixta: el repositorio incluye múltiples formatos y una tabla de desviaciones frente al modelo float32, útil para investigar el compromiso precisión/tamaño en hardware entero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor sí publica métricas de fidelidad frente al modelo float32 y de throughput por plataforma, resumidas a continuación.

| Formato | Tamano | Desviacion media / p99 / maxima (264 respuestas) | Respuestas cambiadas | CPU (tok/s) | SYCL Intel (tok/s) | HIP AMD (tok/s) | CUDA NVIDIA hasta Ada (tok/s) | Vulkan Intel (tok/s) | Vulkan AMD (tok/s) | Vulkan NVIDIA (tok/s) |
|---|---|---|---|---|---|---|---|---|---|---|
| w8a8 | 4,85 GB | 0,0149 / 0,082 / 0,110 | 12 (4,5 %) | 84 | 5.476 | 7.163 | 9.107 | 2.846 | 2.831 | 3.121 |
| w8a8e | 4,86 GB | 0,0104 / 0,047 / 0,075 | 6 (2,3 %) | 84 | 5.439 | 7.174 | 9.093 | 2.840 | 2.830 | 3.104 |
| w4a8 | 3,07 GB | 0,0321 / 0,123 / 0,148 | 21 (8,0 %) | no juzgado | 21 cambiadas | no probado | no probado | no probado | no probado | no probado |
| int4 (mixto) | 4,69 GB | 0,0178 / 0,099 / 0,113 | 5 (1,9 %) | no juzgado | 5 cambiadas | no probado | no probado | no probado | no probado | no probado |
| int4-all | 3,07 GB | 0,1402 / 0,491 / 0,497 | 67 (25,4 %) | no juzgado | 67 cambiadas | no probado | no probado | no probado | no probado | no probado |

Todas las variantes están marcadas por el autor como "fuera de nuestros límites"; `int4-all` está además marcada como **no recomendada**. NVFP4 es nativo solo en NVIDIA Blackwell y el autor indica que nunca lo ha ejecutado allí. Los datos de fp8 no aparecen completos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: entre 3,07 GB (w4a8, int4-all) y 4,86 GB (w8a8e) para los pesos; el espacio de trabajo en tiempo de ejecución no está documentado.
- GPU recomendadas: NVIDIA CUDA (hasta Ada; Blackwell nativo no probado), AMD HIP, Intel SYCL y Vulkan en las tres marcas; Apple Metal (shader arithmetic, no probado en estas variantes enteras).
- Cabe en GPU de consumo: el tamaño de pesos (3-5 GB) es compatible con GPUs de 8 GB o más; el autor no detalla modelos concretos de consumo.
- Despliegue: exclusivamente Glint Decision Server (`gds`), que expone backends CPU, SYCL, HIP, CUDA, Vulkan, Metal y NPU RK3588. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 84 tokens/s en CPU; 2.830-3.121 tokens/s en Vulkan; 5.439-7.174 tokens/s en SYCL/HIP; hasta 9.107 tokens/s en CUDA.
- Plataformas no probadas por el autor: CUDA Blackwell en todas las variantes enteras, Metal y NPU RK3588 en la mayoría de formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intern-Decision-4B-Glint-d1q (este) | 4B (no confirmado) | no disponible | Hasta 9.107 tok/s en CUDA; 12 de 264 respuestas alteradas en w8a8 | Apache-2.0 | Hugging Face, solo ejecutable en `gds` |
| internlm/Intern-Decision-4B (base) | 4B | no disponible | No publicado en la información disponible | No disponible en la información proporcionada | Hugging Face (modelo base) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos alternativos de la misma categoría (modelos de decisión de 4B) en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- **Fidelidad insuficiente según el propio autor**: todas las variantes se marcan como "fuera de nuestros límites" en términos de distancia al modelo float32; `int4-all` cambia 67 de 264 respuestas (25,4 %) y está expresamente no recomendada.
- **Ejecución restringida**: el formato `d1q` solo funciona en Glint Decision Server (`gds`); no es portable a otros runtimes.
- **Sin visión**: la torre de visión y el proyector se han eliminado; cualquier tarea multimodal no es posible con esta conversión.
- **Cobertura de plataformas incompleta**: muchas combinaciones formato/plataforma están sin probar (CUDA Blackwell, Metal, NPU RK3588 en la mayoría de formatos); NVFP4 nunca se ha ejecutado en Blackwell.
- **Idiomas no especificados**: no se documenta qué idiomas soporta el modelo, lo que impide garantizar calidad multilingüe.
- **Contexto no especificado**: no se indica la longitud de contexto máxima, relevante para decisiones que dependan de estados largos.
- **Riesgo de alucinación**: no se documenta; al ser un modelo de clasificación/decisión con respuestas tipadas, el riesgo se traslada a respuestas incorrectas más que a texto libre.
- **Licencia**: Apache-2.0 permite uso comercial, pero la dependencia de `gds` introduce una restricción práctica de portabilidad.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible.
- **Madurez**: repositorio con 0 descargas y 1 like en el momento de la consulta, creado dos días antes de la fecha de esta ficha; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/Intern-Decision-4B-Glint-d1q
- Modelo base: https://huggingface.co/internlm/Intern-Decision-4B
- Glint Decision Server (repositorio): https://github.com/NeuralNotwerk/Glint-Decision-Server

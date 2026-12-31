# NeuralNotwerk/d3-lite-Glint-d1q

## Resumen

d3-lite-Glint-d1q es una conversión cuantizada del modelo base vllm-sr/d3-lite realizada por NeuralNotwerk, orientada a su ejecución en el Glint Decision Server (gds), un servidor ligero que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El modelo no es de propósito general: está diseñado como modelo de decisión y clasificación de texto, y solo funciona dentro del ecosistema Glint, no como un modelo generativo estándar.

La conversión re-codifica 150 matrices del modelo de lenguaje (almacenadas como 156 lineales enteras) en formatos d1q de enteros de 8 y 4 bits y floats pequeños (FP8 E4M3 y MXFP8), manteniendo el torre de visión y su proyector sin cuantizar en un archivo separado. El repositorio ocupa 14,5 GB e incluye múltiples variantes de precisión con distintos compromisos entre exactitud y rendimiento.

Es relevante porque ofrece una vía de despliegue en hardware de matrices enteras de Intel, AMD y NVIDIA (o CPU) para tareas de decisión estructurada, con calibración mediante GPTQ sobre estadísticas de activaciones reales. Sin embargo, todas las variantes quedan fuera de los límites de exactitud autoimpuestos por el autor frente al modelo float32, y algunas presentan tasas de cambio de respuesta significativas (hasta 21,1 % en la variante int4-all).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base vllm-sr/d3-lite); conversión d1q con GPTQ sobre matrices lineales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 (int8), W4A8 (int4 x int8), int4 (int4 x int4 con secciones críticas int8 x int8), int4-all (int4 x int4 en todas las matrices), FP8 E4M3, MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (.d1q.safetensors) |
| Tamano del repositorio | 14,5 GB total; archivos individuales de 1,27 GB a 1,54 GB |
| Pipeline | text-classification |
| Modelo base | vllm-sr/d3-lite |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base vllm-sr/d3-lite, que no se detalla en la información disponible. La model card indica que las 150 matrices del modelo de lenguaje (156 lineales enteras) se re-codifican a formatos d1q, y que el torre de visión junto con su proyector se copian sin cuantizar en `d3-lite.vision.safetensors`, necesario solo para imágenes y vídeo. En las variantes int4, se distinguen secciones críticas: `int4 x int4` cubre el 16 % del trabajo de multiplicación y el 3 % del archivo (feed-forward input y output de las capas L16-L22), mientras que `int8 x int8` cubre el 84 % restante del trabajo y el 28 % del archivo (gdn_in/gdn_out, feed-forward de L0-L15 y L23, y attention input/output de L3, L7, L11, L15, L19 y L23).

La cuantización está calibrada: GPTQ resuelve cada código de peso frente a estadísticas de activaciones de peticiones reales, y las escalas de peso provienen de una búsqueda sobre esas mismas estadísticas, sin redondeo directo. En las variantes enteras se usa un factor de paso calibrado por matriz; en las de float, el paso por fila se toma del valor máximo en tiempo de ejecución y los pesos se resuelven contando el ruido que esto añade. La model card no menciona datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base y no está disponible en esta ficha.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: los tipos `noul`, `choice` y `score` son el único modo de interacción previsto.
- Clasificación de texto, según el pipeline declarado (`text-classification`).
- Procesamiento de imágenes y vídeo mediante el torre de visión incluido en `d3-lite.vision.safetensors` (no cuantizado).
- Ejecución en hardware de matrices enteras de Intel, AMD y NVIDIA, así como en CPU.
- Ejecución específica en el Glint Decision Server (gds); la model card indica explícitamente que el modelo "solo funciona en Glint".
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, modo thinking ni capacidades multilingües específicas.

## Casos de uso

- Enrutamiento de decisiones en servidores Glint: el modelo responde preguntas `choice` sobre un estado para seleccionar una opción entre varias, integrándose en el flujo del servidor gds que ya consume el formato d1q.
- Clasificación de texto en pipelines gds: dado que el pipeline declarado es `text-classification`, se puede usar para etiquetar entradas dentro de las consultas tipadas del servidor.
- Puntuación de estados con `score`: asignar una puntuación a un estado concreto, útil en sistemas de priorización o ranking internos del servidor Glint.
- Despliegue en CPU y hardware heterogéneo: la variante W8A8 reporta ejecución en CPU (341 tokens/s, lento, nativo) y en SYCL/HIP/CUDA/Vulkan con cifras de rendimiento, lo que permite usar el modelo en entornos sin GPU dedicada.
- Inferencia en aceleradores de bajo consumo: la model card contempla Rockchip RK3588 (NPU) y Metal de Apple, aunque sin pruebas realizadas, lo que lo hace candidato para edición en dispositivos con limitaciones de memoria.
- Evaluación de tolerancia a la cuantización: el repositorio incluye múltiples formatos con métricas de cambio de respuesta (de 3 a 38 respuestas cambiadas de 180), lo que permite a investigadores comparar el impacto de cada formato antes de elegir uno para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad frente al modelo float32 (180 respuestas evaluadas) y rendimiento por plataforma:

| Variante | Tamano | peor ejecución: media / p99 / max, respuestas cambiadas de 180 | Mejor plataforma reportada |
|---|---|---|---|
| W8A8 | 1,52 GB | 0,0123 / 0,103 / 0,108, 4 cambiadas (2,2 %) | CUDA 23.619 tok/s, 1 cambiada |
| W4A8 | 1,27 GB | 0,0544 / 0,261 / 0,315, 12 cambiadas (6,7 %) | SYCL nativo, 12 cambiadas |
| int4 | 1,48 GB | 0,0135 / 0,062 / 0,062, 3 cambiadas (1,7 %) | SYCL nativo, 3 cambiadas |
| int4-all | 1,27 GB | 0,1615 / 0,714 / 0,744, 38 cambiadas (21,1 %) | SYCL nativo, 38 cambiadas |
| FP8 | 1,52 GB | 0,0223 / 0,114 / 0,137, 6 cambiadas (3,3 %) | SYCL nativo |
| MXFP8 | 1,54 GB | 0,0193 / 0,101 / 0,101, 4 cambiadas (2,2 %) | SYCL nativo |

El autor marca explícitamente todas las variantes como "fuera de nuestros límites" de fidelidad, y desaconseja `int4-all` (38 de 180 respuestas cambiadas, 21,1 %).

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos pesan entre 1,27 GB y 1,54 GB, por lo que cabe holgadamente en cualquier GPU con 2-4 GB de VRAM; el torre de visión (`d3-lite.vision.safetensors`) se añade solo si se procesan imágenes o vídeo.
- GPU recomendadas: Intel con SYCL, AMD con HIP, NVIDIA con CUDA; metal en Apple; Vulkan en Intel, AMD y NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo con 4 GB o más; también ejecuta en CPU (341 tokens/s en W8A8, lento según el autor).
- Opciones de despliegue: Glint Decision Server (gds) es el único entorno soportado por la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en W8A8 se reportan 341 tok/s en CPU, 14.644 en SYCL, 15.469 en HIP, 23.619 en CUDA (hasta Ada), 7.522 en Vulkan/Intel, 6.367 en Vulkan/AMD y 8.416 en Vulkan/NVIDIA. En SYCL, W4A8, int4 e int4-all reportan 12, 3 y 38 respuestas cambiadas respectivamente; el resto de plataformas están sin probar.
- Nota: NVFP4 solo es nativo en NVIDIA Blackwell y el autor indica que nunca lo ha ejecutado allí.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables en la información recibida; la categoría (modelo de decisión tipado integrado en el servidor Glint) no tiene alternativas documentadas en la model card.

## Limitaciones y advertencias

- Todas las variantes están declaradas "fuera de nuestros límites" de fidelidad respecto al modelo float32; el usuario debe decidir si acepta la desviación medida (de 1,7 % a 21,1 % de respuestas cambiadas).
- `d3-lite-int4-all` no está recomendado: 38 de 180 respuestas cambiadas (21,1 %) en la peor ejecución.
- El modelo solo funciona dentro del Glint Decision Server (gds); no es un modelo de propósito general reutilizable en otros pipelines.
- La model card no indica idiomas soportados ni datos de entrenamiento; el comportamiento fuera de las preguntas tipadas (`noul`, `choice`, `score`) no está documentado y podría ser impredecible.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Algunas plataformas (CUDA Blackwell, Vulkan Intel/AMD, Metal, Rockchip, HIP para W4A8 e int4) están sin probar o requieren ensanchado a int8; los resultados podrían diferir de los reportados.
- La licencia apache-2.0 permite uso comercial, pero el modelo base vllm-sr/d3-lite debe cumplir su propia licencia, no detallada aquí.
- Las cuantizaciones de float (FP8, MXFP8) usan escalas por fila en tiempo de ejecución, con el ruido contabilizado en la resolución de pesos; la exactitud depende de la distribución de activaciones en producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/NeuralNotwerk/d3-lite-Glint-d1q
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server

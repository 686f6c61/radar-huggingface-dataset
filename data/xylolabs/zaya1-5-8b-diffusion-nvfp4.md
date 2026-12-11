# Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4

## Resumen

ZAYA1.5-8B-Diffusion-NVFP4 es una cuantizacion del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por Xylolabs. Se trata de una build en formato NVFP4 (FP4 E2M1 con escalas de grupo FP8 E4M3 de tamano 16) empaquetada con `compressed-tensors` y pensada para su despliegue en vLLM. El modelo base es un transformer con mezcla de expertos (MoE) de aproximadamente 9.500 millones de parametros totales, del que se han cuantizado exclusivamente los 640 expertos enrutados (8.050 millones de parametros) repartidos en 40 capas.

La relevancia de esta build radica en que reduce el peso total de los pesos a 8,79 GB manteniendo en BF16 sin perdidas los componentes criticos para la decodificacion especulativa por diffusion: las cabezas de borrador (`draft-heads.safetensors`), las proyecciones de atencion convolucional (CCA), los routers del MoE, las escalas residuales, las normas y los embeddings atados. Esto permite ejecutar el modelo con un consumo de memoria sustancialmente menor que el checkpoint BF16 completo, a cambio de una degradacion medida en KL y en acuerdo top-1 frente al original.

La build esta licenciada bajo Apache 2.0, se distribuye en safetensors y esta etiquetada como compatible con endpoints de Hugging Face. No se dispone de informacion sobre los idiomas soportados ni de resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K), por lo que la evaluacion disponible se limita a las metricas de fidelidad de cuantizacion publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atencion convolucional (CCA); decodificacion especulativa por diffusion |
| Parametros totales | 9.511.905.784 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas FP8 E4M3 grupo-16); variantes W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion emplea una arquitectura de mezcla de expertos con atencion convolucional (Compressed Convolutional Attention, CCA) y un mecanismo de decodificacion especulativa basado en diffusion, materializado en las cabezas `diffusion_markov_head.w1`, `diffusion_markov_head.w2` y `diffusion_output_layer.weight`. La build cuantizada conserva estas cabezas en BF16 bit a bit (cosine = 1.000000) para preservar el borrador autospeculativo, junto con todas las proyecciones y convoluciones CCA, los routers del MoE, las escalas residuales, las normas y los embeddings atados.

La cuantizacion afecta a los 640 expertos enrutados (`gate_up_proj` y `down_proj` en las capas 0 a 39, 8.050 millones de parametros) y se ha calibrado con Full-Hessian Block-OBS, GPTQ intra-bloque de 16 columnas, shrinkage empirico-bayesiano ponderado por aciertos, refit Gauss-Seidel de escalas FP8 E4M3 y descenso por coordenadas E2M1. El corpus de calibracion es bilingue y sin solapamiento con los textos de evaluacion. Las escalas globales por experto de `gate` y `up` se unifican (`w1_weight_global_scale == w3_weight_global_scale`) para coincidir con la implementacion `FusedMoE` de `ZayaForCausalLM` en vLLM. La evaluacion se realiza dentro de la plantilla de chat del modelo (`<bos><|im_start|>system...<|im_start|>assistant\n`) con `add_special_tokens=False` y `enable_thinking=False`.

## Capacidades

- Generacion de texto conversacional: el modelo base esta orientado a generacion de texto y conversacion, y la build cuantizada mantiene la plantilla de chat requerida para decodificacion en distribucion.
- Razonamiento autospeculativo por diffusion: conserva las cabezas de borrador en BF16, lo que permite el modo de decodificacion especulativa `single_forward` en vLLM.
- Tool calling: la configuracion de despliegue incluye `--enable-auto-tool-choice` con parser `zaya`, lo que habilita el uso de herramientas.
- Razonamiento con parser dedicado: la configuracion incluye `--reasoning-parser zaya`, lo que sugiere soporte de modo de razonamiento (etiquetas think gestionadas por el parser).
- Capacidades multilingues: el corpus de calibracion es bilingue, pero no se detallan los idiomas concretos ni la cobertura oficial; no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Despliegue en vLLM con memoria reducida: la build ocupa 8,79 GB de pesos, lo que permite servir el modelo en GPUs con menos VRAM que el checkpoint BF16 completo, usando el comando de servicio documentado con decodificacion especulativa `single_forward`.
- Asistentes conversacionales multi-turno: el modelo conserva la plantilla de chat y el modo de razonamiento, adecuado para dialogos con contexto gestionado por el servidor de inferencia.
- Agentes con tool calling: la configuracion `--enable-auto-tool-choice --tool-call-parser zaya` permite integrar el modelo en pipelines de agentes que invocan funciones externas.
- Razonamiento multi-paso: el parser de razonamiento `zaya` sugiere soporte de cadenas de razonamiento estructuradas, util para tareas de analisis y planificacion.
- Evaluacion de tecnicas de cuantizacion: la build incluye metricas de KL y acuerdo top-1 frente al BF16, lo que la convierte en referencia para estudiar el impacto de NVFP4 en modelos MoE con diffusion.
- Investigacion en decodificacion especulativa: al preservar las cabezas de borrador en BF16, sirve para experimentar con borradores autospeculativos sin perder fidelidad en esa parte del modelo.
- Prototipado en hardware con soporte FP4: orientada a entornos con aceleracion FP4 (por ejemplo, GPUs de ultima generacion con soporte NVFP4), donde el ahorro de memoria y el rendimiento de la cuantizacion son aprovechables.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion publicadas por el autor frente al checkpoint BF16 completo (control self-KL 0.000000), sobre tres textos compartidos (WikiText-2, Chat, Held-out), posiciones 256..510:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8,79 GB | 0,063732 | 88,02% | 0,044575 | 91,56% | 0,055323 | 88,80% | 0,054543 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 8,79 GB | 0,141838 | 82,39% | 0,119266 | 86,25% | 0,160739 | 81,65% | 0,140614 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 8,79 GB | 0,110525 | 84,40% | 0,107922 | 86,85% | 0,155951 | 81,87% | 0,124800 | - |
| RTN NVFP4 mismo tamano (W4A4) | 8,79 GB | 0,189201 | 79,65% | 0,181218 | 82,91% | 0,258029 | 77,71% | 0,209483 | - |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman 8,79 GB; con overhead de activaciones y cache KV, se recomienda al menos 16 GB de VRAM para despliegue comodo, aunque el minimo depende de la longitud de contexto y del lote.
- GPU recomendadas: el autor orienta la build a vLLM con soporte NVFP4, lo que implica GPUs con aceleracion FP4 (familia Blackwell y posteriores). En GPUs sin soporte nativo FP4 el rendimiento puede degradarse o requerir rutas de emulacion.
- Cabe en GPU de consumo: si, en principio cabe en GPUs de consumo con 16 GB o mas de VRAM, siempre que exista soporte para el formato NVFP4 en el runtime; no disponible la lista concreta de modelos verificados.
- Opciones de despliegue: vLLM es la via documentada, con `--speculative-config '{"method": "single_forward"}'`. No se documentan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 | 9,51 B | no disponible | NVFP4 (W4A16, W4A4) | Apache 2.0 | Hugging Face |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | 9,51 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| RTN NVFP4 mismo tamano (referencia del autor) | 9,51 B | no disponible | NVFP4 (W4A16, W4A4) | no disponible | no disponible |

La comparativa se limita al modelo base y a la referencia RTN incluida por el autor en sus metricas. No se dispone de informacion sobre otros modelos de la misma categoria para una comparacion mas amplia.

## Limitaciones y advertencias

- Degradacion por cuantizacion: la variante W4A16 presenta un KL medio de 0,0545 y un acuerdo top-1 de aproximadamente el 89%; la W4A4 empeora a KL 0,1406 y top-1 en torno al 83%. Para tareas sensibles a la fidelidad de distribucion conviene usar W4A16 o el BF16 original.
- Respuestas correctas: el autor reporta 6/7 respuestas correctas en su evaluacion, sin detallar el criterio; no debe interpretarse como una medida de calidad general.
- Dependencia de la plantilla de chat: el modelo requiere el prefijo de asistente (`<bos><|im_start|>system...<|im_start|>assistant\n`) para decodificar en distribucion; usarlo fuera de esa plantilla puede degradar la calidad.
- Soporte de runtime restringido: el formato NVFP4 con `compressed-tensors` esta pensado para vLLM y GPUs con aceleracion FP4; otros runtimes pueden no cargarlo.
- Idiomas: no se especifican los idiomas soportados; el corpus de calibracion es bilingue pero no se detalla su composicion.
- Sesgos y alucinacion: no se documentan evaluaciones de sesgo ni de tasas de alucinacion en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse los avisos del modelo base (revision 78515d40) y los ficheros LICENSE y NOTICE del repositorio.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Revision del modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion/tree/78515d407392a24f39c3791254ec3e149de85153
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- CSV de precision por tamano: accuracy-by-size.csv (en el repositorio del modelo)

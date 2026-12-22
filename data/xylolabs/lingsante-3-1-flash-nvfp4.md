# Xylolabs/LingSante-3.1-flash-NVFP4

## Resumen

LingSante-3.1-flash-NVFP4 es una version cuantizada en NVFP4 del modelo inclusionAI/LingSante-3.1-flash, publicada por Xylolabs. Se trata de un modelo de lenguaje de tipo mixture-of-experts (MoE) con arquitectura bailing_hybrid, orientado a generacion de texto conversacional y con especial enfasis en el dominio medico segun el articulo tecnico asociado. El modelo original cuenta con 560.000 millones de parametros totales y 25.000 millones de parametros activos por token, lo que permite un coste de inferencia propio de un modelo mucho mas pequeno.

La relevancia de esta publicacion radica en la cuantizacion: Xylolabs aplica cuantizacion NVFP4 (formato FP4 E2M1 con grupos de 16, empaquetado mediante `compressed-tensors`) con tecnicas OBS/GPTQ a las proyecciones de los expertos enrutados de las capas 4 a 71 y a la capa MTP 72, manteniendo en BF16 las capas densas 0 a 3, modulos de atencion, expertos compartidos, routers, normas, embeddings y `lm_head`. El resultado es un checkpoint de 345,53 GB que reduce drasticamente el espacio en disco respecto al modelo en BF16 y que, segun las metricas publicadas, conserva una fidelidad alta frente al checkpoint FP8 de referencia.

El modelo se distribuye bajo licencia MIT, con pesos en formato safetensors y soporte para `transformers` y vLLM. Incluye ademas una variante GGUF publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (mixture-of-experts con atencion hibrida) |
| Parametros totales | 560.000 millones (modelo base) |
| Parametros activos | 25.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo 16, `nvfp4-pack-quantized`); W4A16 y W4A4; capas densas y modulos auxiliares en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors`), GGUF disponible en repo aparte |
| Tamano del repo | 345,6 GB |
| Modelo base | inclusionAI/LingSante-3.1-flash (revision 7a6274439e29) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida denominada bailing_hybrid, con 560.000 millones de parametros totales y 25.000 millones activos por token. La cuantizacion de Xylolabs afecta exclusivamente a las proyecciones de los expertos enrutados (capas 4 a 71 y capa MTP 72), que se cuantizan tanto en configuracion W4A16 (pesos FP4, activaciones BF16) como W4A4 (pesos y activaciones FP4). Las capas densas iniciales (0 a 3), la atencion, los expertos compartidos, los routers, las capas de normalizacion, los embeddings y la cabeza de salida permanecen en BF16, lo que preserva la precision en los componentes mas sensibles.

El proceso de cuantizacion utiliza tecnicas OBS/GPTQ, que optimizan los factores de escala considerando la salida de las capas, frente a la cuantizacion round-to-nearest (RTN) mas sencilla. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El articulo asociado (arXiv 2612.16318) indica que el modelo se orienta al dominio medico, aunque no se detallan en la informacion disponible los detalles del corpus de entrenamiento ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, otros idiomas (no se especifican los idiomas soportados).
- Razonamiento y conocimiento especializado en el dominio medico, segun la orientacion del modelo base.
- Soporte de cuantizacion NVFP4 con doble modo de ejecucion: W4A16 (mayor fidelidad) y W4A4 (mayor ahorro computacional).
- Compatibilidad con `transformers` y vLLM para despliegue en produccion.
- Soporte de la capa MTP (multi-token prediction) del modelo base, cuantizada junto con los expertos.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia clinica y triaje medico: el modelo base esta orientado al dominio medico y su ventana de contexto (no disponible) permite procesar historiales y notas clinicas; la version NVFP4 reduce el coste de despliegue en infraestructura con GPU Hopper o Blackwell.
- Generacion de informes medicos y resumenes de documentacion clinica: la fidelidad de la cuantizacion (KL medio de 0,027 en W4A16) garantiza que la calidad del texto generado se mantenga cercana al modelo original.
- Despliegue en produccion con vLLM: el checkpoint `compressed-tensors` es compatible con vLLM, lo que permite servir el modelo con batching continuo y aprovechar los kernels NVFP4 en GPU NVIDIA H200 o B200.
- Investigacion sobre cuantizacion de modelos MoE de gran escala: el repositorio incluye comparativas detalladas entre GPTQ/OBS y RTN, con metricas de KL y top-1 en WikiText-2, chat y texto reservado, lo que lo convierte en una referencia para estudiar el impacto de la cuantizacion FP4 en modelos de 560.000 millones de parametros.
- Evaluacion de modelos medicos en entornos con restricciones de memoria: la reduccion de tamano a 345,53 GB permite cargar el modelo en configuraciones de GPU unica o multi-GPU con menos memoria que la version BF16.
- Uso educativo y de prototipado con la variante GGUF: el repositorio GGUF del mismo autor facilita pruebas en entornos con llama.cpp u Ollama, aunque el tamano del modelo limita su ejecucion a hardware de alta gama.

## Benchmarks y rendimiento

Los unicos datos de benchmarks publicados corresponden a la fidelidad de la cuantizacion frente al checkpoint FP8 de referencia deconvolucionado a BF16, medidos en NVIDIA H200 (PyTorch, `transformers`, streaming de shards de expertos desde RAM del host; W4A4 emulado por software en SM90):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 345,53 GB | 0,039235 | 95,02% | 0,017114 | 95,78% | 0,024458 | 94,26% | 0,026936 | 40/40 (33/33 + 7/7) |
| Xylolabs NVFP4 (W4A4) | 345,53 GB | 0,075445 | 92,91% | 0,028101 | 94,25% | 0,045484 | 91,88% | 0,049677 | 39/40 (33/33 + 6/7) |
| RTN NVFP4 mismo tamano (W4A16) | 345,53 GB | 0,042818 | 94,69% | 0,021231 | 95,15% | 0,029897 | 93,49% | 0,031315 | - |
| RTN NVFP4 mismo tamano (W4A4) | 345,53 GB | 0,078658 | 92,51% | 0,032126 | 94,05% | 0,051130 | 91,66% | 0,053971 | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 345,53 GB solo para los pesos en NVFP4; con overhead de activaciones, cache KV y buffers de ejecucion, se recomienda un minimo de 400-500 GB de memoria total distribuida.
- GPU recomendadas: NVIDIA H200 (usada en las mediciones oficiales), NVIDIA B200 o configuraciones multi-GPU con H100 de 80 GB (se necesitarian al menos 5-6 GPU para los pesos, mas margen para activaciones).
- No cabe en GPU consumer (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB.
- Opciones de despliegue: vLLM (soporte nativo de `compressed-tensors` NVFP4), `transformers` con `compressed-tensors`, y la variante GGUF para llama.cpp u Ollama (sujeta a las limitaciones de tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Las mediciones publicadas se centraron en fidelidad (KL y top-1), no en velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingSante-3.1-flash-NVFP4 | 560B totales / 25B activos | no disponible | KL medio 0,027 (W4A16) frente a FP8 | MIT | Hugging Face (Xylolabs) |
| inclusionAI/LingSante-3.1-flash (FP8/BF16) | 560B totales / 25B activos | no disponible | Referencia de fidelidad | MIT | Hugging Face (inclusionAI) |
| LingSante-3.1-flash-GGUF | 560B totales / 25B activos | no disponible | no disponible | MIT | Hugging Face (Xylolabs) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en el dominio medico, donde los errores pueden tener consecuencias graves; no debe usarse como sustituto de juicio clinico profesional.
- La cuantizacion NVFP4 introduce degradacion medible: el modo W4A4 pierde aproximadamente 2,1 puntos de top-1 en WikiText-2 y 2,4 puntos en texto reservado respecto a W4A16.
- La ejecucion W4A4 en GPU SM90 (H100/H200) requiere emulacion por software, lo que puede afectar al rendimiento real; los kernels nativos NVFP4 estan orientados a arquitecturas Blackwell.
- Los idiomas soportados no estan documentados; se desconoce si el modelo mantiene calidad equivalente fuera del ingles.
- La longitud de contexto no esta disponible, lo que dificulta planificar casos de uso que requieran ventanas extensas.
- El checkpoint no incluye resultados de benchmarks de tareas estandar, por lo que la evaluacion de capacidades reales (razonamiento, codigo, matematicas) queda pendiente de validacion por parte del usuario.
- Aunque la licencia es MIT, el modelo base puede tener condiciones adicionales; se recomienda revisar el LICENSE y NOTICE del repositorio antes de uso comercial.
- El tamano de 345,53 GB limita el despliegue a infraestructura de centro de datos; no es viable en entornos de desarrollo convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Revision del modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash/tree/7a6274439e29a425e62f0189dee2b4068ced0301
- Variante GGUF: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lingsante-3.1-flash-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulo tecnico (arXiv 2612.16318): http://go/v1/Aa6B6ey6yUgyayrKVAFbetEm4yRBJTOY9JSPJxXqgRIVI8pxGOeUV3uw2oGExxvlA_laoiH6pZ_tkCND9gO-8mbz1AHtZeJPxtP-Pr4J9EsjAhNDNk3trfW8k13KScYZzkHhhMeMItm1Z-0VLd2gqWBw-LFl8B8qD4rj7wFoHF0txbcSNtrlBMhwXyEvbRosxoIJ

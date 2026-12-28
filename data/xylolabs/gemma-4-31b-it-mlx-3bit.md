# Xylolabs/gemma-4-31B-it-MLX-3bit

## Resumen

Xylolabs/gemma-4-31B-it-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo google/gemma-4-31B-it, orientada a ejecucion local en hardware de Apple mediante la libreria mlx-lm. El modelo base, desarrollado por Google DeepMind, es un modelo multimodal de la familia Gemma 4 que procesa texto e imagen y genera texto; esta variante concreta conserva unicamente los pesos de texto y reduce el peso medio a 3,84 bits por parametro, lo que permite ejecutarlo en equipos con memoria unificada limitada.

La relevancia de esta version radica en que ofrece un equilibrio poco habitual entre compresion y fidelidad: segun la model card, con un tamano de 14,726 GB obtiene un 84,779 % de acuerdo top-1 con la referencia BF16 y un 7/7 en la comprobacion de respuestas, mientras reduce a la mitad la divergencia KL del chat template respecto a la cuantizacion estandar de mlx-lm a 3 bits (0,215754 frente a 0,436248). Se apoya en el informe tecnico arXiv:2607.02770 del modelo base.

El modelo esta publicado con licencia Apache 2.0 y cuenta con 660 descargas en el momento de la consulta. La familia Gemma 4 se distribuye en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con arquitecturas densas y Mixture-of-Experts y ventanas de contexto de hasta 256K tokens en los modelos medianos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local intercalada con atencion global); hereda la arquitectura del modelo base Gemma 4 31B |
| Parametros totales | 31B (segun el nombre del modelo base); recuento no verificado en la model card |
| Parametros activos | No aplica (variante densa del modelo base) |
| Longitud de contexto | No disponible en la model card; la familia Gemma 4 declara hasta 256K tokens en modelos medianos y 128K en los pequenos |
| Tipos de cuantizacion | 3 bits (3,84 bits por parametro, por debajo de 4,5 bpw) |
| Idiomas soportados | No disponible; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

Esta publicacion es una cuantizacion del checkpoint google/gemma-4-31B-it (revision @842da3794eaa), no un entrenamiento nuevo. El proceso de conversion a MLX y cuantizacion emplea OBS con reconstruccion por bloques, segun el archivo NOTICE del repositorio. La model card no detalla la composicion del dataset de entrenamiento del modelo base ni si se aplicaron tecnicas de RLHF o DPO.

La familia Gemma 4 del modelo base emplea atencion hibrida que intercala atencion de ventana deslizante local con atencion global completa, junto con soporte nativo del rol system, modos de pensamiento configurables y function calling nativo. El modelo base es multimodal (texto, imagen, video y audio en E2B, E4B y 12B); esta version MLX conserva solo los pesos de texto.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat del modelo base.
- Razonamiento con modos de pensamiento configurables (heredado de Gemma 4).
- Capacidades de codigo y agentes con function calling nativo, segun las caracteristicas declaradas del modelo base.
- Soporte multilingue amplio heredado del modelo base (mas de 140 idiomas declarados por Google), aunque la model card de esta cuantizacion no detalla idiomas verificados.
- Sin capacidades de vision ni audio en esta variante: la model card indica explicitamente que son pesos solo de texto.
- Uso mediante la interfaz de linea de comandos de mlx-lm (generacion y chat interactivo).

## Casos de uso

- Asistente local en Mac con memoria unificada limitada: el peso de 14,726 GB permite ejecutar un modelo de 31B en equipos Apple Silicon de 16-24 GB, eliminando la necesidad de GPU dedicada.
- Prototipado y evaluacion de chat multi-turno: la plantilla de chat y el rol system nativo del modelo base permiten probar asistentes conversacionales localmente con `mlx_lm.chat`.
- Desarrollo en portatiles sin conexion: inferencia en local sin dependencia de servicios en la nube, util para entornos aislados o con restricciones de privacidad.
- Generacion de codigo asistida en editor local: las capacidades de codigo del modelo base y la disponibilidad via mlx-lm permiten integrarlo en flujos de desarrollo en equipos personales.
- Investigacion sobre tecnicas de cuantizacion: la model card publica curvas de KL y acuerdo top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que facilita estudios comparativos de compresion.
- Uso embebido en pipelines de agentes locales: el soporte de function calling del modelo base permite construir agentes ejecutados en local con memoria acotada.
- Evaluacion comparativa de cuantizaciones MLX: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv como referencia para medir el impacto de cada nivel de cuantizacion.

## Benchmarks y rendimiento

Datos declarados en la model card, medidos en NVIDIA H200 con mlx-lm contra MLX BF16 en conversaciones en ingles y coreano con la plantilla de chat del modelo:

| Cuantizacion | Tamano | KL chat template | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360 % | 7/7 |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676 % | 7/7 |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135 % | 7/7 |
| Xylolabs MLX 3-bit | 14,726 GB | 0,215754 | 84,779 % | 7/7 |

La model card senala que la version 3-bit reduce a la mitad la divergencia KL respecto a la cuantizacion estandar de mlx-lm a 3 bits (0,215754 frente a 0,436248). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 15-16 GB solo para pesos (14,726 GB de cuantizacion mas overhead), mas el espacio para la cache KV; el requisito real depende de la longitud de contexto, no detallada en la model card.
- Hardware recomendado: equipos Apple Silicon con memoria unificada, dado que el formato es MLX y la model card documenta las pruebas en un H200, que puede ejecutar MLX para evaluacion pero no es el destino previsto.
- Cabe en GPU de consumo: no en GPUs NVIDIA consumer, porque el formato MLX esta disenado para Metal/Apple Silicon; en Apple Silicon de 24 GB o mas es un escenario valido segun el tamano de los pesos.
- Opciones de despliegue: mlx-lm 0.32.2, con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de pesos | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/gemma-4-31B-it-MLX-3bit | 31B (base) | 14,726 GB | No disponible (base: hasta 256K) | Apache 2.0 | MLX, 3 bits, solo texto, 84,779 % top-1 vs BF16 |
| Xylolabs/gemma-4-31B-it-MLX-4bit | 31B (base) | 17,974 GB | No disponible (base: hasta 256K) | Apache 2.0 | MLX, 4 bits, solo texto, 92,135 % top-1 vs BF16 |
| google/gemma-4-31B-it | 31B (base) | No disponible | Hasta 256K (familia) | Apache 2.0 | Original, multimodal, BF16, referencia de calidad |

No hay en la informacion proporcionada comparativas con modelos de otros autores de tamano o tarea equivalentes.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad: el acuerdo top-1 cae al 84,779 % y la KL del chat template se multiplica por mas de 70 respecto a 8 bits. La propia model card recomienda esta variante para uso con memoria limitada.
- La muestra de evaluacion es reducida (7 items de comprobacion de respuestas y conversaciones en ingles y coreano), por lo que las cifras de calidad son indicativas y no exhaustivas.
- Solo texto: no conserva las capacidades multimodales (imagen, video, audio) del modelo base.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones linguisticas especificas de esta cuantizacion; los riesgos heredados del modelo base son aplicables.
- Formato exclusivo MLX: no es directamente utilizable en ecosistemas CUDA sin conversion.
- Requiere mlx-lm 0.32.2 segun la model card; versiones distintas pueden requerir ajustes.
- Licencia Apache 2.0: sin restricciones de uso comercial conocidas en la informacion disponible, a diferencia de licencias restrictivas de otras familias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Variantes hermanas: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit, https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit, https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit

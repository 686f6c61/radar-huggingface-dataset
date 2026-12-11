# Xylolabs/Hy-MT3-1.8B-NVFP4

## Resumen

Hy-MT3-1.8B-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de 4 bits con escalas de punto flotante) del modelo Tencent Hy-MT3-1.8B, publicada por Xylolabs. Se trata de un checkpoint de pesos cuantizados pensado para inferencia eficiente en GPUs NVIDIA, no de un modelo entrenado desde cero: el trabajo de Xylolabs consiste en aplicar ModelOpt con GPTQ por bloques y escalas FP4 compartidas en las proyecciones fusionadas por vLLM.

El modelo base pertenece a la familia Hunyuan (arquitectura `hunyuan_v1_dense`) y cuenta con 1.791.080.448 parametros, lo que lo situa en la categoria de modelos densos pequenos. La cuantizacion reduce el repositorio a 1,4 GB, aproximadamente la mitad de lo que ocuparia un checkpoint BF16 equivalente, manteniendo las activaciones en BF16 en el modo W4A16 o pasando a FP4 en el modo W4A4 nativo de Blackwell.

Su relevancia practica es doble: por un lado demuestra que la cuantizacion FP4 con GPTQ por bloques puede conservar una calidad razonable (KL media de 0,057 en W4A16 frente a BF16) en modelos de menos de 2.000 millones de parametros; por otro, ofrece una ruta de despliegue con vLLM y aceleracion nativa W4A4 en hardware Blackwell. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Hunyuan, `hunyuan_v1_dense`) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la configuracion de servicio del autor usa `--max-model-len 1024`, pero no se especifica el contexto nativo del modelo base) |
| Tipos de cuantizacion | NVFP4 con dos variantes: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt NVFP4), compatible con `transformers` y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan (`hunyuan_v1_dense`) con 1.791 millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; esos datos corresponden a la model card upstream de Tencent, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: Xylolabs aplica ModelOpt NVFP4 con Full-Hessian Block-OBS e intra-block GPTQ con grupos de 16 pesos. Las proyecciones que vLLM fusiona comparten sus escalas globales FP4. El autor reporta que vLLM 0.34.0 ejecuto el checkpoint en NVIDIA Hopper usando `HummingNvFp4LinearKernel` para GEMM FP4 solo de pesos con activaciones BF16, mientras que la aceleracion W4A4 nativa requiere Blackwell. En la prueba de generacion codiciosa, el modelo produjo texto coherente en dos prompts, con 3 y 7 tokens coincidentes antes de divergir del BF16.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation` y la model card lo etiqueta como conversacional.
- Cuantizacion de pesos en FP4 con dos modos de precision (W4A16 y W4A4) para adaptarse al hardware disponible.
- Compatibilidad con vLLM mediante `--quantization modelopt_fp4`.
- Compatibilidad con `transformers` como libreria de carga.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de bajo coste en GPUs Hopper: el modo W4A16 permite servir el modelo con pesos FP4 y activaciones BF16 en A100/H100, reduciendo el footprint de memoria a 1,363 GB de pesos y liberando VRAM para el KV cache y el contexto.
- Inferencia acelerada en Blackwell: en GPUs con soporte nativo W4A4, el modelo puede aprovechar la aceleracion FP4 de extremo a extremo, adecuado para entornos de alto throughput donde el coste por token es critico.
- Prototipado de asistentes conversacionales: al ser un modelo denso de 1,8B con licencia Apache 2.0, sirve para iterar rapidamente en aplicaciones de chat sin depender de APIs externas.
- Evaluacion de pipelines de cuantizacion: util como referencia para comparar la perdida de calidad (KL) de NVFP4 frente a BF16 y frente a GGUF Q4_K_M en tareas de investigacion sobre compresion de modelos.
- Entornos con VRAM limitada: el tamano de 1,4 GB del repositorio permite ejecutar el modelo en GPUs de consumo con suficiente memoria, aunque la aceleracion W4A4 requiere hardware Blackwell.
- Investigacion sobre robustez de cuantizacion: los datos de KL por dominio (WikiText-2, chat y held-out) permiten estudiar como afecta la cuantizacion FP4 a distintos tipos de texto.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion tal como los reporta el autor:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL media | Respuestas codiciosas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | 1,363 GB | 0,046486 | 88,48% | 0,046118 | 89,36% | 0,079130 | 86,68% | 0,057245 | 18/33 |
| NVFP4-W4A4 | 1,363 GB | 0,139770 | 80,06% | 0,139092 | 82,09% | 0,217663 | 78,52% | 0,165509 | 19/33 |

El autor indica que la variante W4A16 obtuvo 18/33 en respuestas codiciosas con KL media de 0,057245, frente a 19/33 y KL media de 0,066252 de llama.cpp Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB solo de pesos; hay que anadir el KV cache y las activaciones, por lo que en la practica se recomienda al menos 4-6 GB de VRAM para contextos cortos.
- GPUs recomendadas: NVIDIA Hopper (H100, H200) para el modo W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion W4A4 nativa.
- GPU de consumo: el tamano de pesos permite ejecutarlo en GPUs consumer con memoria suficiente, aunque la aceleracion FP4 nativa no esta disponible en generaciones anteriores a Blackwell.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4` (comando documentado por el autor); carga via `transformers`. No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo reporta que el modelo genero texto coherente en dos prompts codiciosos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-NVFP4 | 1,79B | No disponible | NVFP4 (W4A16 y W4A4) | Apache 2.0 | safetensors (ModelOpt) |
| tencent/Hy-MT3-1.8B (base) | 1,79B | No disponible | BF16 | Apache 2.0 | safetensors |
| llama.cpp Q4_K_M del mismo base | 1,79B | No disponible | GGUF Q4_K_M | Apache 2.0 | GGUF |

La comparacion directa con alternativas de otros autores no esta disponible en la informacion proporcionada. El unico punto de referencia cuantitativo es el Q4_K_M de llama.cpp citado por el propio autor (KL media 0,066252 frente a 0,057245 de NVFP4 W4A16).

## Limitaciones y advertencias

- Perdida de calidad medible: la cuantizacion introduce divergencia respecto a BF16; en W4A16 la coincidencia top-1 cae al 86-89% segun dominio, y en W4A4 al 78-82%, con un aumento notable de la KL (0,166 frente a 0,057).
- Divergencia temprana en generacion: en las pruebas codiciosas, el modelo solo coincidio 3 y 7 tokens con BF16 antes de divergir, lo que sugiere que las respuestas largas pueden diferir sustancialmente del modelo original.
- Aceleracion nativa limitada: el modo W4A4 solo se acelera en Blackwell; en Hopper se ejecuta como weight-only FP4 con activaciones BF16.
- Idiomas no documentados: no se especifica que lenguas soporta el modelo base, lo que impide garantizar calidad multilingue.
- Contexto no documentado: no se indica la longitud de contexto nativa; el autor usa `--max-model-len 1024` en el ejemplo de servicio, que es una configuracion de despliegue, no el limite del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo pequeno de 1,8B, es esperable una tasa de alucinacion mayor que en modelos de mayor tamano, pero no hay datos que lo confirmen.
- Sesgos: no documentados en la informacion disponible.
- Uso comercial: la licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar la model card upstream para cualquier restriccion adicional.
- Madurez del artefacto: el repositorio tiene 132 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto reciente con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Revision upstream fijada: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/3e6f986e50bc409f31168973183bf653b236174d
- Model card upstream: https://huggingface.co/tencent/Hy-MT3-1.8B/blob/3e6f986e50bc409f31168973183bf653b236174d/README.md
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4/blob/main/BENCHMARKS.md

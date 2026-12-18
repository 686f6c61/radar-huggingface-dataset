# webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

Sakura · NemoChonk-Nano-95B-A7B-Preview (GGUF) es una cuantizacion comunitaria en formato GGUF del modelo Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) de 95.192.439.439 parametros totales con 6.7B activos por token, desarrollado por Mistral AI. El archivo empaqueta el modelo completo en 30.7 GB, pensado para Macs de 48 GB de memoria unificada y tarjetas graficas de 32 GB, con la posibilidad de ejecutarse en GPUs de 24 GB descargando parte de las capas de expertos a RAM del sistema mediante `--n-cpu-moe`.

La relevancia de esta publicacion radica en que permite ejecutar un MoE de ~95B en hardware de consumo mediante una cuantizacion agresiva de aproximadamente 2.6 bits por peso, combinando IQ2_XXS, IQ2_XS e IQ3_XXS en los expertos enrutados y Q6_K en atencion, experto compartido y proyecciones latentes. Es una release independiente de la comunidad, no oficial de Mistral, y el propio autor advierte de que no ha realizado pruebas reales de inferencia ni reclama puntuaciones de calidad para este archivo concreto.

El modelo es solo de texto, no incluye proyector de vision ni cabeza de prediccion multi-token, y esta construido sobre la version Preview, por lo que la release final de Mistral requerira archivos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, base Mistral 5 Nano Preview |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6.7B por token |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de ejecucion) |
| Tipos de cuantizacion | GGUF DMix-Q2_K (~2.6 bits por peso): expertos enrutados mayoritariamente IQ2_XXS (up-projections de capas 3-25 en IQ2_XS, down-projections de capas 14-25 en IQ3_XXS), atencion/experto compartido/proyecciones latentes en Q6_K, router/gating/indexer en Q8_0 o superior |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | GGUF (un unico archivo de 30.7 GB) |
| Tamano del repositorio | 30.7 GB |
| Requiere | llama.cpp build b13445 o superior (soporte NemoChonk, PR 35028) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95.2B parametros totales y 6.7B activos por token, disenado por Mistral AI. La cuantizacion DMix-Q2_K reduce el modelo a unos 2.6 bits por peso de media, manteniendo las proyecciones criticas (atencion, experto compartido, proyecciones latentes) en Q6_K y los tensores de enrutamiento en Q8_0 o superior, mientras que los expertos enrutados se comprimen con cuantizacion IQ2_XXS, IQ2_XS e IQ3_XXS. Los expertos fueron recuantizados a partir de los pesos MXFP4 de Mistral, por lo que el archivo no es el modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo soporta un parametro de esfuerzo de razonamiento (`reasoning_effort`) con valores `low`, `high` (por defecto) y `max`, ajustable por peticion. Mistral recomienda temperatura 1.0, top_p 1.0 y min_p 0.005.

## Capacidades

- Generacion de texto conversacional en modo chat (`-cnv` en llama-cli, `--jinja` para plantillas de chat).
- Razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`) mediante el campo `reasoning_effort`.
- Mezcla de expertos con 6.7B parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 95B.
- API compatible con OpenAI a traves de `llama-server` en el puerto 8080.
- Soporte de cuantizacion imatrix (etiqueta `imatrix` en el repositorio).
- Solo texto: no incluye vision ni audio.
- No incluye cabeza de prediccion multi-token en este archivo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en Mac de 48 GB: el archivo de 30.7 GB cabe en memoria unificada de 48 GB con alrededor de 29.8 GB al cargar y 30.6 GB con contexto de 32K, permitiendo un MoE de 95B en un portatil o sobremesa Apple sin GPU dedicada.
- Inferencia en GPU de 32 GB: cabe en tarjetas como RTX 5090 o similares de 32 GB, sirviendo una API compatible con OpenAI mediante `llama-server` para prototipos y desarrollo.
- Despliegue en GPU de 24 GB con offload parcial: usando `--n-cpu-moe` se descargan algunas capas de expertos a RAM del sistema, aceptando menor velocidad a cambio de ejecutar el modelo en tarjetas de 24 GB como RTX 4090.
- Evaluacion comparativa de cuantizaciones: el autor del archivo fuente publica divergencia KL frente al modelo original en seis conjuntos de prueba, comparando con AtomicChat IQ2_M e IQ2_XXS, lo que permite a investigadores medir el coste de la cuantizacion a ~2.6 bits.
- Asistente conversacional local con razonamiento ajustable: el parametro `reasoning_effort` permite usar `low` para respuestas rapidas y `max` para tareas que requieren razonamiento profundo, todo dentro de un contexto de 32K tokens.
- Integracion en LM Studio, Ollama o KoboldCpp: una vez que la version empaquetada de llama.cpp incluya el soporte de NemoChonk (build b13445 o superior), el archivo puede cargarse en estas aplicaciones de escritorio.
- Investigacion sobre cuantizacion extrema de MoE: el archivo sirve como referencia para estudiar el impacto de IQ2_XXS/IQ3_XXS en modelos de mezcla de expertos con pesos originales en MXFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de este archivo GGUF en la informacion disponible. La model card incluye imagenes con benchmarks publicados por Mistral del modelo original (medidos por Artificial Analysis a maximo esfuerzo de razonamiento) y una comparativa de divergencia KL del autor del archivo fuente frente a otras cuantizaciones comunitarias (AtomicChat IQ2_M e IQ2_XXS), pero los valores numericos no estan disponibles en el texto proporcionado. El autor de esta ficha advierte explicitamente de que una recuantizacion a ~2.6 bits puntua por debajo del modelo sin cuantizar y que no ha medido cuanto.

## Requisitos de hardware

- VRAM/memoria estimada: unos 29.8 GB al cargar y unos 30.6 GB con contexto de 32K, segun las cifras del repositorio fuente (no medidas por el autor de esta ficha).
- GPU recomendadas: tarjetas de 32 GB (por ejemplo RTX 5090) para carga completa; GPUs de 24 GB (RTX 4090) con `--n-cpu-moe` para descargar parte de los expertos a RAM del sistema, con menor velocidad.
- Macs: 48 GB de memoria unificada; si no cabe, se puede elevar el limite con `iogpu.wired_limit_mb`.
- Cabe en GPU de consumo: si, en 32 GB directamente y en 24 GB con offload parcial de expertos.
- Opciones de despliegue: llama.cpp build b13445 o superior (`llama-server`, `llama-cli`), con API compatible OpenAI; LM Studio, Ollama y KoboldCpp solo cuando su llama.cpp empaquetado incluya el soporte NemoChonk (no probado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Sakura NemoChonk-Nano-95B-A7B-Preview (GGUF DMix-Q2_K) | 95.2B | 6.7B | 32.768 | GGUF ~2.6 bpp, 30.7 GB | Mistral 5 Ecosystem Open-Weight | Cuantizacion comunitaria, sin benchmarks propios |
| Mistral 5 Nano Preview (original) | 95.2B | 6.7B | no disponible | MXFP4 | Mistral 5 Ecosystem Open-Weight | Modelo base sin cuantizar; benchmarks publicados por Mistral |
| AtomicChat IQ2_M (misma base) | 95.2B | 6.7B | no disponible | GGUF IQ2_M | Mistral 5 Ecosystem Open-Weight | Comparado por divergencia KL en el repo fuente |
| AtomicChat IQ2_XXS (misma base) | 95.2B | 6.7B | no disponible | GGUF IQ2_XXS | Mistral 5 Ecosystem Open-Weight | Comparado por divergencia KL en el repo fuente |

## Limitaciones y advertencias

- Sin vision: el archivo no incluye proyector de vision.
- Sin cabeza de prediccion multi-token.
- Construido sobre la version Preview: la release final de Mistral requerira archivos nuevos.
- Inferencia real no probada por el autor de esta ficha: el archivo no fue cargado en llama.cpp ni usado para generar texto en el momento de la publicacion, y no se reclama ninguna puntuacion de calidad.
- La cuantizacion a ~2.6 bits degrada la calidad respecto al modelo original; la magnitud de la degradacion no ha sido medida por el autor de esta ficha.
- Los pesos de los expertos fueron recuantizados desde MXFP4, por lo que el archivo no es el modelo original.
- Licencia: Mistral 5 Ecosystem Open-Weight License (MIT modificada). Las empresas que ofrezcan el modelo como servicio o con mas de 1.000 millones de dolares de ingresos anuales necesitan un acuerdo separado con Mistral.
- Compatibilidad: requiere llama.cpp b13445 o superior; las aplicaciones con llama.cpp antiguo reportaran arquitectura desconocida.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio fuente del archivo: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF/tree/7e700b82edb75f6d8e24c4495e2f9ffbd68c83e3
- Pull request de llama.cpp con soporte NemoChonk: PR 35028 (fusionado el 17 de diciembre de 2026, build b13445)

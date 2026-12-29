# trymirai/Muse-Glimmer-1.5-30B-XS-vllm

## Resumen

Muse-Glimmer-1.5-30B-XS-vllm es una cuantización XS del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario trymirai sobre el modelo base de meta-models. El paquete está descomprimido a BF16 para poder servirse directamente en vLLM sobre GPU NVIDIA, de modo que los pesos conservan los valores cuantizados y la salida refleja la calidad de la cuantización XS, mientras que el consumo de memoria y la velocidad son los del modelo en BF16.

El modelo resuelve el problema de desplegar un modelo de 30B con capacidad de entrada imagen-texto y salida de texto en infraestructura de inferencia estándar (vLLM), manteniendo una ventana de contexto de hasta 262.144 tokens y soporte de razonamiento y tool calling. Su relevancia actual radica en que permite probar la calidad de una cuantización XS concreta (88,1% de coincidencia top-1 con BF16 y 0,1510 de RomaKL en 20 conversaciones) sin cambiar el stack de servicio.

La ficha se basa únicamente en la información pública disponible en el repositorio de Hugging Face; muchos datos técnicos del modelo base no están documentados en ella y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura del transformer no detallada en la informacion disponible) |
| Parametros totales | no disponible (el nombre indica 30B, dato no verificado; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de servicio con `--max-model-len 262144`) |
| Tipos de cuantizacion | XS (cuantizacion propia de Mirai), descomprimida a BF16 para vLLM; el encoder de vision es el BF16 original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con la politica de uso original del modelo base |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la información proporcionada: no se indica si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. Lo que sí se documenta es que el modelo es multimodal (pipeline image-text-to-text), con un encoder de visión en BF16 original y un modelo de lenguaje que Mirai ha cuantizado y cuyos escalas y normas ha ajustado.

La innovación técnica destacable de esta publicación no está en el entrenamiento, sino en el empaquetado: la cuantización XS ocupa aproximadamente 6,5 GB en formato empaquetado, pero se distribuye descomprimida a BF16 en un repositorio de 59,6 GB para que vLLM pueda cargarla en GPU NVIDIA. Las métricas declaradas de fidelidad frente a BF16 son 0,1510 de RomaKL en 20 conversaciones y 88,1% de coincidencia top-1. Se ha probado con vLLM 0.34.0 y transformers 5.22.2 sobre una NVIDIA B200, en modo solo texto.

## Capacidades

- Generación de texto conversacional en formato multimodal image-text-to-text (entrada de imagen y texto, salida de texto).
- Razonamiento con parser específico (`--reasoning-parser muse_glimmer`), lo que indica soporte de modo razonamiento con etiquetas think.
- Tool calling y elección automática de herramientas (`--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`).
- Ventana de contexto larga de hasta 262.144 tokens para conversaciones y documentos extensos.
- Compatibilidad con endpoints estándar de inferencia (`endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Otras capacidades especiales (audio, agentes multi-paso, visión detallada): no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historial extenso y documentación de producto en la misma ventana.
- Análisis de documentos con imagen y texto: al ser image-text-to-text, se puede usar para extraer información de capturas, formularios o gráficos acompañados de preguntas en texto.
- Asistentes con tool calling: el soporte de `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer` permite integrarlo en flujos donde el modelo decide cuándo invocar funciones externas (consultas a bases de datos, APIs).
- Evaluación de calidad de cuantizaciones: la publicación incluye métricas de fidelidad frente a BF16 (RomaKL 0,1510, top-1 88,1%), lo que la convierte en un banco de pruebas para decidir si la cuantización XS es aceptable en producción.
- Servicio de inferencia en clúster con vLLM: al estar descomprimido a BF16 y probado en vLLM 0.34.0, se puede desplegar con el stack estándar de serving sin conversión adicional.
- Razonamiento con modo thinking: el parser de razonamiento permite separar la traza de razonamiento de la respuesta final en aplicaciones que necesitan auditar el proceso.
- Procesamiento de contextos muy largos en modo solo texto: el autor lo ha probado en text only sobre B200 con `--max-model-len 262144`, adecuado para resumen o búsqueda sobre corpus extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). Las únicas métricas declaradas son de fidelidad de la cuantización frente a BF16:

| Metrica | Valor |
|---|---|
| RomaKL, 20 conversaciones | 0.1510 |
| Coincidencia top-1 con BF16 | 88.1% |
| Tamano del modelo de lenguaje empaquetado | aprox. 6.5 GB |
| Tamano de esta descarga descomprimida | 59.6 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos necesitan 56 GiB de memoria de GPU, más espacio para la caché KV; el consumo corresponde al del modelo en BF16, no al de la cuantización empaquetada de 6,5 GB.
- GPU recomendadas: el autor lo ha probado en una NVIDIA B200; por el requisito de 56 GiB de pesos, se necesita una GPU con al menos 80 GB de VRAM (A100 80GB, H100 80GB, B200) para dejar margen a la caché KV.
- ¿Cabe en consumer GPU? No con los pesos descomprimidos a BF16 y 56 GiB de requisito; no cabe en RTX 4090 (24 GB) ni en GPUs de consumo actuales.
- Opciones de despliegue: vLLM (probado con vLLM 0.34.0 y transformers 5.22.2); no se documentan opciones como llama.cpp, Ollama o TGI, y el formato safetensors BF16 lo orienta a vLLM/transformers.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-XS-vllm (esta ficha) | no disponible (nombre indica 30B) | 262.144 | RomaKL 0,1510; top-1 88,1% frente a BF16 | Apache 2.0 | Hugging Face (trymirai) |
| Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | referencia BF16 | Apache 2.0 | Hugging Face (meta-models) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de comparación directa con el modelo base; no hay información de otros modelos comparables en la fuente.

## Limitaciones y advertencias

- La cuantización XS introduce degradación medible frente a BF16: 88,1% de coincidencia top-1 y RomaKL de 0,1510 en 20 conversaciones, por lo que no es equivalente al modelo original.
- Los pesos están descomprimidos a BF16: aunque la cuantización empaquetada ocupa unos 6,5 GB, esta descarga ocupa 59,6 GB y requiere 56 GiB de VRAM más caché KV, con la velocidad y el consumo de memoria de un modelo BF16.
- El autor solo ha probado el despliegue en modo texto sobre una B200; el comportamiento multimodal en producción no está validado en la tarjeta.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación para este modelo.
- Licencia Apache 2.0, pero está sujeta a la política de uso original del modelo base (USAGE_POLICY.md), que debe revisarse antes de uso comercial.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse de él el tamaño de los pesos ni la VRAM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de uso en producción.
- Los cambios respecto al original se limitan a la cuantización del modelo de lenguaje y al ajuste de escalas y normas; el encoder de visión es el BF16 original.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-XS-vllm
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Política de uso: USAGE_POLICY.md (referenciada en el repositorio)

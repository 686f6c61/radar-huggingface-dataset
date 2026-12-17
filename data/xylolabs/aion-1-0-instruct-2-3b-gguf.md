# Xylolabs/Aion-1.0-Instruct-2.3B-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-GGUF es la version cuantizada en formato GGUF del modelo instructivo Aion-1.0-Instruct-2.3B, publicado originalmente por Microsoft y convertido a GGUF por Xylolabs para su uso con llama.cpp. El modelo cuenta con 2.288.831.488 parametros (aproximadamente 2,3 mil millones) y esta orientado a generacion de texto conversacional, con soporte para ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.

La relevancia de esta ficha radica en que el repositorio ofrece un conjunto completo de cuantizaciones (desde Q8_0 hasta Q2_K) con metricas de fidelidad detalladas (divergencia KL y acuerdo top-1 frente a una referencia en f32), lo que permite elegir el compromiso optimo entre tamano y precision para hardware limitado. Ademas, la model card advierte de que llama.cpp estandar no reconoce la arquitectura `aion`, por lo que es necesario aplicar un parche (`aion-llama.cpp.patch`) incluido en el propio repositorio para ejecutar los pesos.

El modelo se distribuye bajo licencia MIT y el repositorio acumula 28.955 descargas, lo que indica una adopcion moderada dentro de la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `aion` (no reconocida por llama.cpp estandar; requiere parche) |
| Parametros totales | 2.288.831.488 (2,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `microsoft/Aion-1.0-Instruct-2.3B` mas alla de la etiqueta `aion` que emplea llama.cpp tras aplicar el parche. No se especifican en la model card el numero de capas, la dimension del modelo, el mecanismo de atencion ni si se trata de un transformer clasico o de una variante hibrida. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro tipo de alineacion.

Lo que si documenta el repositorio es el proceso de cuantizacion: Xylolabs convirtio los pesos originales a GGUF y genero las distintas variantes cuantizadas, usando `imatrix` (segun las etiquetas del repositorio) para mejorar la fidelidad de las cuantizaciones de baja precision. Las metricas de fidelidad se calculan frente a una referencia en transformers con pesos BF16 en precision f32, midiendo divergencia KL media y acuerdo top-1 en tres conjuntos: WikiText-2, chat y held-out.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Soporte multilingue en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Formato de chat compatible con plantillas Jinja (requiere `--jinja` en llama.cpp).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling, agentes o modo de razonamiento explicito.

## Casos de uso

- **Asistente conversacional local en espanol**: el modelo soporta espanol de forma nativa y cabe en GPU de consumo con cuantizaciones Q4_K_M (1,57 GB) o Q5_K_M (1,77 GB), lo que permite desplegar un chatbot privado en un portatil con GPU de 8 GB sin depender de la nube.
- **Generacion de texto multilingue en aplicaciones de traduccion asistida**: al cubrir ocho idiomas, puede emplearse como motor de parafraseo o reescritura entre pares de idiomas (por ejemplo, espanol-aleman o frances-italiano) en pipelines de preprocesado de contenido.
- **Prototipado rapido de asistentes con llama.cpp**: la disponibilidad de cuantizaciones desde Q2_K (1,01 GB) hasta Q8_0 (2,44 GB) permite ajustar el modelo a distintos presupuestos de memoria y latencia durante desarrollo, validando la calidad con las metricas KL y top-1 publicadas.
- **Despliegue en entornos con GPU de 24 GB y contexto largo**: con 32.768 tokens de contexto y el archivo Q8_0 (2,44 GB), el modelo cabe holgadamente en una RTX 4090 o A100 con margen para el KV cache, adecuado para resumir documentos largos o mantener conversaciones extensas.
- **Integracion en servidores de inferencia compatibles con endpoints**: la etiqueta `endpoints_compatible` sugiere que puede servirse a traves de `llama-server` (con `--jinja`) y consumirse mediante API HTTP en aplicaciones web o microservicios.
- **Evaluacion comparativa de cuantizaciones**: las tablas de divergencia KL y acuerdo top-1 por archivo permiten a investigadores seleccionar la cuantizacion minima que mantiene una fidelidad aceptable (por ejemplo, Q4_K_M con 95,24% de top-1 en WikiText-2) para benchmarks de eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio si publica metricas de fidelidad de cuantizacion frente a la referencia f32:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 2,44 GB | 0,00212 | 97,61% | 0,00180 | 98,12% | 0,00238 | 97,25% |
| Q6_K | 2,03 GB | 0,00272 | 97,17% | 0,00292 | 97,65% | 0,00320 | 96,97% |
| Q5_K_M | 1,77 GB | 0,00404 | 96,34% | 0,00388 | 97,30% | 0,00454 | 96,43% |
| Q4_K_M | 1,57 GB | 0,00716 | 95,24% | 0,00656 | 96,46% | 0,00787 | 95,31% |
| Q4_K_S | 1,40 GB | 0,01446 | 93,84% | 0,01298 | 95,16% | 0,01687 | 93,16% |
| IQ4_XS | 1,28 GB | 0,02268 | 92,24% | 0,02136 | 93,87% | 0,02575 | 91,43% |
| IQ3_M | 1,18 GB | 0,04580 | 89,40% | 0,04892 | 90,67% | 0,05419 | 87,92% |
| Q2_K | 1,01 GB | 0,17564 | 79,48% | 0,17004 | 83,64% | 0,20950 | 77,38% |

## Requisitos de hardware

- **VRAM estimada**: el archivo mas grande (Q8_0, 2,44 GB) cabe en cualquier GPU con 4 GB o mas de VRAM; las variantes Q4_K_M (1,57 GB) y Q5_K_M (1,77 GB) son adecuadas para GPUs de 4-6 GB. El contexto de 32K anade memoria para el KV cache, por lo que conviene reservar margen adicional.
- **GPU recomendadas**: segun la model card, todos los archivos caben en una GPU de 24 GB con contexto de 32K; en 24 GB o mas se recomienda Q8_0. Para GPUs de consumo, una RTX 4090 (24 GB) ejecuta Q8_0 sin problemas; GPUs de 8-12 GB (RTX 3060, RTX 4070) pueden usar Q4_K_M o Q5_K_M con contexto reducido.
- **Cabe en GPU de consumo**: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM usando cuantizaciones bajas.
- **Opciones de despliegue**: llama.cpp (con el parche `aion-llama.cpp.patch` aplicado y `--jinja` obligatorio), `llama-server` y `llama-cli`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de comparativas directas con alternativas en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (2-3B parametros, instructivo, multilingue, licencia permisiva) con otros modelos pequenos de la familia de 2-3B, pero no se aportan numeros que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---:|---:|---|---|
| Aion-1.0-Instruct-2.3B-GGUF | 2,3B | 32K | MIT | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Parche obligatorio**: llama.cpp estandar no reconoce la arquitectura `aion`; es imprescindible aplicar `aion-llama.cpp.patch` sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333` de llama.cpp. Sin el parche, los pesos no cargan.
- **Flag `--jinja` requerido**: la plantilla de chat necesita `--jinja` en `llama-server` o `llama-cli`; omitirlo puede degradar el formato de las respuestas.
- **Riesgo de alucinacion**: no se documentan evaluaciones de veracidad ni de tasas de alucinacion; como todo modelo de 2,3B, es esperable una fiabilidad limitada en tareas de conocimiento factual.
- **Sesgos**: no se publica informacion sobre sesgos demograficos, culturales o linguisticos; el desequilibrio entre los ocho idiomas soportados es desconocido.
- **Cuantizaciones agresivas**: Q2_K e IQ3_M muestran caidas notables de fidelidad (top-1 de 79,48% y 89,40% en WikiText-2 respectivamente), por lo que no se recomiendan para produccion.
- **Licencia**: MIT, permisiva para uso comercial, pero conviene revisar el archivo `LICENSE` del repositorio y las condiciones del modelo base de Microsoft.
- **Contexto**: el limite de 32.768 tokens se infiere del ejemplo de ejecucion; no se documenta si el modelo base soporta contextos mayores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Parche de llama.cpp: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/aion-llama.cpp.patch
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de precision KL: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/accuracy-kl-dark.png
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/Qwen3-4B-GGUF

## Resumen

Xylolabs/Qwen3-4B-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-4B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal y CPU. El modelo base Qwen3-4B es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B), desarrollado por el equipo Qwen de Alibaba, orientado a generación de texto conversacional.

La relevancia de esta versión radica en que ofrece cuantizaciones calibradas con ficheros imatrix propios (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS e IQ3_XXS) acompañadas de métricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 de referencia. El objetivo es permitir desplegar el modelo en hardware de consumo con el menor degradación posible.

Licenciado bajo Apache 2.0, el repositorio ocupa 19,3 GB en total (sumando todos los ficheros de cuantización) y acumula 13.327 descargas. La variante Q8_0 (4,280 GB) cabe en una GPU de 12 GB con 32K de contexto, según el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion (el ejemplo de llama-cli usa -c 8192; el autor menciona 32K de contexto para Q8_0 en GPU de 12 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_XXS |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata de la cuantización en GGUF del modelo base Qwen/Qwen3-4B, un transformer denso de 4B parámetros. El proceso de cuantización ha sido realizado por Xylolabs a partir de los pesos originales en BF16, usando ficheros imatrix dedicados: `Qwen3-4B-2m.imatrix` y `Qwen3-4B-imat.imatrix` (7,75 MB cada uno). Para IQ3_XXS, el autor indica que los pesos se optimizaron con su implementación de GSQ (Gumbel-softmax code search) del IST Austria, con calibración del output scale.

La model card no detalla los datos de entrenamiento originales, el número de tokens ni si hubo etapas de RLHF o DPO; remite a la model card de Qwen/Qwen3-4B para el informe técnico. El autor proporciona métricas de fidelidad de cuantización frente a BF16 en WikiText-2, en un conjunto held-out y en evaluación de chat (divergencia KL y acuerdo top-1).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (capacidades heredadas del modelo base Qwen3-4B; no se detallan en esta model card).
- Generación de código (heredada del modelo base; no se detalla en esta ficha).
- Compatible con llama.cpp (`llama-cli` y `llama-server`), en CUDA, Metal y CPU.
- Soporte de plantilla de chat con `--jinja`.
- Soporte de decodificación cuantizada en varios niveles de precisión para equilibrar calidad y memoria.
- Idiomas: inglés y coreano según los metadatos.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: usar Q4_K_M (2,493 GB) o Q5_K_M (2,890 GB) con `llama-server` para conversaciones multi-turno sin conexión, aprovechando el soporte de plantilla `--jinja` y la ventana de contexto configurada.
- Despliegue en GPU de consumo: Q8_0 (4,280 GB) cabe en una GPU de 12 GB con 32K de contexto, lo que permite ejecutar el modelo en tarjetas como RTX 3060 12 GB, RTX 4070 o superiores.
- Inferencia en CPU sin GPU: las variantes IQ4_XS (2,271 GB) e IQ3_XXS (1,670 GB) permiten ejecutar el modelo en portátiles sin GPU dedicada, a costa de mayor degradación (KL 0,198 en IQ3_XXS).
- Prototipado de agentes locales: integrar `llama-server` como endpoint HTTP compatible con el formato conversacional para pruebas de herramientas y pipelines de agentes en entornos aislados.
- Evaluación de impacto de cuantización en investigación: las métricas KL y top-1 publicadas por el autor facilitan estudios comparativos sobre cómo afecta cada nivel de cuantización en tareas downstream.
- Generación de texto en entornos con requisitos de licencia permisiva: al ser Apache 2.0, se puede integrar en productos comerciales sin restricciones de copyleft.
- Aplicaciones en inglés y coreano: la ficha declara soporte para ambos idiomas según los metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas de fidelidad de la cuantización frente a los pesos BF16 de referencia:

| Cuantización | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 4,280 GB | 0,001566 | 98,407% | 0,001625 | 98,147% |
| Xylolabs Q6_K | 3,306 GB | 0,006034 | 96,887% | 0,006976 | 96,676% |
| Xylolabs Q5_K_M | 2,890 GB | 0,011236 | 95,456% | 0,010252 | 95,980% |
| Xylolabs Q4_K_M | 2,493 GB | 0,028130 | 93,319% | 0,021732 | 93,912% |
| Xylolabs Q4_K_S | 2,383 GB | 0,035409 | 92,495% | 0,028137 | 93,284% |
| Xylolabs IQ4_XS | 2,271 GB | 0,048621 | 91,529% | 0,037710 | 92,441% |
| Xylolabs IQ3_XXS | 1,670 GB | 0,198634 | 82,760% | 0,183483 | 82,931% |

| Cuantización | Tamano | Chat KL | Chat top-1 |
|---|---:|---:|---:|
| Xylolabs Q8_0 | 4,280 GB | 0,001453 | 98,686% |
| Xylolabs Q6_K | 3,306 GB | 0,006422 | 97,627% |
| Xylolabs Q4_K_M | 2,493 GB | 0,032165 | 94,962% |
| Xylolabs Q4_K_S | 2,383 GB | 0,05771 | 94,118% |

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 1,7 GB (IQ3_XXS) hasta 4,3 GB (Q8_0) solo para los pesos; hay que añadir el coste de KV cache para el contexto deseado.
- GPU de 12 GB: el autor confirma que Q8_0 con 32K de contexto cabe en una GPU de 12 GB.
- GPU de 8 GB: adecuadas las variantes Q4_K_M (2,493 GB) o Q5_K_M (2,890 GB) con contextos moderados.
- CPU mundial: IQ4_XS e IQ3_XXS permiten ejecución en CPU, con degradación de calidad notable en IQ3_XXS (KL 0,198 frente a BF16).
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) en CUDA, Metal y CPU. Se requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o superior, según el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay datos comparativos con modelos rivales en la información disponible. El autor menciona en la model card que existen "All files and rivals" en `BENCHMARKS.md`, pero ese fichero no se ha incluido en la información disponible.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad medible: incluso en Q4_K_M el acuerdo top-1 baja al 93,3% en WikiText-2 frente al 98,4% de Q8_0; IQ3_XXS solo alcanza 82,8% de top-1, lo que puede degradar seriamente tareas complejas.
- Riesgo de alucinación propio de un modelo de 4B parámetros; el modelo base Qwen3-4B tiene capacidad de conocimiento menor que modelos más grandes.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no está garantizado ni documentado.
- Licencia Apache 2.0, permisiva para uso comercial, pero se recomienda revisar la licencia del modelo base Qwen/Qwen3-4B para confirmar restricciones adicionales.
- Requiere una versión concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), lo cual puede suponer una barrera de compatibilidad.
- La información de la ficha no incluye indicaciones sobre safety tuning, sesgos ni mitigaciones; se recomienda validación en producción.
- El ejemplo de uso emplea `-c 8192`, lo que sugiere que la configuración recomendada comienza en 8K de contexto, aunque el autor menciona 32K para Q8_0 en GPU de 12 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq

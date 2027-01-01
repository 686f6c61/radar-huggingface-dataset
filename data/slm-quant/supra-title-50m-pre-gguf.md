# SLM-Quant/supra-title-50m-pre-GGUF

## Resumen

`SLM-Quant/supra-title-50m-pre-GGUF` es el repositorio de cuantizaciones en formato GGUF del modelo `SupraLabs/supra-title-50m-pre`, desarrollado por SupraLabs y recuantizado por SLM-Quant mediante un pipeline automatizado. Con 51.786.240 parámetros (aproximadamente 50 M), se trata de un modelo de lenguaje pequeño (SLM) orientado, por su nombre y contexto, a tareas de generación de títulos, aunque la model card no describe explícitamente el caso de uso previsto.

El modelo base se distribuye bajo licencia Apache 2.0 y los pesos GGUF están optimizados para inferencia local con llama.cpp y ecosistemas compatibles (Ollama, llama-cpp-python, interfaces con soporte GGUF). El repo ocupa 0,1 GB e incluye tres cuantizaciones: Q4_K_M (35,71 MB), Q5_K_M (39,07 MB) y Q8_0 (53,60 MB), lo que permite ejecutarlo en CPU o en GPUs de muy baja capacidad.

Su relevancia práctica está en el nicho de modelos ultracompactos: con un tamaño inferior a 40 MB en Q4, puede integrarse en aplicaciones embebidas, utilidades de escritorio o microservicios con requisitos mínimos de memoria. La información pública sobre arquitectura, datos de entrenamiento y rendimiento es escasa: la model card del repositorio GGUF únicamente documenta el proceso de cuantización y una nota sobre el tokenizador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `SupraLabs/supra-title-50m-pre`; no se detalla en la información disponible) |
| Parámetros totales | 51.786.240 (según metadatos del Hub) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q8_0 (formato GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Detalle de los ficheros GGUF publicados:

| Fichero | Tamaño | Tipos de tensor |
|---|---|---|
| `supra-title-50m-pre-Q4_K_M.gguf` | 35,71 MB | F32: 25, Q6_K: 7, Q4_K: 66, Q8_0: 6, Q5_0: 6 |
| `supra-title-50m-pre-Q5_K_M.gguf` | 39,07 MB | F32: 25, Q6_K: 7, Q5_K: 66, Q8_0: 6, Q5_1: 6 |
| `supra-title-50m-pre-Q8_0.gguf` | 53,60 MB | F32: 25, Q8_0: 85 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base `SupraLabs/supra-title-50m-pre` más allá de su nombre y su número de parámetros (51.786.240). No se publican detalles sobre el tipo de transformer, número de capas, dimensionalidad de las cabezas de atención, método de tokenización ni longitud de contexto.

Respecto al entrenamiento, no hay datos sobre volumen de tokens, composición del dataset, métodos de alineación (RLHF, DPO, SFT) ni innovaciones técnicas. La model card del repositorio GGUF se limita a documentar la cuantización: indica que la conversión se realizó con una copia parcheada del conversor de llama.cpp usando el pre-tokenizador `gpt-2`, que los IDs de token coincidieron con Hugging Face en las entradas de prueba y que esto no constituye una prueba exhaustiva para cualquier entrada posible.

Sí es verificable que las cuantizaciones mantienen los tensores sensibles (25 en F32 en los tres ficheros), una práctica habitual para preservar capas norm y embeddings, lo que resulta coherente con la metodología estándar del pipeline `slm-quant-pipeline`.

## Capacidades

- Generación de texto: capacidad básica esperada en un modelo de 50 M de parámetros.
- Generación de títulos: es el propósito implícito en el nombre del modelo (`supra-title`), aunque no se documenta explícitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamaño del modelo hace improbable un rendimiento fiable en tareas de agente.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Modo de razonamiento (etiquetas think), visión o audio: no disponibles.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse en los endpoints de Hugging Face.

## Casos de uso

- Generación de títulos para herramientas de escritura y CMS: el modelo de 50 M puede invocarse localmente para sugerir títulos cortos en editores markdown, generadores de entradas de blog o gestores de contenido, con latencia mínima y sin coste de API.
- Autocompletado ligero en aplicaciones de escritorio: por su tamaño (35,71 MB en Q4_K_M), cabe embebido en aplicaciones Electron, plugins de IDE o utilidades CLI que precisen sugerencias de texto breves sin depender de la nube.
- Clasificación y etiquetado de documentos en pipelines por lotes: ejecutándose en CPU, puede procesar grandes volúmenes de documentos para generar títulos o etiquetas en un pipeline de ingesta, donde el coste por token es prácticamente nulo.
- Prototipado y docencia: sirve como modelo didáctico para estudiar pipelines de cuantización GGUF, el flujo de conversión de safetensors a GGUF y la comparación de técnicas de cuantización (Q4_K_M frente a Q5_K_M frente a Q8_0) en entornos docentes.
- Evaluación comparativa de cuantizaciones: al ofrecer tres niveles de cuantización del mismo modelo, es útil para medir el impacto de la cuantización en la calidad de salida y en el tamaño en disco dentro de un mismo benchmark interno.
- Inferencia en dispositivos de recursos limitados: Raspberry Pi, routers, dispositivos IoT o máquinas virtuales sin GPU pueden ejecutar el modelo en Q4_K_M para tareas de generación muy acotadas, siempre que la ventana de contexto del modelo base lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye métricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluación, ni tampoco datos de perplejidad de las cuantizaciones. No se comparan resultados frente al modelo base en fp32/fp16, por lo que no es posible cuantificar la degradación introducida por la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en todas las cuantizaciones, dado el tamaño de los ficheros (35,71 MB a 53,60 MB). La huella total en memoria depende del runtime (overhead de llama.cpp y del contexto), pero en la práctica es inferior a 1 GB en casi cualquier configuración.
- GPU recomendadas: no requiere GPU. Funciona en cualquier GPU compatible con llama.cpp (CUDA, Metal, ROCm, Vulkan), incluida la iGPU de portátiles y GPUs de gama antigua (GTX 10xx, iGPU Intel Arc, Apple Silicon).
- Cabe en cualquier GPU consumer: RTX 4090, RTX 3060, GTX 1650, GPUs integradas y Apple Silicon. El cuello de botella son la longitud de contexto y el tamaño de batch, no los pesos.
- Opciones de despliegue: llama.cpp (referencia, y el formato de destino del repo), Ollama (importable como Modelfile a partir del GGUF), llama-cpp-python para integración en Python, text-generation-webui, y endpoints de Hugging Face por el tag `endpoints_compatible`. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que serían opciones no recomendadas salvo conversión a safetensors.
- Latencia y throughput estimados: no se publican. Para un modelo de 50 M en cuantización Q4 con llama.cpp en CPU moderna, la latencia por token es típicamente de milisegundos, pero no se dispone de mediciones verificadas en la información proporcionada.

## Comparativa con modelos similares

No se han documentado detalles de arquitectura, contexto ni rendimiento del modelo base `SupraLabs/supra-title-50m-pre`, por lo que no es posible establecer comparaciones cuantitativas fiables con alternativas como SmolLM-135M, Qwen2.5-0.5B o distilgpt2.

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| `supra-title-50m-pre` (este repo) | 51,8 M | No disponible | Apache 2.0 | Sí (Q4_K_M, Q5_K_M, Q8_0) |
| SmolLM-135M | 135 M | No verificado en esta ficha | Apache 2.0 | Sí, disponible en terceros |
| DistilGPT-2 | 82 M | No verificado en esta ficha | MIT | Sí, disponible en terceros |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible. Todo SLM entrenado con corpus web hereda sesgos del dataset de entrenamiento; no hay análisis publicado.
- Riesgo de alucinación: alto, como corresponde a un modelo de 50 M de parámetros. Debe restringirse a tareas muy acotadas (por ejemplo, títulos) y validarse la salida.
- Limitaciones de contexto o idioma: no se especifican ni longitud de contexto ni idiomas cubiertos. No debe asumirse cobertura multilingüe más allá de lo que se demuestre empíricamente.
- Restricción de licencia: Apache 2.0 permite uso comercial y modificación, siempre que se preserve el aviso de licencia y se indique al autor original (SupraLabs) en el modelo derivado.
- Caveat de cuantización: la propia model card advierte de que la equivalencia de IDs de token con Hugging Face se verificó solo en las entradas de prueba y no es una prueba exhaustiva. Ante resultados anómalos, contrastar con el modelo base.
- Pre-tokenizador `gpt-2` aplicado mediante una copia parcheada del conversor: es un detalle técnico sensible que conviene revisar en producción si el pipeline depende de un comportamiento exacto del tokenizador.
- Sin benchmarks publicados: no hay evidencia empírica de rendimiento en las cuantizaciones publicadas.
- Sin likes ni descargas registradas en el momento de la ficha: el proyecto es muy reciente y no cuenta con validación comunitaria.

## Enlaces

- Repositorio GGUF (este): https://huggingface.co/SLM-Quant/supra-title-50m-pre-GGUF
- Modelo base: https://huggingface.co/SupraLabs/supra-title-50m-pre
- Autor de la cuantización: https://huggingface.co/SLM-Quant

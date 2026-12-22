# Xylolabs/gemma-4-E2B-it-GGUF

## Resumen

Gemma 4 E2B IT GGUF es una cuantización en formato GGUF del modelo google/gemma-4-E2B-it, publicada por Xylolabs para su uso con llama.cpp y el ecosistema GGUF. El modelo base es un modelo de generación de texto de Google con capacidad multimodal (visión y audio mediante proyectores mmproj), y esta versión cuantizada ofrece múltiples niveles de precisión, desde Q8_0 hasta IQ1_S, con métricas de divergencia KL publicadas frente a la referencia BF16.

El repositorio incluye proyectores multimodales Q8_0 y BF16, así como un fichero imatrix (`gemma-4-E2B-it.imatrix`, 5,66 MB) generado para mejorar la cuantización por debajo de 4,5 bpw. Con 4.647.450.147 parámetros en los pesos completos y un tamaño de repositorio de 50,7 GB que agrupa todos los ficheros, el modelo está pensado para despliegues en GPU de 12 GB o superiores y en Apple Silicon, con soporte de contexto de hasta 128K según la model card.

La relevancia de esta ficha radica en que permite ejecutar un modelo Gemma 4 en hardware de consumo con cuantizaciones ampliamente documentadas (KL y top-1 frente a BF16) y con soporte de entrada de visión y audio, lo que facilita evaluar el compromiso entre tamaño y precisión antes de desplegar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; familia transformer según nomenclatura Gemma, no detallado en la información disponible) |
| Parámetros totales | 4.647.450.147 (metadatos del Hub, pesos completos) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 128K (según la model card, en configuraciones de 12 GB+ de VRAM o Apple Silicon) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_S, IQ3_M, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores multimodales en Q8_0 y BF16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base google/gemma-4-E2B-it (tipo de transformer, composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO). Lo que sí se documenta en esta ficha es el proceso de cuantización: Xylolabs ha generado ficheros GGUF con distintos niveles de precisión, empleando un imatrix (`gemma-4-E2B-it.imatrix`) para las cuantizaciones por debajo de 4,5 bits por peso, lo que mejora la fidelidad de los formatos IQ y Q de baja precisión.

El repositorio incluye proyectores multimodales (`mmproj-gemma-4-E2B-it-Q8_0.gguf` y versión BF16), lo que indica que el modelo base soporta entrada de visión y audio. La model card menciona además un modo de razonamiento controlable mediante `--chat-template-kwargs '{"enable_thinking":false}'`, es decir, etiquetas think que pueden desactivarse para respuestas directas. No se dispone de datos sobre técnicas de entrenamiento adicionales.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Razonamiento con modo de pensamiento opcional (etiquetas think), desactivable para respuestas directas.
- Entrada multimodal de visión y audio mediante los proyectores mmproj (Q8_0 o BF16).
- Soporte de cuantización con imatrix para preservar calidad en formatos de baja precisión.
- Ejecución con llama.cpp (`llama-cli`, `llama-mtmd-cli`) y compatibilidad con endpoints.
- Contexto de hasta 128K tokens en configuraciones de memoria adecuadas.
- No se documenta explícitamente soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con Q4_K_M (3,107 GB) o Q5_K_M (3,356 GB) el modelo cabe en tarjetas de 12 GB y permite conversaciones multi-turno con contexto amplio gracias a la ventana de hasta 128K.
- Procesamiento de documentos con imágenes: usando `llama-mtmd-cli` con el proyector mmproj Q8_0, se pueden pasar capturas o páginas escaneadas junto con preguntas en texto para extracción de información.
- Transcripción y análisis de audio: el proyector multimodal permite alimentar audio y obtener resúmenes o respuestas, útil en entornos sin conexión a servicios en la nube.
- Despliegue en Apple Silicon: los ficheros Q6_K (4,384 GB) y Q8_0 (4,951 GB) caben en Macs con memoria unificada, permitiendo inferencia local con contexto largo.
- Evaluación de compromiso precisión/tamaño: las métricas KL y top-1 publicadas por cuantización permiten elegir el formato adecuado para un presupuesto de memoria concreto antes de desplegar.
- Aplicaciones en coreano e inglés: el soporte bilingüe lo hace adecuado para asistentes o herramientas de traducción y generación en esos dos idiomas.
- Prototipado de pipelines multimodales: al ser GGUF y compatible con llama.cpp, se integra fácilmente en scripts y servicios ligeros para pruebas de concepto.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a BF16) por tamaño de fichero. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantización | Tamaño | Wiki KL | Chat KL | Held KL |
|---|---:|---:|---:|---:|
| Q8_0 | 4,951 GB | 0,0088 | 0,0065 | 0,0081 |
| Q6_K | 4,384 GB | 0,0082 | 0,0054 | 0,0072 |
| Q5_K_M | 3,356 GB | 0,0144 | 0,0112 | 0,0138 |
| Q4_K_M | 3,107 GB | 0,0256 | 0,0168 | 0,0207 |
| Q4_K_S | 3,044 GB | 0,0295 | 0,0195 | 0,0244 |
| IQ4_XS | 2,983 GB | 0,0337 | 0,0241 | 0,0291 |
| IQ4_NL | 2,698 GB | 0,1746 | 0,1169 | 0,1550 |
| Q3_K_M | 2,537 GB | 0,4323 | 0,2985 | 0,3948 |
| IQ3_S | 2,453 GB | 0,5101 | 0,3351 | 0,4344 |
| IQ3_M | 2,373 GB | 0,0994 | 0,0770 | 0,0991 |
| Q2_K | 2,325 GB | 0,1108 | 0,0863 | 0,1125 |
| IQ3_XXS | 2,311 GB | 0,7701 | 0,5752 | 0,6903 |
| IQ2_M | 2,216 GB | 1,4933 | 1,0137 | 1,3026 |
| IQ2_S | 2,164 GB | 2,1231 | 1,4075 | 1,7320 |
| IQ2_XS | 2,142 GB | 2,3889 | 1,6652 | 2,0381 |
| IQ2_XXS | 2,085 GB | 2,5853 | 2,0337 | 2,3568 |
| IQ1_M | 2,020 GB | 3,2017 | 2,8623 | 2,9301 |
| IQ1_S | 1,981 GB | 4,3269 | 3,7606 | 3,7337 |

Las cuantizaciones por debajo de 4,5 bpw están marcadas en la model card como destinadas a configuraciones con memoria limitada. Se recomienda Q4_K_M o superior para uso general, dado el salto de KL entre Q4_K_M (0,0256) y formatos IQ4 o Q3.

## Requisitos de hardware

- VRAM estimada: desde ~2 GB (IQ1_S, 1,981 GB) hasta ~5 GB (Q8_0, 4,951 GB) para los pesos; añadir ~0,56 GB del proyector Q8_0 si se usa multimodalidad.
- GPU recomendadas: la model card indica compatibilidad con GPU de 12 GB o superiores; también Apple Silicon Macs.
- Cabe en GPU de consumo: sí, con Q4_K_M (3,107 GB) o Q5_K_M (3,356 GB) en tarjetas de 8-12 GB; Q6_K y Q8_0 requieren 8-12 GB según el contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), con compatibilidad de endpoints; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Contexto: hasta 128K en configuraciones de 12 GB+ o Apple Silicon, según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card menciona comparaciones con rivales en `BENCHMARKS.md` y `accuracy-by-size.csv`, pero no se incluyen sus resultados en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 E2B IT GGUF (esta ficha) | 4,65B (pesos completos) | hasta 128K | Apache 2.0 | Hugging Face, GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo derivado de Gemma 4, conviene evaluar sesgos propios del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; las cuantizaciones de baja precisión (IQ2, IQ1) degradan notablemente la fidelidad (KL > 1 en varios formatos) y aumentan el riesgo de respuestas erróneas.
- Limitaciones de idioma: solo se declaran inglés y coreano; el rendimiento en castellano no está garantizado.
- Licencia: Apache 2.0, lo que permite uso comercial con atribución y cumplimiento de los términos de la licencia.
- Caveats para producción: los formatos por debajo de 4,5 bpw están destinados a entornos con memoria limitada y no se recomiendan para producción de alta calidad; el uso multimodal requiere cargar el proyector mmproj adicional; el modo de pensamiento (etiquetas think) debe desactivarse explícitamente si se quieren respuestas directas.
- No se documenta soporte explícito de tool calling ni de agentes, por lo que su uso en pipelines de herramientas debe validarse antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/accuracy-by-size.csv

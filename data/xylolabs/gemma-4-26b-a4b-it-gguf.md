# Xylolabs/gemma-4-26B-A4B-it-GGUF

## Resumen

Gemma 4 26B A4B IT GGUF es la cuantización en formato GGUF del modelo de instrucciones `google/gemma-4-26B-A4B-it`, desarrollada por Xylolabs para su uso con llama.cpp. El modelo base es un Mixture-of-Experts (MoE) multimodal de Google DeepMind con 25.233.142.046 parámetros en total y aproximadamente 4B parámetros activos (denominación A4B), capacitado para entrada de texto e imagen y salida de texto. La cuantización resuelve el problema de ejecutar un modelo de 26B en hardware de consumo mediante 18 ficheros GGUF de entre 8,29 GB y 26,86 GB, con proyectores multimodales para la entrada de imagen.

La relevancia de esta librería radica en que ofrece múltiples niveles de compresión con métricas de fidelidad frente al modelo BF16 (divergencia KL y acuerdo top-1), permitiendo a los desarrolladores elegir el equilibrio exacto entre tamaño en disco y fidelidad de salida. Además, el modelo base dispone de ventana de contexto de hasta 256K tokens, capacidades de razonamiento con modos configurables y soporte multilingüe declarado de más de 140 idiomas. La librería publica 57.531 descargas y actualización el 2026-12-28.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (texto + imagen) |
| Parámetros totales | 25.233.142.046 (≈26B) |
| Parámetros activos | ≈4B (denominación A4B del modelo base) |
| Longitud de contexto | Hasta 256K tokens (modelo base); llama.cpp admite configuraciones de 32K y 64K en los ejemplos documentados |
| Tipos de cuantización | 18 variantes GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, Q2_K, IQ4_NL, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | La model card indica en y ko; el modelo base de Google declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamaños de 8,29 GB a 26,86 GB |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` pertenece a la familia Gemma 4 de Google DeepMind y emplea una arquitectura Mixture-of-Experts (MoE) multimodal: procesa texto e imagen con diversidad de resoluciones y relaciones de aspecto, y genera texto. El modelo tiene 25.233.142.046 parámetros totales, con aproximadamente 4B activos por token. La compresión a GGUF se realiza mediante cuantización con `imatrix` (matrices de importancia), preservando la estructura MoE y añadiendo proyectores para la entrada de imagen en los ficheros compatibles con `llama-mtmd-cli`.

El modelo base incorpora razonamiento con "modos de pensamiento" configurables: es posible activar o desactivar la generación de cadenas de razonamiento internas antes de la respuesta final. El modelo está ajustado para instrucciones (variante IT), por lo que las técnicas de alineación como RLHF/DPO se aplican en el modelo original, aunque los detalles concretos de datos de entrenamiento (número de tokens, composición del dataset) no están disponibles en la información proporcionada. La cuantización mantiene la ventana de contexto nativa de 256K tokens del modelo base, limitada únicamente por la configuración de llama.cpp.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables.
- Codificación y capacidades agénticas mejoradas, según la documentación oficial de Gemma 4.
- Procesamiento de entrada multimodal: texto e imagen con soporte de relación de aspecto y resolución variables.
- Capacidad de procesar vídeo (documentado en la familia Gemma 4).
- Multilingüe: el modelo base declara más de 140 idiomas; los ficheros cuantizados incluyen chats de prueba en inglés y coreano.
- Conversación multi-turno con inserción de imágenes; pipeline `image-text-to-text`.
- Compatibilidad con `llama-server` y `llama-mtmd-cli` en llama.cpp con `--jinja` para plantillas de chat.
- Soporte de tool calling y function calling no documentado específicamente en la información disponible; las plantillas Jinja y el modelo IT base sugieren compatibilidad con flujos de agentes.
- Selección determinista: el fichero `IQ4_XS` (14,965 GB) coincide con el modelo BF16 en el 94,2% de las selecciones del siguiente token.

## Casos de uso

- **Inferencia local en portátiles con GPU de 16 GB**: el fichero `IQ3_M` (12,4 GB) permite ejecutar el modelo con 32K de contexto y proyector de imagen dentro de un presupuesto de 16 GB de VRAM, siendo adecuado para asistentes conversacionales locales sin conexión a la nube.
- **Atención al cliente multimodal**: el modelo acepta texto e imagen en la misma conversación y mantiene ventanas de contexto amplias (hasta 64K en los ficheros recomendados para 24 GB), permitiendo gestionar conversaciones multi-turno e incorporar capturas de pantalla o documentos escaneados como entrada.
- **Generación y revisión de código en producción**: las capacidades mejoradas de código y agénticas de Gemma 4, combinadas con las plantillas Jinja, lo hacen adecuado para integrarse en pipelines de desarrollo y herramientas de revisión automática de parches.
- **Razonamiento con cadena de pensamiento para análisis técnico**: los modos de pensamiento configurables permiten activar cadenas de razonamiento para tareas de diagnóstico lógico, depuración o resolución de problemas complejos antes de emitir la respuesta final.
- **Procesamiento de documentos con imagen**: el proyector de imagen incluido en los ficheros GGUF permite extraer información de diagramas, tablas o gráficos, combinando extracción visual con razonamiento textual posterior.
- **Despliegue en servidores de 32 GB para producción**: el fichero `Q8_0` (26,9 GB) ofrece fidelidad del 97,0% frente al BF16 con 64K de contexto, adecuado para servicios con requisitos de precisión altos y presupuesto de memoria moderado.
- **Evaluación de sistemas con contexto largo**: la ventana nativa de 256K del modelo base permite analizar repositorios de código, informes extensos o conversaciones muy largas en una sola pasada (sujeto a la memoria disponible).
- **Prototipado de agentes con tool calling**: el soporte de `--jinja` en `llama-server` y la capacidad de razonamiento del modelo permiten construir agentes de múltiples pasos que invocan herramientas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) del modelo en la información disponible. La model card proporciona únicamente métricas de fidelidad de la cuantización frente al modelo BF16:

| Cuantización | Tamaño (GB) | KL media | Top-1 |
|---|---:|---:|---:|
| IQ1_S | 8,290 | 2,0432 | 46,5% |
| IQ1_M | 8,669 | 1,3802 | 56,8% |
| IQ2_XXS | 9,299 | 1,0193 | 63,1% |
| IQ2_XS | 9,816 | 0,6463 | 72,1% |
| IQ2_S | 9,873 | 0,4617 | 77,2% |
| IQ2_M | 10,013 | 0,2793 | 83,3% |
| IQ3_XXS | 11,321 | 0,1299 | 88,3% |
| IQ3_S | 11,288 | 0,1427 | 87,3% |
| Q2_K | 11,861 | 0,1045 | 89,9% |
| IQ3_M | 12,384 | 0,0819 | 90,2% |
| IQ4_NL | 13,611 | 0,0595 | 92,3% |
| Q3_K_M | 14,384 | 0,0429 | 93,5% |
| IQ4_XS | 14,965 | 0,0301 | 94,2% |
| Q4_K_S | 16,440 | 0,0216 | 95,4% |
| Q4_K_M | 17,725 | 0,0206 | 95,6% |
| Q5_K_M | 19,882 | 0,0128 | 96,7% |
| Q6_K | 23,172 | 0,0082 | 97,1% |
| Q8_0 | 26,860 | 0,0078 | 97,0% |

Las métricas se calculan sobre cuatro chats en inglés y cuatro en coreano; KL más baja indica mayor similitud con el GGUF BF16, y Top-1 indica el porcentaje de coincidencia en la selección del siguiente token.

## Requisitos de hardware

- **16 GB de memoria**: `IQ3_M` (12,4 GB) con 32K de contexto, incluyendo proyector de imagen y KV cache.
- **24 GB de memoria**: `Q5_K_M` (19,9 GB) con 64K de contexto.
- **32 GB o más**: `Q8_0` (26,9 GB) con 64K de contexto.
- Los ficheros de menor tamaño (IQ1_S a IQ3_XXS) pueden ejecutarse en GPUs de consumo como RTX 4090, RTX 3090 o GPUs integradas de portátiles, siempre que el KV cache y el proyector quepan en memoria.
- Despliegue mediante llama.cpp con `llama-server` (selector `-hf`) o `llama-mtmd-cli` para entrada de imagen; requiere llama.cpp `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B A4B IT (GGUF, Xylolabs) | 25,2B totales / ~4B activos | 256K (base) | Texto + imagen | Apache 2.0 | Hugging Face, llama.cpp |
| Gemma 4 12B | No disponible | 256K (medio) | Texto + imagen + vídeo + audio | Apache 2.0 | Hugging Face, Google |
| Gemma 4 31B | No disponible | 256K | Texto + imagen | Apache 2.0 | Hugging Face, Google |
| Alternativas de la misma categoría no incluidas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre Gemma 4 26B A4B y otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos generativos; en producción debe validarse su salida antes de acciones críticas.
- Sesgos: no se documentan sesgos conocidos específicos en la información disponible; el modelo base declara soporte de más de 140 idiomas, pero la fidelidad de cuantización se ha evaluado solo en inglés y coreano, por lo que el rendimiento en otros idiomas puede diferir.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, el modelo base tiene licencia propia de Google (Apache 2.0 según la model card) que pueden existir condiciones adicionales por verificar en el repositorio original de Google.
- El fichero GGUF cuantizado puede presentar degradaciones de fidelidad en las cuantizaciones más agresivas (por ejemplo, IQ1_S con Top-1 del 46,5%); en producción deben evitarse cuantizaciones con KL alta si la precisión es crítica.
- La librería ha sido actualizada el 2026-12-27 reemplazando IQ3_XXS, Q2_K, IQ3_M y Q3_K_M por ficheros más cercanos al BF16; los usuarios que hubieran descargado versiones anteriores deben volver a descargar los ficheros actualizados.
- En contextos superiores a los recomendados por fichero (32K/64K según la tabla de hardware), puede ser necesario reducir el contexto o aumentar la memoria disponible.
- La librería cuantizada no constituye el modelo original de Google; los resultados en producción deben validarse frente al modelo oficial `google/gemma-4-26B-A4B-it`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-gguf/
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación oficial: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de autores Google DeepMind: https://deepmind.google/models/gemma/

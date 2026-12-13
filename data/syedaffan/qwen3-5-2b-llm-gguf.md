# SyedAffan/qwen3.5-2b-llm-gguf

## Resumen

Qwen3.5-2B LLM GGUF (Q4_K_M) es una cuantización del modelo base Qwen/Qwen3.5-2B, publicada por el usuario SyedAffan. Se trata de un artefacto derivado, no de un modelo entrenado desde cero: el autor convirtió los pesos originales a formato GGUF en precisión F16 y posteriormente los cuantizó a Q4_K_M mediante las herramientas de llama.cpp. El resultado es un fichero de 1,27 GB (frente a los 3,8 GB del F16) pensado para ejecución local en CPU o GPU de gama baja a través de llama.cpp y aplicaciones compatibles con GGUF.

El modelo base pertenece a la familia Qwen3.5 de Alibaba, con 1.881.825.088 parámetros totales según los pesos en safetensors del repositorio. La model card indica que el modelo original puede procesar imágenes, pero esta cuantización incluye únicamente el modelo de lenguaje: no se distribuye el proyector de visión (mmproj), por lo que el uso queda restringido a texto. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia práctica es acotada: con 20 descargas y sin resultados de benchmarks publicados, es un artefacto de conveniencia para quien quiera probar Qwen3.5-2B en local sin montar el pipeline de conversión y cuantización. No aporta mejoras de calidad sobre el original y no debe confundirse con una versión oficial de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B, tipo transformer; detalles no especificados en la información proporcionada) |
| Parámetros totales | 1.881.825.088 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (único fichero publicado); F16 disponible como paso intermedio del proceso |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el dataset de entrenamiento ni las fases de alineación (RLHF, DPO u otras) del modelo base Qwen3.5-2B en la documentación proporcionada. La model card del repositorio cuantizado no describe el entrenamiento del original; solo documenta el proceso de conversión.

El proceso de creación del artefacto sí está detallado y consta de tres pasos: conversión de los pesos originales a GGUF F16 con `convert_hf_to_gguf.py`, cuantización a Q4_K_M con `llama-quantize` y una prueba breve con `llama-cli` usando un prompt corto. No se documentan evaluaciones de degradación por cuantización ni comparaciones de perplejidad entre F16 y Q4_K_M. El notebook completo del procedimiento está publicado en el repositorio de GitHub del autor.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Procesamiento de imágenes en el modelo base, no disponible en esta cuantización al faltar el proyector de visión (mmproj).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card declara únicamente inglés.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada para esta versión.

## Casos de uso

- Pruebas locales de Qwen3.5-2B sin infraestructura GPU: el fichero Q4_K_M de 1,27 GB se carga con `llama-cli -hf SyedAffan/qwen3.5-2b-llm-gguf --hf-file Q4_K_M.gguf` en un portátil convencional, lo que permite evaluar el comportamiento del modelo base antes de invertir en el despliegue completo.
- Prototipado de chatbots en inglés: al ser un modelo de 2B cuantizado a 4 bits, encaja en entornos de desarrollo con recursos limitados para validar flujos conversacionales antes de migrar a un modelo mayor.
- Generación de texto en aplicaciones de escritorio: integrable en herramientas que consumen GGUF mediante llama.cpp, sin dependencia de servicios en la nube.
- Experimentación educativa con cuantización: el repositorio documenta el pipeline completo (F16 a Q4_K_M) y enlaza el notebook, lo que lo convierte en material de referencia para aprender el flujo de llama.cpp.
- Filtrado y clasificación de texto simple en inglés: tareas de etiquetado o resumen breve donde la latencia en CPU es aceptable y no se requiere razonamiento complejo.
- Evaluación comparativa de cuantizaciones: sirve para medir la pérdida de calidad de Q4_K_M frente al F16 del mismo modelo base en tareas concretas del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de perplejidad antes y después de la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2 GB con Q4_K_M, considerando el fichero de 1,27 GB más overhead de contexto y caché KV (estimación, no publicada por el autor).
- GPU recomendadas: no disponible; el artefacto está orientado a llama.cpp, que permite ejecución en CPU.
- GPU de consumo: cabe holgadamente en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, entre otras); también es viable en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y aplicaciones compatibles con GGUF; compatibilidad con vLLM, TGI u Ollama no está confirmada en la información proporcionada.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SyedAffan/qwen3.5-2b-llm-gguf (esta ficha) | 1.881.825.088 | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face, 20 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 1.881.825.088 | no disponible | safetensors | Apache 2.0 | Hugging Face (oficial) |
| Otras cuantizaciones GGUF de Qwen3.5-2B | 1.881.825.088 | no disponible | GGUF | Apache 2.0 | no disponible en la información proporcionada |

La comparación relevante es con el modelo base: misma arquitectura y mismos parámetros, pero esta versión ocupa 1,27 GB frente a los 3,8 GB del F16 y pierde la capacidad de visión al no incluir el proyector. Para uso en producción se recomienda partir del repositorio oficial de Qwen, que ofrece los pesos completos y la documentación de entrenamiento.

## Limitaciones y advertencias

- Artefacto derivado no oficial: no lo publica el equipo de Qwen; la calidad de la conversión y cuantización depende del procedimiento del autor, que solo reporta una prueba breve con `llama-cli`.
- Sin evaluación de degradación: no hay datos de perplejidad ni benchmarks que cuantifiquen la pérdida de calidad de Q4_K_M frente al F16.
- Solo texto: la capacidad de visión del modelo base queda fuera de este fichero al no incluirse el proyector mmproj.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está documentado.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar despliegues con ventanas largas.
- Riesgo de alucinación y sesgos: no documentados para el modelo base en la información disponible; en un modelo de 2B el riesgo de alucinación es estructuralmente alto y debe validarse en la tarea concreta.
- Licencia: Apache 2.0 permite uso comercial, pero al ser una versión modificada conviene conservar los avisos de licencia y atribución al modelo base.
- Madurez: 20 descargas y 0 likes indican escasa validación por la comunidad; no se recomienda como dependencia crítica en producción sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SyedAffan/qwen3.5-2b-llm-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del procedimiento de cuantización: https://github.com/SyedAffan10/LLM-GGUF-Quantization
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://huggingface.co/SyedAffan/qwen3.5-2b-llm-gguf/blob/main/LICENSE

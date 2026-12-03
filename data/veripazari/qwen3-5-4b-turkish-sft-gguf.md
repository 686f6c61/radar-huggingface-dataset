# veripazari/qwen3.5-4b-turkish-sft-gguf

## Resumen

Qwen3.5-4B Turkish SFT GGUF es la versión cuantizada en formato GGUF del modelo yusufbaykaloglu/qwen3.5-4b-turkish-sft, un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B especializado en turco. El repositorio lo publica la plataforma VeriPazarı como archivo del trabajo original de Yusuf Baykalioğlu, conservando la documentación, licencia y metadatos del autor primigenio. Está pensado para ejecutarse en CPU y GPU de gama baja mediante llama.cpp, LM Studio o llama-cpp-python.

El modelo parte de una arquitectura Qwen3_5ForConditionalGeneration, es decir, un modelo de lenguaje multimodal (VLM) con 4.205.751.296 parámetros totales, ajustado con LoRA SFT (r=16, alpha=16, bf16) sobre el subconjunto «edit» del dataset helpsteer3-tr, compuesto por 13.740 ejemplos en turco. El resultado es un modelo conversacional orientado a generación de texto en turco e inglés, con soporte de proyector visual en BF16 para uso multimodal.

La relevancia actual radica en que ofrece una vía práctica para desplegar un modelo de ~4B parámetros especializado en turco en hardware modesto: las cuantizaciones van desde 2,6 GB (Q4_K_M) hasta 4,2 GB (Q8_0), lo que permite inferencia local en equipos sin GPU dedicada o con VRAM limitada. La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (VLM, transformer multimodal) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea n_ctx=4096) |
| Tipos de cuantizacion | Q4_K_M (~4,5 bpw), Q5_K_M (~5,5 bpw), Q6_K (~6,5 bpw), Q8_0 (8 bpw), BF16 (proyector visual) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Tamano del repositorio | 14,4 GB |
| Modelo base | yusufbaykaloglu/qwen3.5-4b-turkish-sft (a su vez sobre Qwen/Qwen3.5-4B) |
| Metodo de entrenamiento | LoRA SFT (r=16, alpha=16, bf16) con Unsloth + TRL |
| Dataset de entrenamiento | yusufbaykaloglu/helpsteer3-tr (subconjunto edit, 13.740 ejemplos) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 con 4.205.751.296 parámetros. La arquitectura declarada es Qwen3_5ForConditionalGeneration, que incluye un proyector visual (mmproj) en BF16 de 676 MB para el procesamiento de imágenes. El ajuste fino se realizó mediante LoRA SFT con rango 16 y alpha 16 en precisión bf16, utilizando el framework Unsloth junto con TRL.

El dataset de entrenamiento es yusufbaykaloglu/helpsteer3-tr, una adaptación al turco de HelpSteer3, restringida al subconjunto «edit» con 13.740 ejemplos. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT. La cuantización se realizó con llama.cpp a través de Unsloth, generando los distintos niveles de compresión Q4_K_M, Q5_K_M, Q6_K y Q8_0.

## Capacidades

- Generación de texto conversacional en turco e inglés, con formato de chat multi-turno.
- Razonamiento y respuesta a preguntas generales, según el comportamiento esperado de la familia Qwen3.5.
- Generación de código: el ejemplo de la model card muestra consultas sobre ordenación de listas en Python.
- Capacidades multimodales (visión) mediante el proyector visual BF16-mmproj incluido en el repositorio.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente en la información disponible.
- Capacidades multilingües limitadas a turco e inglés según los metadatos de idioma.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo gestiona diálogos multi-turno con un contexto configurable (el ejemplo oficial usa 4096 tokens) y responde en turco de forma nativa, lo que lo hace adecuado para chatbots de soporte en empresas turcoparlantes.
- Despliegue en local sin GPU: con la cuantización Q4_K_M (2,6 GB) puede ejecutarse en CPU mediante llama.cpp o LM Studio, útil para prototipos, demos y entornos con hardware limitado.
- Generación y edición de texto en turco: el ajuste SFT sobre el subconjunto «edit» de HelpSteer3 lo orienta a tareas de reescritura, corrección y mejora de textos, aprovechable en herramientas de redacción asistida.
- Análisis de documentos con imágenes: gracias al proyector visual BF16, puede emplearse en tareas de descripción de imágenes o extracción de información de capturas y documentos escaneados, siempre que se cargue el mmproj junto con el modelo.
- Integración en aplicaciones de escritorio: LM Studio permite buscarlo por su identificador y descargar la cuantización deseada, facilitando su uso por parte de desarrolladores que quieran un asistente local en turco.
- Educación y práctica de idiomas: al responder en turco e inglés, puede servir como tutor conversacional o herramienta de traducción bidireccional en contextos informales.
- Prototipado rápido de pipelines de generación: la API de llama-cpp-python permite integrarlo en scripts Python con create_chat_completion, útil para validar ideas antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ~2,6 GB; Q5_K_M ~2,9 GB; Q6_K ~3,2 GB; Q8_0 ~4,2 GB. Añadir aproximadamente 676 MB adicionales si se carga el proyector visual BF16.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cualquier GPU con 6-8 GB de VRAM puede alojar las cuantizaciones Q4 a Q8; modelos como RTX 3060, RTX 4060, RTX 4090 o A100 son compatibles, aunque no hay datos oficiales de rendimiento.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs consumer con 6 GB o más de VRAM; Q4_K_M puede ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp (CLI), llama-cpp-python, LM Studio. No se documentan integraciones con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica que Q4_K_M es la opción «más rápida» y Q8_0 la de mayor calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-4B Turkish SFT GGUF (este) | 4,2 B | no disponible | tr, en | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | multilingüe (no detallado) | no disponible en esta ficha | safetensors |
| yusufbaykaloglu/qwen3.5-4b-turkish-sft (original) | 4,2 B | no disponible | tr, en | Apache 2.0 | safetensors (bf16) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo con otras alternativas. La comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- El ajuste se realizó únicamente sobre el subconjunto «edit» de HelpSteer3-tr (13.740 ejemplos), lo que puede sesgar el modelo hacia tareas de edición y reescritura en detrimento de otras capacidades.
- No se documentan evaluaciones de sesgo, toxicidad ni alucinación; se recomienda validación específica antes de uso en producción.
- Los idiomas soportados se limitan a turco e inglés según los metadatos; el rendimiento en otros idiomas no está garantizado.
- La longitud de contexto no está especificada; el ejemplo oficial usa 4096 tokens, por lo que contextos mayores podrían degradar la calidad.
- El repositorio es un archivo de terceros (VeriPazarı) del trabajo original de Yusuf Baykalioğlu; conviene verificar la integridad de los pesos frente al repositorio original.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5-4B puede tener condiciones adicionales que deben revisarse antes de uso comercial.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad sin pruebas.
- El modelo es de 4B parámetros, por lo que su razonamiento complejo y su conocimiento factual serán inferiores a modelos de mayor tamaño.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/veripazari/qwen3.5-4b-turkish-sft-gguf
- Modelo original GGUF: https://huggingface.co/yusufbaykaloglu/qwen3.5-4b-turkish-sft-gguf
- Modelo base bf16: https://huggingface.co/yusufbaykaloglu/qwen3.5-4b-turkish-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/yusufbaykaloglu/helpsteer3-tr
- Plataforma compiladora: https://veripazari.com.tr

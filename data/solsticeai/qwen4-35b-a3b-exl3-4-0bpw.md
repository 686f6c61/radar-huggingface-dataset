# SolsticeAI/Qwen4-35B-A3B-EXL3-4.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.0bpw es una cuantización EXL3 de 4.0 bits por peso (bpw) del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por SolsticeAI. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades de entrada imagen-texto y salida de texto, orientado a conversación, razonamiento y tareas multimodales. Esta versión concreta está pensada para inferencia eficiente en GPUs de consumo y semi-profesionales mediante la librería exllamav3.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal con licencia Apache-2.0 en hardware mucho más modesto que el BF16 original, manteniendo una perplejidad de 7.5126 en WikiText-2 (4.14 bpw efectivos incluyendo la cabeza de 6 bits). El repositorio incluye una tabla de embeddings n-grama de 8 bits que ocupa 20,80 GB de los 41,43 GB totales, un detalle poco habitual que condiciona fuertemente los requisitos de VRAM.

El modelo se distribuye en formato safetensors para exllamav3 v1.7.0 o superior, con los archivos en la raíz del repositorio para facilitar su descarga y uso con herramientas estándar. No se dispone de información sobre el número de parámetros activos ni sobre la longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, segun tags `qwen4_moe`; detalles no disponibles |
| Parametros totales | 10.265.124.480 (10,27 mil millones, segun safetensors); la denominacion comercial "35B-A3B" sugiere 35B totales y 3B activos, no confirmado en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4.0 bpw (4.14 bpw efectivos con cabeza de 6 bits); tabla n-grama en 8 bits (K8) o 4 bits (K4) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto, segun el pipeline `image-text-to-text` y los tags `qwen4_moe`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La cuantización se realizó con exllamav3 v1.7.0 mediante el comando `convert.py -b 4.0 -hq -ngb 8`, que produce pesos de 4.0 bpw con ajuste de alta calidad (`-hq`) y una tabla de embeddings n-grama de 8 bits. Esta tabla n-grama es una innovación destacable del formato EXL3: ocupa 20,80 GB de los 41,43 GB totales y puede sustituirse por una versión de 4 bits (K4) que reduce el repositorio a 31,19 GB con una perplejidad ligeramente inferior (7.5103 frente a 7.5126). La decodificación especulativa u otras técnicas de aceleración no se mencionan en la documentación disponible.

## Capacidades

- Generación de texto conversacional multi-turno, segun el tag `conversational`.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`), lo que habilita tareas de visión y lenguaje.
- Razonamiento y matemáticas: capacidades inferidas del modelo base Qwen4, no detalladas en la información disponible.
- Generación de código: capacidad esperable en la familia Qwen4, no confirmada explícitamente en la documentación proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas no está relleno.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta imágenes y texto y genera respuestas, por lo que puede emplearse en interfaces de chat que reciben capturas de pantalla, fotografías o diagramas junto con preguntas en lenguaje natural.
- Análisis de documentos con imágenes: al ser `image-text-to-text`, puede procesar páginas escaneadas o capturas de interfaces para extraer y resumir información, siempre que se valide la calidad de la cuantización en la tarea concreta.
- Despliegue en GPU de consumo: con 41,43 GB en EXL3 4.0 bpw, el modelo puede cargarse en GPUs con 48 GB de VRAM (A6000, RTX 6000 Ada) o, usando la variante K4 de 31,19 GB, en GPUs de 32 GB (RTX 5090) con margen limitado.
- Servidor compatible con OpenAI: mediante TabbyAPI, el modelo puede exponerse como endpoint compatible con la API de OpenAI para integrarse en aplicaciones existentes sin reescribir el cliente.
- Prototipado de aplicaciones multimodales: al tener licencia Apache-2.0, permite experimentar y desplegar en entornos comerciales sin restricciones de uso, sujeto a las limitaciones del modelo base.
- Evaluación de cuantizaciones: el repositorio incluye scripts de reproducción y logs de perplejidad, lo que lo hace útil para comparar el impacto de distintas anchuras de bits (K8 frente a K4) en tareas de generación de texto.

## Benchmarks y rendimiento

| Metrica | EXL3 4.0 bpw (tabla K8) | EXL3 4.0 bpw (tabla K4) |
|---|---|---|
| Perplejidad WikiText-2 | 7.5126 ± 0.0528 | 7.5103 ± 0.0528 |
| KLD vs BF16 | 0.0399 | 0.0423 |
| Top-1 accuracy vs BF16 | 0.9195 | 0.9174 |
| bpw efectivos | 4.14 (incl. cabeza 6 bits) | 4.14 (incl. cabeza 6 bits) |
| Tamano del repo | 41,43 GB | 31,19 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica explícitamente que solo se evaluó WikiText-2 y que código y razonamiento no fueron medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 41,43 GB para la variante K8 y 31,19 GB para la variante K4, mas overhead de contexto y caché KV.
- GPU recomendadas: A6000 (48 GB), RTX 6000 Ada (48 GB) o H100 (80 GB) para la variante K8; RTX 5090 (32 GB) o A100 40 GB para la variante K4 con margen ajustado.
- GPU de consumo: la variante K4 de 31,19 GB puede caber en una RTX 5090 de 32 GB, pero deja poco espacio para contexto; no cabe en GPUs de 24 GB (RTX 4090, 3090) sin técnicas adicionales no documentadas.
- Opciones de despliegue: exllamav3 v1.7.0 o superior (requerido), TabbyAPI como servidor compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en este repositorio; existe una variante GGUF separada para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.0bpw (este) | 10,27 B (safetensors) | no disponible | EXL3 4.0 bpw | Apache-2.0 | Tabla n-grama 8 bits, 41,43 GB |
| Qwen4-35B-A3B-EXL3-True4bit | no disponible | no disponible | EXL3 4.0 bpw con tabla K4 | Apache-2.0 | 31,19 GB, PPL 7.5103 |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | Apache-2.0 | Referencia de calidad completa |
| SolsticeAI/Qwen4-35B-A3B-GGUF | no disponible | no disponible | GGUF | Apache-2.0 | Para llama.cpp |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4.0 bpw introduce pérdida de calidad respecto a BF16 (KLD 0.0399, top-1 0.9195); no se han evaluado tareas de código ni razonamiento, por lo que el impacto en esas áreas es desconocido.
- La tabla n-grama de 8 bits domina el tamaño del repositorio (20,80 GB de 41,43 GB); usar la variante K4 reduce el peso pero aumenta ligeramente la divergencia respecto a BF16.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en la documentación proporcionada.
- El campo de idiomas no está relleno, por lo que no se puede confirmar el soporte multilingüe.
- Requiere exllamav3 v1.7.0 o superior con soporte para Qwen4; versiones anteriores no cargarán el modelo.
- El tokenizer y el processor de Qwen4 requieren `trust_remote_code`, lo que implica ejecutar código del repositorio.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B por si impone restricciones adicionales.
- La model card advierte que solo se evaluó WikiText-2; no hay garantías de comportamiento en producción para tareas específicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio multi-cuantización EXL3: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- Variante True4bit (tabla K4): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-True4bit
- Variante GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- Tablas n-grama K4: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3/tree/main/ngram-tables/K4
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- GitHub de Solstice-Labs: https://github.com/Solstice-Labs
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- Sitio web: https://solsticeai.ml

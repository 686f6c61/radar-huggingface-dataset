# Prometheus-Project/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2-i1-GGUF

## Resumen

Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2-i1-GGUF es una colección de cuantizaciones GGUF generadas con imatrix a partir del modelo DavidAU/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2, un fine-tune del Gemma 3 27B instruct de Google. El autor del repositorio es Prometheus-Project y las cuantizaciones han sido producidas por mradermacher, según los metadatos de la model card.

El modelo base es un fine-tune "abliterated" y "uncensored" del Gemma 3 27B, entrenado con el dataset TeichAI/gemini-3-pro-preview-high-reasoning-1000x, orientado a razonamiento profundo y a eliminar los rechazos de seguridad del modelo original. Este repositorio concreto aporta únicamente los pesos cuantizados en formato GGUF para su uso con llama.cpp y derivados, incluyendo una matriz de importancia (imatrix) para generar cuantizaciones propias.

Es relevante porque permite ejecutar un modelo de 27.000 millones de parámetros con capacidades de razonamiento y visión en hardware de consumo mediante cuantizaciones desde IQ1_S (6,4 GB) hasta Q6_K, aunque el repositorio ocupa 294,9 GB en total al contener todas las variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 27B; detalles de capas y atención no disponibles en la información proporcionada) |
| Parámetros totales | 27.009.346.304 (≈27,0 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el Gemma 3 27B original soporta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K, entre otras (cuantizaciones ponderadas con imatrix, prefijo i1-) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix; el modelo base está en formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune del Gemma 3 27B instruct de Google, adaptado por DavidAU bajo la serie "Gemini-Heretic-Uncensored-Deeper-Reasoning". El ajuste se realizó sobre el dataset TeichAI/gemini-3-pro-preview-high-reasoning-1000x, orientado a trazas de razonamiento de alta calidad, y el resultado se sometió a técnicas de abliteración ("heretic", "abliterated") para reducir los mecanismos de rechazo del modelo original. Los tags indican el uso de herramientas de Unsloth para el fine-tune.

Este repositorio en concreto no contiene el entrenamiento ni los pesos originales, sino las cuantizaciones GGUF generadas por mradermacher con cuantización ponderada mediante imatrix (fichero imatrix.gguf de 0,1 GB incluido para crear cuantizaciones propias). Se indica que el modelo base es un modelo de visión, por lo que los ficheros mmproj, si existen, se encuentran en el repositorio estático de mradermacher. No se dispone de información sobre número de tokens de entrenamiento, composición completa del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento extendido derivado del dataset de entrenamiento ("Deeper Reasoning").
- Capacidades de visión heredadas de Gemma 3 27B (los ficheros mmproj se distribuyen en el repositorio estático del cuantizador).
- Comportamiento "uncensored" y "abliterated": menor tasa de rechazos ante peticiones que el modelo original rechazaría.
- Razonamiento multi-paso orientado a trazas de pensamiento (el nombre de la serie indica "Deeper Reasoning"; no se detalla si emplea etiquetas think).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según los metadatos del repositorio.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones IQ2_M (9,6 GB) o Q3_K_M (13,5 GB) permiten ejecutar un modelo de 27B en GPUs de 12-16 GB de VRAM con llama.cpp u Ollama, algo inviable con los pesos completos en bf16.
- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando respuestas frente al Gemma 3 27B original en tareas sensibles.
- Generación de texto creativo sin restricciones editoriales: útil para escritura de ficción o guiones donde el modelo original aplica filtros de contenido.
- Razonamiento asistido en local para entornos con requisitos de privacidad: al ejecutarse en hardware propio, los datos no salen de la máquina, con la ventana de contexto del Gemma 3 27B (valor no confirmado en esta ficha).
- Evaluación comparativa de cuantizaciones: el repositorio incluye 20+ variantes de cuantización y el fichero imatrix, lo que permite medir la degradación de calidad entre IQ1_S y Q6_K en tareas de razonamiento.
- Análisis de imágenes en local: al tratarse de un modelo de visión, puede usarse con los ficheros mmproj del repositorio estático para descripción de imágenes y extracción de información visual en entornos aislados.
- Prototipado de pipelines conversacionales: el tag "conversational" y el formato GGUF facilitan su integración en servidores locales compatibles con la API de OpenAI (por ejemplo, llama.cpp server o Ollama).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (pesos + overhead de contexto): IQ1_S ≈ 6,4 GB; IQ2_M ≈ 9,6 GB; IQ3_M ≈ 12,6 GB; Q4_K_M ≈ 16-17 GB (tamaño exacto no listado en el extracto); Q6_K ≈ 22-23 GB (tamaño exacto no listado).
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M o Q5_K_M; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, Tesla T4) para IQ2/IQ3; A100/H100 solo si se requiere mayor contexto o throughput.
- Cabe en GPU de consumo: sí, desde IQ1_S (6,4 GB) en GPUs de 8 GB, hasta Q4_K_M en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los tags indican "endpoints_compatible".
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2-i1-GGUF) | 27,0 B | No disponible | Apache 2.0 | GGUF (imatrix) | Fine-tune uncensored/abliterated con razonamiento; solo inglés |
| Gemma 3 27B IT (Google) | 27,0 B | 128K (según documentación de Google, no confirmado aquí) | Gemma Terms of Use | Safetensors, GGUF comunitario | Modelo oficial con filtros de seguridad y multimodalidad |
| DavidAU/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2 | 27,0 B | No disponible | Apache 2.0 | Safetensors | Modelo base de este repositorio, sin cuantizar |
| mradermacher/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2-GGUF | 27,0 B | No disponible | Apache 2.0 | GGUF (cuantización estática) | Cuantizaciones estáticas del mismo modelo base, sin imatrix |

## Limitaciones y advertencias

- La abliteración y el etiquetado "uncensored" implican que el modelo puede generar contenido que el Gemma 3 original rechazaría; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen la degradación de calidad tras el fine-tune y la abliteración.
- Las cuantizaciones de baja precisión (IQ1_S, IQ1_M, Q2_K_S) tienen pérdida de calidad significativa, advertida por el propio cuantizador ("for the desperate", "very low quality").
- Solo inglés: los metadatos limitan el idioma a "en", por lo que el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 declarada en el repositorio, pero el modelo deriva de Gemma 3, cuyos términos originales de Google pueden aplicar; conviene revisar la compatibilidad para uso comercial.
- El repositorio ocupa 294,9 GB; descargar el conjunto completo no es necesario, pero requiere seleccionar la cuantización adecuada.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que indica que es un repositorio recién publicado sin validación comunitaria.
- Los ficheros mmproj para visión no están en este repositorio, sino en el repositorio estático del cuantizador; sin ellos no hay capacidades de visión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Prometheus-Project/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/TeichAI/gemini-3-pro-preview-high-reasoning-1000x
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

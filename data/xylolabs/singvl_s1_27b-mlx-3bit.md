# Xylolabs/SingVL_S1_27B-MLX-3bit

## Resumen

SingVL_S1_27B es un modelo multimodal de decisión desarrollado por inclusionAI y construido sobre Qwen3.5-27B. No es un modelo generativo al uso: responde preguntas estructuradas de tipo elección (choice), sí/no (noul) y puntuación graduada (score) sobre texto, JSON y hasta cuatro imágenes, devolviendo probabilidades para cada etiqueta candidata en lugar de texto libre.

La versión aquí documentada, Xylolabs/SingVL_S1_27B-MLX-3bit, es una cuantización de 3 bits en formato MLX publicada por Xylolabs, orientada a inferencia en el ecosistema Apple MLX a través de mlx-vlm 0.8.6. El repositorio pesa 13,93 GB y mantiene el vision tower en BF16 para preservar calidad perceptiva. Frente al original (BF16 de aproximadamente 54 GB en un modelo de 27B), reduce el peso unas cuatro veces.

Su relevancia radica en que transforma tareas de clasificación, moderación, ranking y verificación en un único esquema de inferencia normalizado, con métricas de fiabilidad publicadas sobre 900 decisiones de ocho datasets públicos: 88,6 % de aciertos con atención causal y 90,6 % con atención bidireccional mediante decide.py.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal (Qwen3.5-27B con attention bidireccional completa + causal Gated DeltaNet (GDN)) |
| Parametros totales | 27B (según nombre y model card; no verificado de forma independiente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card no la especifica) |
| Tipos de cuantizacion | 3 bits MLX (vision tower en BF16); existen variantes 4, 6 y 8 bits de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, librería mlx) |

## Arquitectura y entrenamiento

SingVL_S1_27B está construido sobre Qwen3.5-27B y adopta una arquitectura híbrida combinando attention bidireccional completa con capas causales Gated DeltaNet. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada. Soporta hasta cuatro imágenes por petición, con un límite de 1.638.400 píxeles por imagen en la ejecución de referencia de visión.

El proceso de entrenamiento original no está detallado en la información disponible. Como modelo de decisión, la evaluación se realiza mediante un predictor nativo que por defecto agrupa por lotes las preguntas independientes dentro de una misma petición. Los resultados de reproducibilidad pública (Decision Index 0.3) se obtuvieron con 16 y 8 workers PPU-ZW810E para los paneles de texto y visión respectivamente, usando PyTorch 2.9 y 2.10, Transformers 5.2 y 5.13, y flash-linear-attention 0.5.2 para el panel de visión.

La cuantización MLX 3-bit de Xylolabs mantiene el vision tower en BF16, una decisión técnica orientada a no degradar la extracción de características visuales. La model card advierte de que esos archivos se probaron en una NVIDIA H200 con MLX CUDA 0.33.0, no en Mac.

## Capacidades

- Generación de decisiones estructuradas en tres modos: choice (elección entre opciones candidatas con probabilidad por opción), noul (probabilidad de que una proposición sí/no sea verdadera) y score (puntuación en 2-10 niveles ordenados con probabilidad por nivel y nivel esperado).
- Procesamiento de texto, JSON y up to cuatro imágenes por petición.
- Vision-language: evaluación de imágenes junto con instrucciones textuales para tareas de comparación visual, QA sobre infografías, grounding y moderación.
- Comprensión de esquemas JSON y entrada estructurada.
- Tareas de selección de herramientas y APIs: BFCL, ToolRet y API-Bank en el benchmark de texto.
- Clasificación de intención en dominios conversacionales: BANKING77 y CLINC150+OOS.
- Atención bidireccional sobre el prompt completo (mediante decide.py), comparable al modo de inferencia del original.
- Inferencia en ecosistema MLX vía mlx-vlm 0.8.6 (comandos generate, chat y server en modo causal; decide.py en modo bidireccional).

## Casos de uso

- Moderación de contenido multimodal: el modelo evalúa imágenes y textos con la métrica Moderation (Hateful Memes 85,49 de accuracy). Se integraría en un servicio que pase cada publicación al modelo con preguntas yes/no predefinidas y aplique un umbral de probabilidad.
- Enrutado de herramientas y function calling en agentes: con BFCL 97,70 de accuracy y ToolRet nDCG@10 de 73,14, es adecuado para elegir entre un conjunto finito de herramientas o APIs en cada turno de un agente.
- Clasificación de intención en soporte al cliente: los resultados en BANKING77 (94,09 macro-F1) y CLINC150+OOS (97,71 macro-F1) permiten enrutar tickets y mensajes a departamentos sin generar una respuesta abierta.
- Extracción de información de documentos e infografías (KIE CORD+FUNSD 96,55; InfographicVQA 99,59): el modelo puntúa posibles valores candidatos para campos clave en formularios escaneados o infografías.
- Ranking y evaluación de calidad sin respuesta de referencia: el modo score permiten asignar un nivel de 1 a 10 a una salida, integrándose como juez automático en pipelines de evaluación o en anotación semiautomática.
- Automatización de tareas web y grounding visual: con Mind2Web 95,79, el modelo puede seleccionar el elemento de interfaz correcto entre candidatos en flujos automatizados.
- Verificación visual y comparación de imágenes: con Winoground 95,50, puede decidir qué imagen se corresponde mejor con una descripción textual en pipelines de curación de datos.
- Decisiones dentro de MLX sobre Apple Silicon: al ser una cuantización 3-bit de 13,93 GB, permite servir estas funciones en un Mac con memoria unificada alta frente a un servidor CUDA.

## Benchmarks y rendimiento

Accuracies en 900 decisiones de ocho datasets públicos (comparación de cuantizaciones MLX de Xylolabs):

| Cuantización | Tamaño | Correctas causal | Correctas con decide.py |
|---|---:|---:|---:|
| MLX 3-bit (este modelo) | 13,93 GB | 88,6 % | 90,6 % |
| MLX 4-bit | 16,05 GB | 89,4 % | 91,6 % |
| MLX 6-bit | 22,78 GB | 89,6 % | 91,7 % |
| MLX 8-bit | 29,50 GB | 89,6 % | 91,9 % |

Resultados del modelo original (Decision Index 0.3):

| Panel | Índice público | Peticiones correctas |
|---|---:|---|
| Text | 75,76 | 140.178 / 140.178 |
| Vision | 84,3352 | 12.210 / 12.210 |

Panel de visión (11 benchmarks, accuracy / skill):

| Benchmark | Accuracy | Skill |
|---|---:|---:|
| CV-Bench | 90,48 | 84,30 |
| BLINK | 88,66 | 82,44 |
| RealWorldQA | 87,27 | 79,19 |
| CharXiv | 88,16 | 84,21 |
| InfographicVQA | 99,59 | 99,45 |
| Mind2Web | 95,79 | 94,38 |
| Winoground | 95,50 | 91,00 |
| KIE (CORD+FUNSD) | 96,55 | 94,32 |
| Moderation (Hateful Memes) | 85,49 | 70,98 |
| R-Bench-M | 63,61 | 56,32 |
| MMMU-Pro vision | 61,04 | 55,32 |

Panel de texto (extracto disponible):

| Benchmark | Métrica | Raw | Skill |
|---|---|---:|---:|
| BFCL | case exact accuracy | 97,70 | 96,89 |
| ToolRet | nDCG@10 | 73,14 | 68,98 |
| API-Bank | accuracy | 86,42 | 86,16 |
| BANKING77 | macro-F1 | 94,09 | 94,01 |
| CLINC150+OOS | macro-F1 | 97,71 | no disponible en el extracto |

## Requisitos de hardware

- VRAM/memoria estimada: el repo cuantizado a 3 bits pesa 13,93 GB, por lo que con overhead de activaciones y KV cache la inferencia requiere aproximadamente 16-18 GB de memoria unificada o VRAM para contexto corto-medio (estimación orientativa; la model card no la aporta).
- GPU recomendadas: para la cuantización MLX sobre Apple Silicon, Mac con 24 GB de memoria unificada o más (M2 Pro/M3 Pro/M4 Pro hacia arriba) permite carga completa; en el ecosistema CUDA MLX, la model card reporta ejecución en NVIDIA H200 con MLX CUDA 0.33.0.
- GPU consumer: cabe en GPUs de 24 GB (RTX 4090/L4 con CUDA), aunque el ecosistema MLX está orientado a Apple Silicon; el modo CUDA de MLX es experimental según la propia model card.
- Opciones de despliegue: mlx-vlm 0.8.6 (comandos generate, chat, server; flujo dedicado decide.py); descarga con hf download.
- Latencia y throughput: no disponible (la model card no publica cifras concretas; remite a la guía de reproducción para latencia).

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Bits | Accuracy causal | Accuracy decide.py | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| SingVL_S1_27B-MLX-3bit | 13,93 GB | 3 | 88,6 % | 90,6 % | Apache-2.0 | MLX, mlx-vlm |
| Xylolabs MLX 4-bit | 16,05 GB | 4 | 89,4 % | 91,6 % | Apache-2.0 | MLX, mlx-vlm |
| Xylolabs MLX 6-bit | 22,78 GB | 6 | 89,6 % | 91,7 % | Apache-2.0 | MLX, mlx-vlm |
| Xylolabs MLX 8-bit | 29,50 GB | 8 | 89,6 % | 91,9 % | Apache-2.0 | MLX, mlx-vlm |

No se han localizado en la información proporcionada modelos de decisión multimodal equivalentes con los que comparar directamente; las alternativas más cercanas son las otras cuantizaciones del propio modelo.

## Limitaciones y advertencias

- El modelo responde preguntas con etiquetas candidatas; no es un chatbot generativo. Usarlo fuera de los modos choice/noul/score requiere prompts estructurados específicos.
- Los comandos propios de mlx-vlm (generate, chat, server) emplean atención causal, con peor precisión que decide.py: 797 frente a 815 decisiones correctas sobre 900. Para reproducir el comportamiento del original debe usarse decide.py.
- La cuantización a 3 bits pierde aproximadamente 1 punto porcentual de accuracy respecto a la de 4 bits (88,6 % frente a 89,4 % en causal; 90,6 % frente a 91,6 % con decide.py). Si la precisión es crítica, conviene valorar 4 o 6 bits.
- La model card no especifica la longitud de contexto, los idiomas soportados ni la metodología de entrenamiento (RLHF, datos de entrenamiento).
- La model card advierte de que los archivos solo se probaron en NVIDIA H200 con MLX CUDA 0.33.0, no en Mac. El rendimiento en Apple Silicon no está verificado oficialmente.
- El modelo base es 27B y la cuantización mantiene el vision tower en BF16; el tamaño total en memoria puede superar los 13,93 GB de pesos durante la ejecución.
- En los benchmarks de visión, los peores resultados son R-Bench-M (63,61) y MMMU-Pro vision (61,04), lo que indica margen de mejora en tareas visuales complejas de razonamiento.
- Aviso de licencia: Apache-2.0 permite uso comercial sin necesidad de permisos adicionales, siempre que se conserve el aviso de licencia y se cumpla con NOTICE.
- El ID tiene solo 95 descargas y 0 likes en el momento de la consulta; comunidad de usuarios muy pequeña, sin validación independiente de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/4e42b47570d43d46cb45b5e1e5f11a3caa2c8920
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/singvl_s1_27b-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Cuantización MLX 6-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Repositorio de benchmarks: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit/BENCHMARKS.md (ficha BENCHMARKS.md)
- Dataset de resultados Decision Index (panel de texto): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/text
- Dataset de resultados Decision Index (panel de visión): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision

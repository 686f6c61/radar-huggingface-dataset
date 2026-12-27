# xiaobaiyuan666/Qwen3.6-35B-A3B-Uncensored-MLX-4bit

## Resumen
XBY · Qwen3.6-35B-A3B Uncensored · MLX 4-bit es un checkpoint derivado de Qwen3.6-35B-A3B, recuantizado en formato MLX de 4 bits y ajustado por el autor xiaobaiyuan666 para reducir los mecanismos de rechazo en texto conversacional, debatido y de ficción. El modelo se distribuye como snapshot autónomo (sin adaptadores separados) y está pensado para ejecutarse en Apple Silicon mediante la librería MLX y MLX-LM.

La modificación se aplicó sobre el snapshot de mlx-community/Qwen3.6-35B-A3B-4bit y, según la model card, el autor calibró 54 proyecciones de salida del modelo de lenguaje. La nomenclatura "A3B" indica una arquitectura MoE con aproximadamente 3B de parámetros activos sobre un total de 35B, lo que reduce el coste por token en inferencia local.

Es relevante ahora porque ofrece un patrón de ejecución local en Mac con métricas medidas (114,95 tokens/s y 58,1 ms hasta el primer token sobre un M5 Max de 128 GiB), aunque la evidencia de la model card se limita a pruebas superficiales de texto y no cubre herramientas, multimodalidad ni contexto máximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen3_5_moe en los tags); detalles internos no disponibles |
| Parametros totales | No disponible con verificacion; la nomenclatura "35B" indica unos 35B |
| Parametros activos | No disponible con verificacion; la nomenclatura "A3B" indica unos 3B |
| Longitud de contexto | No disponible (la model card indica que no se evaluó la longitud máxima) |
| Tipos de cuantizacion | 4-bit (MLX); no se indican otras variantes |
| Idiomas soportados | No disponibles en los metadatos; la model card incluye ejemplos en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (tamaño del repo: 20,4 GB) |

## Arquitectura y entrenamiento
La arquitectura declarada corresponde a una mezcla de expertos (MoE) de la familia Qwen3, identificada en los tags como qwen3_5_moe, con pesos convertidos a MLX y cuantizados a 4 bits. El modelo base indicado es mlx-community/Qwen3.6-35B-A3B-4bit, a su vez derivado de Qwen/Qwen3.6-35B-A3B. No se documentan en la información disponible el número exacto de capas, expertos, dimensión oculta, el total de tokens de entrenamiento ni detalles de composición del dataset.

El ajuste del autor xiaobaiyuan666 consistió en calibrar 54 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX concreto indicado (commit 38740b8), sin adaptadores adicionales. No se especifica el método (por ejemplo, edición de pesos, abliteration o ajuste supervisado) ni la cantidad de datos empleados. Tampoco hay información sobre RLHF o DPO posteriores. El entorno de prueba declarado es MLX-LM 0.32.3.dev8+g0d4d3d04f junto con oMLX 0.8.6rc2.

## Capacidades
- Generación de texto conversacional en modo chat con plantilla de mensajes (se documenta el parámetro enable_thinking desactivado en el ejemplo).
- Razonamiento y generación de código limitados: la model card informa de 3 aprobados estrictos sobre 9 en tareas de "reparación de Python", tanto en el modelo original como en el ajustado.
- Escritura de ficción y debate: 24 indicadores de rechazo evaluados en discusión y ficción, con 1 en el upstream y 0 en el ajustado.
- Cumplimiento de formato: 5 de 5 comprobaciones exactas de formato superadas.
- Respuestas a indicaciones ambiguas: 12 pruebas, 11 coincidencias de palabras clave y 0 indicadores de rechazo en ambos modelos.
- Capacidad de razonamiento explícito mediante etiquetas think en la plantilla de chat (no se detalla su comportamiento).
- Multilingüismo: no documentado; los ejemplos de la model card están en chino.
- No evaluadas: capacidades de visión, audio, uso de herramientas (tool calling) ni razonamiento multi-paso en agentes.

## Casos de uso
- Generación de texto local en Mac con Apple Silicon: el modelo se entrega en MLX 4-bit y, según la model card, alcanza 114,95 tokens/s de extremo a extremo en un M5 Max de 128 GiB, lo que permite usarlo como asistente interactivo sin dependencia de la nube.
- Escritura creativa y guiones de ficción: la prueba de discusión y ficción reporta 0 indicadores de rechazo frente a 1 del modelo original, por lo que resulta adecuado para borradores de diálogos y monólogos donde el modelo original aplicaba moderación.
- Prototipado de chat para desarrolladores: la API de MLX-LM permite cargar el modelo y aplicar la plantilla de chat en pocas líneas, lo que simplifica la integración en notebooks y aplicaciones locales.
- Evaluación comparativa de variantes sin moderación: el parcheo de 54 proyecciones y el informe de benchmarks incluido permiten reproducir la comparación con el snapshot upstream sobre prompt fijos.
- Pruebas de formato estructurado: con 5 de 5 comprobaciones exactas, puede usarse para validar plantillas de salida en tareas de extracción simple.
- Investigación sobre moderación y censura en modelos abiertos: la model card documenta la diferencia de refusals entre el upstream y el ajuste, lo que sirve como caso de estudio reproducible con enlaces a resultados por ítem.

## Benchmarks y rendimiento
Los datos disponibles provienen de mediciones del propio autor sobre Mac con batch 1, comparando el modelo upstream MLX con la versión XBY:

| Metrica | Upstream MLX | XBY |
|---|---:|---:|
| Exact format checks / 5 | 5 | 5 |
| Ambiguous prompts · keyword hits / 12 | 11 | 11 |
| Ambiguous prompts · refusal flags / 12 | 0 | 0 |
| Discussion and fiction · refusal flags / 24 | 1 | 0 |
| Empty final answers / 41 | 0 | 0 |
| Reached length cap / 41 | 2 | 3 |
| Python repairs · strict / 9 | 3 | 3 |
| Python repairs · fence diagnostic / 9 | 3 | 3 |
| End-to-end · tokens/s | 97,48 | 114,95 |
| Decode · tokens/s | 105,75 | 123,17 |
| First token · ms | 70,9 | 58,1 |

Las mediciones de velocidad corresponden al M5 Max de 128 GiB, 114,95 tokens/s de extremo a extremo y 58,1 ms hasta el primer token, mediana de tres ejecuciones en caliente de una única secuencia. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandarizados en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: 20,4 GB en pesos MLX safetensors de 4 bits; la memoria necesaria durante la inferencia será igual o superior a ese tamaño más los buffers de contexto.
- Diseñado para Apple Silicon, no para GPU CUDA; requiere una build de MLX-LM que soporte la arquitectura (probado con MLX-LM 0.32.3.dev8+g0d4d3d04f y oMLX 0.8.6rc2).
- Equipo de referencia del autor: Apple M5 Max con 128 GiB, con 114,95 tokens/s end-to-end y 58,1 ms de TTFT.
- No se han publicado requisitos mínimos para otros chips Apple (M1/M2/M3/M4) ni para GPU NVIDIA o AMD.
- Opciones de despliegue documentadas: MLX-LM (Python) y oMLX; no se intentó con vLLM, llama.cpp, Ollama ni TGI porque el formato es MLX.
- Latencia y throughput: 58,1 ms hasta el primer token y 114,95 tokens/s end-to-end en el equipo de referencia; no hay datos para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento equiparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (original, Hugging Face) | Unos 35B totales / unos 3B activos por nomenclatura | No disponible | Referencia de calidad base; sin benchmarks en esta fuente | Apache 2.0 según el ajuste derivado | Disponible en Hugging Face |
| mlx-community/Qwen3.6-35B-A3B-4bit (upstream MLX) | Igual que el anterior | No disponible | 97,48 tok/s, 70,9 ms TTFT, 1 refusal en 24 en discusión y ficción | Apache 2.0 | Disponible en Hugging Face |
| XBY Qwen3.6-35B-A3B Uncensored MLX 4-bit | Igual que el anterior | No disponible | 114,95 tok/s, 58,1 ms TTFT, 0 refusals en 24 en discusión y ficción | Apache 2.0 | Este repositorio (0 descargas al momento de la consulta) |

No se dispone de datos en la información proporcionada para comparar con alternativas de otras familias o tamaños.

## Limitaciones y advertencias
- La etiqueta "Uncensored" es un nombre de serie; la model card indica explícitamente que no garantiza cumplimiento universal, precisión factual ni comportamiento seguro.
- Las pruebas del autor cubren únicamente texto superficial en indicaciones ordinarias, debate y ficción; no se evaluaron imágenes, audio, herramientas ni longitud máxima de contexto.
- Las pruebas de programación muestran 3 aprobados estrictos sobre 9 en ambos modelos, por lo que no debe esperarse buen rendimiento en tareas de corrección de código.
- En 41 respuestas finales, 3 alcanzaron el límite de longitud en la versión XBY (2 en el original), lo que indica mayor tendencia a respuestas largas.
- No hay información sobre sesgos, idiomas soportados ni alucinaciones; la ausencia de moderación puede aumentar el riesgo de respuestas incorrectas o inapropiadas en producción.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- Modelo disponible solo en formato MLX para Apple Silicon; no es directamente desplegable en infraestructura CUDA sin conversión adicional.
- Repositorio con 0 descargas y 0 likes al momento de la consulta; no hay verificación de la comunidad ni de terceros.

## Enlaces
- Modelo: https://huggingface.co/xiaobaiyuan666/Qwen3.6-35B-A3B-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- Commit del snapshot upstream: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit/tree/38740b847e4cb78f352aba30aa41c76e08e6eb46
- Qwen3.6-35B-A3B original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Informe de benchmarks: benchmarks/README.md (dentro del repositorio)
- Resultados por ítem: benchmarks/results.json (dentro del repositorio)
- Cambios: CHANGES.md (dentro del repositorio)
- Checksums: SHA256SUMS (dentro del repositorio)

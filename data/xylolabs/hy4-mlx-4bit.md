# Xylolabs/Hy4-MLX-4bit

## Resumen

Hy4 MLX 4-bit es una conversión y cuantización a 4 bits del modelo tencent/Hy4, un transformer de tipo mezcla de expertos (MoE) de 770.000 millones de parámetros totales y 49.000 millones de parámetros activos por token. La conversión la firma Xylolabs, que adapta los pesos originales de Tencent al formato MLX para su ejecución con la librería mlx-lm (versión 0.32.2) sobre hardware Apple Silicon. El modelo resuelve el problema de desplegar un MoE de escala muy grande en entornos con memoria unificada de Apple, un escenario donde las alternativas basadas en CUDA (vLLM, TGI) no están disponibles.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas rutas prácticas para ejecutar un modelo de 770B en un Mac Studio M5 Ultra de 512 GB; por otro, cuantifica el coste de esa compresión. Frente a BF16, la versión 4-bit mantiene un top-1 de acuerdo del 88,5 % en WikiText-2 y del 90,1 % en datos de chat, con una KL media de 0,14 y 0,19 respectivamente. La versión 8-bit del mismo autor sube esos valores al 94,1 % y 93,6 %, a costa de 828,7 GB de pesos.

El modelo base es multimodal: la card indica que la torre de visión y el drafter DFly2 se distribuyen como ficheros separados, y que la decodificación especulativa se activa mediante un módulo Python aparte. La licencia es la Tencent Hy License 1.0, que no es una licencia de código abierto permisiva y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); el autor etiqueta el modelo como `hy_v4` |
| Parametros totales | 769.907.408.797 (770B) |
| Parametros activos | 49B (según la model card del autor de la conversión) |
| Longitud de contexto | 16K tokens (según la tabla de hardware de la card, para el fichero de 4 bits) |
| Tipos de cuantizacion | 4-bit (este repo); existe una variante 8-bit del mismo autor |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (`license: other`) |
| Formato de pesos | MLX safetensors (librería `mlx`, `mlx-lm` 0.32.2); torre de visión y drafter DFly2 en ficheros separados |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo base tencent/Hy4 es un transformer con arquitectura de mezcla de expertos de 770B parámetros totales y 49B activos, y que la conversión mantiene esa topología en formato MLX. El repositorio incluye un módulo `hy_v4.py` con código derivado de Transformers y de mlx-lm, lo que implica que la implementación de la arquitectura se distribuye con los pesos y requiere `--trust-remote-code`. La card menciona además una torre de visión y un drafter de decodificación especulativa denominado DFly2, ambos empaquetados como artefactos separados dentro del repositorio.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base pasó por RLHF, DPO u otra fase de alineamiento. Tampoco se documenta en la información proporcionada ninguna innovación de atención (attention linear, SSM híbrido, etc.) más allá de la propia arquitectura MoE y del mecanismo de decodificación especulativa DFly2. La cuantización aplicada por Xylolabs se evalúa contra BF16 con métricas de divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite acotar la pérdida de calidad introducida por el paso a 4 bits.

## Capacidades

- Generación de texto conversacional y de formato largo, con pipeline `text-generation` y modo chat disponible vía `mlx_lm.chat`.
- Razonamiento y generación de código: no hay benchmarks publicados en la información disponible que lo confirmen de forma específica, pero la categoría del modelo base (MoE de gran escala) y el pipeline declarado lo sitúan en ese ámbito.
- Procesamiento multimodal: la card indica que la torre de visión se distribuye como fichero separado, por lo que la capacidad de visión existe en el paquete aunque requiere carga adicional.
- Decodificación especulativa mediante el drafter DFly2, con API `stream_generate` y contadores `SpecStats` para medir la tasa de aceptación.
- Soporte multilingüe limitado a inglés y chino según los metadatos del repositorio.
- Servidor HTTP local mediante `mlx_lm.server`, útil para exponer el modelo a otras aplicaciones.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modos de razonamiento extendido con etiquetas think.

## Casos de uso

- Inferencia local en estación de trabajo Apple: un Mac Studio M5 Ultra con 512 GB de memoria unificada y el límite de memoria GPU de macOS elevado puede cargar el fichero de 456,6 GB y servir generación de texto con 16K de contexto, sin depender de GPUs NVIDIA ni de servicios en la nube.
- Prototipado de asistentes conversacionales en inglés o chino: el modo `mlx_lm.chat` permite iterar sobre prompts multi-turno con un modelo de 770B en hardware de sobremesa, algo inviable con alternativas CUDA de ese tamaño en una sola máquina.
- Evaluación de la pérdida por cuantización antes de un despliegue: las métricas KL y top-1 frente a BF16 permiten decidir entre la variante 4-bit (456,6 GB, top-1 del 88,5 % en WikiText-2) y la 8-bit (828,7 GB, top-1 del 94,1 %) según la tolerancia a degradación del caso de uso.
- Investigación sobre decodificación especulativa: el drafter DFly2 y la API `stream_generate` con `SpecStats` permiten medir tasas de aceptación y aceleración real en hardware Apple, un dato poco frecuente en la literatura para modelos de este tamaño.
- Servicio interno de generación de texto: `mlx_lm.server` expone el modelo como endpoint HTTP para integrarlo en herramientas internas de documentación, resumen o generación asistida, siempre que el uso encaje en la Tencent Hy License.
- Experimentación multimodal controlada: cargando la torre de visión como artefacto separado se puede evaluar el comportamiento del modelo sobre imágenes, manteniendo el resto del pipeline en MLX.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización publicadas por el autor, medidas contra BF16:

| Cuantización | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 456,63 GB | 0,142528 | 88,549 % | 0,193011 | 90,126 % | 0,066185 | 92,363 % |
| Xylolabs MLX 8-bit | 828,68 GB | 0,038634 | 94,118 % | 0,119845 | 93,565 % | 0,016506 | 96,088 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores miden únicamente la divergencia respecto a BF16, no el rendimiento absoluto del modelo.

## Requisitos de hardware

- VRAM o memoria unificada: el fichero de 4 bits ocupa 456,6 GB, por lo que se necesita un equipo con al menos esa cantidad de memoria disponible para pesos, más margen para KV cache y activaciones.
- Según la tabla del autor, solo el Mac Studio M5 Ultra con GPU de 80 núcleos y 512 GB de memoria unificada puede cargar el modelo, y requiere elevar el límite de memoria GPU de macOS. Los perfiles de 36, 48, 64, 96 y 128 GB no admiten ningún fichero de este repositorio.
- No cabe en GPUs de consumo (RTX 4090, 5090) ni en aceleradores de 80 GB o 141 GB individuales; el formato MLX está pensado para Apple Silicon.
- Despliegue mediante `mlx-lm` 0.32.2 con `--trust-remote-code`, en modo `generate`, `chat` o `server`. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa con DFly2 está pensada para reducir la latencia, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Hy4 MLX 4-bit | 770B totales, 49B activos | 16K | MLX safetensors, mlx-lm | Tencent Hy License 1.0 | Hugging Face, 752 descargas |
| Xylolabs Hy4 MLX 8-bit | 770B totales, 49B activos | no disponible | MLX safetensors, mlx-lm | Tencent Hy License 1.0 | Hugging Face |
| tencent/Hy4 (BF16) | 770B totales, 49B activos | no disponible | safetensors originales | Tencent Hy License 1.0 | Hugging Face |

La comparación con modelos de otras familias (por ejemplo, MoE abiertos de escala comparable) no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento absoluto que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Degradación por cuantización: el paso a 4 bits reduce el acuerdo top-1 al 88,5 % en WikiText-2 y al 90,1 % en chat respecto a BF16; para tareas sensibles a matices conviene evaluar la variante 8-bit.
- Idiomas: solo inglés y chino declarados; no hay soporte documentado de castellano, lo que limita su uso en producción en España sin evaluación previa.
- Contexto limitado a 16K tokens según la tabla del autor, muy por debajo de otros modelos contemporáneos.
- Licencia: la Tencent Hy License 1.0 no es una licencia de código abierto permisiva; es obligatorio revisar sus términos antes de cualquier uso comercial o redistribución.
- Requiere `--trust-remote-code`: la arquitectura se carga con código Python incluido en el repositorio (`hy_v4.py`), lo que implica ejecutar código de terceros.
- Hardware muy restringido: en la práctica solo es desplegable en un Mac Studio M5 Ultra de 512 GB, lo que limita la reproducibilidad y el escalado.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible evaluaciones de sesgo, toxicidad o tasas de alucinación del modelo base ni de la versión cuantizada.
- Madurez: el repositorio tiene 1 like y 752 descargas, con actualizaciones recientes (última el 2026-12-07), lo que sugiere poca validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Licencia: https://huggingface.co/Xylolabs/Hy4-MLX-4bit/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy4-MLX-4bit/blob/main/BENCHMARKS.md
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Organización del autor en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq

# WqYuu/Qwen3.5-4B-Math-Merged

## Resumen

Qwen3.5-4B-Math-Merged es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) especializado en resolución de problemas matemáticos, publicado por el usuario WqYuu en Hugging Face. No es un modelo entrenado desde cero, sino el resultado de una fusión de pesos (model merge) entre dos modelos: el base Qwen/Qwen3.5-4B y el modelo de dominio matemático XINLI1997/DN-MOPD-Qwen3.5-4B-teacher-math. El autor indica que emplea un método de fusión propio orientado al dominio matemático.

El modelo se distribuye en pesos BF16 con la arquitectura `Qwen3_5ForCausalLM`, en formato safetensors, y se carga con la librería `transformers` (el autor cita PyTorch 2.12.0 y Transformers 5.20.2). La licencia declarada es Apache 2.0, heredada de los modelos padre, lo que facilita su uso comercial y su integración en pipelines existentes de Qwen3.5.

Su relevancia radica en que ofrece una alternativa compacta (4B) y de licencia permisiva para tareas de razonamiento matemático, con soporte de modo thinking configurable mediante el parámetro `enable_thinking=False` en la plantilla de conversación. La información publicada es escasa: no se detallan datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (familia Qwen3.5, transformer causal de texto) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura `Qwen3_5ForCausalLM`, es decir, un transformer causal de texto de la familia Qwen3.5, cargado mediante `AutoTokenizer` y `Qwen3_5ForCausalLM` en `transformers`. Los pesos se ofrecen en BF16 y el repositorio ocupa 8,4 GB, coherente con un modelo denso de unos 4,2B parámetros en precisión bfloat16.

No es un modelo entrenado de forma independiente: es una fusión (merge) de dos checkpoints, `Qwen/Qwen3.5-4B` como base y `XINLI1997/DN-MOPD-Qwen3.5-4B-teacher-math` como modelo de dominio matemático. El autor describe el procedimiento como un método de fusión propio, pero no publica detalles sobre la técnica concreta (por ejemplo, si es linear interpolation, SLERP, TIES, DARE o una combinación), ni sobre datos de entrenamiento, número de tokens, composición del dataset o uso de RLHF/DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del soporte de modo thinking en la plantilla de conversación.

## Capacidades

- Generación de texto conversacional en un modelo de 4,2B parámetros.
- Razonamiento matemático como dominio principal declarado del modelo fusionado.
- Modo thinking configurable: la plantilla de conversación admite `enable_thinking=False` para desactivar el razonamiento extendido.
- Soporte de chat multi-turno mediante plantilla de conversación de la familia Qwen3.5.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` en las etiquetas del repositorio).
- Capacidades de tool calling, agentes, visión, audio o multilingüismo: no disponibles en la información publicada.

## Casos de uso

- Resolución de problemas matemáticos en entornos educativos: el modelo puede recibir enunciados de álgebra, cálculo o aritmética y generar la solución paso a paso, aprovechando el modo thinking para problemas que requieren razonamiento intermedio.
- Asistente de tutoría matemática: integrado en una aplicación de chat, gestiona conversaciones multi-turno donde el estudiante plantea dudas sucesivas y el modelo mantiene el contexto del problema.
- Generación y verificación de ejercicios: se puede usar para producir enunciados de práctica y comprobar soluciones en pipelines de creación de contenido educativo.
- Prototipado rápido en local: al ser un modelo de 4,2B en BF16, puede ejecutarse en una GPU de consumo con suficiente VRAM, lo que facilita experimentación sin infraestructura de servidor.
- Evaluación de técnicas de model merging: sirve como caso de estudio reproducible para investigadores que quieran analizar el efecto de fusionar un modelo base con un modelo de dominio.
- Integración en endpoints gestionados: la etiqueta `endpoints_compatible` permite desplegarlo en Hugging Face Endpoints para pruebas de API sin gestionar la infraestructura.
- Subtarea dentro de un pipeline de razonamiento mayor: el modo thinking desactivable permite usar el modelo en modo rápido para consultas simples y en modo extendido para problemas complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 10-12 GB de VRAM para contexto moderado.
- Cuantización: no se publican variantes cuantizadas oficiales; con cuantización a 8 bits o 4 bits (si se genera externamente) el modelo podría bajar a unos 4-5 GB o 2-3 GB respectivamente.
- GPU recomendadas: A100, H100 o L40S para servicio en producción; RTX 4090 (24 GB) para uso local con margen amplio; RTX 3090 (24 GB) igualmente viable.
- GPU de consumo: cabe en tarjetas de 12 GB o más en BF16 con contexto limitado; en tarjetas de 8 GB requeriría cuantización.
- Opciones de despliegue: `transformers` con `device_map="auto"` es el método documentado por el autor; no se mencionan recetas para vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo Qwen3.5 en safetensors podría adaptarse a vLLM si la versión instalada soporta la arquitectura `Qwen3_5ForCausalLM`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WqYuu/Qwen3.5-4B-Math-Merged | 4,2B | no disponible | Apache 2.0 | Merge de Qwen3.5-4B con un modelo matemático; sin benchmarks publicados |
| Qwen/Qwen3.5-4B | 4B (aprox.) | no disponible | Apache 2.0 (según modelo padre) | Modelo base generalista del que deriva la fusión |
| XINLI1997/DN-MOPD-Qwen3.5-4B-teacher-math | 4B (aprox.) | no disponible | no disponible | Modelo de dominio matemático usado como segunda fuente del merge |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay métricas publicadas (MMLU, GSM8K, MATH, HumanEval, etc.) que respalden la calidad del modelo fusionado frente a sus padres.
- Metodología de fusión opaca: el autor no documenta el método de merge ni los hiperparámetros, lo que dificulta reproducir el resultado o evaluar riesgos de degradación.
- Riesgo de alucinación: como cualquier modelo de 4B, puede producir razonamientos matemáticos plausibles pero incorrectos; se recomienda verificación externa en producción.
- Idiomas no especificados: no se declara qué idiomas soporta; el dominio matemático puede estar sesgado hacia el chino o el inglés según los datos de los modelos padre.
- Contexto desconocido: no se indica la longitud de contexto máxima, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor remite a los LICENSE y NOTICE del repositorio y a las páginas de los modelos padre, que deben revisarse para confirmar obligaciones de atribución.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso comunitario ni validación independiente.
- Sin variantes cuantizadas oficiales: el despliegue en hardware limitado requiere cuantizar por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WqYuu/Qwen3.5-4B-Math-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de dominio matemático: https://huggingface.co/XINLI1997/DN-MOPD-Qwen3.5-4B-teacher-math

# wangchong123321/HARP-Math-Llama-3.1-8B-SFT

## Resumen
HARP-Math-Llama-3.1-8B-SFT es un ajuste fino por supervisión (SFT) del modelo base Llama-3.1-8B de Meta, desarrollado por el usuario wangchong123321 dentro del proyecto HARP-Math. Resuelve una tarea muy concreta: la generación de problemas de matemáticas de instituto en China a partir de cuatro restricciones (punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH), así como su resolución, con una salida estructurada en enunciado, análisis y respuesta.

El modelo no es un solucionador matemático general: está entrenado sobre 25.021 ejemplos mixtos (12.510 de generación de problemas y 12.511 de resolución) y su ajuste se hizo con LoRA r16 sobre las proyecciones de atención, fusionado después a pesos bf16 completos. Su relevancia es acotada pero clara para pipelines de generación de datos matemáticos sintéticos y evaluación de modelos en chino.

Los pesos ocupan 16,1 GB en el repositorio de Hugging Face, el modelo tiene 8.030.261.248 parámetros y se distribuye bajo la licencia Llama 3.1 Community License, con la marca "Built with Llama".

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino por LoRA r16 fusionado a bf16 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (cutoff de entrenamiento); 128k en el modelo base |
| Tipos de cuantizacion | Entrenado con 4-bit NF4; pesos publicados en bf16 completos |
| Idiomas soportados | Chino (zh) según el autor |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (transformers, bf16) |

## Arquitectura y entrenamiento
El modelo parte de meta-llama/Llama-3.1-8B, un transformer decoder-only denso de 8.030 millones de parámetros. El ajuste se realizó con LoRA de rango 16 y alpha 32 sobre q_proj, k_proj, v_proj y o_proj, con entrenamiento en 4 bits NF4, learning rate 1e-5, scheduler cosine, warmup del 5 % y una única época. El batch efectivo fue de 16 (batch por dispositivo 1 con acumulación de gradientes) y la longitud máxima de corte, 4096 tokens. Los adaptadores se fusionaron en un checkpoint bf16 completo que se puede cargar directamente con transformers.

Los datos de entrenamiento son 25.021 ejemplos del conjunto mixto HARP-Math en formato ShareGPT (`messages`), con 12.510 ejemplos de generación de problemas y 12.511 de resolución, más un conjunto de validación de 2.110 ejemplos. La selección de preferencias documentada para el proyecto asociado se apoya en evaluaciones de siete dimensiones generadas con un modelo denominado GPT-6.1 Sol, lo que introduce ruido de juicio según el propio autor. No se detalla el uso de RLHF o DPO en este checkpoint, ni la composición exacta de los datos de origen.

## Capacidades
- Generación de problemas de matemáticas de bachillerato chino condicionada por cuatro ejes: punto de conocimiento, nivel de dificultad, competencia matemática y categoría de tarea MATH.
- Resolución de problemas matemáticos siguiendo el formato de tres bloques (enunciado, análisis, respuesta) y terminando con el marcador `【命题结束】`.
- Generación de conversaciones multi-turno en formato Llama 3 (plantilla de chat de Llama 3).
- Salida controlada estructuralmente, apta para parsing programático.
- Capacidad multilingüe limitada: el autor declara únicamente chino como idioma.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Generación de bancos de problemas para formación: se invoca el modelo con la cuádruple restricción (conocimiento, dificultad, competencia y categoría MATH) para producir lotes de ejercicios etiquetados y listos para currículo.
- Evaluación comparativa de modelos matemáticos: sirve como generador sintético de preguntas calibradas por dificultad para construir benchmarks internos.
- Aumento de datos para fine-tuning: las respuestas y análisis generados alimentan corpus adicionales de instrucciones matemáticas en chino.
- Sistemas de tutoría con currículo cerrado: el formato estructurado permite mostrar paso a paso el análisis al estudiante.
- Automatización de exámenes: producción reproducible de enunciados con respuesta y desarrollo para pruebas escritas.
- Curación de datasets de preferencias: al combinarse con el conjunto HARP-Math-DPO-1500, se pueden generar múltiples candidatos por problema para selección posterior.
- Validación de pipelines de extracción: el marcador de cierre `【命题结束】` facilita la segmentación de salidas en herramientas downstream.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia en bf16: aproximadamente 16 GB de VRAM solo para los pesos, más overhead de KV cache; óptimo en A100 40 GB, H100 o A6000 48 GB.
- Cuantización a 8 bits: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) con contexto corto (hasta 4096 tokens).
- Cuantización 4 bits (GGUF Q4_K_M o equivalente): cabe en tarjetas de 12 a 16 GB (RTX 3060 12 GB, RTX 4070).
- Despliegue: transformers nativo (según la model card), vLLM, TGI y llama.cpp/Ollama con conversión previa a GGUF.
- Con contexto de entrenamiento de 4096 tokens, el KV cache es reducido; no se ofrecen cifras de latencia o throughput.
- El formato de chat debe ser el de Llama 3; configuraciones recomendadas en la model card: temperature 0.8 y max_new_tokens 4096.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Llama-3.1-8B-SFT | 8,03 B | 4.096 (entrenamiento), 128k base | Generación y resolución de problemas matemáticos en chino | Llama 3.1 Community License | Hugging Face (132 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B | 8,03 B | 128k | Propósito general | Llama 3.1 Community License | Hugging Face (oficial) |
| Qwen2.5-Math-7B | 7 B | 4.096 | Matemáticas generales multilingües | Apache 2.0 | Hugging Face |
| DeepSeek-Math-7B | 7 B | 4.096 | Matemáticas generales | DeepSeek Model License | Hugging Face |

No hay datos de rendimiento comparativo en la información disponible. Las alternativas se listan por categoría y tamaño, no por resultados medidos.

## Limitaciones y advertencias
- Sesgo hacia el currículo de bachillerato chino; no es un modelo de matemáticas general y no debe usarse como solucionador fuera de dominio.
- El autor advierte de ruido en los juicios de preferencia provenientes del modelo evaluador de siete dimensiones.
- El registro declara solo chino como idioma soportado; el rendimiento en castellano o inglés no está verificado.
- La ventana de contexto efectiva de entrenamiento es 4.096 tokens, aunque el modelo base soporte 128.000; usar longitudes mayores puede degradar la calidad.
- Riesgo de alucinación en respuestas matemáticas cuando el problema queda fuera de la distribución de entrenamiento.
- La licencia Llama 3.1 Community License impone obligaciones de atribución ("Built with Llama"), uso del nombre "Llama" en derivados y restricciones para empresas con más de 700 millones de usuarios mensuales.
- El modelo tiene 0 likes y 132 descargas en el momento de la consulta; no hay evidencia pública de validación independiente.
- Requiere seguir la plantilla de chat de Llama 3; el uso sin ella empeora la fidelidad del formato de salida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Llama-3.1-8B-SFT
- Dataset asociado HARP-Math-DPO-1500: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1 Community: https://www.llama.com/llama3_1/license/

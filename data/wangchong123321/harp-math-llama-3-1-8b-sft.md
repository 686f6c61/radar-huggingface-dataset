# wangchong123321/HARP-Math-Llama-3.1-8B-SFT

## Resumen

HARP-Math-Llama-3.1-8B-SFT es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.1-8B, desarrollado en el marco del proyecto HARP-Math por el usuario wangchong123321. El modelo está especializado en la generación de problemas de matemáticas de bachillerato chino bajo cuatro restricciones simultáneas: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH. No es un modelo de resolución general de matemáticas, sino una herramienta de autoría de enunciados con formato estructurado.

El entrenamiento se realizó sobre 25.021 ejemplos mixtos (12.510 de generación de problemas y 12.511 de resolución), con un conjunto de validación de 2.110 ejemplos, usando LoRA r16/alpha 32 sobre las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) en cuantización 4-bit NF4, y posteriormente fusionado en pesos bf16 completos. La longitud de contexto de entrenamiento es de 4.096 tokens y el modelo solo declara soporte para chino.

Su relevancia es acotada pero específica: ofrece un punto de partida reproducible para pipelines de generación automática de bancos de problemas matemáticos con control fino de atributos pedagógicos, sobre una base Llama 3.1 de 8.030 millones de parámetros con licencia comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino SFT con LoRA fusionado |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (cutoff de entrenamiento); contexto nativo de la base: 131.072 tokens |
| Tipos de cuantizacion | Pesos publicados en bf16; entrenamiento con 4-bit NF4; cuantizaciones GGUF/AWQ/GPTQ no publicadas oficialmente |
| Idiomas soportados | chino (zh) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La base es un transformer decoder-only denso de la familia Llama 3.1 con 8.030 millones de parámetros, atención por grupos (GQA) y contexto nativo de 131.072 tokens, aunque el ajuste se realizó con un cutoff de 4.096 tokens. El SFT aplica LoRA con rango 16 y alpha 32 sobre las cuatro proyecciones de atención, entrenado en 4-bit NF4 con learning rate 1e-5, scheduler cosine, warmup del 5 % y una sola época, con batch por dispositivo de 1 y acumulación de gradiente de 16. Los adaptadores se fusionaron en pesos bf16 completos, por lo que el repositorio se carga directamente con transformers sin necesidad de PEFT.

Los datos de entrenamiento son 25.021 ejemplos en formato ShareGPT `messages`, divididos casi a partes iguales entre generación de problemas (12.510) y resolución (12.511). La selección de preferencias del pipeline asociado se apoyó en un juez de siete dimensiones basado en qwen-plus, cuyo ruido de evaluación el propio autor reconoce. No se documenta un número total de tokens de entrenamiento ni una fase de RLHF o DPO aplicada a estos pesos; el repositorio de preferencias (1.500 pares) existe como material separado.

## Capacidades

- Generación de problemas de matemáticas de bachillerato chino condicionada por cuatro atributos: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Salida estructurada en tres bloques (enunciado, análisis y respuesta) terminada en el marcador `【命题结束】`.
- Resolución de problemas matemáticos, gracias a la mitad del dataset de SFT dedicada a esta tarea.
- Conversación multi-turno mediante la plantilla de chat de Llama 3.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del propio análisis incluido en la respuesta.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al chino según la model card.

## Casos de uso

- Generación de bancos de ejercicios para plataformas educativas: el modelo produce enunciados completos con análisis y respuesta a partir de una especificación de conocimiento, dificultad, competencia y categoría, lo que permite poblar catálogos de práctica de forma automatizada y consistente en formato.
- Control de cobertura curricular: al aceptar el punto de conocimiento como condición de entrada, se puede recorrer el temario de bachillerato chino y generar problemas para cada epígrafe, detectando huecos de cobertura en un banco existente.
- Calibración de dificultad: la condición explícita de dificultad permite generar variantes de un mismo concepto en distintos niveles, útil para sistemas de práctica adaptativa que escalan según el rendimiento del alumno.
- Producción de material de evaluación con solución: la salida incluye análisis y respuesta final, de modo que el problema generado llega con su solución y puede revisarse antes de publicarse.
- Aumento de datos para entrenar correctores o tutores matemáticos: los pares enunciado-solución generados sirven como corpus sintético para otros modelos del pipeline, siempre con revisión humana dado el ruido del juez de preferencias.
- Prototipado de asistentes de autoría docente: un profesor introduce las cuatro restricciones y recibe borradores editables, reduciendo el tiempo de redacción de problemas frente a la creación manual.
- Investigación en generación condicionada: el modelo y su dataset de preferencias asociado permiten estudiar hasta qué punto el condicionamiento multi-atributo se respeta y cómo de fiable es un juez LLM para filtrar candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda entre 18 y 24 GB para inferencia con contexto moderado.
- En cuantización de 8 bits: en torno a 8-9 GB de pesos; en 4 bits: en torno a 4-5 GB, aunque no se publican artefactos cuantizados oficiales y habría que generarlos.
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente; una RTX 4090 (24 GB) es suficiente para bf16 en un solo flujo; una RTX 3090 (24 GB) también sirve en bf16 con contexto contenido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (vía documentada por el autor), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles; dependen del backend y del hardware, y no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Llama-3.1-8B-SFT | 8,03 B | 4.096 (entrenamiento) | Generación de problemas de matemáticas en chino | Llama 3.1 Community | Hugging Face, ModelScope |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 131.072 | Propósito general, alineado para instrucciones | Llama 3.1 Community | Hugging Face, amplia adopción |
| Qwen2.5-Math-7B-Instruct | 7,6 B | 4.096 | Razonamiento y resolución matemática, multilingüe | Apache 2.0 (según variante) | Hugging Face |
| DeepSeek-Math-7B-Instruct | 6,9 B | 4.096 | Razonamiento matemático | DeepSeek License | Hugging Face |

La comparación directa con los modelos matemáticos de Qwen y DeepSeek no es equivalente en tarea: aquellos están orientados a resolver problemas, mientras que HARP-Math se orienta a generarlos bajo restricciones pedagógicas. Frente a Llama-3.1-8B-Instruct, la diferencia principal es el condicionamiento multi-atributo y el formato de salida fijo, a costa de un contexto de entrenamiento mucho menor y de capacidades generales degradadas por el ajuste estrecho.

## Limitaciones y advertencias

- Modelo especializado y no generalista: el propio autor advierte que no es un modelo de resolución matemática general, sino de generación de problemas bajo condiciones.
- Solo declara chino; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será deficiente.
- Contexto de entrenamiento de 4.096 tokens, muy por debajo del contexto nativo de la base; entradas largas pueden degradar la calidad.
- El filtrado de preferencias depende de un juez qwen-plus de siete dimensiones con ruido de evaluación reconocido por el autor, lo que puede propagar sesgos de selección a los datos.
- Riesgo de alucinación en el análisis y la respuesta de los problemas generados: el formato estructurado no garantiza corrección matemática, por lo que se requiere verificación automática o revisión humana.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones, obligación de conservar la atribución "Built with Llama" y restricciones de la licencia (por ejemplo, cláusula de usuarios con más de 700 millones de usuarios mensuales).
- Repositorio con pocas descargas (115) y ningún like en el momento de la consulta, sin benchmarks publicados; madurez y soporte comunitario limitados.
- El ruido del juez y la ausencia de una fase DPO aplicada a estos pesos implican que la alineación con las preferencias pedagógicas es solo aproximada.
- No se publican cuantizaciones oficiales; cualquier despliegue en 4 u 8 bits requiere conversión propia y validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Llama-3.1-8B-SFT
- Dataset de preferencias HARP-Math-DPO-1500: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio ModelScope: `tjnu_edu_community/harp-math-llama-sft-8B` (referenciado en la model card; URL no disponible)
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/

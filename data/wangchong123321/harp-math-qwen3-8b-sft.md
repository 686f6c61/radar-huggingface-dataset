# wangchong123321/HARP-Math-Qwen3-8B-SFT

## Resumen

HARP-Math-Qwen3-8B-SFT es un ajuste fino supervisado (SFT) del modelo base Qwen3-8B-Base, desarrollado por el usuario wangchong123321 en el marco del proyecto HARP-Math. Su propósito no es el de un solucionador matemático general, sino el de un generador de problemas de matemáticas de bachillerato chino bajo restricciones explícitas: el modelo recibe cuatro condiciones (punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH) y produce un enunciado, su desarrollo y su respuesta final.

El modelo parte de una arquitectura transformer decoder-only de Qwen3 con 8.190.735.360 parámetros totales (aproximadamente 8,2 mil millones) y pesos en bf16 fusionados tras un entrenamiento LoRA. El contexto de entrenamiento se fijó en 4096 tokens y el único idioma declarado es el chino (zh), lo que delimita su ámbito de aplicación de forma estricta.

Es relevante ahora porque forma parte de una cadena de entrenamiento por etapas (base, SFT y posterior DPO) orientada a la generación condicionada de problemas matemáticos, un caso de uso poco frecuente frente a los modelos centrados en resolución. Su licencia Apache 2.0 y su compatibilidad con transformers y text-generation-inference facilitan su evaluación, aunque su reducido número de descargas (47) y la ausencia de likes indican que se trata de un artefacto de investigación reciente y de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parámetros totales | 8.190.735.360 (8,2 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (cutoff de entrenamiento); longitud nativa del contexto no disponible |
| Tipos de cuantización | Entrenamiento en 4-bit NF4; pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones de inferencia |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B-Base. El ajuste se realizó mediante LoRA con rango 16 y alpha 32 sobre las proyecciones q_proj, k_proj, v_proj y o_proj, con cuantización 4-bit NF4 durante el entrenamiento y fusión posterior de los adaptadores en pesos bf16 completos. La configuración de entrenamiento fue: learning rate 1e-5 con scheduler cosine, warmup del 5 %, una sola época, batch por dispositivo de 1 con acumulación de gradiente de 16 y cutoff de 4096 tokens en bf16.

El conjunto de datos de SFT consta de 25.021 ejemplos de la mezcla HARP-Math, repartidos en 12.510 de generación de problemas y 12.511 de resolución, con un conjunto de validación de 2.110 ejemplos en formato ShareGPT `messages`. La innovación principal no reside en la arquitectura, sino en el enfoque de datos: la generación se condiciona a cuatro atributos (punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH) y la selección de preferencias se apoya en una evaluación de siete dimensiones realizada con qwen-plus, cuyo ruido de juicio el propio autor reconoce. Existe una etapa DPO posterior publicada como HARP-Math-Qwen3-8B-DPO.

## Capacidades

- Generación condicionada de problemas de matemáticas de bachillerato chino a partir de cuatro restricciones: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Producción de soluciones estructuradas con el formato 题干 / 解析 / 答案 (enunciado, desarrollo, respuesta), cerradas con el marcador 【命题结束】.
- Resolución de problemas matemáticos dentro del dominio de entrenamiento (12.511 ejemplos de resolución en el SFT).
- Conversación multi-turno en formato de plantilla Qwen, con historial en estructura ShareGPT `messages`.
- Generación de texto en chino; no se declaran capacidades multilingües.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso fuera del formato de solución matemática.
- No se documenta modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Generación de bancos de ejercicios para preparación de exámenes de acceso a la universidad en China: el modelo produce problemas nuevos ajustados a un punto de conocimiento y una dificultad concretos, lo que permite poblar un repositorio con variantes controladas en lugar de reutilizar ejercicios existentes.
- Creación de material docente diferenciado: un profesor puede solicitar problemas de un mismo concepto con niveles de dificultad distintos para atender a alumnos con ritmos diferentes, usando la restricción de dificultad como parámetro de entrada.
- Evaluación automática de competencias matemáticas: al condicionar por competencia y categoría MATH, se pueden construir baterías de evaluación alineadas con un marco curricular concreto.
- Aumento de datos para entrenar otros modelos: los problemas generados con solución y respuesta final sirven como corpus sintético para ajustar modelos de resolución, siempre que se filtren por calidad.
- Investigación sobre generación condicionada: el modelo y su dataset asociado permiten estudiar cómo responde un LLM a restricciones múltiples y cómo se relaciona con la selección de preferencias posterior (etapa DPO).
- Prototipado de asistentes educativos en chino: integrado en un pipeline con la plantilla Qwen y temperature 0.8, puede alimentar una interfaz que devuelva enunciado, desarrollo y respuesta de forma estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16-17 GB solo para pesos, más overhead de activaciones y caché KV; con 4096 tokens de contexto conviene reservar 20-24 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB de pesos, con margen para contexto.
- VRAM estimada en cuantización de 4 bits: aproximadamente 5-6 GB de pesos, aunque el repositorio no publica versiones GGUF ni AWQ/GPTQ listas para usar.
- GPU recomendadas: A100 40 GB u H100 para bf16 sin compromisos; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090 (24 GB) en las mismas condiciones.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en bf16; en tarjetas de 8-12 GB requeriría cuantización, que el autor no proporciona y habría que generar.
- Opciones de despliegue: transformers (vía documentada por el autor), text-generation-inference (etiqueta text-generation-inference presente) y endpoints compatibles; llama.cpp u Ollama requerirían convertir los pesos a GGUF por cuenta propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-SFT | 8,2 B | 4096 (entrenamiento) | Generación condicionada de problemas de matemáticas en chino | Apache 2.0 | Hugging Face y ModelScope |
| Qwen/Qwen3-8B-Base | 8,2 B | no disponible en la información | Modelo base generalista | Apache 2.0 | Hugging Face |
| HARP-Math-Qwen3-8B-DPO | 8,2 B | no disponible en la información | Igual que el SFT, con preferencias alineadas por DPO | Apache 2.0 | Hugging Face |

La comparación con otros modelos de generación de problemas matemáticos de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: está diseñado para generar problemas de matemáticas de bachillerato chino bajo cuatro restricciones, no como solucionador matemático general ni como asistente conversacional generalista.
- Idioma único: solo se declara chino; su rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- Ruido en la selección de preferencias: el autor reconoce que el filtrado se apoya en una evaluación de siete dimensiones con qwen-plus y que existe ruido de juicio, lo que puede propagar sesgos de calidad en los datos.
- Riesgo de alucinación matemática: al ser un modelo de 8 B ajustado con 25.021 ejemplos, los desarrollos y respuestas pueden contener errores aritméticos o de razonamiento; requiere verificación automática o humana antes de su uso en producción educativa.
- Contexto limitado a 4096 tokens en entrenamiento, lo que restringe conversaciones largas y problemas extensos.
- Formato de salida rígido: el marcador 【命题结束】 y la estructura enunciado/desarrollo/respuesta obligan a adaptar cualquier pipeline que consuma la salida.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B-Base y de los datos de entrenamiento derivados.
- Madurez baja: 47 descargas y ningún like en el momento de la consulta; no hay evidencia de validación externa ni de benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-SFT
- Dataset asociado (1.500 pares de preferencia y puntuaciones de cinco candidatos en siete dimensiones): https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio ModelScope del SFT: `tjnu_edu_community/harp-math-sft-8B`
- Versión DPO: `HARP-Math-Qwen3-8B-DPO` (referenciada en la model card; enlace directo no disponible)

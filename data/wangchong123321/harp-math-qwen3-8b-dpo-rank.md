# wangchong123321/HARP-Math-Qwen3-8B-DPO-Rank

## Resumen

HARP-Math-Qwen3-8B-DPO-Rank es un ajuste fino del modelo base Qwen3-8B-Base, desarrollado en el marco del proyecto HARP-Math por el autor wangchong123321. Su propósito no es resolver problemas matemáticos de forma general, sino generar enunciados de problemas de matemáticas de bachillerato chino a partir de cuatro restricciones: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH. Es, por tanto, un modelo especializado en generación de preguntas condicionada, no un solucionador.

El entrenamiento sigue una cadena de tres etapas: partida desde Qwen3-8B-Base, un ajuste supervisado (SFT) sobre 25.021 ejemplos y una fase final de DPO con 1.501 pares de preferencia construidos mediante ranking en siete dimensiones. Esta variante concreta ("Rank") es una línea base de ablación que sustituye el emparejamiento estándar de DPO por un esquema de ranking sobre cinco candidatos generados bajo las mismas condiciones.

El modelo tiene 8.190.735.360 parámetros y se distribuye en safetensors en precisión bf16 (16,4 GB de repositorio), con licencia Apache 2.0. Su relevancia actual es acotada: sirve como referencia reproducible para investigar cómo afecta el método de construcción de pares de preferencia al comportamiento de un modelo generador de problemas matemáticos en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), pesos fusionados en bf16 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B-Base) |
| Tipos de cuantizacion | El repositorio publica bf16; el entrenamiento DPO uso LoRA r16 con cuantizacion 4bit NF4. No se publican GGUF ni otras variantes |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B-Base |
| Etapas de entrenamiento | SFT (25.021 ejemplos) + DPO con ranking (1.501 pares) |
| Parametros DPO | LoRA r16, 4bit NF4, beta=0.1, 1 epoch |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-8B-Base, un transformer decoder-only denso de unos 8,19 mil millones de parámetros. Sobre esa base se aplica primero un SFT con 25.021 ejemplos orientados a la generación de problemas matemáticos condicionados. Después se ejecuta una fase DPO con LoRA de rango 16 sobre pesos cuantizados en 4 bits NF4, con beta de 0,1 y una sola época; los adaptadores resultantes se han fusionado en un checkpoint bf16 completo, de modo que el repositorio se carga directamente con transformers sin necesidad de aplicar LoRA por separado.

La innovación metodológica está en la construcción de los pares de preferencia. Para cada condición se generan cinco candidatos y un modelo qwen-plus los puntúa en siete dimensiones (C, K, D, R, M, S, U) con valores 0, 1 o 2. El candidato mejor clasificado se usa como elegido y el peor como rechazado, en lugar del emparejamiento convencional. Esta variante "Rank" existe como línea base de ablación frente al método principal del proyecto HARP-Math, y su propósito es aislar el efecto del esquema de ranking en la calidad del ajuste por preferencias. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset SFT ni el uso de RLHF adicional.

## Capacidades

- Generación de enunciados de problemas de matemáticas de bachillerato chino bajo cuatro restricciones simultáneas: punto de conocimiento, nivel de dificultad, competencia matemática y categoría de tarea MATH.
- Producción de problemas con estructura fija de tres partes (enunciado, resolución y respuesta), cerrados con el marcador de fin de proposición indicado en la model card.
- Generación conversacional con la plantilla de chat de Qwen.
- Ajuste fino por preferencias orientado a mejorar la adecuación del problema generado a las condiciones solicitadas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni razonamiento multi-turno estructurado.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito con etiquetas think.
- Capacidad multilingüe limitada al chino según la model card.

## Casos de uso

- Generación de bancos de ejercicios para plataformas educativas: el modelo permite solicitar problemas filtrando por punto de conocimiento y dificultad, lo que facilita construir conjuntos de práctica etiquetados de forma automática para matemáticas de bachillerato chino.
- Creación de evaluaciones personalizadas: un profesor puede especificar la competencia matemática y la categoría de tarea MATH deseadas y obtener problemas con resolución y respuesta incluidos, listos para revisión docente.
- Investigación sobre DPO y esquemas de preferencia: la variante Rank sirve como referencia reproducible para comparar emparejamiento por ranking frente a emparejamiento estándar en tareas de generación condicionada.
- Aumento de datos sintéticos para entrenar correctores o clasificadores: los problemas generados con metadatos de dificultad y competencia pueden alimentar pipelines de datos supervisados en dominios educativos.
- Prototipado de asistentes de estudio en chino: integrado en una interfaz conversacional con plantilla Qwen, puede proponer ejercicios al alumno según sus puntos débiles declarados.
- Ablación metodológica en publicaciones: al ser una línea base explícita del proyecto HARP-Math, encaja en experimentos que midan el impacto del diseño de pares de preferencia en la calidad final del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16-17 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contextos moderados.
- Cuantización a 8 bits: aproximadamente 9-10 GB de pesos, viable en GPU de 16 GB con contexto reducido.
- Cuantización a 4 bits (no publicada en el repo, pero derivable con herramientas externas): en torno a 5-6 GB de pesos, apta para GPU de consumo de 8-12 GB.
- GPU recomendadas: A100 40/80 GB o H100 para producción con contexto largo y concurrencia; RTX 4090 (24 GB) para bf16 en un solo usuario; RTX 3090 o 4080 para cuantización 8 bits.
- Cabe en GPU de consumo con cuantización; en bf16 requiere tarjetas de 24 GB o más.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (el repo está marcado como compatible con endpoints), vLLM y llama.cpp/Ollama previa conversión a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-DPO-Rank | 8,19 B | no disponible | Generación de problemas matemáticos en chino con DPO por ranking | Apache 2.0 | Hugging Face y ModelScope |
| Qwen/Qwen3-8B-Base | 8,19 B | no disponible | Modelo base generalista multilingüe | Apache 2.0 | Hugging Face |
| HARP-Math baseline (ModelScope, tjnu_edu_community/harp-math-baseline-rank-8B) | 8,19 B | no disponible | Misma cadena de entrenamiento, publicada en ModelScope | Apache 2.0 | ModelScope |

La comparación con modelos especializados en matemáticas de otros tamaños no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está diseñado para generar problemas, no para resolverlos; usarlo como solucionador matemático produciría resultados fuera de su dominio de entrenamiento.
- El ámbito es exclusivamente matemáticas de bachillerato chino y el idioma de trabajo es el chino; el rendimiento en otros idiomas o niveles educativos no está documentado.
- La calidad de la preferencia depende de las puntuaciones del modelo qwen-plus en siete dimensiones, con ruido de juicio reconocido por el autor; los pares de preferencia pueden contener etiquetas imperfectas.
- Riesgo de alucinación en las resoluciones y respuestas generadas: al no haber verificación formal, los pasos intermedios pueden contener errores aunque el enunciado sea correcto.
- No se documentan sesgos específicos más allá de los heredados del modelo base y del corpus de entrenamiento en chino.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad de los problemas generados en contextos de evaluación real.
- Es una línea base de ablación, no el modelo principal del proyecto; no debe interpretarse como el mejor resultado de HARP-Math.
- No se publican versiones cuantizadas GGUF ni datos de throughput, lo que complica la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-DPO-Rank
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de preferencias y puntuaciones en ModelScope: https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio ModelScope equivalente: https://www.modelscope.cn/models/tjnu_edu_community/harp-math-baseline-rank-8B

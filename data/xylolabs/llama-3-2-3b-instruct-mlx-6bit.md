# Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit

## Resumen

Llama-3.2-3B-Instruct-MLX-6bit es una versión cuantizada a 6 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecución eficiente en hardware Apple Silicon. El modelo base, desarrollado por Meta y liberado en septiembre de 2024, es un transformer autorregresivo de 3.212.749.824 parámetros (3,21B) optimizado para diálogo multilingüe, recuperación agéntica y resumen. Esta variante concreta reduce el peso de los pesos a 2,77 GB, lo que permite ejecutarlo en equipos con memoria unificada modesta.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desplegar un modelo de 3B en Macs sin renunciar apenas a calidad: según las métricas del autor, la cuantización a 6 bits mantiene un acuerdo top-1 del 97,65 % en WikiText-2 y del 97,80 % en datos de chat respecto a la referencia BF16 en GPU completa, con una divergencia KL media de 0,001929. Frente a las variantes de 4 y 3 bits del mismo autor, el salto de calidad es notable, y frente a la de 8 bits el ahorro de espacio (2,77 GB frente a 3,41 GB) es significativo.

El modelo conserva las capacidades del Llama 3.2 original: contexto de 128k tokens en la versión completa (8k en la cuantizada según la model card), soporte oficial de ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), GQA y embeddings compartidos. Está pensado para asistentes conversacionales, reescritura de consultas y aplicaciones móviles o de escritorio con IA local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) y embeddings compartidos |
| Parametros totales | 3.212.749.824 (3,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k tokens en el modelo base; 8k en la versión cuantizada según la model card |
| Tipos de cuantizacion | 6 bits (esta release); el autor publica también 3, 4 y 8 bits |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español y tailandés (oficiales) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Llama 3.2: transformer autorregresivo con atención de consultas agrupadas (GQA) para mejorar la escalabilidad en inferencia y embeddings compartidos entre la capa de entrada y la de salida. El entrenamiento de Meta combinó hasta 9 billones de tokens de una mezcla nueva de datos públicos en línea, con un corte de conocimiento en diciembre de 2023. Las versiones instruct se alinearon mediante supervised fine-tuning (SFT) y RLHF para ajustarse a preferencias humanas de utilidad y seguridad.

Esta release de Xylolabs no reentrena el modelo: aplica cuantización de pesos a 6 bits y los convierte al formato MLX, la librería de Apple para cómputo en silicio propio. El autor reporta métricas de fidelidad frente a la referencia BF16 en GPU completa (control self-KL de 0,000000), con divergencia KL de 0,001929 en WikiText-2, 0,002904 en datos de chat y 0,002717 en un conjunto held-out, además de un "answer check" de 7/7. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y diálogo multilingüe en ocho idiomas oficiales, incluido el español.
- Razonamiento y respuesta a instrucciones gracias al ajuste SFT + RLHF del modelo base.
- Generación de código y texto técnico (la model card indica salida de texto y código).
- Recuperación agéntica y resumen de documentos, casos de uso declarados por Meta para la familia.
- Reescritura de consultas y prompts, orientada a asistentes de escritura.
- Soporte de conversaciones multi-turno con contexto largo (hasta 8k tokens en la versión cuantizada).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.
- No dispone de capacidades de visión ni audio (modelo solo texto).

## Casos de uso

- Asistente conversacional local en macOS: el formato MLX permite cargar el modelo en una Mac con memoria unificada y mantener conversaciones multi-turno sin conexión, aprovechando el contexto de 8k tokens de la versión cuantizada.
- Reescritura y expansión de consultas en buscadores internos: el modelo base está optimizado para query rewriting, y la variante de 6 bits conserva el 97,80 % de acuerdo top-1 en datos de chat, suficiente para producción de bajo riesgo.
- Resumen de documentos y actas: con 8k tokens de contexto puede procesar informes, correos largos o transcripciones y generar resúmenes en español, uno de los idiomas oficiales.
- Generación de borradores de código y explicaciones técnicas: útil en editores locales o plugins de escritorio que necesiten autocompletado y explicación de fragmentos sin enviar datos a la nube.
- Atención al cliente de primera línea en aplicaciones móviles: al ser un modelo de 3B cuantizado a 2,77 GB, puede integrarse en apps de iOS/iPadOS con MLX y gestionar respuestas frecuentes con latencia baja.
- Prototipado de pipelines agénticos de recuperación: la familia Llama 3.2 está orientada a tareas de knowledge retrieval y summarization, y esta variante sirve para validar flujos RAG en local antes de escalar a modelos mayores.
- Traducción y localización ligera entre los ocho idiomas soportados, especialmente en combinaciones con español, francés, italiano o portugués.

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización publicadas por el autor frente a la referencia BF16 en GPU completa:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta) | 2,77 GB | 0,001929 | 97,65 % | 0,002904 | 97,80 % | 0,002717 | 96,71 % | 7/7 |
| MLX 8-bit | 3,41 GB | 0,001313 | 98,14 % | 0,001379 | 98,69 % | 0,001863 | 97,75 % | no disponible |
| MLX 4-bit | 1,85 GB | 0,037574 | 90,15 % | 0,041731 | 91,31 % | 0,050510 | 87,10 % | no disponible |
| MLX 3-bit | 1,680 GB | 0,097052 | 85,86 % | 0,104113 | 86,78 % | 0,112110 | 81,71 % | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta release cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 2,77 GB solo para los pesos; con overhead de runtime MLX conviene reservar 4-5 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores) con al menos 8 GB de memoria unificada; 16 GB recomendable para contextos largos.
- No está pensado para GPU NVIDIA/AMD: el formato MLX es específico del ecosistema Apple.
- Opciones de despliegue: runtime MLX (mlx-lm) en macOS; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin reconversión de pesos.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-6bit | 3,21B | 8k (cuantizado) | llama3.2 | MLX safetensors, 2,77 GB |
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3,21B | 8k (cuantizado) | llama3.2 | MLX safetensors, 3,41 GB |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3,21B | 8k (cuantizado) | llama3.2 | MLX safetensors, 1,85 GB |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128k | llama3.2 | safetensors, referencia completa |

Frente a la variante de 8 bits, la de 6 bits pierde entre 0,4 y 1 punto porcentual de acuerdo top-1 pero ahorra un 19 % de espacio. Frente a la de 4 bits, gana entre 7 y 10 puntos de top-1 a cambio de un 50 % más de tamaño. La referencia BF16 completa ofrece el contexto de 128k íntegro, pero requiere bastante más memoria y no está empaquetada para MLX.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una divergencia medible (KL ≈ 0,002-0,003) frente a BF16; en tareas de alta precisión puede ser insuficiente.
- El contexto se reduce a 8k tokens en la versión cuantizada según la model card, muy por debajo de los 128k del modelo base.
- Riesgo de alucinación inherente a un modelo de 3B: menor fiabilidad factual que modelos de mayor tamaño en dominios especializados.
- Sesgos heredados del dataset de entrenamiento de Meta; no se documentan evaluaciones de sesgo específicas para esta cuantización.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial, obligaciones de atribución y políticas de uso aceptable; conviene revisarla antes de desplegar en producción.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a servidores NVIDIA sin reconversión.
- No se documenta soporte de tool calling ni de modo thinking; para flujos agénticos complejos puede requerir prompting manual o fine-tuning.
- Modelo estático con corte de conocimiento en diciembre de 2023; no incorpora información posterior.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio Llama Models: https://github.com/meta-llama/llama-models
- Llama Recipes: https://github.com/meta-llama/llama-recipes
- Paper referenciado (arxiv:2204.05149): https://arxiv.org/abs/2204.05149
- Paper referenciado (arxiv:2405.16406): https://arxiv.org/abs/2405.16406

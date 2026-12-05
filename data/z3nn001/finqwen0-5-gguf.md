# Z3NN001/finQwen0.5-GGUF

## Resumen

finQwen0.5 es un modelo de lenguaje especializado en finanzas, inversión y contabilidad, desarrollado por Z3NN-AI. Se trata de un ajuste fino mediante LoRA SFT (fusionado en bf16) sobre Qwen3.5-4B, un transformer denso de aproximadamente 4.200 millones de parámetros. El modelo está diseñado para explicar 207 conceptos financieros fundamentales —ratios como PER, EV/EBITDA, ROE o ROIC; métodos de valoración como DCF, Gordon, CAPM o WACC; conceptos de renta fija como duración, convexidad o YTM— en cinco idiomas: español (es-ES), inglés, francés, alemán y portugués (pt-PT).

La propuesta del modelo es la de una pequeña enciclopedia financiera conversacional, no la de una calculadora. Está entrenado para razonar primero (con etiquetas think y trazas de razonamiento en inglés) y después responder en el idioma del usuario. Su relevancia radica en su enfoque metodológico: es un banco de pruebas de 4B para un pipeline de datos sintéticos validados que el autor planea aplicar a modelos de mayor tamaño. La distribución en GGUF con cuantizaciones Q8_0, Q4_K_M y BF16 facilita su despliegue local con llama.cpp, Ollama, LM Studio o Jan.

Es un modelo experimental, con licencia Apache 2.0, publicado en diciembre de 2026. No ofrece asesoramiento financiero ni dispone de datos de mercado en tiempo real; su función es explicativa y educativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B, instruct) con ajuste LoRA SFT fusionado |
| Parametros totales | 4.205.751.296 (≈4,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (longitud máxima de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | Q8_0 (4,2 GB), Q4_K_M (2,5 GB), BF16 (7,9 GB) |
| Idiomas soportados | es, en, fr, de, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b11960); safetensors en el repo base Z3NN001/finQwen0.5 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (variante instruct) y se entrena mediante LoRA SFT con Unsloth y TRL, calculando la pérdida únicamente sobre los turnos del asistente y fusionando el adaptador en el modelo base en bf16. La configuración LoRA emplea r=16, alpha=32, dropout=0 y adaptadores en las proyecciones q/k/v/o/gate/up/down del modelo de lenguaje, lo que resulta en 21,2 millones de parámetros entrenables (0,47 % del total). El entrenamiento se ejecutó durante 2 épocas y 2.220 pasos, con batch 1 y 16 pasos de acumulación, learning rate 2e-4 con schedule coseno, warm-up del 4 %, weight decay 0,01, AdamW de 8 bits y longitud máxima de 8.192 tokens. Se realizó en una única A100 SXM4 de 40 GB durante aproximadamente 2 horas.

El dataset es sintético y privado: 17.747 ejemplos de entrenamiento y 495 de validación, con unos 10,3 millones de tokens, de los cuales el 60 % incluye trazas de razonamiento, repartidos en cinco idiomas. Cada concepto cuenta con una ficha de referencia verificada contra fuentes públicas (Wikipedia, páginas IAS/IFRS) en cinco idiomas; las trazas de razonamiento fueron generadas por modelos abiertos locales (Gemma 4 26B-A4B, MiniCPM-V 4.7) y validadas por scripts que comprueban idioma, filtraciones de contexto, cifras procedentes de la ficha y coherencia de signos en comparaciones. El conjunto incluye además relaciones entre conceptos, inversiones de fórmulas, trampas de conceptos inventados, rechazos de asesoramiento personal e identidad, y chat general respondido por el modelo base para preservar habilidades generales. La pérdida evolucionó de 0,654 en validación a 0,518 sin señales de sobreajuste. Se probó una variante con DPO que se descartó por no aportar mejoras. La versión publicada es el segundo entrenamiento de v0.5, tras corregir errores de signos y nueve fichas de referencia defectuosas.

## Capacidades

- Explicación de 207 conceptos de finanzas, inversión y contabilidad: definición, para qué sirve, fórmula, ejemplo trabajado y advertencias sobre cuándo induce a error.
- Razonamiento previo a la respuesta con etiquetas think, con trazas en inglés y respuesta en el idioma del usuario (mediana ≈330 palabras, máximo ≈650 en el test de 207 preguntas).
- Multilingüe en español, inglés, francés, alemán y portugués.
- Rechazo entrenado de conceptos inventados que suenan plausibles, respondiendo que no conoce el concepto en lugar de fabricar una fórmula.
- Reconocimiento de preguntas fuera de su ámbito, indicándolo explícitamente.
- Inversión de fórmulas y comprobación de si una cifra tiene sentido.
- Formatos de respuesta controlados y trampas de conceptos inventados.
- Rechazo de solicitudes de asesoramiento financiero personal.
- Conversación general preservada del modelo base, con y sin razonamiento.

## Casos de uso

- Formación financiera interna: el modelo actúa como glosario conversacional para equipos junior que necesitan entender ratios, métodos de valoración o conceptos de renta fija con ejemplos y advertencias, sin depender de documentación dispersa.
- Atención al cliente en banca o fintech: puede resolver dudas conceptuales de usuarios sobre productos financieros (qué es el YTM, qué indica el ROE) en cinco idiomas, derivando a un asesor humano cuando la consulta requiere recomendación personalizada.
- Soporte a analistas en fase de documentación: genera borradores explicativos de conceptos y fórmulas que el analista revisa y valida, acelerando la redacción de notas educativas o material de onboarding.
- Asistente de estudio para opositores y estudiantes de finanzas: responde preguntas conceptuales en español con estructura de definición, fórmula y ejemplo, y señala cuándo un concepto se malinterpreta habitualmente.
- Despliegue local en entornos con requisitos de privacidad: al distribuirse en GGUF y funcionar con llama.cpp u Ollama, puede ejecutarse en estaciones de trabajo sin enviar consultas a la nube, adecuado para entidades con datos sensibles.
- Generación de contenido educativo multilingüe: produce explicaciones coherentes en es, en, fr, de y pt para blogs, cursos o glosarios, con la salvedad de revisar las cifras de los ejemplos.
- Filtro de conceptos en herramientas de análisis: puede integrarse en pipelines que detecten preguntas sobre conceptos financieros inventados o mal formulados y responder con un rechazo controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta dos evaluaciones internas con revisores externos (un modelo comercial, Gemini, y un modelo local, Qwen4-35B-A3B):

| Prueba | Evaluador | Correctas | Menores | Incorrectas |
|---|---|---|---|---|
| Explicación (207 preguntas, 5 idiomas) | Gemini | 172 | 34 (25 solo gramática en fr/de/pt) | 1 |
| Ejemplo trabajado (207 preguntas, español) | Gemini | 174 | 26 | 7 |

Tras la revisión manual, en la prueba de explicación unas 5 de 207 respuestas darían al aprendiz una idea equivocada (signo invertido en sorpresa de beneficios negativa, venta en corto descrita como préstamo del activo, ratio de caja confundido con ratio rápido, contradicción sobre fiscalidad de TIPS estadounidenses). En la prueba de ejemplos trabajados, la mayoría de errores son aritméticos en los ejemplos que el propio modelo inventa, y en ocasiones un desliz invierte la conclusión (YTM o divisa). Las 207 respuestas de la prueba de explicación llegaron en el idioma de la pregunta y cerraron su razonamiento; una contenía un carácter chino suelto.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ≈2,5 GB de pesos, con overhead de contexto adicional; Q8_0 ≈4,2 GB; BF16 ≈7,9 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M o Q8_0; BF16 requiere 10-12 GB o más según longitud de contexto. Una A100 de 40 GB se usó para el entrenamiento, no es necesaria para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, así como en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (b11960 o superior), Ollama, LM Studio, Jan. Compatible con endpoints según los tags del repo.
- Parámetros de inferencia recomendados: temperatura 0 (greedy), repetition penalty 1.0, thinking activado, mínimo 4.096 tokens nuevos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finQwen0.5 | ≈4,2 B | 8.192 (entrenamiento) | Finanzas explicativas, 5 idiomas, GGUF | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Qwen3.5-4B (base) | ≈4,2 B | No disponible | Propósito general, instruct | Apache 2.0 (según base) | Hugging Face |
| Modelos financieros de 7B-8B de la familia abierta | 7-8 B | Variable | Finanzas generales | Variable | Hugging Face |

La comparación con alternativas financieras específicas no está disponible en la información proporcionada. El modelo base Qwen3.5-4B es el referente directo por herencia; finQwen0.5 lo especializa en 207 conceptos con razonamiento previo y rechazo de conceptos inventados, a costa de perder capacidad de cálculo fiable y de no disponer de datos de mercado.

## Limitaciones y advertencias

- No es una calculadora: comete errores aritméticos en los ejemplos que genera; las cifras deben verificarse con calculadora, Python u hoja de cálculo.
- No ofrece asesoramiento financiero ni dispone de datos de mercado: desconoce precios actuales y cifras de empresas.
- Riesgo de alucinación fuera de su ámbito: lo que añade más allá de sus 207 conceptos proviene del modelo base sin revisión.
- Sesgos y errores residuales documentados: signos invertidos en casos concretos, venta en corto descrita como préstamo del activo, confusión entre ratio de caja y ratio rápido, y contradicciones fiscales puntuales.
- Limitación de contexto: 8.192 tokens de longitud máxima de entrenamiento; conversaciones muy largas pueden degradar la calidad.
- Cobertura idiomática limitada a es, en, fr, de y pt; se detectaron deslices gramaticales en fr, de y pt.
- Modelo experimental de 4B pensado como banco de pruebas; no se recomienda como única fuente en producción sin revisión humana.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y los errores documentados exigen validación en entornos regulados.
- No se han publicado benchmarks estandarizados; la evaluación disponible es interna y con revisores automáticos más revisión manual parcial.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Z3NN001/finQwen0.5-GGUF
- Pesos completos en safetensors: https://huggingface.co/Z3NN001/finQwen0.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante base usada en entrenamiento: https://huggingface.co/unsloth/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Jan: https://jan.ai
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft

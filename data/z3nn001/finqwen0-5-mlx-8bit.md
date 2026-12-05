# Z3NN001/finQwen0.5-MLX-8bit

## Resumen

finQwen0.5-MLX-8bit es un ajuste fino (fine-tuning) del modelo Qwen3.5-4B de Alibaba, desarrollado por Z3NN-AI y publicado por el usuario Z3NN001 en Hugging Face. El modelo está especializado en la explicación de 207 conceptos fundamentales de finanzas, inversión y contabilidad, y se distribuye en formato MLX cuantizado a 8 bits para su ejecución en Apple Silicon. Con 4.205.751.296 parámetros, es un modelo de tamaño contenido que prioriza la portabilidad sobre la potencia bruta.

El modelo resuelve un problema concreto: ofrecer explicaciones rigurosas y multilingües (español, inglés, francés, alemán y portugués) de conceptos financieros como ratios (PER, EV/EBITDA, ROE, ROIC), valoración (DCF, Gordon, CAPM, WACC), bonos (duración, convexidad, YTM), estados financieros, riesgo y finanzas del comportamiento. Se entrenó mediante LoRA SFT con trazas de razonamiento en inglés dentro de etiquetas think, y responde en el idioma del usuario. Es relevante ahora porque demuestra que un modelo de 4B puede ofrecer explicaciones financieras estructuradas y multilingües con un coste de despliegue muy bajo, aunque con limitaciones aritméticas explícitas.

La versión publicada es experimental: un banco de pruebas de 4B para un método que el autor planea aplicar a modelos mayores. No es una herramienta de cálculo ni un asesor financiero, sino una enciclopedia pequeña que explica qué es un concepto, qué indica, para qué sirve y cuándo engaña.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B), ajuste fino LoRA SFT fusionado |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud máxima de entrenamiento); ventana nativa del modelo base no disponible |
| Tipos de cuantización | 8 bits (MLX); el modelo base admite otras cuantizaciones, no disponibles en este repo |
| Idiomas soportados | es, en, fr, de, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B` (variante instruct) y se entrena mediante LoRA SFT con Unsloth y TRL, con la pérdida calculada únicamente sobre los turnos del asistente y posteriormente fusionado en el modelo base en bf16. La configuración LoRA emplea r=16, alpha=32, dropout=0 y adaptadores en las proyecciones q/k/v/o/gate/up/down del modelo de lenguaje, lo que supone 21,2 millones de parámetros entrenables (0,47 % del total). El entrenamiento se ejecutó durante 2 épocas, 2.220 pasos, batch 1 con acumulación de 16, learning rate 2e-4 con decaimiento coseno, 4 % de warm-up, weight decay 0,01, AdamW de 8 bits y longitud máxima de 8.192 tokens, en una única A100 SXM4 de 40 GB durante aproximadamente 2 horas.

El conjunto de datos es privado y sintético: 17.747 ejemplos de entrenamiento y 495 de validación, aproximadamente 10,3 millones de tokens, con un 60 % de trazas de razonamiento y en cinco idiomas. Cada concepto dispone de una ficha de referencia verificada contra fuentes públicas (Wikipedia, páginas IAS/IFRS) en cinco idiomas. Las trazas de razonamiento fueron redactadas por modelos abiertos locales (Gemma 4 26B-A4B, MiniCPM-V 4.7) a partir de esas fichas y validadas con scripts que comprueban idioma, fuga de contexto, cifras que deben provenir de la ficha y signos en comparaciones con `<` y `>`. El dataset incluye además relaciones entre conceptos, inversiones de fórmulas, comprobaciones de sentido numérico, formatos de respuesta, trampas con conceptos inventados, rechazos de asesoramiento personal, identidad y conversación general respondida por el propio modelo base. La pérdida de entrenamiento fue 0,507 y la de validación evolucionó de 0,654 a 0,560, 0,532 y 0,518, sin sobreajuste. Se probó una variante con DPO que se descartó por no aportar mejoras.

## Capacidades

- Explicación de 207 conceptos de finanzas, inversión y contabilidad, incluyendo definición, utilidad, fórmula, ejemplo trabajado y advertencias.
- Razonamiento previo a la respuesta mediante etiquetas think, con una mediana de aproximadamente 330 palabras y un máximo de aproximadamente 650 en el conjunto de prueba de 207 preguntas.
- Generación de texto multilingüe en español (es-ES), inglés, francés, alemán y portugués (pt-PT), respondiendo en el idioma de la pregunta.
- Rechazo explícito de conceptos inventados que suenan reales, respondiendo "no conozco ese concepto" en lugar de fabricar una fórmula.
- Reconocimiento de preguntas fuera de su ámbito y aviso al usuario.
- Conversación general heredada del modelo base, con y sin razonamiento, para no perder habilidades generales.
- Inversión de fórmulas y comprobaciones de coherencia numérica ("¿tiene sentido este número?").
- No dispone de tool calling ni de capacidades de agente documentadas.
- No dispone de visión ni de audio.
- No ofrece asesoramiento de inversión ni datos de mercado.

## Casos de uso

- Formación financiera interna: el modelo puede explicar conceptos como EBITDA, ROIC o duración de bonos a empleados junior en su idioma, con definición, fórmula y ejemplo, gracias a su entrenamiento específico sobre 207 conceptos y a su capacidad de responder en cinco idiomas.
- Atención al cliente en banca o fintech: puede resolver dudas conceptuales de usuarios (qué es el PER, qué indica el ratio de liquidez) en conversaciones multi-turno dentro de su ventana de 8.192 tokens, derivando a un asesor humano cuando la pregunta requiera datos de mercado o consejo personalizado.
- Soporte a equipos de contabilidad: explicación de estados financieros, ratios y conceptos IAS/IFRS en español, francés, alemán o portugués, útil para equipos multinacionales que necesitan una referencia común de conceptos.
- Generación de material didáctico: producción de fichas explicativas y ejemplos trabajados sobre conceptos financieros que luego un humano revisa y corrige, aprovechando la estructura de definición, fórmula y advertencias que el modelo ha aprendido.
- Asistente de estudio para oposiciones o certificaciones financieras (CFA, FRM): el modelo puede explicar conceptos y advertir de cuándo una métrica engaña, con la salvedad de que los cálculos deben verificarse con una calculadora real.
- Despliegue local en Mac para investigación: al ejecutarse con mlx_lm, oMLX o LM Studio en cualquier Mac con 16 GB de RAM, sirve como banco de pruebas para experimentar con ajustes finos especializados y comparar metodologías sin depender de la nube.
- Filtro de conceptos inventados en documentación: el modelo está entrenado para rechazar conceptos que suenan reales pero no existen, lo que puede emplearse como primera barrera en la revisión de textos financieros generados automáticamente.

## Benchmarks y rendimiento

| Prueba | Evaluador | Correctas | Menores | Incorrectas |
|---|---|---|---|---|
| Explicación (207 preguntas, 5 idiomas) | Gemini | 172 | 34 (25 solo gramática en fr/de/pt) | 1 |
| Explicación (207 preguntas, 5 idiomas) | Qwen4-35B-A3B (local) | no disponible en detalle | no disponible | no disponible |
| Ejemplo trabajado (207 preguntas en español) | Gemini | 174 | 26 | 7 |

Tras la revisión manual, aproximadamente 5 de las 207 respuestas de explicación darían al estudiante una idea equivocada. Entre los errores detectados figuran un signo invertido en una sorpresa de beneficios negativa, la venta en corto descrita como préstamo del activo, la confusión entre ratio de caja y ratio rápido, y una contradicción sobre la fiscalidad de los TIPS estadounidenses. Las 207 respuestas llegaron en el idioma de la pregunta y cerraron su razonamiento; una respuesta contenía un carácter chino suelto. En la prueba de ejemplos trabajados, la mayoría de los errores son aritméticos en los ejemplos que el propio modelo inventa, y en ocasiones un desliz invierte una conclusión (el rendimiento al vencimiento o qué divisa está sobrevalorada o infravalorada).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,2 GB en la cuantización 8 bits publicada.
- Cabe en cualquier Mac con 16 GB de memoria unificada, según el autor.
- GPU recomendadas: no aplica para esta versión MLX (orientada a Apple Silicon); el entrenamiento se realizó en una A100 SXM4 de 40 GB.
- Opciones de despliegue: mlx_lm, oMLX y LM Studio. Existe una variante `-MLX-8bit-MTP` con la cabeza de predicción multi-token del modelo base adjunta, solo para oMLX, cuya aceleración no se ha medido en esta versión.
- Latencia y throughput estimados: no disponibles.
- Ajustes recomendados: temperatura 0 (greedy), penalización de repetición 1,0 (las penalizaciones desvían fórmulas y cifras) y un máximo de tokens nuevos de al menos 4.096 cuando el razonamiento está activado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| finQwen0.5-MLX-8bit | 4,2 B | 8.192 (entrenamiento) | Apache 2.0 | Hugging Face (MLX 8 bits) | Finanzas, 207 conceptos, 5 idiomas |
| Qwen3.5-4B (base) | 4 B | no disponible | Apache 2.0 | Hugging Face | Propósito general |
| Gemma 4 26B-A4B | 26 B (MoE) | no disponible | no disponible | Uso local (citado como generador de trazas) | Propósito general |
| Qwen4-35B-A3B | 35 B (MoE) | no disponible | no disponible | Uso local (citado como evaluador) | Propósito general |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No es una calculadora: comete errores aritméticos en los ejemplos trabajados que inventa, y en ocasiones un desliz invierte la conclusión (YTM, divisa sobrevalorada o infravalorada). Los números deben verificarse con una calculadora real, Python u hoja de cálculo.
- Aproximadamente 5 de 207 respuestas de explicación darían al estudiante una idea equivocada tras la revisión manual.
- No ofrece asesoramiento de inversión y no dispone de datos de mercado: no conoce precios actuales ni cifras de empresas.
- Fuera de sus 207 conceptos, lo que añade proviene del modelo base y no ha sido revisado.
- Puede contener caracteres sueltos en otros idiomas (se detectó un carácter chino en una respuesta).
- El razonamiento se realiza en inglés dentro de etiquetas think, lo que puede no ser deseable en todos los entornos.
- La primera versión del entrenamiento aprendió errores de datos (signos invertidos, nueve fichas de referencia con errores, una raíz cuadrada perdida en volatilidad y una fórmula inventada); aunque se corrigieron y se reentrenó, persiste el riesgo de errores residuales en los datos sintéticos.
- El conjunto de datos es privado y sintético, lo que limita la auditabilidad externa del entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la exactitud del contenido financiero.
- El modelo es experimental y está pensado como banco de pruebas de 4B, no como producto final.

## Enlaces

- Hugging Face: https://huggingface.co/Z3NN001/finQwen0.5-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante del modelo base usada en entrenamiento: https://huggingface.co/unsloth/Qwen3.5-4B
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft

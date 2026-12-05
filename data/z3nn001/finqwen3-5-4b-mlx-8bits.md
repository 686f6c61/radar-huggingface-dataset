# Z3NN001/FinQwen3.5-4B-MLX-8Bits

## Resumen

FinQwen3.5-4B-MLX-8Bits (también denominado finQwen0.5) es un ajuste fino del modelo Qwen3.5-4B desarrollado por Z3NN-AI, orientado a la explicación de conceptos financieros, de inversión y contabilidad. El modelo parte del checkpoint instructivo de Qwen3.5-4B y se ha especializado mediante LoRA SFT (posteriormente fusionado en bf16) para cubrir 207 conceptos financieros fundamentales: ratios (PER, EV/EBITDA, ROE, ROIC), valoración (DCF, Gordon, CAPM, WACC), renta fija (duración, convexidad, YTM), estados financieros, riesgo y finanzas del comportamiento. Está disponible en cinco idiomas: español (es-ES), inglés, francés, alemán y portugués (pt-PT).

La arquitectura subyacente es la de Qwen3.5-4B, un transformer denso de aproximadamente 4.205 millones de parámetros. El modelo se distribuye en formato MLX cuantizado a 8 bits, lo que reduce el peso del repositorio a unos 4,2 GB y permite su ejecución en cualquier Mac con 16 GB de memoria unificada mediante `mlx_lm`, oMLX o LM Studio. La licencia es Apache 2.0.

Su relevancia radica en dos factores: por un lado, demuestra una metodología de ajuste fino con datos sintéticos verificados y trazas de razonamiento que mejora sustancialmente al modelo base en su dominio (93 % menos respuestas erróneas y el triple de respuestas completamente correctas según la evaluación del autor); por otro lado, se presenta explícitamente como un banco de pruebas experimental de 4B para un método que el autor planea aplicar a modelos mayores. El modelo "piensa primero" (razonamiento en inglés dentro de etiquetas think) y responde en el idioma del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B) |
| Parámetros totales | 4.205.751.296 (~4,2 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 8.192 tokens) |
| Tipos de cuantización | 8 bits (formato MLX); el base admite otras cuantizaciones no publicadas en este repo |
| Idiomas soportados | es, en, fr, de, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de Qwen3.5-4B (variante instructiva), ajustado mediante LoRA SFT con Unsloth y TRL, con la pérdida calculada únicamente sobre los turnos del asistente. La LoRA emplea rango 16, alpha 32, dropout 0, y se aplica a las proyecciones q/k/v/o/gate/up/down del modelo de lenguaje, resultando en 21,2 millones de parámetros entrenables (0,47 % del total). Posteriormente se fusionó en el modelo base en bf16.

El dataset de entrenamiento es privado y sintético: 17.747 ejemplos de entrenamiento y 495 de validación, aproximadamente 10,3 millones de tokens, con un 60 % de trazas de razonamiento y en cinco idiomas. Cada concepto dispone de una tarjeta de referencia verificada contra fuentes públicas (Wikipedia, páginas IAS/IFRS) en cinco idiomas; las trazas de razonamiento fueron generadas por modelos abiertos locales (Gemma 4 26B-A4B, MiniCPM-V 4.7) y validadas mediante scripts que comprueban idioma, fuga de contexto, procedencia de cifras y signos en comparaciones. El entrenamiento se realizó durante 2 épocas, 2.220 pasos, batch 1 con acumulación de 16, learning rate 2e-4 con scheduler coseno, 4 % de warm-up, weight decay 0,01, AdamW de 8 bits y longitud máxima de 8.192 tokens, en una A100 SXM4 de 40 GB durante unas 2 horas. La pérdida de evaluación evolucionó de 0,654 a 0,518 sin señales de sobreajuste. Se probó una variante con DPO que fue descartada por no aportar mejoras.

## Capacidades

- Generación de texto y razonamiento financiero: explica conceptos de finanzas, inversión y contabilidad con definición, utilidad, fórmula, ejemplo trabajado y advertencias.
- Modo de razonamiento previo (etiquetas think): el modelo razona primero en inglés y responde después en el idioma del usuario; mediana de ~330 palabras de razonamiento y máximo de ~650 en el conjunto de prueba.
- Multilingüismo en cinco idiomas: español (es-ES), inglés, francés, alemán y portugués (pt-PT).
- Rechazo de conceptos inventados: entrenado para responder "no conozco ese concepto" en lugar de fabricar fórmulas.
- Delimitación de alcance: entrenado para indicar cuándo una pregunta queda fuera de su ámbito.
- Inversión de fórmulas y comprobación de coherencia numérica ("¿tiene sentido esta cifra?").
- Formatos de respuesta variados y trampas de conceptos inventados.
- Rechazo de consejos de inversión personalizados.
- Conversación general: conserva habilidades generales del modelo base gracias a ejemplos de chat general incluidos en el entrenamiento.
- No soporta tool calling, function calling ni agentes multi-paso de forma nativa según la información disponible.

## Casos de uso

- Formación financiera interna: el modelo sirve como enciclopedia interactiva para empleados junior que necesitan entender ratios como PER o EV/EBITDA con ejemplos trabajados, gracias a su cobertura de 207 conceptos y a su capacidad de explicar cuándo una métrica engaña.
- Atención al cliente en banca o fintech: puede resolver dudas conceptuales de usuarios sobre productos financieros (qué es la duración de un bono, qué indica el YTM) en cinco idiomas, sin dar consejos de inversión, lo que encaja con requisitos de compliance.
- Soporte a analistas en fase de onboarding: consultas rápidas sobre fórmulas de valoración (DCF, CAPM, WACC) y su significado, con la advertencia de que los cálculos numéricos deben hacerse en una calculadora o hoja de cálculo.
- Generación de material didáctico: creación de borradores de explicaciones de conceptos contables en varios idiomas para cursos, blogs o documentación interna, que después revisa un humano.
- Asistente local en Mac para profesionales: al ejecutarse en Apple Silicon con 16 GB mediante MLX, permite consultas financieras sin enviar datos a la nube, útil en entornos con requisitos de confidencialidad.
- Detección de conceptos mal utilizados: su entrenamiento para rechazar conceptos inventados lo hace útil como filtro en revisiones de documentación financiera generada por otros sistemas.
- Prototipado de métodos de ajuste fino: como banco de pruebas de 4B para la metodología de datos sintéticos verificados y trazas de razonamiento del autor, sirve de referencia para equipos que quieran replicar el enfoque en dominios propios.

## Benchmarks y rendimiento

| Evaluación | FinQwen3.5-4B | Qwen3.5-4B (base) |
|---|---|---|
| Respuestas erróneas (207 preguntas) | 2 | 29 |
| Respuestas completamente correctas | 123 | 40 |
| Preguntas sin responder | 0 | 15 |
| Tiempo total de la prueba | ~38 min | ~110 min |
| Corrección por Gemini (juicio externo) | 172 correctas, 34 menores, 1 errónea | No disponible |
| Tras revisión manual | ~5 de 207 darían una idea equivocada | No disponible |

Los datos provienen de la evaluación del propio autor sobre 207 preguntas de explicación (una por concepto, repartidas entre los cinco idiomas), con dos revisores externos (Gemini y Qwen4-35B-A3B) y verificación manual de las respuestas marcadas como erróneas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~4,2 GB en cuantización 8 bits MLX; requiere al menos 16 GB de memoria unificada en Apple Silicon para ejecutarse con comodidad.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con 16 GB o más; el entrenamiento se realizó en una A100 SXM4 de 40 GB, pero la inferencia en MLX está pensada para Mac.
- Cabe en GPU de consumo: sí, en cualquier Mac con 16 GB; no se distribuye en formato GGUF para GPU NVIDIA/AMD en este repositorio.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), oMLX y LM Studio.
- Latencia y throughput: la prueba de 207 preguntas con razonamiento activado tardó ~38 minutos, aproximadamente 3 veces más rápido que el modelo base (~110 minutos) en el mismo hardware, según el autor.
- Configuración recomendada: temperatura 0 (greedy), repetition penalty 1.0, thinking activado, máximo de tokens nuevos ≥ 4096.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| FinQwen3.5-4B-MLX-8Bits | ~4,2 B | No disponible (entrenamiento 8.192) | Finanzas (207 conceptos), 5 idiomas | Apache 2.0 | MLX 8 bits |
| Qwen3.5-4B (base) | ~4,2 B | No disponible | Generalista | Apache 2.0 | Múltiples |
| Gemma 4 26B-A4B | 26 B (MoE) | No disponible | Generalista | No disponible | No disponible |
| Qwen4-35B-A3B | 35 B (MoE) | No disponible | Generalista | No disponible | No disponible |

La comparación directa con modelos financieros especializados de tamaño similar no está disponible en la información proporcionada. El modelo base Qwen3.5-4B es la referencia más directa: mismo tamaño y licencia, pero sin especialización financiera ni trazas de razonamiento específicas del dominio, y con peor rendimiento en la prueba de explicación del autor (29 respuestas erróneas frente a 2).

## Limitaciones y advertencias

- Es un explicador, no una calculadora: comete errores aritméticos en ejemplos trabajados; los cálculos deben verificarse con calculadora, Python o hoja de cálculo.
- No dispone de datos de mercado: no conoce precios actuales ni cifras de empresas.
- No ofrece asesoramiento de inversión; está entrenado para rechazar consejos personalizados.
- Riesgo de alucinación fuera de su ámbito: las respuestas sobre temas ajenos a los 207 conceptos provienen del modelo base y no han sido revisadas.
- La evaluación es del propio autor y emplea jueces automáticos (Gemini y Qwen4-35B-A3B) con revisión manual parcial; no hay benchmarks estándar independientes publicados.
- Se detectaron ~5 respuestas de 207 que podrían dar una idea equivocada (signo invertido en sorpresa de beneficios negativa, venta en corto descrita como préstamo del activo, confusión entre ratio de caja y ratio rápido, contradicción sobre la fiscalidad de los TIPS estadounidenses).
- Se observó un carácter chino aislado en una de las 207 respuestas.
- El modelo es experimental y de tamaño reducido (4B); el autor lo describe como banco de pruebas para métodos que se aplicarán a modelos mayores.
- El formato es MLX 8 bits para Apple Silicon; no se distribuyen pesos en otros formatos (GGUF, safetensors estándar) en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y las limitaciones anteriores desaconsejan su uso en producción sin validación humana.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z3NN001/FinQwen3.5-4B-MLX-8Bits
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base utilizado en entrenamiento (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- LM Studio: https://lmstudio.ai

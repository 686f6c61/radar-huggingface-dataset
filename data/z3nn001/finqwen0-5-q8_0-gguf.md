# Z3NN001/finQwen0.5-Q8_0-GGUF

## Resumen

finQwen0.5 es un ajuste fino del modelo Qwen3.5-4B desarrollado por Z3NN-AI, orientado a la explicación de conceptos de finanzas, inversión y contabilidad. Se trata de un modelo experimental de 4.205.751.296 parámetros que actúa como una pequeña enciclopedia financiera: define 207 conceptos fundamentales (ratios como PER, EV/EBITDA, ROE o ROIC; valoración como DCF, Gordon, CAPM o WACC; bonos, duración, convexidad, YTM; estados financieros, riesgo y finanzas del comportamiento) en cinco idiomas. No es una calculadora ni una fuente de datos de mercado.

El modelo parte de la arquitectura transformer de Qwen3.5-4B en su variante instruct y se ha entrenado mediante LoRA SFT (r 16, alpha 32) fusionado en el modelo base en bf16. Está diseñado para razonar primero en inglés dentro de etiquetas think y responder después en el idioma del usuario. Según la model card, frente al modelo base reduce un 93 % las respuestas incorrectas (de 29 a 2) y triplica las respuestas totalmente correctas (de 40 a 123) en un test de 207 preguntas de explicación.

Su relevancia actual reside en que demuestra una metodología de ajuste fino con datos sintéticos validados aplicable a modelos mayores, y en que ofrece una alternativa ligera (4,2 GB en Q8_0) desplegable en hardware de consumo para consultas educativas sobre conceptos financieros. Es un modelo de texto, sin capacidades de visión ni audio, con licencia Apache 2.0 y soporte para es, en, fr, de y pt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, instruct) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó longitud máxima de 8.192, pero no se especifica la ventana de inferencia) |
| Tipos de cuantización | Q8_0 (8 bits); safetensors en precisión completa disponible en el repo base |
| Idiomas soportados | Español (es-ES), inglés, francés, alemán, portugués (pt-PT) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); safetensors en el repo Z3NN001/finQwen0.5 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4B parámetros heredado de Qwen3.5-4B instruct. El ajuste se realizó con LoRA SFT usando Unsloth y TRL, con la pérdida calculada únicamente sobre los turnos del asistente y posterior fusión en el modelo base en bf16. La configuración LoRA emplea r 16, alpha 32, dropout 0 y se aplica a las proyecciones q/k/v/o/gate/up/down del modelo lingüístico, resultando en 21,2 millones de parámetros entrenables (0,47 % del total). El entrenamiento se ejecutó en una A100 SXM4 de 40 GB durante aproximadamente 2 horas, con 2 épocas, 2.220 pasos, batch 1 con acumulación 16, learning rate 2e-4 con decaimiento coseno, warm-up del 4 %, weight decay 0,01 y AdamW de 8 bits. La pérdida de entrenamiento fue 0,507 y la de validación evolucionó de 0,654 a 0,518 sin señales de sobreajuste.

Los datos de entrenamiento son un conjunto sintético privado de 17.747 ejemplos de entrenamiento y 495 de validación, con aproximadamente 10,3 millones de tokens y un 60 % de trazas de razonamiento. Cada concepto cuenta con una ficha de referencia verificada contra fuentes públicas (Wikipedia, páginas IAS/IFRS) en cinco idiomas. Las trazas de razonamiento fueron generadas por modelos abiertos locales (Gemma 4 26B-A4B y MiniCPM-V 4.7) y validadas mediante scripts que comprueban idioma, fuga de contexto, cifras provenientes de la ficha y signos en comparaciones. El dataset incluye además relaciones entre conceptos, inversiones de fórmulas, comprobaciones de coherencia numérica, formatos de respuesta, trampas de conceptos inventados, rechazos de consejo personal, identidad y chat general respondido por el modelo base. Se probó una variante con DPO que fue descartada por no aportar mejoras.

## Capacidades

- Generación de texto explicativo sobre 207 conceptos de finanzas, inversión y contabilidad, con definición, utilidad, fórmula, ejemplo trabajado y advertencias.
- Razonamiento previo en inglés dentro de etiquetas think antes de responder en el idioma del usuario, con una mediana de aproximadamente 330 palabras y un máximo de 650 en el test de 207 preguntas.
- Multilingüismo en español (es-ES), inglés, francés, alemán y portugués (pt-PT), respondiendo en el idioma de la pregunta.
- Reconocimiento de preguntas fuera de su ámbito y rechazo de conceptos inventados que suenan reales, indicando que no conoce el concepto en lugar de fabricar una fórmula.
- Inversión de fórmulas y comprobación de coherencia numérica ("¿tiene sentido este número?").
- Rechazo de solicitudes de consejo de inversión personal.
- Conversación general heredada del modelo base, incluyendo capacidades sin y con razonamiento.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Formación financiera para estudiantes: el modelo explica conceptos como PER, EV/EBITDA o ROIC con definición, fórmula y ejemplo, lo que lo hace adecuado para plataformas de e-learning que necesiten respuestas en varios idiomas sin depender de un modelo grande.
- Atención al cliente en entidades financieras: puede resolver dudas conceptuales de usuarios sobre productos (qué es la duración de un bono, qué indica el YTM) en español, francés, alemán o portugués, derivando las consultas de datos concretos a sistemas transaccionales.
- Soporte a analistas junior: como glosario interactivo que explica la interpretación de ratios y la lógica de modelos de valoración (DCF, CAPM, WACC) antes de que el analista construya el modelo en hoja de cálculo.
- Generación de material didáctico multilingüe: producción de fichas y explicaciones consistentes en cinco idiomas para manuales de formación interna, con la ventaja de que el modelo rechaza conceptos inventados.
- Asistente de documentación para equipos de contabilidad: aclaración de conceptos de estados financieros y normas IAS/IFRS en consultas internas, con la advertencia de que las cifras deben verificarse contra la fuente normativa.
- Despliegue local en estaciones de trabajo: al ocupar 4,2 GB en Q8_0, puede ejecutarse con llama.cpp, Ollama, LM Studio o Jan en un portátil con GPU de consumo, útil para consultas offline en entornos con restricciones de privacidad.
- Filtro de alcance en pipelines de soporte: el modelo está entrenado para indicar cuándo una pregunta queda fuera de su ámbito, lo que permite usarlo como primera capa de clasificación antes de escalar a un modelo mayor o a un humano.

## Benchmarks y rendimiento

La model card reporta una evaluación con 207 preguntas de explicación (una por concepto, repartidas entre los cinco idiomas) revisadas por dos evaluadores externos: un modelo comercial (Gemini) y uno local (Qwen4-35B-A3B), con verificación manual de cada respuesta marcada como incorrecta.

| Métrica | Base Qwen3.5-4B | finQwen0.5 |
|---|---|---|
| Respuestas incorrectas | 29 | 2 |
| Respuestas totalmente correctas | 40 | 123 |
| Preguntas sin responder | 15 | 0 |
| Tiempo para las 207 preguntas | ~110 min | 38 min |

En la evaluación con Gemini, finQwen0.5 obtuvo 172 respuestas correctas, 34 con fallos menores (25 de ellos solo errores gramaticales en francés, alemán o portugués) y 1 incorrecta. Tras la revisión manual, aproximadamente 5 de las 207 respuestas podrían dar una idea equivocada al estudiante, con ejemplos como un signo invertido en una sorpresa de beneficios negativa, la venta en corto descrita como préstamo del activo, la confusión entre ratio de caja y ratio rápido, y una contradicción sobre la fiscalidad de los TIPS estadounidenses. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB para el archivo Q8_0 de 4,2 GB, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 permiten ejecución holgada con contexto largo.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (versión b11960 o superior), Ollama (`ollama run hf.co/Z3NN001/finQwen0.5-Q8_0-GGUF`), LM Studio y Jan.
- Configuración recomendada: temperatura 0 (greedy), repetition penalty 1.0, thinking activado y al menos 4.096 tokens nuevos cuando el razonamiento está activo.
- Latencia y throughput: la model card indica que el modelo es aproximadamente 3 veces más rápido que el base en el test de 207 preguntas (38 min frente a ~110 min), aunque no se especifican tokens por segundo ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finQwen0.5 | 4,2B | No disponible | Finanzas, inversión y contabilidad (207 conceptos) | Apache 2.0 | GGUF Q8_0 y safetensors en Hugging Face |
| Qwen3.5-4B (base) | 4,2B | No disponible | Propósito general | No disponible en la información | Hugging Face |
| Modelos financieros de 7B-8B (categoría general) | 7-8B | No disponible | Finanzas | Varía | Varía |

La comparación cuantitativa directa con alternativas de la misma categoría no está disponible en la información proporcionada. El único contraste documentado es frente a su modelo base, donde finQwen0.5 reduce las respuestas incorrectas de 29 a 2 y triplica las totalmente correctas de 40 a 123 en el test de explicación de 207 preguntas.

## Limitaciones y advertencias

- No es una calculadora: comete errores aritméticos en ejemplos trabajados, por lo que los cálculos deben realizarse con una calculadora, Python u hoja de cálculo.
- No proporciona consejo de inversión ni dispone de datos de mercado; no conoce precios actuales ni cifras de empresas.
- Aproximadamente 5 de las 207 respuestas de la evaluación podrían dar una idea equivocada al estudiante, incluyendo signos invertidos y confusiones entre ratios.
- Fuera de sus 207 conceptos, las respuestas provienen del modelo base sin revisión, lo que aumenta el riesgo de alucinación.
- Es un modelo experimental concebido como banco de pruebas de 4B para un método que se aplicará a modelos mayores; su robustez en producción no está validada.
- Puede presentar errores gramaticales en francés, alemán o portugués (25 de las 34 respuestas con fallos menores en la evaluación).
- La ventana de contexto de inferencia no está especificada; el entrenamiento usó 8.192 tokens, pero no se confirma el límite operativo.
- Aunque la licencia es Apache 2.0, el uso comercial debe considerar que el modelo no sustituye la verificación de cifras contra fuentes fiables y que la model card declara explícitamente que no es asesoramiento financiero.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z3NN001/finQwen0.5-Q8_0-GGUF
- Modelo base en precisión completa: https://huggingface.co/Z3NN001/finQwen0.5
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B

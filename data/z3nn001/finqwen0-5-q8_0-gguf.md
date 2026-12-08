# Z3NN001/finQwen0.5-Q8_0-GGUF

## Resumen

finQwen0.5 es un modelo de lenguaje especializado en finanzas, inversión y contabilidad desarrollado por Z3NN-AI. Se trata de un ajuste fino mediante LoRA SFT (fusionado en los pesos base) del modelo Qwen3.5-4B de Alibaba, orientado a explicar 207 conceptos financieros fundamentales: ratios como PER, EV/EBITDA, ROE o ROIC, métodos de valoración como DCF, Gordon, CAPM o WACC, conceptos de renta fija como duración, convexidad o YTM, así como análisis de estados financieros, riesgo y finanzas del comportamiento.

El modelo está diseñado explícitamente como un explicador, no como una calculadora. Genera razonamiento interno en inglés (etiquetas think) antes de responder en el idioma del usuario, y está entrenado para admitir cuándo una pregunta queda fuera de su ámbito o cuándo se le plantea un concepto inventado. Soporta cinco idiomas: español de España, inglés, francés, alemán y portugués de Portugal.

La relevancia de este lanzamiento reside en su enfoque metodológico: es un banco de pruebas de 4B parámetros para una técnica de ajuste fino que el autor planea aplicar a modelos mayores. Según la model card, frente al modelo base reduce un 93 % las respuestas erróneas (de 29 a 2) y triplica las respuestas completamente correctas (de 40 a 123) en un conjunto de 207 preguntas de evaluación, con una velocidad aproximadamente tres veces superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B), ajuste fino LoRA fusionado |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de entrenamiento: 8.192 tokens) |
| Tipos de cuantizacion | Q8_0 (8 bits); safetensors en bf16 en el repo base |
| Idiomas soportados | es (es-ES), en, fr, de, pt (pt-PT) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); safetensors en el repo de precision completa |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B en su variante instruct y se ajusta mediante LoRA SFT con Unsloth y TRL, aplicando la pérdida únicamente sobre los turnos del asistente y fusionando el adaptador en los pesos base en bf16. La configuración LoRA emplea r=16, alpha=32, dropout=0 y se aplica a las proyecciones q/k/v/o/gate/up/down del modelo de lenguaje, lo que resulta en 21,2 millones de parámetros entrenables (0,47 % del total). El entrenamiento consistió en 2 épocas, 2.220 pasos, batch de 1 con acumulación de 16, learning rate 2e-4 con scheduler coseno, warm-up del 4 %, weight decay 0.01, AdamW de 8 bits y longitud máxima de 8.192 tokens, ejecutado en una única A100 SXM4 de 40 GB durante aproximadamente 2 horas.

El conjunto de datos es privado y sintético: 17.747 ejemplos de entrenamiento y 495 de validación, unos 10,3 millones de tokens, con un 60 % de trazas de razonamiento y repartido en cinco idiomas. Cada concepto dispone de una ficha de referencia verificada contra fuentes públicas (Wikipedia, páginas IAS/IFRS) en los cinco idiomas. Las trazas de razonamiento fueron generadas por modelos abiertos locales (Gemma 4 26B-A4B y MiniCPM-V 4.7) a partir de esas fichas y validadas mediante scripts que comprueban idioma, fuga de contexto, procedencia de las cifras y coherencia de signos en comparaciones. El dataset incluye además relaciones entre conceptos, inversiones de fórmulas, trampas de conceptos inventados, rechazos de asesoramiento personal e identidad, así como conversación general respondida por el propio modelo base para no perder habilidades genéricas. Las preguntas de evaluación del usuario nunca forman parte del conjunto de entrenamiento. Se probó una variante con DPO que fue descartada por no aportar mejoras.

## Capacidades

- Generación de explicaciones estructuradas de conceptos financieros: definición, para qué sirve, fórmula, ejemplo trabajado y advertencias sobre cuándo el concepto induce a error.
- Razonamiento interno previo a la respuesta (etiquetas think), con una mediana de aproximadamente 330 palabras y un máximo de 650 en el conjunto de prueba de 207 preguntas, siempre cerrando la etiqueta.
- Multilingüismo activo en cinco idiomas: español de España, inglés, francés, alemán y portugués de Portugal, respondiendo en el idioma del usuario tras razonar en inglés.
- Reconocimiento de límites de ámbito: entrenado para indicar cuándo una pregunta queda fuera de su alcance.
- Rechazo de conceptos inventados que suenan plausibles, respondiendo que no conoce el concepto en lugar de fabricar una fórmula.
- Inversión de fórmulas y comprobaciones de coherencia numérica básica ("¿tiene sentido esta cifra?").
- Conversación general heredada del modelo base, tanto con como sin modo de razonamiento.
- No dispone de tool calling ni de capacidades de agente declaradas en la información proporcionada.
- No dispone de visión ni audio.

## Casos de uso

- Formación financiera interna: el modelo puede actuar como enciclopedia de consulta para equipos junior de banca, auditoría o corporate finance, explicando ratios, métodos de valoración y conceptos de renta fija con definición, fórmula y ejemplo en el idioma del empleado.
- Soporte a la docencia en cursos de finanzas: generación de material explicativo multilingüe sobre los 207 conceptos cubiertos, útil para preparar apuntes o guiones de clase en español, inglés, francés, alemán o portugués.
- Asistente de primera línea para atención al cliente en entidades financieras: resolución de dudas conceptuales sobre productos (qué es la duración de un bono, qué indica el ROE) sin dar asesoramiento de inversión, con rechazo explícito cuando la consulta entra en terreno de recomendación personalizada.
- Verificación de vocabulario en herramientas de análisis: integración como capa de explicación en plataformas de screener o dashboards, de modo que el usuario pueda consultar el significado de una métrica sin salir de la aplicación.
- Generación de glosarios y documentación técnica: producción automatizada de fichas de concepto en varios idiomas para manuales internos, wikis corporativas o documentación de producto financiero.
- Filtro de conceptos inválidos en pipelines de datos: dado que el modelo está entrenado para detectar conceptos inventados, puede emplearse como verificador preliminar en la revisión de terminología financiera en textos generados o traducidos.
- Despliegue en local para entornos con requisitos de privacidad: al distribuirse en GGUF Q8_0 de 4,2 GB y funcionar con llama.cpp, Ollama, LM Studio o Jan, puede ejecutarse en estaciones de trabajo sin enviar consultas a servicios externos.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre 207 preguntas de explicación (una por concepto, repartidas entre los cinco idiomas), revisadas por dos evaluadores externos: un modelo comercial (Gemini) y uno local (Qwen4-35B-A3B), con verificación manual de cada respuesta marcada como errónea.

| Metrica | Modelo base (Qwen3.5-4B) | finQwen0.5 | Variacion |
|---|---|---|---|
| Respuestas erroneas | 29 | 2 | -93 % |
| Respuestas totalmente correctas | 40 | 123 | ~3x |
| Preguntas sin responder | 15 | 0 | eliminadas |
| Tiempo total (207 preguntas) | ~110 min | 38 min | ~3x mas rapido |

Desglose de la evaluacion con Gemini sobre finQwen0.5: 172 correctas, 34 menores (25 de ellas solo deslices gramaticales en francés, alemán o portugués) y 1 errónea. Tras la revisión manual, aproximadamente 5 de las 207 respuestas podrían dar una idea equivocada al estudiante (por ejemplo, un signo invertido en una sorpresa de beneficios negativa, el short selling descrito como préstamo del activo, o la confusión entre cash ratio y quick ratio).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,2 GB para el archivo GGUF Q8_0, más overhead de contexto; en la práctica, entre 5 y 6 GB con una ventana de contexto moderada.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM. Una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 lo ejecutan con holgura. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamaño, pero permiten mayor concurrencia.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más. También puede ejecutarse en CPU mediante llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (probado con la build b11960), Ollama (incluye ejecución directa desde Hugging Face con `ollama run hf.co/Z3NN001/FinQwen3.5-4B-GGUF-8Bits`), LM Studio y Jan. No se menciona soporte verificado para vLLM o TGI en la información disponible.
- Latencia y throughput: la model card reporta que el modelo completo de 207 preguntas se resolvió en 38 minutos frente a los aproximadamente 110 minutos del modelo base, lo que supone una mejora de aproximadamente 3x en velocidad de generación, atribuible a la brevedad del razonamiento aprendido. No se proporcionan cifras de tokens por segundo.
- Configuración recomendada: temperatura 0 (greedy), repetition penalty 1.0, thinking activado y al menos 4.096 tokens nuevos cuando el razonamiento está activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| finQwen0.5 (Z3NN-AI) | 4,2 B | no disponible | Explicador financiero en 5 idiomas, ajuste LoRA sobre Qwen3.5-4B | Apache 2.0 | GGUF Q8_0, safetensors |
| Qwen3.5-4B (Alibaba) | 4,2 B | no disponible | Modelo generalista instruct, base del anterior | Apache 2.0 (según repo base) | safetensors, GGUF |
| Modelos financieros de 7B-8B (categoría general) | 7-8 B | variable | Ajuste fino financiero, habitualmente solo en inglés | variable | variable |

La comparación directa con alternativas específicas de finanzas no está disponible en la información proporcionada. El referente más inmediato es el propio modelo base Qwen3.5-4B, sobre el que finQwen0.5 mejora sustancialmente en precisión dentro de su dominio según la evaluación del autor, a costa de especializarse y perder generalidad fuera de los 207 conceptos cubiertos.

## Limitaciones y advertencias

- Es un explicador, no una calculadora: comete errores aritméticos en los ejemplos trabajados. Las cifras deben verificarse con calculadora, Python u hoja de cálculo.
- Alrededor de 5 de las 207 respuestas evaluadas podrían inducir a error a un estudiante, según la revisión manual del propio autor (signos invertidos, confusión entre ratios, descripciones imprecisas de short selling).
- No proporciona asesoramiento de inversión y no dispone de datos de mercado: desconoce precios actuales y cifras de empresas.
- Fuera de su ámbito de 207 conceptos, las respuestas provienen del modelo base sin revisión, por lo que la calidad no está garantizada.
- Riesgo de alucinación en preguntas fuera de dominio o en cálculos numéricos; el entrenamiento contra conceptos inventados reduce pero no elimina este riesgo.
- El razonamiento interno se genera en inglés aunque la respuesta sea en otro idioma, lo que puede introducir matices de traducción.
- Es un modelo experimental de 4B concebido como banco de pruebas metodológico, no como producto final para producción crítica.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara explícitamente que no constituye asesoramiento financiero; cualquier despliegue en contexto regulado requiere supervisión humana y verificación de cifras.
- El conjunto de datos de entrenamiento es privado y sintético, lo que limita la auditabilidad externa del ajuste.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Z3NN001/finQwen0.5-Q8_0-GGUF
- Modelo en precisión completa (safetensors): https://huggingface.co/Z3NN001/finQwen0.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante base empleada en el entrenamiento (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com

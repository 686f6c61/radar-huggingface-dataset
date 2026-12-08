# Z3NN001/finQwen0.5-GGUF

## Resumen

finQwen0.5-GGUF es la versión cuantizada en 8 bits (Q8_0) del modelo finQwen0.5, un ajuste fino de Qwen3.5-4B desarrollado por Z3NN001 (Z3NN-AI) para explicar conceptos de finanzas, inversión y contabilidad. El modelo cubre 207 conceptos fundamentales (ratios como PER, EV/EBITDA, ROE o ROIC; valoración como DCF, Gordon, CAPM o WACC; bonos, duración, convexidad, YTM; estados financieros, riesgo y finanzas del comportamiento) en cinco idiomas: español (es-ES), inglés, francés, alemán y portugués (pt-PT).

La relevancia del modelo reside en su enfoque de dominio acotado: no pretende ser un asistente financiero general, sino una enciclopedia técnica que define cada concepto, indica para qué sirve, muestra la fórmula, un ejemplo trabajado y sus limitaciones. El autor reporta mejoras sustanciales frente al modelo base en su propio conjunto de evaluación: 93 % menos respuestas incorrectas (de 29 a 2), el triple de respuestas completamente correctas (de 40 a 123) y ausencia de preguntas sin responder, con una velocidad aproximadamente tres veces mayor.

Se trata de un modelo experimental de 4B parámetros, concebido como banco de pruebas de un método de ajuste que el autor prevé aplicar a modelos mayores. La arquitectura subyacente es la de Qwen3.5-4B (transformer denso, no MoE), con 4.205.751.296 parámetros totales y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-4B, instruct) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 8.192 tokens) |
| Tipos de cuantización | Q8_0 (8 bits) |
| Idiomas soportados | es, en, fr, de, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, 4,2 GB); safetensors en precisión completa en Z3NN001/finQwen0.5 |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B` (variante instruct) y se ajusta mediante LoRA SFT con Unsloth y TRL, calculando la pérdida únicamente sobre los turnos del asistente y fusionando el adaptador en el modelo base en bf16. La configuración LoRA emplea r=16, alpha=32, dropout=0 y se aplica a las proyecciones q/k/v/o/gate/up/down del modelo de lenguaje, lo que resulta en 21,2 millones de parámetros entrenables (0,47 % del total). El entrenamiento se ejecutó durante 2 épocas (2.220 pasos, batch 1 con acumulación de 16, learning rate 2e-4 con decaimiento coseno, warm-up del 4 %, weight decay 0,01, AdamW de 8 bits, longitud máxima 8.192) en una única A100 SXM4 de 40 GB durante aproximadamente 2 horas.

El conjunto de datos es sintético y privado: 17.747 ejemplos de entrenamiento y 495 de validación, con unos 10,3 millones de tokens, de los cuales el 60 % incluye trazas de razonamiento. Cada concepto dispone de una tarjeta de referencia verificada contra fuentes públicas (Wikipedia, páginas IAS/IFRS) en los cinco idiomas; las trazas de razonamiento fueron generadas por modelos abiertos locales (Gemma 4 26B-A4B, MiniCPM-V 4.7) y validadas mediante scripts que comprueban idioma, fuga de contexto, procedencia de cifras y coherencia de signos en comparaciones `<` / `>`. Se añadieron además relaciones entre conceptos, inversiones de fórmulas, trampas de conceptos inventados y rechazos de asesoramiento personal. Las trazas de pérdida (train 0,507; eval 0,654 → 0,560 → 0,532 → 0,518) no muestran sobreajuste. Se probó una variante con DPO que fue descartada por no aportar mejoras.

## Capacidades

- Explicación de 207 conceptos de finanzas, inversión y contabilidad: definición, utilidad, fórmula, ejemplo trabajado y advertencias sobre cuándo el concepto induce a error.
- Razonamiento previo a la respuesta mediante etiquetas think, con trazas en inglés y respuesta en el idioma del usuario (mediana de unas 330 palabras, máximo de unas 650 en el conjunto de prueba).
- Capacidad multilingüe en español (es-ES), inglés, francés, alemán y portugués (pt-PT).
- Reconocimiento de preguntas fuera de su ámbito: entrenado para indicar que una cuestión queda fuera de alcance en lugar de improvisar.
- Rechazo de conceptos inventados que suenan plausibles ("no conozco ese concepto") en lugar de fabricar una fórmula.
- Inversión de fórmulas y comprobaciones de coherencia numérica básica ("¿tiene sentido esta cifra?").
- Conversación general heredada del modelo base, con y sin razonamiento, para no perder habilidades generales.
- Compatible con tool calling y function calling en la medida en que lo sea el modelo base Qwen3.5-4B (no verificado en la información disponible para este ajuste).

## Casos de uso

- Formación financiera interna: el modelo actúa como glosario interactivo para empleados junior de banca, consultoría o auditoría, explicando ratios y conceptos contables con fórmulas y ejemplos, gracias a su cobertura de 207 conceptos en cinco idiomas.
- Atención al cliente en entidades financieras: puede resolver dudas conceptuales ("¿qué es el YTM?", "¿en qué se diferencia el ratio cash del quick ratio?") sin dar consejo de inversión, lo que encaja con un primer nivel de soporte informativo.
- Documentación técnica y bases de conocimiento: generación de fichas explicativas de conceptos financieros para wikis internas o manuales de producto, con estructura homogénea (definición, fórmula, ejemplo, caveats).
- Traducción y localización de material financiero: al estar entrenado en es, en, fr, de y pt, puede adaptar explicaciones de conceptos entre esos idiomas manteniendo terminología técnica consistente.
- Asistente de estudio para opositores y estudiantes de CFA o similares: explicaciones razonadas paso a paso de valoración (DCF, CAPM, WACC) y de renta fija (duración, convexidad), con la advertencia de que los cálculos deben verificarse aparte.
- Filtro de alcance en pipelines RAG: al estar entrenado para declarar cuándo una pregunta queda fuera de su ámbito, puede usarse como clasificador previo que derive consultas no financieras a otro modelo o a un humano.
- Despliegue en local para entornos con requisitos de confidencialidad: al distribuirse como GGUF Q8_0 de 4,2 GB, se ejecuta con llama.cpp, Ollama, LM Studio o Jan en hardware de consumo sin enviar datos a la nube.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 207 preguntas de explicación (una por concepto, repartidas entre los cinco idiomas), revisadas por dos evaluadores externos: un modelo comercial (Gemini) y uno local (Qwen4-35B-A3B), con verificación manual de cada respuesta marcada como incorrecta.

| Métrica | Modelo base (Qwen3.5-4B) | finQwen0.5 |
|---|---|---|
| Respuestas incorrectas | 29 | 2 |
| Respuestas completamente correctas | 40 | 123 |
| Preguntas sin responder | 15 | 0 |
| Tiempo total (207 preguntas) | ~110 min | 38 min |

En la revisión con Gemini, finQwen0.5 obtuvo 172 respuestas correctas, 34 con fallos menores (25 de ellos solo gramaticales en francés, alemán o portugués) y 1 incorrecta. Tras la comprobación manual, el autor estima que unas 5 de las 207 respuestas darían al lector una idea equivocada (por ejemplo, un signo invertido en una sorpresa de beneficios negativa, la venta en corto descrita como préstamo del activo, o confusión entre ratio cash y quick ratio). No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q8_0 (archivo de 4,2 GB más overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q8_0; A100 o H100 si se despliega en servidor con mayor concurrencia; RTX 4090, RTX 4080, RTX 3090 o RTX 4070 Ti para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: llama.cpp (probado con la build b11960), Ollama (`ollama run hf.co/Z3NN001/FinQwen3.5-4B-GGUF-8Bits`), LM Studio y Jan. vLLM y TGI no están confirmados para este formato GGUF en la información disponible.
- Parámetros de inferencia recomendados: temperatura 0 (greedy), repetition penalty 1.0, razonamiento activado por defecto y al menos 4.096 tokens nuevos cuando el razonamiento está activo.
- Latencia y throughput: el autor reporta una velocidad aproximadamente tres veces mayor que el modelo base en su conjunto de 207 preguntas (38 min frente a ~110 min), aunque no se especifican tokens por segundo ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finQwen0.5-GGUF (Q8_0) | 4,2 B | no disponible (entrenamiento 8.192) | Finanzas y contabilidad, 5 idiomas | Apache 2.0 | GGUF en Hugging Face; safetensors en repo separado |
| Qwen3.5-4B (base) | 4,2 B | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | ~35 B (MoE, ~3 B activos) | no disponible | Propósito general | no disponible | Usado como evaluador local en la model card |

La comparación directa con alternativas especializadas en finanzas no está disponible en la información proporcionada. El principal punto de referencia es el propio modelo base, frente al cual finQwen0.5 mejora notablemente en el dominio financiero según la evaluación del autor, a costa de un alcance mucho más acotado.

## Limitaciones y advertencias

- Es un explicador, no una calculadora: comete errores aritméticos en ejemplos trabajados; las cifras deben verificarse con calculadora, Python u hoja de cálculo.
- No dispone de datos de mercado ni conoce precios o cifras de empresas actuales.
- No ofrece asesoramiento de inversión; cualquier respuesta debe tratarse como material educativo.
- Fuera de sus 207 conceptos, las respuestas provienen del modelo base sin revisión, por lo que su fiabilidad es menor.
- El autor estima que unas 5 de cada 207 respuestas pueden inducir a error conceptual, pese a las mejoras frente al modelo base.
- La evaluación es interna del autor, con dos evaluadores automáticos y verificación manual, no un benchmark independiente ni estandarizado.
- El conjunto de datos de entrenamiento es sintético y privado, lo que limita la reproducibilidad y la auditoría externa.
- Riesgo de alucinación en preguntas limítrofes o en conceptos no cubiertos, aunque el modelo está entrenado para rechazar conceptos inventados.
- El contexto máximo de entrenamiento es de 8.192 tokens; no se especifica la longitud de contexto efectiva del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos sintéticos deben evaluarse por separado para cumplimiento en producción.
- Es un modelo experimental de 4B pensado como banco de pruebas; el autor prevé aplicar el método a modelos mayores, por lo que su mantenimiento y soporte a largo plazo no están garantizados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Z3NN001/finQwen0.5-GGUF
- Modelo en precisión completa (safetensors): https://huggingface.co/Z3NN001/finQwen0.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante base usada en el entrenamiento: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft

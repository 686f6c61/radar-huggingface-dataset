# Z3NN001/FinQwen3.5-4B-GGUF-8Bits

## Resumen

FinQwen3.5-4B-GGUF-8Bits (también conocido como finQwen0.5) es un modelo especializado en finanzas, inversión y contabilidad desarrollado por Z3NN-AI. Se trata de un ajuste fino mediante LoRA SFT (fusionado en los pesos base) de Qwen3.5-4B, orientado a explicar 207 conceptos financieros fundamentales: ratios como PER, EV/EBITDA, ROE o ROIC, métodos de valoración como DCF, Gordon, CAPM o WACC, instrumentos de renta fija como duración, convexidad o YTM, además de estados financieros, riesgo y finanzas del comportamiento.

El modelo está diseñado como un explicador, no como una calculadora: su función es definir qué es un concepto, qué indica, para qué sirve y cuándo induce a error, no realizar operaciones aritméticas fiables. Emplea un modo de razonamiento interno (etiquetas think, con el razonamiento en inglés) antes de responder en el idioma del usuario, y cubre cinco idiomas: español (es-ES), inglés, francés, alemán y portugués (pt-PT).

Con 4.205.751.296 parámetros totales y distribuido en formato GGUF con cuantización Q8_0 (8 bits, 4,2 GB), está pensado para ejecutarse en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan. Se presenta explícitamente como un banco de pruebas experimental de 4B para un método que se aplicará después a modelos mayores. Su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste LoRA SFT fusionado |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de entrenamiento: 8.192 tokens) |
| Tipos de cuantizacion | Q8_0 (8 bits); safetensors en bf16 en el repo base |
| Idiomas soportados | Espanol (es-ES), ingles, frances, aleman, portugues (pt-PT) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); safetensors en el repositorio de precision completa |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B` (variante instruct) y se entrena mediante LoRA SFT con Unsloth y TRL, con la pérdida calculada únicamente sobre los turnos del asistente y fusionando después el adaptador en los pesos base en bf16. La configuración LoRA emplea r=16, alpha=32, dropout=0 y afecta a las proyecciones q/k/v/o/gate/up/down del modelo de lenguaje, lo que resulta en 21,2 M de parámetros entrenables (0,47 % del total). El entrenamiento se realizó durante 2 épocas (2.220 pasos, batch 1 × 16 de acumulación, lr 2e-4 coseno, 4 % de warm-up, weight decay 0,01, AdamW de 8 bits, longitud máxima 8.192) en una única A100 SXM4 de 40 GB durante aproximadamente 2 horas. La pérdida evolucionó de 0,654 a 0,518 en evaluación sin señales de sobreajuste.

El conjunto de datos es privado y sintético: 17.747 ejemplos de entrenamiento y 495 de validación, aproximadamente 10,3 M de tokens, con un 60 % de trazas de razonamiento y repartido en cinco idiomas. Cada concepto dispone de una tarjeta de referencia verificada contra fuentes públicas (Wikipedia, páginas IAS/IFRS) en cinco idiomas; las trazas de razonamiento fueron redactadas por modelos abiertos locales (Gemma 4 26B-A4B, MiniCPM-V 4.7) y validadas mediante scripts que comprueban idioma, filtraciones de contexto, cifras que deben provenir de la tarjeta y signos de comparación. El dataset incluye además relaciones entre conceptos, inversiones de fórmulas, comprobaciones de coherencia numérica, formatos de respuesta, trampas de conceptos inventados, rechazos de asesoramiento personal, identidad y conversación general respondida por el propio modelo base. Las preguntas de evaluación del usuario nunca forman parte del entrenamiento. Un detalle relevante: la primera versión de entrenamiento aprendió errores de datos (signos invertidos por una regex de decodificación restringida que no podía escribir el símbolo menor que, y nueve tarjetas de referencia con fallos), que se corrigieron y motivaron un reentrenamiento; una variante con DPO se probó y se descartó por no aportar mejoras.

## Capacidades

- Explicación de 207 conceptos financieros, de inversión y contabilidad: definición, utilidad, fórmula, ejemplo trabajado y advertencias sobre cuándo el concepto induce a error.
- Razonamiento previo a la respuesta (etiquetas think, razonamiento en inglés) con una mediana de aproximadamente 330 palabras y un máximo de unas 650 en el conjunto de prueba de 207 preguntas.
- Respuesta en el idioma del usuario entre los cinco soportados: español, inglés, francés, alemán y portugués.
- Rechazo entrenado de conceptos inventados que suenan plausibles, respondiendo que no conoce el concepto en lugar de fabricar una fórmula.
- Reconocimiento de preguntas fuera de su ámbito, indicando explícitamente que quedan fuera de su alcance.
- Inversión de fórmulas y comprobaciones de coherencia numérica ("¿tiene sentido esta cifra?").
- Conversación general y multi-turno heredada del modelo base, incluyendo conversación con y sin modo de razonamiento.
- No dispone de tool calling ni function calling documentado en la información disponible.
- No dispone de visión, audio ni otras modalidades.
- No ofrece asesoramiento de inversión ni datos de mercado.

## Casos de uso

- Formación financiera interna: el modelo actúa como enciclopedia de conceptos para equipos junior de banca, consultoría o corporate finance, explicando ratios y métodos de valoración con definición, fórmula y ejemplo en el idioma del empleado.
- Atención al cliente en entidades financieras: resolución de dudas conceptuales de usuarios (qué es el YTM, qué mide el ROIC) en conversaciones multi-turno, con la ventaja de que el modelo rechaza conceptos inventados en lugar de improvisar respuestas.
- Soporte a analistas en la fase de documentación: generación de borradores explicativos de métricas y metodologías para informes internos o materiales de formación, que después revisa un analista humano.
- Asistente de estudio para certificaciones (CFA, FRM, EFA): explicación de conceptos y comprobación de si una cifra concreta tiene sentido, con la advertencia de que los cálculos deben hacerse aparte.
- Localización de contenido financiero: al cubrir cinco idiomas, permite generar explicaciones equivalentes de un mismo concepto para materiales multilingües, con revisión posterior de nativos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en 4,2 GB con llama.cpp u Ollama, puede integrarse en estaciones de trabajo sin enviar consultas a servicios externos, algo relevante en banca y auditoría.
- Filtro de conceptos erróneos en herramientas de educación financiera: el modelo está entrenado para detectar conceptos inventados, lo que permite usarlo como capa de validación semántica en plataformas de contenido educativo.

## Benchmarks y rendimiento

La model card reporta una evaluación con 207 preguntas (una por concepto, repartidas entre los cinco idiomas) centrada en explicaciones, sin cálculos. Dos revisores externos, un modelo comercial (Gemini) y uno local (Qwen4-35B-A3B), comprobaron cada respuesta de forma independiente, y las marcadas como incorrectas se revisaron a mano.

| Metrica | finQwen0.5 | Qwen3.5-4B (base) |
|---|---|---|
| Respuestas incorrectas (207 preguntas) | 2 | 29 (93 % menos) |
| Respuestas totalmente correctas | 123 | 40 (3× mas) |
| Preguntas sin responder | 0 | 15 |
| Tiempo total de la prueba | ~38 min | ~110 min (unas 3× mas lento) |
| Veredicto de Gemini | 172 correctas, 34 menores (25 solo gramatica en fr/de/pt), 1 incorrecta | No disponible |
| Tras revision manual | ~5 de 207 darian una idea erronea al aprendiz | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB con la cuantización Q8_0 (archivo de 4,2 GB más overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 lo ejecutan con holgura. En entornos profesionales, una A100 o H100 no son necesarias para inferencia y quedarían sobredimensionadas.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (convertido con la build b11960), Ollama (`ollama run hf.co/Z3NN001/FinQwen3.5-4B-GGUF-8Bits`), LM Studio y Jan.
- Configuración recomendada: temperatura 0 (greedy), repetition penalty 1,0, razonamiento activado y al menos 4.096 tokens nuevos cuando el modo de razonamiento está activo.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que la prueba de 207 preguntas tardó unos 38 minutos frente a unos 110 del modelo base, lo que supone aproximadamente tres veces más rápido en ese escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| FinQwen3.5-4B (este modelo) | 4,2 B | No disponible (entrenamiento a 8.192) | Explicador financiero, 5 idiomas | Apache 2.0 | GGUF Q8_0, safetensors |
| Qwen3.5-4B (base) | 4,2 B | No disponible | Proposito general, instruct | Apache 2.0 (segun modelo base) | safetensors, GGUF |
| Gemma 4 26B-A4B | 26 B (MoE, ~4 B activos) | No disponible | Proposito general, usado como generador de datos | No disponible en la informacion | No disponible |
| Qwen4-35B-A3B | 35 B (MoE, ~3 B activos) | No disponible | Proposito general, usado como evaluador | No disponible en la informacion | No disponible |

La comparación directa más relevante es con el modelo base Qwen3.5-4B, sobre el que la model card reporta mejoras sustanciales en el dominio financiero (de 29 a 2 respuestas incorrectas y de 40 a 123 respuestas totalmente correctas en el conjunto de 207 preguntas). No se dispone de datos de benchmarks estandar que permitan comparar con otros modelos financieros de tamaño similar.

## Limitaciones y advertencias

- El modelo es un explicador, no una calculadora: comete errores aritméticos en ejemplos trabajados, por lo que los cálculos deben verificarse con Python, una hoja de cálculo o una calculadora real.
- No ofrece asesoramiento de inversión y no dispone de datos de mercado: desconoce precios actuales y cifras de empresas.
- Sesgos conocidos: no documentados explícitamente en la información disponible; al derivar de un modelo base de propósito general, puede heredar sesgos de este.
- Riesgo de alucinación: fuera de sus 207 conceptos, cualquier contenido adicional proviene del modelo base sin revisión. La evaluación manual detectó que aproximadamente 5 de 207 respuestas podrían dar una idea errónea al aprendiz (signo invertido en una sorpresa de beneficios negativa, venta en corto descrita como préstamo del activo, confusión entre cash ratio y quick ratio, y una contradicción no detallada).
- Limitaciones de idioma: aunque cubre cinco idiomas, 25 de las 34 respuestas calificadas como menores por Gemini eran únicamente deslices gramaticales en francés, alemán o portugués, lo que sugiere una calidad lingüística inferior en esos idiomas frente al español y el inglés.
- El modelo es experimental y se presenta como banco de pruebas de 4B para un método que se aplicará a modelos mayores; no debe tratarse como un producto final validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3.5-4B y las condiciones de los datos sintéticos, que son privados.
- El conjunto de datos de entrenamiento es privado y sintético, generado por modelos locales, lo que limita la auditabilidad externa de su calidad.
- La longitud de contexto efectiva no está documentada; el entrenamiento usó 8.192 tokens como máximo, por lo que contextos mayores no están garantizados.
- En producción, conviene limitar el uso a consultas dentro de los 207 conceptos y añadir una capa de verificación para cualquier cifra o recomendación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z3NN001/FinQwen3.5-4B-GGUF-8Bits
- Repositorio de precisión completa (safetensors): https://huggingface.co/Z3NN001/finQwen0.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante base usada en entrenamiento: https://huggingface.co/unsloth/Qwen3.5-4B
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.

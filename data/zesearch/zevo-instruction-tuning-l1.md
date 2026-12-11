# Zesearch/Zevo-Instruction-Tuning-L1

## Resumen

Zevo-Instruction-Tuning-L1 es un modelo de lenguaje de 32.233.522.176 parámetros (aproximadamente 32,2 mil millones) desarrollado por Zesearch mediante un proceso que el autor denomina "evolución autónoma de modelos" en nivel de autonomía L1. Se trata de un ajuste fino por supervisión (SFT) sobre el modelo base allenai/Olmo-3-1125-32B, orientado a generación de texto conversacional e instrucciones. El checkpoint publicado es el seleccionado por validación dentro de la iteración 3, no necesariamente el último entrenado.

El modelo resuelve el problema de adaptar un modelo base de gran tamano a tareas de seguimiento de instrucciones y conversación mediante SFT, con resultados que en el conjunto de test alcanzan un promedio de 48,18 %, frente a un 27,17 % del baseline inicial y un 48,37 % de la referencia humana de entrenamiento. Es relevante porque documenta de forma pública el proceso de entrenamiento (journal de la ejecución) y porque parte de un modelo base abierto como Olmo 3, lo que facilita la reproducibilidad.

La arquitectura subyacente es la del modelo Olmo 3 de AllenAI, un transformer decoder-only de 32 mil millones de parámetros. La información disponible no detalla la longitud de contexto ni la composición exacta del dataset de SFT. La licencia es Apache 2.0, aunque el uso queda sujeto también a los términos del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de allenai/Olmo-3-1125-32B) |
| Parámetros totales | 32.233.522.176 (~32,2 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en allenai/Olmo-3-1125-32B, un transformer decoder-only de 32 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino supervisado (SFT) en la iteración 3 de la ejecución identificada con el ID `0d6cc735-2c10-4900-a505-55736f2be583`. El autor indica que los detalles de ejecución (método, datos de entrenamiento) fueron elegidos por el sistema Zevo dentro de un proceso de evolución autónoma de nivel L1, mientras que la elección de modelo base, método de entrenamiento y datos fue especificada por el usuario.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas adicionales como RLHF o DPO. El checkpoint publicado es el retenido y seleccionado por validación, y los resultados de test se evaluaron de forma independiente sin usarse para la selección del checkpoint. El release contiene pesos de inferencia, tokenizer, ficheros de configuración y metadatos de evaluación, pero excluye el estado del optimizador y los logs internos de ejecución.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Seguimiento de instrucciones, con resultados destacados en IFEval (86,14 %) y en pruebas estrictas de instrucciones verificables (78,60 %).
- Razonamiento matemático: GSM8K (94,39 % en validación), MATH (74,41 % en test), aunque con rendimiento bajo en competición (AIME 2024 y 2025 al 10,00 %).
- Razonamiento general: ARC Challenge (91,97 % en validación), BigBenchHard (60,64 % en test), AGIEval English (73,49 %).
- Generación de código: HumanEval+ (77,44 %), MBPP+ (63,49 %), LiveCodeBench v3 (33,50 %), CodeContests (10,00 %).
- Conocimiento factual: MMLU (79,93 % en test), OpenBookQA (89,56 % en validación), GPQA Main (44,42 %).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el modelo se entrenó con SFT y no se mencionan modos de pensamiento ni etiquetas think.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional en inglés: el modelo puede gestionar diálogos multi-turno con un rendimiento razonable en pruebas de chat (AlpacaEval LC 52,65 % con GPT-4.1 como juez), adecuado para prototipos de atención al cliente en inglés.
- Generación de código asistida: con HumanEval+ al 77,44 % y MBPP+ al 63,49 %, puede integrarse en entornos de desarrollo para autocompletar funciones y resolver problemas de programación de dificultad media.
- Resolución de problemas matemáticos de nivel escolar: GSM8K al 94,39 % lo hace útil para tutores automáticos y generación de ejercicios resueltos paso a paso.
- Evaluación de instrucciones y formato: su alto rendimiento en IFEval (86,14 %) permite usarlo para generar respuestas que respeten restricciones estrictas de formato, longitud y estructura en pipelines de datos.
- Investigación sobre evolución autónoma de modelos: al publicarse el journal de la ejecución, sirve como caso de estudio reproducible para investigar procesos de ajuste fino automatizados.
- Generación de datos sintéticos de instrucciones: puede emplearse para producir pares instrucción-respuesta en inglés que alimenten otros procesos de SFT, dado su buen seguimiento de instrucciones.
- Razonamiento sobre conocimiento general: con MMLU al 79,93 % y AGIEval English al 73,49 %, es adecuado para tareas de pregunta-respuesta sobre conocimiento enciclopédico en inglés.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). Validación y test usan conjuntos distintos y no deben compararse como intercambiables.

| Benchmark | Split | Puntuación (%) |
|---|---|---|
| MATH-Hard | Validación | 51,37 |
| GSM8K | Validación | 94,39 |
| ARC Challenge | Validación | 91,97 |
| FOLIO | Validación | 63,24 |
| CodeContests | Validación | 10,00 |
| MBPP | Validación | 58,43 |
| Verifiable IF (strict) | Validación | 78,60 |
| Length & Structure (strict) | Validación | 70,67 |
| OpenBookQA | Validación | 89,56 |
| MMLU Validation | Validación | 79,14 |
| Dolly (win rate) | Validación | 67,03 |
| Multi-turn Context (win rate) | Validación | 49,20 |
| MATH | Test | 74,41 |
| AIME 2024 | Test | 10,00 |
| AIME 2025 | Test | 10,00 |
| OMEGA | Test | 17,87 |
| BigBenchHard | Test | 60,64 |
| ZebraLogic | Test | 26,80 |
| AGIEval English | Test | 73,49 |
| HumanEval+ | Test | 77,44 |
| MBPP+ | Test | 63,49 |
| IFEval | Test | 86,14 |
| IFBench | Test | 31,33 |
| MMLU | Test | 79,93 |
| PopQA | Test | 28,77 |
| GPQA Main | Test | 44,42 |
| AlpacaEval LC (GPT-4.1) | Test | 52,65 |
| LiveCodeBench v3 | Test | 33,50 |

Promedios de suite: validación 66,97 %; test 48,18 %; baseline inicial de test 27,17 %; referencia humana de test 48,37 %.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en FP16/BF16, aproximadamente 64 GB solo para los pesos (el repo ocupa 64,5 GB); con cuantización a 8 bits, en torno a 32-34 GB; a 4 bits, alrededor de 16-18 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16 sin cuantizar; una RTX 4090 (24 GB) solo sería viable con cuantización a 4 bits y posible offload.
- Cabe en GPU de consumo: posiblemente en RTX 4090 o RTX 3090 con cuantización agresiva (4 bits) y gestión cuidadosa de memoria; no se garantiza sin cuantizaciones publicadas.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible, aunque al ser un transformer estándar podrían ser compatibles previa conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zevo-Instruction-Tuning-L1 | ~32,2 B | no disponible | Apache 2.0 | SFT sobre Olmo-3-1125-32B; MMLU 79,93; IFEval 86,14 |
| allenai/Olmo-3-1125-32B (base) | ~32 B | no disponible | no disponible en esta ficha | Modelo base sin ajuste de instrucciones |
| Referencia humana de entrenamiento (Zevo) | no disponible | no disponible | no disponible | Promedio test 48,37 frente a 48,18 del modelo |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Sesgos: el autor advierte que las salidas pueden ser incorrectas o sesgadas; no se documentan sesgos específicos.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; el bajo rendimiento en PopQA (28,77 %) sugiere debilidad en conocimiento factual de entidades poco frecuentes.
- Contexto e idioma: solo se declara soporte de inglés; la longitud de contexto no está documentada, lo que limita la planificación de aplicaciones con ventanas largas.
- Razonamiento matemático de competición: AIME 2024 y 2025 al 10,00 % y OMEGA al 17,87 % indican poca fiabilidad en problemas de alta dificultad.
- Código en competición: CodeContests al 10,00 % y LiveCodeBench v3 al 33,50 % muestran limitaciones en programación compleja.
- Restricciones de licencia: Apache 2.0, pero el uso está sujeto también a la licencia y términos del modelo base allenai/Olmo-3-1125-32B; conviene revisarlos antes de uso comercial.
- Uso previsto: liberado para investigación sobre evolución autónoma de modelos; las puntuaciones describen la suite de evaluación reportada y no garantizan fiabilidad en entradas arbitrarias.
- Producción: al ser un modelo de investigación con 245 descargas y sin documentación de tool calling ni contexto, requiere validación adicional antes de desplegarlo en entornos productivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Instruction-Tuning-L1
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
- Ejecución pública (journal y historial de entrenamiento): https://console.zevoai.dev/runs/0d6cc735-2c10-4900-a505-55736f2be583?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Instruction Tuning: https://huggingface.co/collections/Zesearch/zevo-instruction-tuning-6b14ab4ee43bb49d959e0f39

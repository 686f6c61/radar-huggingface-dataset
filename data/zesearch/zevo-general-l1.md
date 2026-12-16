# Zesearch/Zevo-General-L1

## Resumen

Zevo-General-L1 (publicado en el Hub como `Zesearch/Zevo-General-L1`) es un modelo de lenguaje de 32.233.522.176 parametros (~32,2 B) obtenido por ajuste fino supervisado (SFT) sobre `allenai/Olmo-3-1125-32B`. Lo publica Zesearch dentro de su linea Zevo, un marco de "evolucion autonoma de modelos" en el que el sistema elige detalles de ejecucion (iteraciones, configuracion de entrenamiento) mientras el usuario fija el modelo base, el metodo y los datos. La ficha corresponde al punto de control seleccionado por validacion de la iteracion 3, no necesariamente al ultimo entrenado.

El modelo esta orientado a generacion de texto conversacional e instrucciones en ingles, con pesos completos en formato `safetensors` y plantilla de chat propia incluida en el repositorio. Su relevancia es doble: por un lado, es un ajuste de instrucciones sobre una base abierta de 32 B con licencia Apache 2.0; por otro, documenta de forma trazable el proceso de seleccion de checkpoints (con ID de ejecucion publico, diario de entrenamiento y metadatos de evaluacion), algo poco habitual en modelos ajustados.

Los resultados publicados muestran un promedio de suite de validacion de 66,97 % y de test de 48,18 %, frente a una linea base inicial de 27,17 % y una referencia humana de 48,37 % en el conjunto de test. El rendimiento es solido en matemáticas escolares (GSM8K 94,39 %) y conocimiento general (MMLU 79,93 %), pero cae mucho en tareas de competicion (CodeContests 10,00 %, AIME 2024/2025 10,00 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3; detalles internos no disponibles) |
| Parametros totales | 32.233.522.176 (~32,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (sujeta ademas a la licencia del modelo base) |
| Formato de pesos | Safetensors (repositorio de 64,5 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por SFT de `allenai/Olmo-3-1125-32B`, un transformer decoder-only de ~32,2 B de parametros. La model card no detalla la arquitectura interna de OLMo 3 (atencion, posiciones, normalizacion) ni la composicion del dataset de SFT; solo indica que el metodo de la etapa seleccionada es SFT y que se trata de la iteracion 3 de la ejecucion `0d6cc735-2c10-4900-a505-55736f2be583`.

No se documentan fases de RLHF, DPO ni recompensa basada en preferencias. El checkpoint publicado es el retenido y seleccionado por validacion, y la evaluacion de test se realizo de forma independiente sin usarse para la seleccion. El repositorio incluye pesos de inferencia, tokenizador, ficheros de configuracion y metadatos de evaluacion; excluye estado del optimizador y registros internos de ejecucion. Se menciona una innovacion metodologica (evolucion autonoma a nivel L1 con seleccion de checkpoints trazable), pero no innovaciones arquitectonicas.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Razonamiento y resolucion de problemas: ARC Challenge 91,97 %, FOLIO 63,24 %, BigBenchHard 60,64 % en validacion/test.
- Matematicas: GSM8K 94,39 % y MATH 74,41 %; bajo rendimiento en problemas de competicion (AIME 10,00 %).
- Generacion de codigo: HumanEval+ 77,44 %, MBPP+ 63,49 %, LiveCodeBench v3 33,50 %.
- Seguimiento de instrucciones: IFEval 86,14 %, Verifiable IF estricto 78,60 %, Length & Structure estricto 70,67 %.
- Conocimiento factual y cientifico: MMLU 79,93 %, OpenBookQA 89,56 %, GPQA Main 44,42 %.
- Conversacion multi-turno: evaluado con Multi-turn Context (49,20 % de tasa de victoria frente a referencia).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el benchmark Multi-turn Context es el unico indicio.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es `text-generation`.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en ingles: el modelo esta ajustado por SFT con plantilla de chat incluida, lo que permite desplegar dialogos multi-turno con system prompt; su tasa de victoria de 67,03 % en Dolly y 52,65 % en AlpacaEval LC lo situa como base razonable para prototipos de asistente.
- Resolucion de problemas matematicos de nivel escolar y universitario basico: con GSM8K al 94,39 % y MATH al 74,41 %, es adecuado para tutoria automatica y generacion de ejercicios resueltos paso a paso en ese rango de dificultad.
- Generacion de codigo asistida en entornos de desarrollo: HumanEval+ 77,44 % y MBPP+ 63,49 % permiten autocompletado y generacion de funciones; para tareas de competicion o algoritmia avanzada el rendimiento (CodeContests 10,00 %, LiveCodeBench 33,50 %) es insuficiente.
- Evaluacion de pipelines de instrucciones: los benchmarks estrictos de seguimiento de instrucciones (Verifiable IF 78,60 %, Length & Structure 70,67 %) lo hacen util para validar restricciones de formato y longitud en sistemas de generacion controlada.
- Investigacion sobre evolucion autonoma de modelos: el modelo se publica explicitamente para reproducir y estudiar el marco Zevo, con ID de ejecucion, diario de entrenamiento y metadatos de evaluacion accesibles publicamente.
- Clasificacion y respuesta sobre conocimiento general en ingles: MMLU 79,93 % y OpenBookQA 89,56 % lo hacen viable para tareas de QA factual en dominios generales, siempre con verificacion posterior.
- Base para ajustes adicionales: al ser un checkpoint SFT con licencia Apache 2.0 y pesos completos en safetensors, puede servir como punto de partida para fine-tuning especifico de dominio.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; validacion y test usan conjuntos distintos y no son intercambiables).

| Metrica | Valor (%) |
|---|---:|
| Promedio suite validacion | 66,97 |
| Promedio suite test | 48,18 |
| Linea base inicial test (comparacion del paper) | 27,17 |
| Referencia humana test (comparacion del paper) | 48,37 |

Validacion:

| Benchmark | Valor (%) |
|---|---:|
| Math · MATH-Hard | 51,37 |
| Math · GSM8K | 94,39 |
| Reasoning · ARC Challenge | 91,97 |
| Reasoning · FOLIO | 63,24 |
| Coding · CodeContests | 10,00 |
| Coding · MBPP | 58,43 |
| Instruction Following · Verifiable IF (strict) | 78,60 |
| Instruction Following · Length & Structure (strict) | 70,67 |
| Knowledge · OpenBookQA | 89,56 |
| Knowledge · MMLU Validation | 79,14 |
| Chat · Dolly (tasa de victoria frente a referencia) | 67,03 |
| Chat · Multi-turn Context (tasa de victoria frente a referencia) | 49,20 |

Test:

| Benchmark | Valor (%) |
|---|---:|
| Math · MATH | 74,41 |
| Math · AIME 2024 | 10,00 |
| Math · AIME 2025 | 10,00 |
| Math · OMEGA | 17,87 |
| Reasoning · BigBenchHard | 60,64 |
| Reasoning · ZebraLogic | 26,80 |
| Reasoning · AGIEval English | 73,49 |
| Coding · HumanEval+ | 77,44 |
| Coding · MBPP+ | 63,49 |
| Instruction Following · IFEval | 86,14 |
| Instruction Following · IFBench | 31,33 |
| Knowledge · MMLU | 79,93 |
| Knowledge · PopQA (coincidencia de subcadena de alias) | 28,77 |
| Knowledge · GPQA Main | 44,42 |
| Chat · AlpacaEval LC (GPT-4.1) | 52,65 |
| Coding · LiveCodeBench v3 | 33,50 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible; la unica referencia es la linea base inicial (27,17 %) y la referencia humana (48,37 %) del articulo citado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano, 32,2 B en FP16/BF16 ocupan aproximadamente 64 GB de pesos; en cuantizacion de 8 bits rondaria 32 GB y en 4 bits unos 16-18 GB, pero no se confirman formatos cuantizados publicados.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo en precision completa requiere configuraciones multi-GPU (por ejemplo, 2x A100 80 GB o 2x H100 80 GB) o una unica GPU de 80 GB con cuantizacion.
- GPU de consumo: en precision completa no cabe en GPU de consumo. En cuantizacion 4 bits podria caber en tarjetas de 24 GB (RTX 3090/4090), pero el autor no publica pesos GGUF ni cuantizaciones verificadas.
- Opciones de despliegue: la model card solo documenta carga con `transformers` + `accelerate` (`device_map="auto"`, `torch_dtype="auto"`). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. Como referencia estructural, el modelo base `allenai/Olmo-3-1125-32B` pertenece a la familia OLMo 3 de AI2 (32 B, licencia Apache 2.0, pesos abiertos); no se dispone de datos de contexto, rendimiento ni cuantizaciones de ese modelo base en la informacion proporcionada para construir una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zevo-General-L1 | 32,2 B | No disponible | Apache 2.0 | Pesos completos en HF |
| allenai/Olmo-3-1125-32B (base) | 32,2 B (heredado) | No disponible | Apache 2.0 (segun model card) | Pesos completos en HF |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evaluacion ni declaracion de capacidades multilingues.
- Riesgo de alucinacion: la model card advierte explicitamente de que las puntuaciones describen la suite evaluada y no garantizan fiabilidad en entradas arbitrarias; las salidas pueden ser incorrectas o sesgadas.
- Brecha grande entre validacion (66,97 %) y test (48,18 %): indica sobreajuste al conjunto de validacion o diferencias de dificultad entre conjuntos; conviene no extrapolar los mejores numeros.
- Rendimiento muy bajo en tareas de competicion: CodeContests 10,00 %, AIME 2024 y 2025 10,00 %, OMEGA 17,87 %, ZebraLogic 26,80 %, IFBench 31,33 % y PopQA 28,77 %. No es adecuado para razonamiento avanzado ni para QA de entidades raras.
- La comparacion con "referencia humana" (48,37 %) se refiere a un checkpoint de referencia disenado por humanos, no a precision humana, y puede implicar modelos base distintos.
- Licencia Apache 2.0, pero sujeta a la licencia y terminos del modelo base `allenai/Olmo-3-1125-32B`; revisar condiciones antes de uso comercial.
- El modelo esta liberado para investigacion sobre evolucion autonoma de modelos; no hay garantias de robustez en produccion.
- No se documentan soporte de tool calling, agentes, vision ni modo de razonamiento extendido.
- El checkpoint publicado es el seleccionado por validacion de la iteracion 3, no necesariamente el de mejor rendimiento en test.
- No se publican pesos cuantizados ni guias de despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-General-L1
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
- Paper: https://arxiv.org/pdf/2612.22933
- Ejecucion publica (consola Zevo): https://console.zevoai.dev/runs/0d6cc735-2c10-4900-a505-55736f2be583?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Instruction Tuning: https://huggingface.co/collections/Zesearch/zevo-instruction-tuning-6b14ab4ee43bb49d959e0f39

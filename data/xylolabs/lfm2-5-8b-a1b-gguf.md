# Xylolabs/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B-GGUF es la version cuantizada en formato GGUF del modelo LFM2.5-8B-A1B de LiquidAI, publicada por Xylolabs el 20 de diciembre de 2026. Se trata de un modelo de generacion de texto de tipo MoE (Mezcla de Expertos) con 8,3 mil millones de parametros totales y 1,5 mil millones activos, disenado especificamente para despliegue en dispositivo (on-device) y para tareas de asistente personal con encadenamiento de llamadas a herramientas.

El modelo base emplea una arquitectura hibrida con 24 capas (18 capas convolucionales con doble compuerta y 6 capas de atencion con consultas agrupadas, GQA), un presupuesto de entrenamiento de 38 billones de tokens y una ventana de contexto de 128.000 tokens. La version GGUF de Xylolabs anade cuantizaciones de 2 a 8 bits con calibracion imatrix, lo que permite ejecutar el modelo en GPU de consumo y en CPU mediante llama.cpp.

Su relevancia radica en combinar un rendimiento competitivo con modelos de mayor tamano en tareas de instruccion y agenticas, con una velocidad de inferencia destacada en su clase y soporte de primer dia en llama.cpp, MLX, vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 18 capas convolucionales con doble compuerta + 6 capas GQA (consultas agrupadas) |
| Parametros totales | 8,3 mil millones (8.467.856.832 segun metadatos del Hub) |
| Parametros activos | 1,5 mil millones |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K (calibracion imatrix) |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues y espanol |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

LFM2.5-8B-A1B es un modelo de solo texto con arquitectura hibrida MoE. De las 24 capas totales, 18 son capas convolucionales con doble compuerta y 6 son capas de atencion con consultas agrupadas (GQA). El vocabulario tiene 128.000 tokens. El entrenamiento del modelo base cubre un presupuesto de 38 billones de tokens y se completa con una fase de ajuste mediante aprendizaje por refuerzo (RL), segun indica la model card del modelo base. No se detalla la composicion exacta del dataset de entrenamiento ni si se empleo RLHF o DPO especificamente.

La cuantizacion publicada por Xylolabs es una version GGUF con calibracion imatrix derivada del checkpoint `dd83f5cb02` de LiquidAI/LFM2.5-8B-A1B. Se ofrecen diez niveles de cuantizacion, desde Q8_0 (9,01 GB) hasta Q2_K (3,37 GB). Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M, Q3_K_S y Q2_K) estan marcadas como destinadas a entornos con memoria limitada.

## Capacidades

- Generacion de texto en diez idiomas (ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues y espanol).
- Razonamiento de proposito general y seguimiento de instrucciones complejas.
- Encadenamiento de llamadas a herramientas (tool calling) y soporte de agentes.
- Razonamiento de multiples pasos (multi-step reasoning).
- Modelo de solo texto: sin capacidades de vision ni audio.
- Compatible con endpoints y con el ecosistema llama.cpp.
- Parametros de generacion recomendados: temperatura 0,2, top_k 80, penalizacion de repeticion 1,05.

## Casos de uso

- Asistente personal en dispositivo: el modelo puede ejecutarse en portatiles y estaciones de trabajo con GPU de consumo gracias a las cuantizaciones de 4 a 6 bits, manteniendo conversaciones multi-turno con contexto de hasta 128.000 tokens.
- Automatizacion de tareas con agentes: al soportar tool calling y razonamiento multi-paso, puede orquestar cadenas de llamadas a funciones (busqueda, calculo, acceso a APIs) en flujos de trabajo complejos.
- Generacion de codigo en pipelines de CI/CD: su capacidad de seguir instrucciones complejas y encadenar herramientas permite integrarlo como asistente de revision o generacion de codigo en automatizaciones de desarrollo.
- Atencion al cliente multilingue: con soporte de diez idiomas y contexto largo, puede gestionar conversaciones con historial extenso y usuarios de distintos idiomas.
- Procesamiento de documentos largos en local: la ventana de 128.000 tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos sin salir del dispositivo.
- Prototipado rapido en investigacion: su despliegue sencillo con llama.cpp y las cuantizaciones de 2 a 8 bits permiten experimentar con el modelo en entornos de pocos recursos.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (divergencia KL respecto a BF16 y coincidencia Top-1) medidas con llama.cpp (version b13270, `-ngl 99`) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9,01 GB | 0,02599 | 0,02713 | 0,01693 | 0,02335 | 94,02% | 7/7 |
| Q6_K | 7,13 GB | 0,02903 | 0,02842 | 0,01911 | 0,02552 | 93,56% | 7/7 |
| Q5_K_M | 6,45 GB | 0,03700 | 0,03550 | 0,02237 | 0,03163 | 92,80% | 7/7 |
| Q5_K_S | 6,10 GB | 0,04050 | 0,03760 | 0,02556 | 0,03455 | 92,36% | 6/7 |
| Q4_K_M | 5,46 GB | 0,05426 | 0,05405 | 0,04040 | 0,04957 | 90,40% | 6/7 |
| Q4_K_S | 5,15 GB | 0,06347 | 0,06842 | 0,04685 | 0,05958 | 89,73% | 7/7 |
| IQ4_XS | 4,83 GB | 0,07437 | 0,05991 | 0,05708 | 0,06379 | 89,05% | 7/7 |
| Q3_K_M | 4,38 GB | 0,12642 | 0,10229 | 0,10580 | 0,11150 | 85,39% | 7/7 |
| Q3_K_S | 4,04 GB | 0,15861 | 0,12499 | 0,13119 | 0,13826 | 83,61% | 7/7 |
| Q2_K | 3,37 GB | 0,29477 | 0,22801 | 0,27240 | 0,26506 | 77,55% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card cita el indice AA-Omniscience de Artificial Analysis, pero no incluye las cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,37 GB (Q2_K) a 9,01 GB (Q8_0), aproximadamente, segun el tamano de archivo publicado para cada cuantizacion.
- Cabe en GPU de consumo: las cuantizaciones Q4_K_M (5,46 GB) y Q5_K_M (6,45 GB) caben en tarjetas de 8 GB; Q6_K (7,13 GB) y Q8_0 (9,01 GB) requieren 10 GB o mas. La cuantizacion Q2_K (3,37 GB) y Q3_K_S (4,04 GB) caben en GPU de 4-6 GB o en CPU.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el modelo esta disenado para despliegue en dispositivo con soporte de llama.cpp, MLX, vLLM y SGLang.
- Opciones de despliegue: llama.cpp (llama-cli, con `-ngl 99` segun la medicion publicada), MLX, vLLM y SGLang.
- Latencia y throughput: la model card del modelo base afirma que es el mas rapido de su clase tanto en CPU como en GPU, pero no se proporcionan cifras concretas de latencia o throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-GGUF | 8,3B | 1,5B | 128.000 | LFM Open License v1.0 | Hugging Face (GGUF) |
| LFM2.5-8B-A1B-Base | 8,3B | 1,5B | 128.000 | LFM Open License v1.0 | Hugging Face (base no ajustado) |

La informacion disponible no incluye otros modelos comparables de la misma categoria. No se dispone de datos de benchmarks de tareas para establecer comparativas de rendimiento.

## Limitaciones y advertencias

- Modelo de solo texto: no soporta entrada de imagenes ni audio.
- La cuantizacion degrada la precision: las cuantizaciones por debajo de 4,5 bits (Q3_K_M, Q3_K_S, Q2_K) muestran un KL medio notablemente superior (0,11 a 0,27) y una coincidencia Top-1 inferior (77,55% a 85,39%), por lo que pueden producir mas alucinaciones.
- Riesgo de alucinacion: la model card menciona explicitamente que el indice AA-Omniscience penaliza las alucinaciones, lo que indica que el modelo puede generar contenido incorrecto con confianza.
- Restricciones de licencia: la licencia LFM Open License v1.0 es de tipo "other" (no Apache/MIT); deben revisarse los terminos de `LICENSE` para uso comercial y redistribucion.
- La cuantizacion IQ4_XS, Q3_K_M, Q3_K_S y Q2_K estan marcadas como destinadas a entornos con memoria limitada.
- El repositorio ocupa 55,9 GB por contener todas las cuantizaciones; la descarga individual de un solo archivo es posible pero debe seleccionarse la variante adecuada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base pre-entrenado: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Blog de LiquidAI sobre LFM2.5-8B-A1B: https://www.liquid.ai/blog/lfm2-5-8b-a1b
- Playground: https://playground.liquid.ai/
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- LEAP: https://leap.liquid.ai/
- Discord de LiquidAI: https://discord.com/invite/liquid-ai
- Informe de benchmarks de la cuantizacion: BENCHMARKS.md (en el repositorio)
- CSV de precision por tamano: accuracy-by-size.csv (en el repositorio)
- Articulos citados en las etiquetas: arxiv:2511.23404, arxiv:2607.15232

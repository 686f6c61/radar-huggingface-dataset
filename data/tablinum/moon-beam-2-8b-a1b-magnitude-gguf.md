# tablinum/Moon-Beam-2-8B-A1B-Magnitude-GGUF

## Resumen

Moon-Beam-2-8B-A1B-Magnitude-GGUF es una cuantizacion en Q4_K_M de un solo fichero (4,92 GB) del modelo Moon-Beam 2, un transformer de mezcla de expertos (MoE) de 8.000 millones de parametros con unos 1.000 millones activos por token, publicado por tablinum. El modelo base tablinum/Moon-Beam-2-8B-A1B esta orientado a conversaciones de contexto muy largo: declara una ventana de 3.145.728 tokens con extension mediante YaRN y un mecanismo de capas de atencion latente combinadas con capas recurrentes (arquitectura denominada BailingMoE3 en la documentacion).

El fichero no es un GGUF estandar: modifica la forma de dos tipos de tensores para que los lea el motor Magnitude, de modo que no es compatible con llama.cpp, LM Studio ni terrabeam. Ademas, ninguna version publicada de Magnitude soporta todavia la arquitectura, por lo que el modelo solo se ha verificado con una compilacion de desarrollo y solo en CPU. La relevancia del modelo radica en el enfoque experimental de tablinum sobre memoria de contexto largo mediante un "session ledger" externo al modelo, con resultados publicados en el conjunto de datos Staircase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) BailingMoE3: 6 capas de atencion latente y 18 capas recurrentes |
| Parametros totales | 7.898.504.608 (~7,9B) |
| Parametros activos | ~1B por token |
| Longitud de contexto | 3.145.728 tokens (extension YaRN) |
| Tipos de cuantizacion | Q4_K_M (unica variante en este repositorio) |
| Idiomas soportados | Ingles (etiqueta de idioma: en) |
| Licencia | MIT |
| Formato de pesos | GGUF modificado (layout propio para el motor Magnitude) |
| Tamano del fichero | 4,92 GB (un solo archivo) |
| Modelo base | tablinum/Moon-Beam-2-8B-A1B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Moon-Beam 2 es un transformer MoE con 7.898.504.608 parametros totales y aproximadamente 1.000 millones activos por token. La arquitectura, identificada como BailingMoE3, combina 6 capas de atencion latente con 18 capas recurrentes; en esta variante Magnitude, las tensores `attn_k_b` y `attn_v_b` de las capas de atencion latente se extienden para cubrir las columnas rotatorias y se almacenan en F32, y se modifican tensores de 9 de las 18 capas recurrentes. El contexto nominal es de 3.145.728 tokens y se gestiona con extension YaRN.

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF, DPO u otros) en la informacion disponible. La model card si menciona un conjunto de datos propio, tablinum/staircase, orientado a tareas sobre conversaciones empresariales de hasta 3 millones de tokens, y un mecanismo externo llamado "session ledger" que, segun el autor, eleva la tasa de acierto de 8/100 a 77/100 en Staircase y de 27,3% a 89,6% en WorkBench (432 tareas de oficina en conversaciones de 8K a 256K tokens).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento sobre documentos muy largos (hasta 3,1M de tokens declarados) cuando se le proporciona el pasaje relevante de forma directa: 99 de 100 aciertos en Staircase en ese modo.
- Soporte comprobado de prompts de codigo y aritmetica en la verificacion del fichero (5 prompts de prueba que incluian ingles, chino, codigo y aritmetica).
- Modo de razonamiento con etiquetas think, segun la configuracion de las pruebas del autor (cuatro con el modo desactivado y uno activado).
- Uso de un mecanismo externo de memoria de sesion ("session ledger") a traves de terrabeam para localizar pasajes en conversaciones muy largas.
- No dispone de capacidades de vision, audio, tool calling ni agentes segun la informacion disponible.

## Casos de uso

- Analisis de transcripciones o registros empresariales extensos: el modelo procesa ventanas de hasta 3,1 millones de tokens, por lo que puede recibir de forma directa documentos largos; conviene, sin embargo, usar el session ledger para localizar el pasaje relevante antes de la inferencia, dado que el rendimiento sin ledger cae a 8/100 en Staircase.
- Procesamiento batch de documentos largos en CPU: este GGUF de 4,92 GB cabe en memoria RAM de una maquina convencional y permite ejecutar inferencia de un solo pase en Windows ARM64, Linux o macOS con Apple silicon (solo CPU en Magnitude).
- Prototipado de investigacion sobre memoria de contexto largo: es un artefacto util para reproducir los experimentos de Staircase y WorkBench publicados por el autor, comparando el modo "con ledger" y "sin ledger".
- Evaluacion de kernels y motores de inferencia: el fichero, con tensores reexpandidos y en F32, sirve como referencia para validar implementaciones de BailingMoE3 contra una implementacion NumPy independiente (98/100 de coincidencia en el top token).
- Generacion de codigo y aritmetica en prompts cortos: cubierto en las pruebas del autor con 5 prompts de codigo y aritmetica, aunque no hay benchmarks sistematicos.
- No apto para atencion al cliente en produccion con agentes ni para recuperacion multi-documento: el modelo obtuvo 35% en AA-LCR, por debajo del 56% de Moon-Beam 1.

## Benchmarks y rendimiento

| Evaluacion | Moon-Beam 2 (Magnitude GGUF) | Notas |
|---|---|---|
| Staircase (sin ledger, 100 tareas) | 8/100 | 2, 2, 1, 0, 1, 0, 0, 0, 1, 1 por tramos de 8K a 3M |
| Staircase (con session ledger) | 77/100 | 9, 10, 8, 10, 6, 9, 9, 6, 5, 5 |
| Staircase (pasaje directo) | 99/100 | Indica capacidad de lectura a todas las longitudes |
| WorkBench (432 tareas, 8K-256K) | 27,3% sin ledger; 89,6% con ledger | Resultado del autor |
| AA-LCR | 35% | Moon-Beam 1: 56% con el mismo juez |
| Desarrollo a 8K tokens | 45% como maximo | Moon-Beam 1: 90% |
| Consistencia de tokens (Magnitude dev vs NumPy) | 98/100 | Desviacion maxima de 0,094 logits en los dos desacuerdos |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al menos 4,92 GB para cargar el fichero Q4_K_M, mas memoria para el contexto; el autor recomienda reservar RAM adicional si se opera con ventanas muy largas.
- GPU: no evaluado. La unica verificacion se hizo en CPU Windows ARM64, por lo que no hay datos de rendimiento en A100, H100, RTX 4090 ni otras GPU. Magnitude no tiene todavia backend Metal, CUDA ni Vulkan para esta arquitectura.
- Cabida en GPU de consumo: no confirmada; el backend CUDA no funciona y llama.cpp/LM Studio no son compatibles con el layout de este fichero.
- Motores de despliegue: solo Magnitude (compilacion de desarrollo; no en la version 0.3.53 publicada el 25 de diciembre de 2026). Para ejecutar el modelo en otros entornos hay que usar tablinum/Moon-Beam-2-8B-A1B-GGUF con terrabeam 0.7.5 o superior.
- Latencia y throughput: no disponibles; el autor indica que no ha medido velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam-2-8B-A1B-Magnitude-GGUF | 7,9B totales, ~1B activos | 3.145.728 tokens | 8/100 Staircase sin ledger; 77/100 con ledger; 35% AA-LCR | MIT | Requiere Magnitude en desarrollo; solo CPU |
| tablinum/Moon-Beam-2-8B-A1B-GGUF | 7,9B totales, ~1B activos | 3.145.728 tokens | Mismos experimentos, ejecutables hoy con terrabeam; soporta -LOOP | MIT | Ejecutable con terrabeam 0.7.5 |
| Moon-Beam 1 (tablinum/Moon-Beam-8B-A1B-GGUF) | 8B totales, ~1B activos | No disponible en la ficha | 90% a 8K tokens; 56% AA-LCR | No indicada | Ejecutable con terrabeam |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (MoE de ~8B con contexto multimillonario).

## Limitaciones y advertencias

- No es ejecutable con ninguna version publicada de Magnitude en la fecha de la ficha (0.3.53, 25 de diciembre de 2026); solo funciona con una compilacion de desarrollo.
- Incompatible con llama.cpp, LM Studio y terrabeam, porque este fichero altera la forma de dos tipos de tensores.
- Solo se ejecuta en CPU: los backends Metal, CUDA y Vulkan de Magnitude todavia no implementan esta arquitectura.
- Es un solo pase: no admite los ficheros -LOOP de dos pases; para esos casos hay que usar el GGUF estandar.
- Las pruebas con este fichero se limitaron a 5 prompts cortos, decodificacion greedy y contexto de 256 tokens; conversaciones largas, muestreo, benchmarks, velocidad y GPU no se han evaluado.
- El modelo depende fuertemente del session ledger: sin el, el acierto en Staircase cae a 8/100; se recomienda usar Moon-Beam 1 en conversaciones de 8K sin ledger (90% frente al 45% maximo de este modelo).
- Rendimiento debil en recuperacion de multiples documentos (35% en AA-LCR frente a 56% de Moon-Beam 1).
- Solo soporta ingles de forma declarada; los ejemplos de prueba incluyen chino, pero no hay soporte multilingue documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de calibracion; el uso en produccion sin evaluacion adicional no esta recomendado.
- Licencia MIT permisiva para uso comercial, pero la inmadurez del soporte de motor condiciona el despliegue real.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Magnitude-GGUF
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- GGUF ejecutable con terrabeam: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Moon-Beam 1: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Paper del autor: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Motor Magnitude: https://github.com/magnitudedev/magnitude
- Ejecutor terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Web del proyecto tablinum: https://tablinum.co/

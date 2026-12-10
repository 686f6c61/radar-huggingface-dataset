# qualcomm-ai-hub-community/Qwen3.5-9B-NPU-fraQtl

## Resumen

Qwen3.5-9B-NPU-fraQtl es una cuantización Q4_0 en formato GGUF del modelo Qwen3.5-9B de Alibaba Qwen, optimizada específicamente para su ejecución en la NPU Hexagon de los SoC Snapdragon 8 Elite Gen 6 (SM8975) mediante el backend Hexagon de llama.cpp. La conversión corre a cargo de fraQtl y se distribuye a través del repositorio comunitario qualcomm-ai-hub-community, con licencia Apache 2.0 y un tamaño de repositorio de 5,4 GB. El modelo base tiene 8.953.803.264 parámetros (aproximadamente 8,95 mil millones), por lo que se trata de un modelo denso de escala 9B orientado a generación de texto y tool calling en dispositivos edge.

El interés de esta ficha no reside en el modelo base, sino en el trabajo de cuantización: el autor publica una comparativa medida contra la cuantización Q4_0 de unsloth sobre los mismos benchmarks (BFCL v4 live, MMLU-Pro, GSM8K, IFEval, EvalPlus), con intervalos de confianza y corrección de Holm, además de métricas de divergencia KL respecto al modelo original en bf16. El resultado declarado es una mayor fidelidad al original con un tamaño de archivo ligeramente inferior (5.375.223.008 bytes frente a 5.379.417.312), a costa de mantener la misma velocidad de decodificación en la NPU.

Es relevante ahora porque ejemplifica una tendencia práctica: la cuantización deja de ser un proceso genérico y pasa a ser un artefacto con evaluación estadística propia, orientado a hardware concreto (NPU Hexagon) y a casos de uso con requisitos estrictos de tool calling, donde "saber cuándo no llamar a una herramienta" importa tanto como la precisión bruta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-9B; detalles de atención y capas no disponibles en la información proporcionada) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_0 con 5 tensores elevados a Q8_0 (imatrix); existe una variante sin las elevaciones de 5.329.085.664 bytes |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5.375.223.008 bytes; repo de 5,4 GB) |

## Arquitectura y entrenamiento

El artefacto es una cuantización, no un modelo entrenado desde cero. El modelo base es Qwen/Qwen3.5-9B, un transformer denso de 8,95 mil millones de parámetros del que la información disponible no detalla número de capas, cabezas de atención, dimensión oculta ni longitud de contexto. Tampoco se especifican los datos de entrenamiento del base (número de tokens, composición del corpus, uso de RLHF o DPO). Lo que sí documenta la model card es el pipeline de cuantización: cuantización Q4_0 con una matriz de importancia (imatrix) y una selección medida de 5 tensores que se elevan a Q8_0, elegidos por su impacto en la fidelidad al original en lugar de aplicar la regla por defecto de llama.cpp (`use_more_bits`).

La innovación técnica destacable es metodológica. El autor mide la divergencia KL de next-token respecto al modelo original en bf16 sobre 144 ventanas de texto congeladas (tarea = instrucciones + tool calling; general = conocimiento + razonamiento), con bootstrap emparejado e intervalos al 95 %, y valida la elección de tensores en ventanas held-out disjuntas de las usadas para seleccionarlas. Frente a un fichero de control construido con la regla de llama.cpp y un 9 % más de bytes dedicados a elevaciones, el fichero de fraQtl obtiene KL 0,0816 frente a 0,0877 (−7 %, intervalo [−12,5, −1,6]), con 34 de 47 ventanas held-out a favor. No se menciona decodificación especulativa, atención lineal ni otras modificaciones arquitectónicas: el modelo base se mantiene intacto y solo cambia la representación numérica de los pesos.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Tool calling y function calling: evaluado sobre BFCL v4 live completo (2.251 prompts), con subconjuntos de llamadas simples, múltiples, paralelas y paralelas múltiples.
- Detección de irrelevancia: capacidad de no invocar herramientas cuando la consulta no lo requiere, medida explícitamente en el benchmark (633 aciertos de "saber cuándo no llamar").
- Razonamiento y conocimiento general: evaluado con MMLU-Pro (12.032 preguntas).
- Razonamiento matemático: evaluado con GSM8K (1.319 problemas).
- Seguimiento de instrucciones: evaluado con IFEval en modo estricto (541 prompts).
- Generación de código: evaluado con EvalPlus (563 tareas).
- Modo thinking: la evaluación se realiza con "thinking off"; el modelo base dispone de modo de razonamiento, aunque la información proporcionada no detalla su comportamiento en esta cuantización.
- Ejecución en NPU Hexagon mediante el backend de llama.cpp, con verificación de sha256 en dispositivo.

## Casos de uso

- Asistentes de voz o texto en smartphone con aceleración NPU: el modelo se ejecuta en la NPU Hexagon del Snapdragon 8 Elite Gen 6 con 15,24 tok/s de decodificación y 1.029 tok/s de prefill (pp512), lo que permite respuestas conversacionales interactivas sin salir del dispositivo y sin coste de inferencia en la nube.
- Agentes de tool calling en aplicaciones móviles: con 1.721 puntos en BFCL v4 live y una tasa de respuestas rotas de 88 frente a las 141 de la alternativa unsloth, es adecuado para asistentes que deben decidir cuándo consultar APIs locales (calendario, contactos, ajustes del sistema) y cuándo responder directamente.
- Automatización de tareas ofimáticas offline: la puntuación de 453/541 en IFEval estricto indica un seguimiento de instrucciones razonable para generar resúmenes, reformatear texto o extraer campos de documentos en local, sin conexión.
- Procesamiento de datos en el borde para privacidad: al ejecutarse íntegramente en el dispositivo, permite clasificar, resumir o extraer información de textos sensibles (historiales, mensajes) sin transmitirlos a un servidor.
- Prototipado y evaluación de pipelines de cuantización: el repositorio incluye métricas reproducibles (KL, BFCL, MMLU-Pro con intervalos y corrección de Holm) que sirven como referencia para equipos que construyan sus propias cuantizaciones Q4_0 y quieran comparar métodos de selección de tensores.
- Razonamiento matemático y de código de complejidad media en local: con 1.249/1.319 en GSM8K y 366/563 en EvalPlus, cubre asistencia a estudiantes o generación de fragmentos de código en herramientas de desarrollo móvil, aunque no sustituye a modelos mayores en tareas de código de larga longitud.
- Evaluación de calidad de cuantizaciones en CI: el enfoque de medir "respuestas cambiadas respecto al original" (2.093 frente a 2.660 de unsloth en MMLU-Pro) es directamente reutilizable como test de regresión para decidir qué fichero GGUF desplegar en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor. Configuración: thinking off, greedy, misma ejecución para todos los ficheros, denominador fijo sin respuesta y corrección de Holm sobre 12 tests emparejados.

| Benchmark | fraQtl NPU Q4_0 | unsloth Q4_0 | Diferencia (p Holm) |
|---|---|---|---|
| BFCL v4 live (2.251) | 1.721 | 1.685 | +36 (cota inferior +15,2) |
| MMLU-Pro (12.032) | 6.303 | 6.165 | +1,15 pt (0,001) |
| GSM8K (1.319) | 1.249 | 1.232 | +1,29 pt (0,13) |
| IFEval estricto (541) | 453 | 455 | −0,37 pt (1,0) |
| EvalPlus (563) | 366 | 355 | +1,95 pt (1,0) |

Desglose de BFCL v4 live:

| Fichero | Bytes | Total | Llamadas a herramienta | Sabe cuándo no llamar | Respuestas rotas vs original |
|---|---|---|---|---|---|
| Original bf16 | — | 1.761 | 1.062 | 686 | — |
| unsloth Q4_0 | 5.379.417.312 | 1.685 | 1.076 | 594 | 141 |
| fraQtl NPU Q4_0 | 5.375.223.008 | 1.721 | 1.074 | 633 | 88 |

Fidelidad al original (KL de next-token sobre 144 ventanas congeladas):

| Fichero | KL tarea | KL general | Ventanas con menor KL (tarea / general) |
|---|---|---|---|
| fraQtl NPU Q4_0 | 0,03151 | 0,02034 | 78/80 · 63/64 |
| unsloth Q4_0 | 0,05116 | 0,02629 | — |

Rendimiento en dispositivo (Snapdragon 8 Elite Gen 6, SM8975, backend Hexagon de llama.cpp, media de dos ejecuciones, sha256 verificado):

| Fichero | Decodificación tok/s (tg128) | Prefill tok/s (pp512) | Operaciones rechazadas por la NPU |
|---|---|---|---|
| unsloth Q4_0 | 15,24 | 1.029 | 0 |
| fraQtl NPU Q4_0 | (dato truncado en la información proporcionada; la model card afirma "misma velocidad de decodificación") | No disponible | No disponible |

Nota sobre la significancia: el autor reconoce que en la mitad par de prompts (1.126) la cota inferior de llamadas (−16,4) no alcanza la línea del −2 % (−10,9), por lo que la paridad en número de llamadas no está demostrada en ese subconjunto.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero GGUF ocupa 5.375.223.008 bytes (aproximadamente 5,0 GiB). Para inferencia completa en CPU o NPU se necesita al menos esa cantidad de memoria más overhead del runtime y del contexto KV; con 8 GiB de RAM el modelo cabe con margen ajustado.
- GPU de escritorio: no se han publicado requisitos ni rendimiento para GPU en la información disponible. El artefacto está orientado a NPU Hexagon y a llama.cpp.
- Hardware objetivo declarado: Snapdragon 8 Elite Gen 6 (SM8975) con backend Hexagon de llama.cpp, donde alcanza 15,24 tok/s de decodificación y 1.029 tok/s de prefill en la variante comparable.
- GPU de consumo: al tratarse de un GGUF Q4_0 de ~5 GB, es plausible su ejecución en GPUs de consumo con 8 GB o más de VRAM mediante llama.cpp, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp (CLI con `llama-cli -hf fraQtl/Qwen3.5-9B-NPU-GGUF:Q4_0`), backend Hexagon para NPU Snapdragon. No se mencionan vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput: solo disponibles para la NPU del Snapdragon 8 Elite Gen 6 (15,24 tok/s decode, 1.029 tok/s prefill para el fichero comparable). Sin datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | BFCL v4 live | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3.5-9B (original bf16) | 8,95 B | No disponible | bf16 | 1.761 | 6.434 | Apache 2.0 | Hugging Face (Qwen/Qwen3.5-9B) |
| Qwen3.5-9B-NPU-fraQtl (este) | 8,95 B | No disponible | Q4_0 + 5 tensores Q8_0 | 1.721 | 6.303 | Apache 2.0 | Hugging Face (qualcomm-ai-hub-community) |
| Qwen3.5-9B-GGUF de unsloth | 8,95 B | No disponible | Q4_0 | 1.685 | 6.165 | Apache 2.0 | Hugging Face (unsloth/Qwen3.5-9B-GGUF) |
| Control con regla `use_more_bits` de llama.cpp | 8,95 B | No disponible | Q4_0 + elevaciones por regla | 1.709 | 6.314 | Apache 2.0 | No publicado como repo independiente |

La comparación relevante es entre cuantizaciones del mismo modelo base, ya que la información disponible no incluye otros modelos de 9B comparables. Frente a unsloth Q4_0, este fichero gana 36 puntos en BFCL v4 live y 1,15 puntos en MMLU-Pro con 4,2 MB menos, y rompe un 38 % menos de respuestas correctas del original. Frente al control con la regla de llama.cpp, mantiene mejor KL held-out (−7 %) y cambia un 4 % menos de respuestas en MMLU-Pro, aunque el control obtiene 11 puntos más en MMLU-Pro (6.314 frente a 6.303), diferencia no significativa.

## Limitaciones y advertencias

- La model card está redactada por el autor de la conversión y todos los benchmarks son autoevaluados; no hay validación independiente en la información disponible.
- La ventaja en tool calling se concentra en la detección de irrelevancia (saber cuándo no llamar), no en el número de llamadas: en la mitad par de prompts la cota inferior de llamadas no alcanza el umbral del −2 %, por lo que la paridad en llamadas no está demostrada.
- La evaluación se realiza con thinking off; el rendimiento en modo de razonamiento no está caracterizado.
- La cuantización Q4_0 introduce degradación respecto al original: 2.093 respuestas cambiadas en MMLU-Pro (de 12.032) y 88 respuestas correctas del original que este fichero falla en BFCL.
- El rendimiento medido corresponde exclusivamente al Snapdragon 8 Elite Gen 6 con backend Hexagon; no hay datos para otras NPU, GPU o CPU, y el comportamiento puede diferir sustancialmente.
- La información sobre idiomas soportados no está disponible; al derivar de Qwen3.5-9B cabe esperar multilingüismo, pero no se documenta en esta ficha.
- La longitud de contexto no está especificada; planificar despliegues con ventanas largas requiere consultar la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero persisten las obligaciones de atribución habituales y las condiciones del modelo base deben verificarse por separado.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización; la puntuación de 6.303/12.032 en MMLU-Pro indica un margen de error considerable en conocimiento especializado.
- El repositorio tiene 1.691 descargas y 0 likes en el momento de la consulta, señal de adopción todavía baja.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Qwen3.5-9B-NPU-fraQtl
- Repositorio canónico del autor de la conversión: https://huggingface.co/fraQtl/Qwen3.5-9B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantización de referencia unsloth: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- llama.cpp (backend Hexagon): https://github.com/ggml-org/llama.cpp
- BFCL (Berkeley Function Calling Leaderboard): no disponible en la información proporcionada
- Paper o blog técnico del modelo base: no disponible en la información proporcionada

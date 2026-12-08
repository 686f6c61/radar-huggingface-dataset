# PixilabAI/Blink-v0.3-26B-A4B-FP8

## Resumen

Blink v0.3 26B-A4B FP8 es un modelo de decisión calibrado desarrollado por PixilabAI en colaboración con nemini.ai, construido sobre el modelo base google/gemma-4-26B-A4B-it. Su función no es la generación de texto libre, sino leer un estado (típicamente un JSON), una pregunta y una lista de opciones, y devolver una distribución de probabilidad calibrada sobre cada opción en un único paso de inferencia y un único token generado. Está pensado para sustituir llamadas a LLM grandes cuyo resultado se parsea en prosa: enrutamiento, moderación, etiquetado, gating, deduplicación y comprobaciones sí/no.

La arquitectura es un transformer de mezcla de expertos (MoE) con 25.805.936.206 parámetros totales y 4B activos, derivado del Gemma 4 26B-A4B instruct. Esta build concreta usa cuantización FP8 mediante compressed-tensors, con pesos y activaciones en FP8 para GPUs de clase Hopper y Ada (H100, H200, L40S). Ocupa 27,2 GB en disco y habla el protocolo "surogate decisions v1": una pregunta por prompt, thinking desactivado, y la respuesta es el softmax sobre las letras de las opciones en la primera posición generada.

Su relevancia actual radica en el enfoque: en lugar de competir en generación generalista, se posiciona como un componente de decisión de baja latencia y alta calibración. En la suite Decision Index 0.2.1 (38 benchmarks puntuados en cinco áreas) obtiene 57,48, segundo entre las entradas públicas y a la par del mejor modelo open-weight del tablero. Su calibración declarada es de 0,739 de confianza frente a 0,735 de precisión, con un error de calibración de 0,016 sobre 216.942 decisiones puntuadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (aproximado, segun nomenclatura A4B) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada de servicio) |
| Tipos de cuantizacion | FP8 (pesos y activaciones, compressed-tensors); existe build NVFP4 para Blackwell |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors FP8) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 26B-A4B instruct, un transformer MoE con 25.805.936.206 parámetros totales y aproximadamente 4B activos por token, lo que le confiere un coste de inferencia muy inferior al de un modelo denso del mismo tamaño. Sobre esa base, PixilabAI aplica un ajuste orientado a la tarea de decisión: el modelo recibe un estado compartido, una pregunta y una lista de opciones (hasta 26, identificadas con letras de la A a la Z), y produce como salida la distribución softmax sobre las letras de las opciones en la primera posición generada. El modo de razonamiento (thinking) debe estar desactivado; la decisión se toma en un único forward pass y un único token.

La innovación principal no es arquitectónica sino de protocolo y calibración. El modelo implementa el protocolo "surogate decisions v1", que estandariza el formato de entrada y la extracción de probabilidades, de modo que cualquier servidor compatible lo consume sin código de pegamento. La temperatura recomendada de decisión es 1,3 (definida en decision_config.json), y con ella la confianza del modelo coincide con su precisión. Para preguntas sí/no se coloca la opción "no" en primer lugar (A) y "yes" en segundo (B); con más de 26 opciones se emplean etiquetas de dos letras. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en el ajuste.

## Capacidades

- Clasificación y decisión con probabilidades calibradas: devuelve una distribución sobre opciones en lugar de texto libre, apta para umbrales y gating automático.
- Enrutamiento y selección de herramienta: BFCL tool selection 94,6 en la suite declarada, orientado a decidir qué herramienta o equipo debe atender una petición.
- Moderación y etiquetado de contenido: clasificación de mensajes en categorías predefinidas con confianza explícita.
- Deduplicación y comprobaciones booleanas: preguntas sí/no con opción "no" primero.
- Juicio lingüístico y semántico: iSarcasmEval 58,9 y RAGTruth 59,1 en la suite del autor, orientados a detectar sarcasmo y alucinaciones en respuestas.
- Razonamiento sobre documentos y contratos: ContractNLI 66,7 y FinEntity 86,2.
- Predicción y forecasting: ForecastBench 28,0.
- Evaluación de código: CRUXEval 58,5.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque la model card no detalla su uso en el flujo de decisión.
- Soporte de tool calling a nivel de protocolo de decisión (selección de herramienta), no de generación de llamadas complejas.
- Multilingüe limitado: declarado únicamente en inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente como estado JSON y una lista de equipos (billing, technical support, sales, other), y devuelve la probabilidad de cada uno; con la temperatura 1,3 las probabilidades son directamente utilizables para umbrales de escalado.
- Moderación de contenido en plataformas: clasificación de publicaciones o comentarios en categorías de riesgo con confianza calibrada, lo que permite fijar umbrales de revisión humana sin recalibrar.
- Selección de herramienta en agentes: dado el estado de la conversación y el catálogo de herramientas disponibles, decidir cuál invocar (BFCL tool selection 94,6), sustituyendo una llamada a un LLM generalista por un único token de salida.
- Deduplicación de registros: comparar pares de entradas y decidir si son duplicadas mediante una pregunta sí/no, con la opción "no" en primer lugar y probabilidad explícita para el umbral.
- Verificación de respuestas RAG: dado el contexto recuperado y la respuesta generada, decidir si la respuesta está fundamentada (RAGTruth 59,1), como filtro previo a la entrega al usuario.
- Etiquetado de entidades financieras: clasificación de menciones en documentos financieros (FinEntity 86,2) para pipelines de extracción y cumplimiento.
- Revisión de contratos: decidir si una cláusula implica una obligación o condición concreta (ContractNLI 66,7) en flujos de análisis documental.
- Gating de bajo coste en producción: al generar un solo token por decisión y usar 4B parámetros activos, encaja en servicios de alta concurrencia donde una llamada a un LLM grande resultaría prohibitiva en latencia y coste.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. Las cifras de Blink v0.3 se midieron sobre la build NVFP4; esta build FP8 se comparó con los pesos sin cuantizar en 16 decisiones, con la misma respuesta en las 16 y una diferencia máxima de probabilidad de 0,065. El resto de filas son cifras del tablero público, reproducidas con el mismo harness (150.759 peticiones por modelo).

| Modelo | Index | Knowledge | Language | Retrieval | Tools | Arts |
|---|---|---|---|---|---|---|
| Jev (hosted) | 57,91 | 51,4 | 62,0 | 55,4 | 75,1 | 37,7 |
| Blink v0.3 26B-A4B NVFP4 | 57,48 | 42,8 | 64,3 | 63,0 | 70,0 | 43,8 |
| Surogate Rune 26B-A4B v3 | 57,44 | 43,4 | 63,1 | 63,5 | 71,2 | 41,9 |
| Decider chat Gemma-4-31B | 57,33 | 44,3 | 60,4 | 63,1 | 75,6 | 38,3 |
| AutoJev-27B | 56,40 | 40,9 | 63,5 | 54,9 | 79,4 | 39,4 |
| Blink v0.2 26B-A4B NVFP4 | 55,97 | 42,3 | 60,4 | 63,0 | 69,3 | 41,4 |
| simple-jev Qwen3.8-27B | 55,74 | 36,6 | 62,1 | 63,3 | 76,2 | 36,5 |
| Blink v0.1 26B-A4B NVFP4 | 54,90 | 40,9 | 60,0 | 62,5 | 66,3 | 42,0 |
| frontier-infra Jebadiah 27B | 54,67 | 38,8 | 60,7 | 53,9 | 78,1 | 38,7 |
| Eikos-27B-FP8 | 53,13 | 39,9 | 54,3 | 55,9 | 74,4 | 39,8 |
| reflex Qwen3.8-27B-FP8 | 52,16 | 35,1 | 54,2 | 57,8 | 74,1 | 39,7 |
| Decider chat Qwen3.6-27B | 51,35 | 37,0 | 57,1 | 52,2 | 71,4 | 35,1 |
| Decider 35B-A3B NVFP4 | 47,11 | 31,8 | 55,5 | 54,7 | 56,5 | 32,6 |

Subidas destacadas frente a v0.2: iSarcasmEval 58,9 frente a 41,8; RAGTruth 59,1 frente a 48,3; ForecastBench 28,0 frente a 17,4; FinEntity 86,2 frente a 80,2; ContractNLI 66,7 frente a 61,1; CRUXEval 58,5 frente a 54,4; ToolRet 60,9 frente a 57,5; Home appliances 48,9 frente a 45,5.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27 GB de pesos en FP8, más overhead de activaciones y caché KV; se recomienda al menos 32 GB de VRAM para contexto moderado y 40-48 GB para contexto largo (32.768 tokens).
- GPU recomendadas: H100, H200 y L40S para FP8 nativo (Hopper y Ada). En Blackwell, la build NVFP4 ocupa 17,5 GB y es más rápida.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en FP8; sería necesario recurrir a cuantizaciones adicionales no publicadas en esta ficha.
- Opciones de despliegue: vLLM con los parámetros documentados (`--max-model-len 32768 --enable-prefix-caching --chat-template-content-format string`), servidores compatibles con el protocolo surogate decisions v1, y endpoints compatibles con OpenAI para el cliente.
- Latencia y throughput: no se publican cifras concretas de latencia ni tokens por segundo; el diseño de un solo token por decisión y 4B parámetros activos apunta a latencias muy bajas en comparación con modelos densos del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Index (0.2.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Blink v0.3 26B-A4B FP8 | 25,8B | 4B | 32.768 | 57,48 (NVFP4) | Apache 2.0 | Hugging Face (FP8 y NVFP4) |
| Surogate Rune 26B-A4B v3 | 26B | 4B | no disponible | 57,44 | no disponible | tablero público |
| Decider chat Gemma-4-31B | 31B | denso | no disponible | 57,33 | no disponible | tablero público |
| Blink v0.2 26B-A4B NVFP4 | 25,8B | 4B | no disponible | 55,97 | Apache 2.0 | Hugging Face |

Blink v0.3 se sitúa a la par de Surogate Rune v3 y por delante de Decider chat Gemma-4-31B en el índice global, con ventaja en Language (64,3) y Arts (43,8) frente a ambos, y desventaja en Knowledge (42,8) frente a Decider (44,3) y en Tools (70,0) frente a Decider (75,6) y AutoJev (79,4).

## Limitaciones y advertencias

- Modelo especializado en decisión: no está pensado para generación de texto libre, razonamiento multi-paso ni conversación abierta; forzarlo a esos usos degrada su utilidad.
- Solo inglés declarado: no hay soporte multilingüe verificado, lo que limita su uso en productos en castellano sin evaluación previa.
- Riesgo de alucinación en la interpretación del estado: aunque el protocolo trata el estado como datos y no como instrucciones, entradas malformadas o ambiguas pueden producir decisiones erróneas con confianza alta.
- Calibración dependiente de la temperatura: la calibración declarada (error 0,016) se obtiene con temperatura 1,3; usar otra temperatura invalida esa garantía.
- Límite de 26 opciones por pregunta con letras simples; para más opciones se requieren etiquetas de dos letras, lo que añade complejidad al parseo.
- Los benchmarks son ejecuciones del propio autor sobre la build NVFP4; esta build FP8 solo se validó en 16 decisiones, por lo que las cifras no son una medición directa de los pesos FP8.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad ni equidad; al heredar el modelo base Gemma, puede arrastrar sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-26B-A4B-it, que pueden imponer términos adicionales.
- Dependencia de infraestructura: el FP8 requiere GPUs Hopper o Ada; en otras arquitecturas es necesario usar la build NVFP4 o recurrir a cuantizaciones no oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PixilabAI/Blink-v0.3-26B-A4B-FP8
- Build NVFP4 para Blackwell: https://huggingface.co/PixilabAI/Blink-v0.3-26B-A4B-NVFP4
- Demo en vivo: https://huggingface.co/spaces/PixilabAI/Blink
- Sitio del autor: https://pixilab.ai/
- Colaborador: https://nemini.ai/
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it

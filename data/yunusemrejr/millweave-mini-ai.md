# yunusemrejr/millweave-mini-ai

## Resumen

`millweave-mini-ai` (v1.0.0) es un asistente neuronal multitarea desarrollado por yunusemrejr para el proyecto Millweave, una plataforma de monitorización industrial (SCADA, historia de datos, alarmas). A diferencia de un LLM, no genera texto de forma autorregresiva: es una red neuronal de 1.044.023 parámetros entrenada desde inicialización aleatoria (sin pesos preentrenados) que calcula simultáneamente detección de idioma, clasificación de intención, selección de formato de salida, enrutado de herramientas, selección de respuesta y recomendación de seguimiento.

Su relevancia radica en el despliegue: el modelo se cuantiza a int8 con Quantization-Aware Training y se compila en un único binario WebAssembly de 1.170.339 bytes (aprox. 1,12 MiB) sin importaciones WASM ni dependencias en tiempo de ejecución, escrito en Rust con `#![no_std]`. Esto permite ofrecer una función de asistente integrada en el navegador o en el borde de la red sin claves de API ni conectividad externa.

La arquitectura es una red multirama con codificadores de hash de n-gramas (carácter 1..4 y subpalabras 3/4), convolución separable en profundidad, pooling por atención de 2 cabezas, dos bloques residuales SwiGLU con Pre-Norm y cabezas de salida condicionadas por contexto. La ventana máxima de secuencia es de 32 tokens, muy por debajo de los modelos conversacionales, lo que encaja con su propósito de clasificación y selección sobre consultas cortas de operación industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal multitarea multirama (no LLM): hash de n-gramas de carácter/subpalabra, conv 1D separable en profundidad, pooling por atención de 2 cabezas, 2 bloques residuales Pre-Norm SwiGLU y cabezas de salida cruzadas |
| Parametros totales | 1.044.023 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 32 tokens de entrada |
| Tipos de cuantizacion | int8 por fila simétrico (STE) mediante QAT; normas y sesgos en float32 |
| Idiomas soportados | Inglés (`en`) para operación completa; detección de 65 idiomas (inglés + 64) con respuesta nativa de rechazo |
| Licencia | apache-2.0 |
| Formato de pesos | `model.safetensors`, `pytorch_model.bin`, binario `MWNN` v1 y WASM autocontenido (`millweave_mini_ai.wasm`, 1.170.339 bytes) |

## Arquitectura y entrenamiento

`MillweaveMiniNet v1` se construyó desde cero en PyTorch. La rama A (detección de idioma, 65 clases) combina embeddings hash FNV-1a de n-gramas de carácter 1..4 (`3072 × 48`, pool con norma L2) con un codificador de 28 dimensiones de script y diacríticos Unicode (`28 → 32`, SiLU), seguido de `Linear(80 → 96)` con LayerNorm y SiLU, un MLP residual 96→96 y una proyección `Linear(96 → 65)` con escalado de temperatura. La rama B codifica tokens y subpalabras con una tabla de unigramas y bigramas (`6144 × 64`) más una tabla de n-gramas 3/4 de carácter (`3072 × 48`), fusionadas en `Linear(112 → 96)` con LayerNorm y SiLU para hasta 32 tokens.

La mezcla de secuencia usa una conv 1D separable en profundidad (`k=3`, `d=96`, residual) seguida de pooling por atención de 2 cabezas y max-pool (`288 → 128`). Un vector de contexto de 72 dimensiones (página actual de Studio, intención previa, feedback previo y sesgos de preferencia decrecientes) se proyecta con `Linear(72 → 48)` y se fusiona en `176 → 144`, alimentando dos bloques SwiGLU residuales Pre-Norm (`144 → 224 → 144`). Las cabezas finales producen intención (40), feedback y urgencia (6), formato de interfaz (10), herramientas (20), respuesta (96 clústeres), seguimiento (36), estilo (8 banderas) y una proyección de frase de 64 dimensiones con norma L2.

El entrenamiento partió de inicialización aleatoria en una GPU NVIDIA T4 de Google Colab y duró 257,5 segundos. El conjunto de datos multitarea, sin fugas, comprendió 60.000 ejemplos de entrenamiento en inglés, 4.000 de validación y 2.500 de prueba retenida; y 72.000 ejemplos de entrenamiento para 65 idiomas, 4.000 de validación y 4.000 de prueba retenida, incluyendo 1.100 consultas abreviadas de SCADA en inglés, con cero solapamiento exacto de texto entre particiones. No se informa de RLHF ni DPO. El corpus de respuestas consta de 684 frases de ingeniería de Millweave. La diferencia numérica máxima entre la implementación en Python/NumPy y el binario Rust WASM fue de `3.05e-5` sobre 5.520 valores float.

## Capacidades

- Clasificación de intención en 40 clases para navegación de Studio (17 páginas), creación y planificación de entidades, análisis de telemetría e historia, alarmas, protocolos, guías y resolución de problemas.
- Detección de 65 idiomas, con respuesta nativa en el idioma detectado informando de que solo se opera en inglés, y tasa de falsos positivos del 0,00 % sobre consultas abreviadas de SCADA en inglés (0/1.100).
- Selección de formato de salida de interfaz en 10 categorías: tarjetas de estado, de navegación, asistentes de creación, paneles de métricas, diagnósticos, guías paso a paso, tablas comparativas, exploradores de catálogo, tarjetas de feedback y resúmenes concisos.
- Enrutado multilabel de 20 herramientas (telemetría del motor, historia, alarmas, anomalías, previsión, planificación, navegación de Studio).
- Selección de respuesta por clúster semántico (96 clústeres) y ranking de frases de 64 dimensiones sobre 684 frases.
- Recomendación contextual de seguimiento con 36 etiquetas.
- Clasificación de feedback y urgencia en 6 clases (`neutral_query`, `positive_feedback`, `negative_feedback`, `correction_request`, `urgent_incident`, `learning_mode`) y control de estilo con 8 banderas condicionadas a preferencias de usuario con decaimiento por hilo.
- No dispone de generación libre de texto, razonamiento matemático, generación de código ni capacidades de visión o audio.

## Casos de uso

- Asistente integrado en el navegador para Millweave Studio: el binario WASM de 1,12 MiB se ejecuta sin red ni claves de API y enruta cada consulta del operador a la página o herramienta adecuada (40 intenciones y 20 herramientas), lo que permite cobertura funcional incluso en plantas con conectividad restringida.
- Detección de incidentes urgentes en planta: la cabeza de feedback y urgencia clasifica las consultas como `urgent_incident` con una exactitud del 92,20 % en prueba retenida, lo que permite elevar la prioridad de alarmas en la cola de atención sin intervención humana.
- Filtrado lingüístico en despliegues multinacionales: con una cobertura de 65 idiomas y un recall del 97,66 % sobre los 64 idiomas no ingleses, el sistema responde en el idioma del usuario que solo se opera en inglés, evitando respuestas erróneas en operadores que no dominan el idioma.
- Enrutado de consultas de historia y telemetría: las consultas del tipo "última lectura del motor" se asignan a las herramientas de historia o telemetría mediante la cabeza multilabel, lo que reduce la necesidad de un router basado en reglas o de un LLM en el borde.
- Selección de plantilla de respuesta en interfaces de operación: con una exactitud del 90,08 % en las 10 clases de formato, el frontend elige directamente entre panel de métricas, diagnóstico, tabla comparativa o guía paso a paso sin coste de inferencia en servidor.
- Recomendación de acciones siguientes en flujos de diagnóstico: la cabeza de seguimiento (36 etiquetas, micro-F1 del 87,60 %) sugiere el siguiente paso tras cada interacción, útil en guías de resolución de problemas repetitivas.
- Entrenamiento y validación de preferencias por hilo: las 8 banderas de estilo combinadas con el decaimiento de feedback previo permiten ajustar el tono y el formato de forma adaptativa en cada conversación sin reentrenar el modelo.
- Incrustación en dispositivos de borde industrial: al compilarse en WASM sin importaciones, el modelo puede embeberse en gateways o interfaces HMI con memoria y cómputo limitados.

## Benchmarks y rendimiento

Resultados en prueba retenida estricta, comparando float32 (PyTorch) frente a int8 (`MWNN`/WASM):

| Metrica (prueba retenida estricta) | Float32 | Int8 / WASM | Delta |
|---|---:|---:|---:|
| Clasificacion de intencion Top-1 (40 clases) | 86,12 % | 86,16 % | +0,04 % |
| Clasificacion de intencion Top-3 (40 clases) | 93,84 % | 93,80 % | -0,04 % |
| Feedback y urgencia (6 clases) | 92,24 % | 92,20 % | -0,04 % |
| Formato de salida de interfaz (10 clases) | 90,08 % | 90,08 % | 0,00 % |
| Router de herramientas, micro-F1 (20 herramientas) | 88,12 % | 88,13 % | +0,01 % |
| Recomendador de seguimiento, micro-F1 (36 etiquetas) | 87,58 % | 87,60 % | +0,02 % |
| Control de estilo y comportamiento, micro-F1 (8 banderas) | 91,52 % | 91,43 % | -0,09 % |
| Clustering de respuesta Top-1 (96 clusters) | 76,84 % | 77,12 % | +0,28 % |
| Clustering de respuesta Top-3 (96 clusters) | 88,40 % | 88,32 % | -0,08 % |
| Identificacion exacta de idioma (65 idiomas) | 88,23 % | 88,18 % | -0,05 % |
| Recall de idiomas no ingleses (64 idiomas) | 97,56 % | 97,66 % | +0,10 % |
| Falsos positivos de jerga SCADA en ingles (0/1.100) | 0,00 % | 0,00 % | 0,00 % |

La diferencia maxima de exactitud entre float32 e int8 en todas las cabezas evaluadas es de 0,28 %.

## Requisitos de hardware

- Inferencia en CPU: el objetivo principal es WASM en el navegador; con 1,12 MiB de binario y 1,04 M de parametros, ocupa una fraccion minima de memoria y no requiere GPU.
- VRAM estimada: con pesos int8 de 1.116.288 bytes, el peso ocupa aproximadamente 1,06 MiB; los tensores float32 auxiliares y activaciones para 32 tokens son del orden de pocos MiB. No se publica una cifra exacta de pico de memoria.
- GPUs recomendadas: no hay requisitos de GPU; el autor entreno con una NVIDIA T4 de Google Colab en 257,5 segundos.
- Compatibilidad con GPU de consumo: si, cualquier GPU o integrada, asi como CPU sin aceleracion.
- Opciones de despliegue: binario WASM autocontenido con `#![no_std]` y cero importaciones; pesos en `safetensors`/`pytorch_model.bin` para carga en PyTorch; formato `MWNN` v1 para el runtime Rust. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | `millweave-mini-ai` | Modelo LLM pequeno generico (referencia de categoria) | Clasificador de intenciones BERT-base |
|---|---|---|---|
| Parametros | 1.044.023 | del orden de 0,5 a 3,8 B (no aplica especificamente) | 110 M (no verificado en la informacion) |
| Contexto | 32 tokens | 4.096 a 32.768 tokens tipicamente | 512 tokens tipicamente |
| Tarea | Clasificacion multitarea y seleccion de respuesta | Generacion autorregresiva | Clasificacion de una sola tarea |
| Despliegue | WASM sin dependencias (1,12 MiB) | Requiere runtime o servidor de inferencia | Requiere PyTorch/ONNX Runtime |
| Licencia | Apache-2.0 | No disponible para esta comparativa | No disponible para esta comparativa |
| Benchmark publicado | Si, tabla completa float32 vs int8 | No disponible para esta comparativa | No disponible para esta comparativa |

No se dispone en la informacion proporcionada de modelos comparables con metricas publicadas para esta tarea concreta (SCADA industrial, assistente integrado en WASM); las filas de referencia son solo de categoria y se marcan como no verificadas.

## Limitaciones y advertencias

- No es un LLM: no genera texto libre; las respuestas se seleccionan de un corpus curado de 684 frases y 96 clusters, por lo que nunca producira una formulacion completamente nueva.
- Ventana de 32 tokens: las consultas mas largas deben recortarse o dividirse; no soporta razonamiento sobre documentos largos.
- La exactitud de identificacion exacta de idioma es del 88,18 % en int8, de modo que cerca de un 12 % de las consultas cortas podria clasificarse con el idioma incorrecto, aunque el recall de rechazo en idiomas no ingleses es del 97,66 %.
- El clustering de respuesta Top-1 obtiene un 77,12 %, la metrica mas baja del conjunto; el Top-3 sube al 88,32 %, por lo que conviene ofrecer alternativas o pedir confirmacion.
- El modelo esta entrenado sobre datos de Millweave y su dominio SCADA; fuera de ese dominio su rendimiento no esta evaluado.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan avisos de terceros sobre el corpus de frases de ingenieria ni sobre posibles datos de entrenamiento.
- No se han publicado evaluaciones de sesgo ni de robustez adversaria; el comportamiento ante entradas maliciosas, inyeccion o texto ofuscado no esta verificado.
- Las cifras de benchmarks proceden de una unica ejecucion del autor en una T4; no se reportan intervalos de confianza ni repeticiones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0,0 GB; conviene verificar la integridad de los artefactos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunusemrejr/millweave-mini-ai
- Repositorio del proyecto Millweave: https://github.com/yunusemrejr/millweave

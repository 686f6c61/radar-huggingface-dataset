# Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed-FP16

## Resumen

Inkling-2-Mini-MTPLX-Optimized-Speed-FP16 es un paquete de pesos cuantizados y optimizados para Apple Silicon del modelo base Inkling-2-Mini de Thinking Machines Lab, publicado por el usuario Youssofal. El modelo base es un MoE de 26.400 millones de parámetros totales con 3.400 millones activos por token y una ventana de contexto de hasta 1 millón de tokens, orientado a programación, agentes e imágenes (pipeline image-text-to-text). Esta variante concreta es la compilación para Macs con chip M1 y M2, que carecen de bfloat16 nativo, por lo que todos los tensores de 16 bits (torre de visión y cabeza de borrador incluidas) se almacenan en float16.

El paquete se ejecuta sobre MTPLX, aplicación y CLI para modelos locales en Apple Silicon que implementa decodificación especulativa mediante la propia cabeza de borrador del modelo (multi-token prediction), verificando varios tokens en una sola pasada del modelo completo. La cuantización mantiene atención, embeddings y cabeza de salida en 8 bits con grupos de 128, conserva los pesos MXFP8 originales en la capa de expertos 20 junto a NVFP4 en las otras 23 capas de expertos, aplica calibración offline de activaciones (redondeo consciente de activaciones) y pliega una base de Hadamard con signo en las proyecciones de atención relativa. El repositorio ocupa 33,8 GB y la descarga indicada es de 17,2 GB.

Su relevancia radica en que permite ejecutar un MoE de 26,4B con visión y contexto de 1M en hardware de consumo Apple con 32 GB o más de memoria unificada, con velocidades de decodificación medidas de hasta 97,1 tokens por segundo en un MacBook Pro M5 Max con 128 GB, superando a mlx-serve y oMLX en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de visión y cabeza de borrador para multi-token prediction; detalles de capas no disponibles |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | Hasta 1.000.000 tokens (1M) |
| Tipos de cuantizacion | FP16 en tensores de 16 bits; 8 bits en atención, embeddings y cabeza de salida (grupos de 128); MXFP8 en expertos de la capa 20; NVFP4 en las otras 23 capas de expertos; calibración offline de activaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mtplx) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos con 26,4B de parámetros totales y 3,4B activos por token, según la model card del modelo base. Esta variante cuantizada conserva el diseño de cuantización mixta: proyecciones de atención, embeddings y cabeza de salida en 8 bits con grupos de 128; pesos MXFP8 originales en la capa de expertos 20 y NVFP4 en las capas 0-19 y 21-23 (estas últimas recodificadas de MXFP8 a NVFP4). Además, se aplica calibración offline de activaciones con redondeo consciente de activaciones en las proyecciones de atención y la cabeza de salida, y una base de Hadamard con signo plegada offline en las proyecciones y tablas de atención relativa.

La innovación técnica destacable es la integración con MTPLX, que aprovecha la cabeza de borrador del propio modelo para decodificación especulativa: se redactan varios tokens por adelantado y se verifican todos en una sola pasada del modelo completo, preservando la distribución original del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Programación: generación de código y resolución de tareas de codificación ejecutables (6 de 6 pruebas ejecutables superadas en 3 tareas con 2 semillas cada una a temperatura 1,0).
- Visión: lectura de capturas de pantalla, diagramas y fotografías mediante la torre de visión completa incluida en el paquete (capacidad verificada leyendo el nombre y ambos conteos de una captura de un test fallido).
- Soporte de tool calling / function calling (verificado llamando a la herramienta solicitada con la ciudad indicada por el usuario).
- Capacidades de agente y razonamiento multi-paso, orientado a flujos de agentes según la model card.
- Contexto largo de hasta 1M de tokens.
- Decodificación especulativa mediante multi-token prediction (MTP) nativa en MTPLX.
- Modo de razonamiento con etiquetas think (mencionado en los tags del modelo base como "thinking-machines"; no se detalla su funcionamiento).

## Casos de uso

- Asistente de programación local en Mac: el modelo puede resolver tareas de codificación con pruebas ejecutables (verificado 6/6 en la evaluación publicada) y mantener conversaciones sobre un prompt de más de 4.000 tokens a velocidades de 90-101 tokens por segundo en M5 Max, adecuado para un IDE con asistencia en tiempo real.
- Agente de automatización con tool calling: la capacidad verificada de invocar herramientas con parámetros correctos permite integrarlo en flujos de agentes que consultan APIs, bases de datos o sistemas internos desde un portátil Apple.
- Análisis de capturas y diagramas técnicos: la torre de visión completa permite extraer información de capturas de pantalla de errores, diagramas de arquitectura o documentación visual, útil para depuración asistida sin enviar datos a la nube.
- Procesamiento de documentos extensos: con hasta 1M de tokens de contexto, puede analizar repositorios completos, contratos largos o transcripciones extensas en una sola pasada, manteniendo coherencia entre secciones.
- Desarrollo de prototipos offline y entornos con requisitos de privacidad: al ejecutarse íntegramente en Apple Silicon con MTPLX, los datos no salen del equipo, lo que lo hace adecuado para código propietario o información sensible.
- Investigación sobre decodificación especulativa: el paquete y las métricas publicadas (246/256 tokens superiores coincidentes con los pesos oficiales, KL media de 0,0155) sirven como referencia reproducible para estudiar MTP y cuantización mixta en Apple Silicon.
- Chat multilingüe: aunque los idiomas soportados no están documentados, el modelo base está orientado a conversación; conviene validar el rendimiento en castellano antes de usarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento publicados por el autor son los siguientes:

| Prueba | Resultado |
|---|---|
| Coincidencia del token superior con los pesos oficiales (256 posiciones tras un prompt de 4.142 tokens) | 246 de 256 (96,1%), divergencia KL media de 0,0155 |
| Pruebas de codificación ejecutables (3 tareas, 2 semillas, temperatura 1,0) | 6 de 6 superadas |
| Captura de pantalla de un test fallido | Leyó el nombre del test y ambos conteos |
| Turno de tool calling | Llamó a la herramienta solicitada con la ciudad indicada |
| Memoria pico sirviendo un prompt de 4.142 tokens | 19,5 GiB |

Velocidad de decodificación (tokens por segundo, MacBook Pro M5 Max con 128 GB, 23 de noviembre de 2026):

| Prueba | MTPLX 2.13.2 | mlx-serve 26.11.4 | oMLX 0.8.3 |
|---|---:|---:|---:|
| Prompt de código de 4.142 tokens, primera petición tras carga (pesos oficiales) | 96,2 | 79,0 | 62,9 |
| Prompt de código de 4.142 tokens, petición repetida (pesos oficiales) | 90,5 | 73,9 | 57,6 |
| Prompt corto de 558 tokens (pesos oficiales) | 75,0 | 72,3 | 56,8 |
| Respuesta larga de 1.500 tokens (pesos oficiales) | 78,1 | 70,1 | 53,0 |
| Media de las cuatro pruebas (pesos oficiales) | 85,0 | 73,8 | 57,6 |
| Media con el paquete rápido propio de cada motor | 97,1 | 85,7 | 68,9 |

Tiempo al primer token (pesos oficiales): 1,53 s en mlx-serve, 1,78 s en MTPLX y 2,54 s en oMLX para un prompt nuevo de 4.142 tokens; en petición repetida, 0,19 s, 0,81 s y 0,21 s respectivamente. El autor indica que no se listan velocidades para M1/M2 porque esta compilación aún no se ha ejecutado en esos chips.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor recomienda Macs M1 y M2 con 32 GB o más; memoria pico medida de 19,5 GiB sirviendo un prompt de 4.142 tokens; descarga de 17,2 GB.
- GPU recomendadas: Apple Silicon M1 y M2 (esta compilación FP16); los Macs más nuevos usan las compilaciones padre. Probado en MacBook Pro M5 Max con 128 GB.
- Cabe en GPU de consumo: sí, en Apple Silicon con 32 GB o más de memoria unificada (MacBook Pro hasta Mac Studio).
- Opciones de despliegue: MTPLX (aplicación y CLI, `mtplx start`); comparado con mlx-serve y oMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput estimados: 85,0 tokens/s de media con pesos oficiales y 97,1 tokens/s con el paquete rápido en M5 Max; tiempo al primer token de 1,78 s (prompt nuevo de 4.142 tokens) y 0,81 s (repetido). Sin datos para M1/M2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-MTPLX-Optimized-Speed-FP16 (este) | 26,4B totales / 3,4B activos | 1M | Apache 2.0 | Hugging Face, formato safetensors/mtplx |
| Inkling-2-Mini-MTPLX-Optimized-Speed (paquete padre) | 26,4B totales / 3,4B activos | 1M | Apache 2.0 | Hugging Face, para Macs más nuevos |
| Inkling-2-Mini (pesos oficiales) | 26,4B totales / 3,4B activos | 1M | No disponible en la información | Hugging Face (thinkingmachines/Inkling-2-Mini) |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada. La única comparación publicada es de motores de inferencia (MTPLX, mlx-serve y oMLX) ejecutando el mismo modelo, con MTPLX por delante en velocidad de decodificación y por detrás en tiempo al primer token en prompts nuevos.

## Limitaciones y advertencias

- Esta compilación está pensada para M1 y M2; en Macs más nuevos MTPLX selecciona automáticamente los paquetes padre. No se ha medido velocidad en M1/M2, solo en un M5 Max.
- Las cifras de fidelidad (96,1% de coincidencia del token superior) se midieron sobre los pesos iniciales del paquete, antes del diseño de almacenamiento actualizado, la calibración de activaciones y la base de atención relativa plegada.
- La cuantización mixta (8 bits, MXFP8, NVFP4) introduce divergencia respecto a los pesos originales (KL media de 0,0155 en la prueba publicada), con posible degradación en tareas sensibles a la precisión.
- Los idiomas soportados no están documentados; el rendimiento en castellano debe validarse antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus términos deben verificarse por separado.
- El ecosistema de despliegue está limitado a MTPLX y herramientas MLX para Apple Silicon; no hay soporte documentado para GPUs NVIDIA ni para servidores estándar.
- Los datos de rendimiento provienen del propio autor del paquete y de una única máquina (MacBook Pro M5 Max con 128 GB), con condiciones térmicas controladas.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed-FP16
- Paquete padre: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- MTPLX: https://mtplx.com
- Página del modelo en MTPLX: https://mtplx.com/models/inkling-2-mini/
- Comparativa de motores: https://mtplx.com/compare/mlx-serve-vs-omlx-vs-mtplx/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

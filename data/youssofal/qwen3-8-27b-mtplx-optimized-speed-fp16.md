# Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16

## Resumen

Qwen3.8-27B-MTPLX-Optimized-Speed-FP16 es un empaquetado de pesos derivado del checkpoint Qwen/Qwen3.8-27B, publicado por el usuario Youssofal para su uso con MTPLX, un runtime de inferencia para Apple Silicon que implementa decodificación especulativa nativa mediante predicción multi-token (MTP). No se trata de un modelo entrenado desde cero, sino de una conversión del modelo base de Qwen a un formato optimizado para macOS y chips de la serie M, con cuantización dinámica de 4 bits y los tensores restantes (escalas, sesgos, normas, parámetros de convolución y estado del bloque GDN, y la cabeza MTP) almacenados en fp16 en lugar de bf16.

La motivación del build es concreta: los Mac con M1 y M2 no ejecutan bien bf16, por lo que esta variante mantiene los bytes de los pesos cuantizados idénticos al modelo padre y cambia únicamente la precisión de los tensores flotantes. Según la model card, el resultado es un pack que corre en equipos con 32 GB o más de memoria unificada, con una ventana de contexto de 262.144 tokens y una profundidad MTP de 3, y que MTPLX selecciona por defecto en máquinas M1 o M2 con 32 GB o más.

El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto, y la licencia es Apache 2.0. El repositorio ocupa 22,5 GB y acumula 1.281 descargas y 25 likes en el momento de la consulta. La relevancia actual reside en la adopción de decodificación especulativa exacta en hardware de consumo Apple, un nicho donde las alternativas de alto rendimiento suelen requerir GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B, con bloque GDN y cabeza MTP para predicción multi-token; runtime MLX |
| Parametros totales | 27B (según denominación del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Cuantización dinámica de 4 bits en los pesos; tensores flotantes restantes en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack MLX), con manifiesto de conversión `MTPLX_FP16_CONVERSION_MANIFEST.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de 27.000 millones de parámetros según la nomenclatura del checkpoint. La model card menciona explícitamente un bloque GDN con parámetros de convolución y estado, así como una cabeza MTP dedicada a la predicción multi-token. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens procesados ni si hubo fases de RLHF o DPO; estos datos corresponden al modelo base y no se reproducen en esta ficha.

La innovación técnica del empaquetado es la integración con MTPLX, que aplica decodificación especulativa con aceptación exacta en cualquier temperatura mediante la regla de ratio de probabilidades más remuestreo residual. Según la model card, los borradores se aceptan con esa regla, de modo que la distribución de salida coincide con la del decodificado plano. El pack fija una profundidad MTP de 3 y un contrato de muestreo de temperatura 1,0, top-p 0,95 y top-k 20. La conversión a fp16 se documenta tensor a tensor con hashes sha256 por shard, y los pesos cuantizados se mantienen byte-idénticos al modelo padre.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento extendido, con modos de razonamiento de alta profundidad citados en la model card (xhigh) y etiquetas think.
- Generación de código, con orientación explícita a flujos de trabajo de asistentes de programación (se mencionan opencode y claude-code en las etiquetas).
- Entrada multimodal de imagen y texto, según el pipeline image-text-to-text declarado.
- Decodificación especulativa multi-token con profundidad 3, exacta a cualquier temperatura.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el uso previsto con asistentes de código sugiere flujos multi-paso.

## Casos de uso

- Asistencia de programación local en Mac: el pack está pensado para integrarse con asistentes de código en terminal o IDE sobre Apple Silicon, con velocidades declaradas de 58,7 tok/s en tarea de coding y 35,1 a 37,3 tok/s en razonamiento largo sobre M5 Max, lo que permite iteraciones interactivas sin salir del equipo.
- Reescritura y refactorización de archivos: la model card reporta 87,6 tok/s reescribiendo un archivo recién generado con ajustes por defecto, un escenario típico de edición de código donde la latencia percibida importa más que el throughput agregado.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden cargar bases de código extensas, expedientes o transcripciones completas y consultar sobre ellos sin truncar, algo viable en un Mac Studio con memoria unificada suficiente.
- Análisis de imágenes con texto asociado: al declarar pipeline image-text-to-text, el modelo puede emplearse para describir capturas de pantalla, diagramas o documentación escaneada y responder preguntas sobre ellos en local.
- Desarrollo y pruebas de pipelines de decodificación especulativa: el pack sirve como referencia para validar implementaciones de MTP, dado que incluye manifiesto de conversión con hashes y métricas de acuerdo top-1 (96,0 por ciento) y KL (0,012) frente al checkpoint bf16.
- Despliegue de un asistente privado en estaciones de trabajo Apple: al ejecutarse íntegramente en local sobre MLX, encaja en entornos con requisitos de confidencialidad donde no se permite enviar código o datos a APIs externas.
- Evaluación comparativa de cuantizaciones: al existir variantes Bare Speed, Optimized Speed y Optimized Quality (4 y 8 bits), permite medir el compromiso entre calidad y velocidad en el mismo hardware.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de velocidad y de calidad de empaquetado, no benchmarks académicos estándar. Se reproducen a continuación tal como aparecen.

| Métrica | Valor | Condiciones |
|---|---|---|
| Throughput reescritura de archivo | 87,6 tok/s | MTPLX 2.10.0, M5 Max, ajustes por defecto |
| Throughput tarea de coding nueva | 65,2 tok/s | Bare Speed, MTPLX 2.7.0, muestreo oficial Qwen 3.8 |
| Throughput respuesta de chat de 3k tokens | 64,3 tok/s | Optimized Speed, MTPLX 2.10.0 |
| Récord 27B en generación nueva | 81,74 tok/s | Qwen 3.6 27B Optimized Speed, bench de 192 tokens, 2 de julio de 2026 |
| Acuerdo top-1 frente a bf16 (Optimized Speed) | 96,0 % | Teacher forcing sobre 2.389 posiciones, KL 0,012 |
| Acuerdo top-1 frente a bf16 (Optimized Quality) | 99,3 % | Teacher forcing, KL 0,0005 |
| Exactitud de especulación | mil draws de cuatro tokens coinciden con el camino plano dentro del ruido | temperatura 1, top-p 0,95, top-k 20 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 32 GB para este build (36 GB para la variante Optimized Quality).
- Pico de memoria unificada medido en el modelo padre sobre M5 Max: 23,6 GB.
- Tamaño de descarga: 20,7 GB.
- GPUs compatibles: Apple Silicon M1 a M5 en MacBook Pro, MacBook Air, Mac mini y Mac Studio. Este build está dirigido específicamente a M1 y M2; en M3 o superior se recomienda el pack padre en bf16.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este empaquetado, que depende del runtime MLX y de memoria unificada.
- Despliegue: aplicación de escritorio MTPLX o CLI mediante `pip install mtplx` y `mtplx serve --model Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no hay cifras publicadas específicas para M1 o M2; la model card indica que las velocidades absolutas dependen del chip y remite a los valores de M5 Max del modelo padre.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MTPLX-Optimized-Speed-FP16 | 27B (no verificado) | 262.144 | 4 bits dinámica + fp16 | Apache 2.0 | Hugging Face, runtime MTPLX |
| Qwen3.8-27B-MTPLX-Optimized-Speed (padre) | 27B (no verificado) | 262.144 | 4 bits dinámica + bf16 | Apache 2.0 | Hugging Face, runtime MTPLX |
| Qwen3.8-27B-MTPLX-Optimized-Quality-FP16 | 27B (no verificado) | 262.144 | 8 bits dinámica + fp16 | Apache 2.0 | Hugging Face, runtime MTPLX |
| Qwen3.8-27B-MTPLX-Bare-Speed-FP16 | 27B (no verificado) | 262.144 | 4 bits + fp16 | Apache 2.0 | Hugging Face, runtime MTPLX |

Las tres variantes comparten arquitectura y contexto; difieren en el nivel de cuantización y en el equilibrio entre velocidad y fidelidad respecto al checkpoint bf16. No se dispone de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de la denominación del modelo.
- Dependencia exclusiva del runtime MTPLX y de MLX: no es un pack portable a vLLM, llama.cpp, Ollama o GPUs dedicadas.
- Este build está pensado para M1 y M2; en M3 o superior se recomienda el pack padre en bf16, por lo que usarlo fuera de su hardware objetivo puede degradar el rendimiento.
- No hay cifras de velocidad publicadas para M1 ni M2, solo para M5 Max, de modo que las expectativas de throughput en el hardware objetivo son inciertas.
- La cuantización de 4 bits implica una pérdida medible de fidelidad: 96,0 por ciento de acuerdo top-1 y KL 0,012 frente al checkpoint bf16 en la muestra evaluada.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y de los datos de entrenamiento originales no se detallan en esta ficha.
- La fecha de creación del repositorio (15 de agosto de 2026) y la de actualización (14 de diciembre de 2026) sitúan el pack en un ciclo de versiones rápido del runtime, por lo que conviene fijar la versión de MTPLX en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pack padre Optimized Speed: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed
- Pack Bare Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16
- Pack Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16
- Sitio de MTPLX: https://mtplx.com
- Benchmarks de MTPLX: https://mtplx.com/benchmarks/
- Notas de la versión 2.11.3: https://mtplx.com/releases/2.11.3/
- Guía para ejecutar Qwen 3.8 27B en Mac: https://mtplx.com/models/qwen3.8-27b/

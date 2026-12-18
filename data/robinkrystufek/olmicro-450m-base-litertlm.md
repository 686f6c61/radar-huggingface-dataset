# robinkrystufek/olmicro-450m-base-litertlm

## Resumen

OLMicro 450M Base for LiteRT-LM es un paquete de pesos cuantizados y empaquetados para el runtime LiteRT-LM (versión 0.20.0), orientado a inferencia local en CPU y dispositivos móviles. Lo publica el usuario robinkrystufek en Hugging Face y deriva del modelo base allenai/olmicro-450m-base de Ai2, con licencia Apache 2.0. Se distribuye en dos variantes: una en FP32 (1.818,9 MB) y otra cuantizada INT4-INT8 (467,6 MB), ambas con la misma ventana de contexto de 4.096 tokens y el tokenizador original del modelo base.

El objetivo del paquete es ejecutar un modelo de lenguaje de 450 millones de parámetros en CPU sin GPU, con latencias de decodificación de 37,77 tokens/s en un Pixel 10 Pro y 46,78 tokens/s en un Intel Core i9-13900KF (WSL2), según las mediciones del autor. La variante INT4-INT8 incorpora una destilación con adaptadores LoRA de rango 64 (QAD, quantization-aware distillation) sobre 512 pasajes de Dolma 3, que mejora la concordancia del token top-1 con el profesor FP32 del 94,92 % al 96,19 % en 64 pasajes reservados.

Su relevancia práctica reside en que proporciona un artefacto listo para `litert-lm run` con cuantización agresiva y una receta reproducible de conversión documentada en PROVENANCE.md, lo que facilita el despliegue de completado de texto en entornos sin acelerador y con presupuesto de memoria muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base allenai/olmicro-450m-base) |
| Parametros totales | 450M (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | FP32; INT4-INT8 (embeddings INT8, 281 capas FullyConnected INT8 y 2 INT4 en el grafo exportado, estados recurrentes y de atención en FP32, cuantización dinámica de activaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm); paquetes de 1.818,9 MB (FP32) y 467,6 MB (INT4-INT8) |

## Arquitectura y entrenamiento

El paquete hereda la arquitectura del modelo base allenai/olmicro-450m-base, un transformer decoder-only de 450 millones de parámetros con contexto de 4.096 tokens. El autor no documenta en la model card detalles adicionales sobre la arquitectura interna, el número de capas, la dimensión de las cabezas de atención ni la composición del corpus de preentrenamiento del modelo base.

El trabajo específico de este repositorio es la conversión a LiteRT-LM y la cuantización. La variante INT4-INT8 se generó con una receta de cuantización dinámica: embeddings en INT8, 281 capas FullyConnected en INT8 y dos en INT4, manteniendo los estados recurrentes y de atención en FP32. Sobre esa base se aplicó QAD (quantization-aware distillation) con adaptadores LoRA de rango 64 entrenados a partir de las distribuciones de next-token del profesor FP32 sobre 512 pasajes de Dolma 3 repartidos en ocho dominios, simulando el redondeo de pesos INT8 channelwise e INT4 blockwise. El checkpoint de la época 1 se seleccionó con 64 pasajes de desarrollo independientes, se fusionó y se exportó con la misma receta de cuantización dinámica usada en la línea base sin QAD. El resultado es un paquete un 74 % más pequeño que FP32, con prefill entre 1,9 y 2,1 veces más rápido y decodificación entre 2,4 y 2,7 veces más rápida.

## Capacidades

- Generación de texto en modo completado (raw completion), con el formato y el tokenizador originales del modelo base.
- Ejecución en CPU mediante el backend CPU de LiteRT-LM 0.20.0, sin necesidad de GPU.
- Despliegue en dispositivos Android (validado en Pixel 10 Pro con Android 17) y en escritorio Linux/WSL2.
- Ventana de contexto de 4.096 tokens para completados de longitud moderada.
- Cuantización INT4-INT8 con cuantización dinámica de activaciones en los kernels de CPU soportados.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- No se documenta soporte multilingüe; el autor no indica la lista de idiomas.

## Casos de uso

- Autocompletado de texto en aplicaciones de escritorio: el paquete INT4-INT8 de 467,6 MB puede cargarse en memoria en un portátil con CPU convencional y ofrecer completados con una latencia de primer token de 0,439 s en un Core i9-13900KF, adecuado para asistencia de escritura integrada.
- Funciones de completado en aplicaciones Android: con 37,77 tokens/s de decodificación en un Pixel 10 Pro, el modelo puede alimentar sugerencias de texto o continuaciones en apps nativas sin depender de la nube.
- Prototipado de pipelines de generación de texto en entornos sin GPU: sirve como modelo de referencia pequeño para validar integraciones con LiteRT-LM antes de escalar a modelos mayores.
- Evaluación de técnicas de cuantización: el repositorio incluye la receta QAD y los resultados de concordancia top-1 con el profesor FP32 (96,19 % frente a 94,92 %), lo que lo convierte en un caso de estudio reproducible para investigar destilación con cuantización.
- Generación de texto en entornos con restricciones de memoria: el paquete FP32 (1.818,9 MB) y el INT4-INT8 (467,6 MB) permiten elegir el equilibrio entre fidelidad y huella de memoria según el dispositivo.
- Completado de prompts largos con contexto de 4.096 tokens: útil para tareas de continuación de documentos o resúmenes extractivos donde el prompt ocupa una fracción significativa de la ventana.
- Inferencia en WSL2 sobre Windows: el autor documenta el uso del wheel de Linux dentro de Ubuntu en WSL2 como solución para errores de asignación de tensores en AMD con el paquete INT4-INT8.

## Benchmarks y rendimiento

El autor publica mediciones de CPU con seis ejecuciones por paquete y plataforma, cuatro hilos de CPU, top-k 1 y temperatura 0. El límite de generación fue de 1.100 tokens en PC y 500 en Pixel. Las filas FP32 son mediciones de referencia guardadas con el mismo protocolo.

| Plataforma | Modelo | TTFT mediana | Prefill | Decode |
|---|---|---:|---:|---:|
| Intel Core i9-13900KF, Ubuntu WSL2 | FP32 | 0,853 s | 28,74 tok/s | 17,22 tok/s |
| Intel Core i9-13900KF, Ubuntu WSL2 | INT4-INT8 Dolma QAD | 0,439 s | 55,92 tok/s | 46,78 tok/s |
| Pixel 10 Pro, Android 17 | FP32 | 1,265 s | 19,15 tok/s | 15,97 tok/s |
| Pixel 10 Pro, Android 17 | INT4-INT8 Dolma QAD | 0,590 s | 40,62 tok/s | 37,77 tok/s |

Resultados de fidelidad de la cuantización: en 64 pasajes reservados adicionales, el paquete QAD exportado coincidió con el token top-1 del FP32 el 96,19 % de las veces, frente al 94,92 % sin QAD. La perplejidad fue similar en ambos casos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica, el modelo está diseñado para ejecutarse en CPU. El paquete INT4-INT8 ocupa 467,6 MB en disco y el FP32 1.818,9 MB.
- GPU recomendadas: no se documentan; el backend validado es CPU.
- Cabe en cualquier CPU de escritorio o móvil moderna: validado en Intel Core i9-13900KF (WSL2) y en Pixel 10 Pro (Android 17).
- Opciones de despliegue: LiteRT-LM 0.20.0 con backend CPU, mediante `litert-lm run --from-huggingface-repo robinkrystufek/olmicro-450m-base-litertlm <paquete> --backend cpu`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: TTFT de 0,439 s y 46,78 tok/s de decodificación en Core i9-13900KF; TTFT de 0,590 s y 37,77 tok/s en Pixel 10 Pro, con el paquete INT4-INT8 y cuatro hilos de CPU.
- Advertencia de plataforma: en AMD sobre Windows, el paquete INT4-INT8 puede fallar al asignar tensores o inicializar el motor con el wheel nativo de Windows; el autor recomienda usar el wheel de Linux de LiteRT-LM 0.20.0 dentro de Ubuntu en WSL2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robinkrystufek/olmicro-450m-base-litertlm | 450M | 4.096 | LiteRT-LM, FP32 e INT4-INT8 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| allenai/olmicro-450m-base | 450M | no disponible | Pesos del modelo base (formato no especificado en la información disponible) | no disponible en la información proporcionada | Hugging Face |
| Otros modelos de 450M para on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: el autor advierte que la generación greedy puede repetir texto o continuar el prompt en un formato inesperado. No está ajustado para instrucciones ni para diálogo.
- Riesgo de alucinación inherente a un modelo base de 450M parámetros; no se han publicado evaluaciones de factualidad.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas soportados no documentados; no hay garantía de rendimiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente y el dataset Dolma 3 tienen sus propias condiciones que conviene verificar antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La cuantización INT4-INT8 introduce una pérdida de fidelidad respecto al FP32: la concordancia top-1 es del 96,19 % con QAD, no del 100 %.
- El soporte de plataformas es limitado: se documentan problemas en AMD sobre Windows con el wheel nativo y se recomienda WSL2.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no es adecuado para pipelines que requieran esas funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robinkrystufek/olmicro-450m-base-litertlm
- Modelo base: https://huggingface.co/allenai/olmicro-450m-base
- Resultados de tests (TEST_RESULTS.md): https://huggingface.co/robinkrystufek/olmicro-450m-base-litertlm/blob/main/TEST_RESULTS.md
- Procedencia y conversión (PROVENANCE.md): https://huggingface.co/robinkrystufek/olmicro-450m-base-litertlm/blob/main/PROVENANCE.md

# Sihyeon02/qwen35-4b-tool-necessity-check

## Resumen

`Sihyeon02/qwen35-4b-tool-necessity-check` es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario Sihyeon02 como comprobación retrospectiva de una semilla para su participación en la White Circle Halo Competition. Su propósito es especializar al modelo en la decisión de si es necesario invocar una herramienta (tool necessity check) dentro de flujos conversacionales con tool calling, reduciendo llamadas innecesarias y mejorando la precisión balanceada entre "llamar" y "no llamar".

El modelo tiene 4.659.865.088 parámetros (aproximadamente 4,66 mil millones), se distribuye en formato safetensors con un tamaño de repositorio de 9,3 GB y está etiquetado como `image-text-to-text`, lo que indica que hereda capacidades multimodales del modelo base. La licencia es Apache 2.0, lo que permite uso comercial con atribución.

Su relevancia radica en que aborda un problema práctico de los agentes con herramientas: la sobre-invocación. Según la model card, el ajuste reduce las llamadas por ítem de 1,866 a 0,538 y los tokens de finalización de 114,24 a 36,88, manteniendo o mejorando la precisión en la decisión de llamada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; familia qwen3_5, con atención GatedDeltaNet según las referencias de entrenamiento) |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales del Hub: pipeline `image-text-to-text`, tags `halo`, `tool-calling`, `conversational`, `endpoints_compatible`; modelo base `Qwen/Qwen3.5-4B` (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`); 34 descargas y 0 likes en el momento de la consulta; creado y actualizado el 14 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante una combinación de SFT, GRPO ambiental (environmental GRPO) y GRPO offline, ejecutados con semilla de entrenamiento 101. Los 109 grupos offline se recogieron con el modelo Qwen3 anterior. Los rollouts de entrenamiento utilizaron prefill de Triton GatedDeltaNet, lo que sugiere que la arquitectura base incorpora capas de atención lineal de tipo GatedDeltaNet junto con atención estándar.

La evaluación se realizó con el parser nativo de herramientas `qwen3_xml`, con modo de razonamiento (etiquetas think) activado y sin batch invariance. El ajuste se centra en la tarea When2Call (decidir si procede llamar a una herramienta) y en tareas de registro (record tasks), con evaluación adicional sobre BFCL. No se detalla la composición exacta del dataset de entrenamiento ni el número total de tokens utilizados.

## Capacidades

- Generación de texto y razonamiento conversacional en formato multi-turno.
- Decisión de necesidad de herramienta (tool necessity check): determina si una consulta requiere invocar una función o si puede responderse directamente.
- Tool calling / function calling con el formato nativo `qwen3_xml` de Qwen.
- Modo de razonamiento (etiquetas think) disponible durante la inferencia, según la configuración de evaluación descrita.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text` heredado del modelo base).
- Capacidades multilingües: no disponibles en los metadatos; no se especifican idiomas.
- Soporte de agentes y razonamiento multi-paso: orientado a flujos de agente con herramientas, aunque la tarea principal es la decisión binaria llamar/no llamar.

## Casos de uso

- Enrutador de herramientas en agentes: el modelo decide, antes de ejecutar una función, si la consulta del usuario realmente la necesita. Es adecuado porque el ajuste reduce las llamadas por ítem de 1,866 a 0,538, lo que evita invocaciones superfluas y costes asociados.
- Atención al cliente con herramientas: en un asistente que dispone de APIs de consulta de pedidos o tickets, el modelo evita llamar a la API cuando la pregunta es puramente informativa, reduciendo latencia y tokens de salida (de 114,24 a 36,88 según la model card).
- Optimización de costes en pipelines de agentes: al disminuir las llamadas y los tokens generados, se reduce el gasto por consulta en despliegues con APIs de pago.
- Sistemas de registro estructurado (record tasks): el modelo muestra una tasa de éxito sin exceso del 68,32 % frente al 39,58 % del punto de partida, por lo que es adecuado para extraer y registrar información en bases de datos sin duplicar operaciones.
- Evaluación de calidad de tool calling en producción: puede usarse como clasificador previo para filtrar invocaciones antes de un modelo mayor, aprovechando su tamaño reducido (~4,66 B) y su licencia Apache 2.0.
- Integración en flujos conversacionales multimodales: al heredar el pipeline `image-text-to-text`, puede recibir imágenes junto al texto y decidir si se necesita una herramienta para responder sobre el contenido visual.
- Despliegue en entornos con recursos limitados: con ~4,66 B de parámetros, es viable en GPUs de consumo mediante cuantización, aunque el autor no publica versiones cuantizadas.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan el punto de partida (E1) con este ajuste (semilla 101):

| Metrica | Antes | Despues | Diferencia / nota |
|---|---|---|---|
| When2Call, precisión balanceada (451 ítems, semilla 17) | 78,17 % | 84,38 % | +6,21 pp (IC 95 %: +3,48 a +9,07) |
| When2Call, precisión balanceada (3 semillas: 17, 29, 43) | 78,07 % | 84,26 % | +6,20 pp (IC 95 %: +3,53 a +8,94) |
| Record success sin exceso | 39,58 % | 68,32 % | Mejora |
| Llamadas por ítem | 1,866 | 0,538 | Reducción |
| Tokens de finalización | 114,24 | 36,88 | Reducción |
| Latencia media por ítem | 1,671 s | 0,680 s | Reducción |
| BFCL correctness global | 292/339 | 296/339 | IC incluye cero |
| BFCL ítems ejecutables | 127/159 | 143/159 | Mejora |
| BFCL ítems de irrelevancia | 165/180 | 153/180 | Empeora |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con ~4,66 B de parámetros, en FP16/BF16 se estiman aproximadamente 9,3 GB de pesos (coherente con el tamaño del repositorio de 9,3 GB), más overhead de activaciones y contexto; en cuantización de 8 bits rondaría los 5 GB y en 4 bits los 3 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantización; para despliegue de producción se usarían A100/H100/L40S, pero son estimaciones no confirmadas por el autor.
- Cabe en consumer GPU: sí, previsiblemente en RTX 3090/4090 en FP16 y en GPUs de 8-12 GB con cuantización, sujeto a verificación.
- Opciones de despliegue: transformers (librería declarada); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card reporta una latencia media por ítem de 0,680 s tras el ajuste (frente a 1,671 s antes), en el entorno de evaluación del autor; no se especifica el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sihyeon02/qwen35-4b-tool-necessity-check | ~4,66 B | no disponible | When2Call 84,38 % (bal. acc.); BFCL 296/339 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B (no confirmado) | no disponible | Punto de partida del ajuste | no disponible en la información | Hugging Face |
| Qwen3 (modelo anterior citado en la model card) | no disponible | no disponible | Usado para recoger los 109 grupos offline | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (por ejemplo, otros modelos de 4 B orientados a tool calling); la información disponible solo permite la comparación con el modelo base y con Qwen3 como referencia histórica del autor.

## Limitaciones y advertencias

- El ajuste empeora el rendimiento en ítems de irrelevancia de BFCL (de 165/180 a 153/180), por lo que puede rechazar llamadas que sí eran necesarias en ese tipo de casos.
- La mejora en BFCL global (292/339 a 296/339) tiene un intervalo de confianza que incluye cero, por lo que no es estadísticamente concluyente.
- Es una comprobación retrospectiva de una sola semilla (101) para una competición; no hay validación independiente publicada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4 B, cabe esperar limitaciones propias del tamaño.
- Idiomas soportados: no disponibles en los metadatos; no se garantiza cobertura multilingüe.
- Longitud de contexto: no disponible; no se puede confirmar el soporte de conversaciones largas.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base Qwen/Qwen3.5-4B debe verificarse por separado.
- El modelo está orientado a una tarea muy concreta (decisión de necesidad de herramienta); su uso fuera de ese ámbito no está validado.
- Los datos de entrenamiento y la composición del dataset no se detallan, lo que dificulta evaluar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sihyeon02/qwen35-4b-tool-necessity-check
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Writeup de la competición: https://huggingface.co/spaces/Sihyeon02/halo-tool-necessity-writeup

# Walkowicz/kairos-pi-2.0-low

## Resumen

Kairos PI 2.0 Low es un modelo de decisión no autorregresivo de 153,1 millones de parámetros, desarrollado por Walkowicz y afinado a partir de `dmis-lab/UltraBERT-150M`. No genera texto libre: su función es producir decisiones calibradas sobre un conjunto cerrado de opciones, lo que el autor denomina "System-1 decision encoder". Resuelve el problema del enrutamiento y la clasificación de baja latencia en entornos de producción, con capacidad de abstención activa cuando la confianza es insuficiente.

El modelo está diseñado para elección múltiple de hasta 255 opciones en una sola pasada, verificación binaria (`noul`), puntuación continua y abstención calibrada. Según la model card, alcanza un 100,0 % de recall de abstención con una latencia p50 de 93,68 ms en CPU con ONNX INT8 selectivo (223 MB), lo que lo sitúa en el terreno de los modelos desplegables en hardware modesto sin GPU.

Es bilingüe inglés y portugués de Brasil, con un currículo de ajuste fino en cuatro etapas sobre un corpus de 18K ejemplos con anclaje 50/50 EN/PT-BR. Su relevancia actual radica en la combinación de calibración explícita (ECE de 0,0385), invariancia al orden de las opciones (100 %) y abstención fiable, propiedades poco habituales en clasificadores pequeños y críticas en pipelines de decisión automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder no autorregresivo (base UltraBERT-150M) |
| Parametros totales | 153.110.791 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (ONNX), INT8 selectivo (ONNX) |
| Idiomas soportados | en, pt (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8 selectivo) |

## Arquitectura y entrenamiento

El modelo parte de `dmis-lab/UltraBERT-150M`, un encoder tipo BERT de 153,1 M de parámetros, y se ajusta mediante un currículo de cuatro etapas con destilación cero ("zero-distillation curriculum") sobre un corpus de 18K ejemplos con anclaje bilingüe 50/50 EN/PT-BR. La arquitectura es no autorregresiva: no decodifica tokens secuencialmente, sino que produce directamente una distribución de decisión sobre las opciones candidatas presentadas en la entrada.

La calibración se realiza mediante L-BFGS sobre la log-verosimilitud negativa (NLL), con un protocolo declarado de "zero leakage" y un holdout bloqueado de 1.200 ejemplos. El autor reporta propiedades de invariancia al orden de las opciones (100 % en 33 pares "twins") y una abstención activa con recall del 100 % sobre el conjunto de prueba de seguridad. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del recuento de ejemplos y el equilibrio de idiomas.

## Capacidades

- Clasificación y enrutamiento de elección múltiple con hasta 255 opciones en una sola pasada.
- Verificación binaria mediante la etiqueta `noul`.
- Puntuación continua (scoring) sobre candidatos, útil para ranking y umbrales.
- Abstención activa calibrada: el modelo puede rechazar decidir cuando la confianza es baja.
- Calibración de probabilidades con ECE de 0,0385, apta para umbrales operativos.
- Invariancia al orden de presentación de las opciones (100 % en la prueba de twins).
- Bilingüe inglés y portugués de Brasil.
- Inferencia en CPU con ONNX INT8 selectivo (223 MB, 93,68 ms p50).
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso autorregresivo.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica una consulta entrante entre hasta 255 categorías o colas en una sola pasada, con abstención cuando la confianza cae por debajo del umbral, derivando a revisión humana.
- Moderación de contenido binaria: uso de la verificación `noul` para decidir si un texto cumple o no una política concreta, con calibración que permite fijar umbrales de precisión/recall ajustables.
- Clasificación de intenciones en asistentes conversacionales en portugués de Brasil e inglés, con latencia inferior a 100 ms en CPU y sin necesidad de GPU.
- Filtrado previo en pipelines RAG: scoring continuo de candidatos recuperados para descartar documentos irrelevantes antes de pasarlos a un modelo generativo, reduciendo coste y latencia.
- Decisión de escalado en sistemas de atención automatizada: el modelo decide si una conversación debe escalarse a un agente humano, con abstención calibrada para minimizar falsos negativos.
- Etiquetado y triaje en entornos con hardware limitado: despliegue en contenedores CPU-only o dispositivos edge gracias al ONNX INT8 de 223 MB, sin dependencia de GPU.
- Verificación de pares en control de calidad de datos: comprobar si dos textos son equivalentes o si una respuesta satisface un criterio binario antes de incorporarlos a un dataset.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Holdout bloqueado (1.200 ejemplos), exactitud | 84,36 % |
| Holdout bloqueado, F1 | 89,08 % |
| INT8 CPU, exactitud | 84,87 % |
| PT-BR, exactitud | 82,74 % |
| Abstención, recall | 100 % (33/33 twins) |
| ECE (calibración) | 0,0385 |
| Invariancia al orden | 100 % |
| Decision Index Probe | 30,12 (+17,42) |
| Latencia p50 CPU (INT8 ONNX) | 93,68 ms |
| Tamano INT8 ONNX | 223,00 MB |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para inferencia en CPU.
- GPU recomendadas: no aplica; cualquier GPU con soporte ONNX Runtime puede ejecutarlo, pero no es el escenario objetivo.
- Consumer GPU: cabe holgadamente en cualquier GPU de consumo, aunque el despliegue previsto es CPU-only.
- Despliegue: ONNX Runtime (FP32 o INT8 selectivo), transformers con safetensors; compatible con endpoints de Hugging Face.
- Latencia: 93,68 ms p50 en CPU con INT8 selectivo según la model card.
- Huella en disco: 223 MB en INT8 ONNX; 1,5 GB de repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos PI 2.0 Low | 153,1 M | no disponible | Clasificación/decisión calibrada | Apache 2.0 | Hugging Face |
| UltraBERT-150M (base) | 153,1 M | no disponible | Encoder general | no disponible | Hugging Face |
| Modelos de clasificación BERT-base | ~110 M | 512 tokens típico | Clasificación de texto | variable | Hugging Face |

No se dispone en la información proporcionada de comparativas directas con modelos de decisión equivalentes; la comparación con UltraBERT-150M es la más pertinente por linaje directo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni admite tool calling ni razonamiento multi-paso.
- Solo soporta inglés y portugués de Brasil; el rendimiento en otros idiomas no está caracterizado.
- La longitud de contexto no está documentada en la información disponible, lo que limita la planificación de entradas largas.
- El conjunto de evaluación es pequeño (1.200 ejemplos de holdout, 33 twins), por lo que las métricas reportadas tienen intervalos de confianza amplios.
- Riesgo de alucinación estructural bajo al ser clasificación cerrada, pero la calidad depende de que las opciones candidatas cubran el espacio real de decisión.
- La abstención calibrada debe validarse en el dominio de despliegue; los umbrales óptimos pueden diferir de los del holdout del autor.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base UltraBERT-150M.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha: no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-pi-2.0-low
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
- BENCHMARK.md: https://huggingface.co/Walkowicz/kairos-pi-2.0-low/blob/main/BENCHMARK.md
- DATASET_CARD.md: https://huggingface.co/Walkowicz/kairos-pi-2.0-low/blob/main/DATASET_CARD.md

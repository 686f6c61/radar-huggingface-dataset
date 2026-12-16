# todo1111/drawing-ocr-reader-z28b

## Resumen

`todo1111/drawing-ocr-reader-z28b` es un modelo de OCR especializado en el análisis de recortes de planos de ingeniería (engineering drawings). Desarrollado por el usuario `todo1111`, se trata de un fine-tuning mediante LoRA (rango 16) sobre el modelo base `Qwen/Qwen3.5-2B`, con los adaptadores fusionados en los pesos finales. Su tarea concreta es recibir un recorte de un plano y devolver un objeto JSON con la estructura `{"type": ..., "text": ...}`, clasificando el contenido del recorte (dimensión, tolerancia, nota, etc.) y transcribiendo el texto.

El modelo resuelve un problema muy específico: la lectura automática de anotaciones en planos técnicos, incluyendo casos degradados como recortes con caracteres cortados o parcialmente visibles. La versión z28b introduce un nuevo tipo de salida, `unreadable`, para recortes que no pueden leerse con fiabilidad, y mejora de forma notable el rendimiento sobre recortes "sucios" (simulando condiciones reales de detección imperfecta) respecto a la versión anterior z27.

Es relevante porque aborda un nicho poco cubierto por los modelos generalistas: la extracción estructurada de información de planos de ingeniería, con un formato de salida estricto y pensado para integrarse en pipelines de digitalización de documentación técnica. El modelo tiene 2.213.241.664 parámetros y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-2B, fine-tuning LoRA r16 fusionado en pesos) |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (la model card está en japonés y el dominio es lectura de planos técnicos; el idioma de las anotaciones no se especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ha ajustado mediante LoRA con rango 16, fusionando posteriormente los adaptadores en los pesos finales para su distribución en formato safetensors. No se especifica la arquitectura interna del modelo base más allá de su nombre, ni la longitud de contexto nativa.

Los datos de entrenamiento son exclusivamente sintéticos: planos generados por un generador propio (versión v28) a partir de piezas de Zero-to-CAD. El conjunto consta de 26.843 líneas, entrenado durante 1 época, con aumento de datos consistente en texto pequeño con probabilidad p=0.6 y escalado entre el 30 % y el 100 %. Respecto a la versión z27, se ajustó la generación de recortes para acercarla a cómo se leen planos reales: desplazamiento de las cajas de detección (distribución de ratios de altura de letra), expansión en las cuatro direcciones, borrado con blanco de otras cajas del mismo plano (con un 1/4 de los casos sin borrar), agrupación de ítems adyacentes en una sola caja y fusión de las cajas de tolerancia geométrica superior e inferior. Se introdujo el nuevo tipo `unreadable` para recortes con caracteres cortados en el borde o con solo una parte de un datum. También se añadieron al generador v28 casos de radios con tolerancia (R5.5 +0.3/-0.5, R3.5 ±0.2), ranuras con dos tolerancias (11 +0.7/0 ×8 +0.2/0) y tolerancias decimales de un dígito con texto pequeño (±0.2 frente a ±0.02, +0.2/0 frente a +0.02/0).

## Capacidades

- Clasificación y transcripción de recortes de planos de ingeniería en formato JSON con campos `type` y `text`.
- Detección de recortes no legibles mediante el tipo `unreadable` (caracteres cortados, datums parciales).
- Discriminación de contenido no relevante (tablas, tolerancias generales, cajetín, notas) devolviendo `none` cuando el recorte no corresponde a un ítem.
- Manejo de tolerancias dimensionales, tolerancias geométricas, radios con tolerancia, ranuras con doble tolerancia y decimales de precisión variable.
- Lectura de texto pequeño (aumento de datos con caracteres entre el 30 % y el 100 % de escala).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni multilingüismo más allá del dominio específico.

## Casos de uso

- Digitalización de planos de ingeniería: el modelo recibe cada recorte detectado por un pipeline de OCR/detección y devuelve el tipo de anotación y su texto, permitiendo reconstruir la información estructurada de un plano en formato JSON.
- Control de calidad en la extracción de tolerancias: al distinguir entre `dim`, `tol`, `none` y `unreadable`, el pipeline puede marcar automáticamente los recortes dudosos para revisión humana en lugar de propagar errores.
- Integración en flujos CAD/CAM: la salida JSON con tipo y texto encaja directamente en procesos de verificación de cotas y tolerancias frente a especificaciones de fabricación.
- Procesamiento de documentación técnica heredada: planos escaneados con detección imperfecta generan recortes "sucios"; la versión z28b está entrenada específicamente para ese escenario (94,3 % de acierto en recortes degradados frente al 79,4 % de z27).
- Clasificación previa de regiones de plano: usar el tipo `none` para descartar tablas, cajetín y notas generales antes de aplicar extracción más costosa.
- Detección de recortes inválidos en pipelines de OCR: el tipo `unreadable` permite filtrar recortes mal segmentados (caracteres cortados, datums parciales) sin necesidad de un clasificador adicional.
- Generación de datasets etiquetados: el modelo puede asistir en el etiquetado de recortes reales para iterar sobre el generador sintético y mejorar versiones futuras.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validación sintético (v28, 50 planos). La métrica es el porcentaje de acierto conjunto en tipo y texto:

| Escenario | z27 | z28b (este modelo) |
|---|---|---|
| Recortes limpios (2.253 ítems) | 97,1 | 95,5 |
| Recortes degradados como planos reales (2.164 ítems) | 79,4 | 94,3 |
| Recortes degradados, tipo `tol` | 90,2 | 93,6 |
| Recortes limpios, tipo `tol` | 90,5 | 92,2 |
| Recortes degradados, tipo `none` | 36,8 | 98,5 |
| Recortes degradados, tipo `unreadable` | 0 | 86,6 |

La caída en recortes limpios (de 97,1 a 95,5) se atribuye principalmente a dos causas: recortes legibles clasificados como `unreadable` (21 casos) y diámetros sin símbolo φ (estilo JIS) clasificados como `dim` (8 casos). El propio autor advierte que este conjunto de validación se genera con el mismo método que el entrenamiento y no representa el rendimiento sobre planos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 2.213 millones de parámetros, una estimación orientativa sería de aproximadamente 4,5 GB en fp16 y 2,5 GB en cuantización de 4 bits, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no confirmado; por tamaño de parámetros sería viable en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: no disponibles. El formato de pesos es safetensors, compatible con frameworks estándar de inferencia, pero no se documenta ninguno concreto.
- Latencia y throughput: no disponibles.
- Configuración de inferencia recomendada por el autor: pensamiento desactivado (`enable_thinking=False`) y temperatura 0.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única comparación disponible es con la versión anterior del mismo modelo (z27), cuyos resultados se reflejan en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| drawing-ocr-reader-z28b | 2.213.241.664 | No disponible | Apache 2.0 | Hugging Face |
| drawing-ocr-reader-z27 | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento y validación son exclusivamente sintéticos (generador propio sobre piezas de Zero-to-CAD); el rendimiento en planos reales no está medido y puede diferir sustancialmente de las cifras publicadas.
- El modelo está entrenado para un formato de salida JSON muy concreto (`type`/`text`); fuera de ese contrato de entrada/salida su comportamiento no está documentado.
- La caída de rendimiento en recortes limpios respecto a z27 (97,1 % a 95,5 %) indica una regresión en ese escenario, con tendencia a clasificar recortes legibles como `unreadable`.
- Los diámetros sin símbolo φ (estilo JIS) se clasifican erróneamente como `dim` en algunos casos.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio de planos de ingeniería.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene sus propias condiciones que conviene verificar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.
- Es imprescindible usar temperatura 0 y desactivar el modo de pensamiento para obtener el formato de salida esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z28b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

# todo1111/drawing-ocr-reader-z40

## Resumen

drawing-ocr-reader-z40 es un modelo de OCR especializado en recortes de planos de ingeniería mecánica, desarrollado por el usuario todo1111 en Hugging Face. Se trata de un ajuste fino (LoRA de rango 16 fusionado en los pesos) de Qwen/Qwen3.5-2B, con 2.213.241.664 parámetros totales, entrenado durante una época sobre datos sintéticos generados a partir de componentes de Zero-to-CAD.

El modelo resuelve un problema muy concreto: dado un recorte de un plano técnico (habitualmente de estilo GB chino), devuelve un único objeto JSON con la clasificación del elemento (`type`) y su texto transcrito (`text`), cubriendo más de veinte categorías como cotas con tolerancia, llamadas de taladro, roscas, tolerancias geométricas, rugosidad, tratamientos, bloques de título, listas de materiales o tablas de especificaciones.

Su relevancia es acotada pero clara: los modelos de OCR generalistas rara vez respetan la estructura semántica de un plano (cota, tolerancia, símbolo, nota), por lo que un modelo pequeño de 2B parámetros con licencia Apache 2.0 y un prompt cerrado puede integrarse como componente de un pipeline de digitalización de planos sin requerir hardware de gran tamaño. Es un modelo recién publicado (25 de diciembre de 2026) con 0 descargas y 0 likes, por lo que no existe todavía validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste fino LoRA r16 fusionado en los pesos |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se han publicado variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (el OCR está orientado a planos con texto en chino GB, japonés y notación simbólica técnica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 4,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ha ajustado mediante LoRA de rango 16 durante una única época, fusionando el adaptador en los pesos finales. El entrenamiento se ha realizado exclusivamente sobre recortes sintéticos de planos generados a partir de piezas de Zero-to-CAD, con la misma configuración de entrenamiento, preguntas y número de filas que el modelo previo z29a del mismo autor.

Los cambios respecto a z29a son únicamente de datos: se normalizó la escritura de tolerancias (un espacio antes de ± y tolerancias apiladas, ninguno después de ±), se limpió el texto de las respuestas `tol` eliminando anotaciones entre paréntesis, palabras posteriores y marcas previas que no fueran dimension o tolerancia, y se añadieron 3.000 filas de `tol` con caracteres vecinos (anotaciones entre paréntesis, marcas previas, cotas adyacentes, marcas circulares). No se menciona RLHF, DPO ni aprendizaje por refuerzo en la información proporcionada.

El prompt de inferencia forma parte del modelo: es una instrucción larga y cerrada que define la taxonomía de tipos (`basic_dim`, `ref_dim`, `limit_dim`, `fit`, `tol`, `hole`, `thread`, `dia`, `radius`, `angle`, `chamfer`, `dim_other`, `dim`, `general_tol`, `gdt`, `datum`, `rough`, `rough_general`, `treatment`, `weld`, `knurl_mark`, `local_note`, `note`, `title`, `bom`, `revision`, `spec_table`, `view`, `balloon`), prescribe la regla de "elegir el primero que coincida", la representación de símbolos (Φ, ±, °, ×, ↧, ⌴, ⌵, □) y el formato de salida JSON, incluyendo una salida `{"type": "none", "text": ""}` cuando el recorte no contiene texto. El autor indica que la entrada debe usarse literalmente y con el modo de razonamiento desactivado (se refiere a las etiquetas think del modelo base) y temperature 0.

## Capacidades

- OCR estructurado de recortes de planos de ingeniería mecánica, con clasificación en 29 tipos de elemento más la clase `none`.
- Extracción de texto literal tal como aparece impreso, incluyendo símbolos técnicos (Φ, ±, °, ×, ↧, ⌴, ⌵, □) y notación de tolerancias.
- Manejo de elementos multilínea: notas y requisitos técnicos se devuelven uniendo las líneas con un salto de línea dentro de un único ítem.
- Salida estructurada en JSON para bloques de título, listas de materiales, tablas de revisión y tablas de especificaciones, con campos `fields`, `records` y `text`.
- Robustez parcial ante elementos vecinos: el prompt indica ignorar texto de elementos adyacentes o líneas en los bordes del recorte, y se añadieron 3.000 filas de `tol` con caracteres vecinos para reforzar este caso.
- Clasificación de tolerancias geométricas (`gdt`), símbolos de datum, rugosidad superficial (con y sin valor), tratamientos térmicos, soldadura y moleteado.
- Detección de ausencia de texto (`none`) para evitar inventar contenido.
- No se documenta soporte de tool calling, agentes, visión general fuera del recorte o multimodalidad de audio.

## Casos de uso

- Digitalización de planos heredados: el modelo convierte cada recorte en un objeto JSON tipado que puede volcarse a una base de datos o a un CAD, permitiendo reconstruir cotas, tolerancias y notas sin transcripción manual.
- Integración en un pipeline OCR por etapas: un detector de regiones recorta cada elemento del plano y drawing-ocr-reader-z40 clasifica y transcribe; el tipo devuelto decide el postprocesado (por ejemplo, parsear `fit` con su código H7/g6 o `tol` con su formato +0.02/0).
- Extracción de tablas de especificaciones: para los tipos `title`, `bom`, `revision` y `spec_table` el modelo devuelve `fields` y `records` con etiquetas tal como aparecen, lo que permite poblar directamente una hoja de cálculo de lista de materiales o de datos de engranajes, muelles o taladros.
- Población de un sistema PLM o ERP: al emitir `fields` etiqueta-valor para el bloque de título (material, número de pieza, escala, fecha), el resultado es directamente ingerible por un gestor documental sin heurísticas adicionales.
- Control de calidad de dibujos: el campo `type` permite detectar ausencias o excesos (por ejemplo, cotas sin tolerancia donde se espera `tol`, o falta del bloque `general_tol`), alimentando reglas de revisión automática.
- Auditoría de requisitos técnicos: las notas y requisitos (`note`) y los tratamientos (`treatment`) se extraen como texto íntegro para indexarlos en un buscador interno y responder consultas sobre condiciones de tratamiento o inspección.
- Extracción de tolerancias geométricas y datum para metrología: los recortes de `gdt` y `datum` se clasifican y transcriben para generar las características de un programa de inspección CMM.
- Traducción y normalización de planos chinos GB a notación ISO: al devolver los símbolos normalizados (Φ, ±, ⌴, ⌵) y el texto literal, un postprocesado puede mapear denominaciones chinas a equivalentes internacionales.

## Benchmarks y rendimiento

El autor publica únicamente una validación sobre datos sintéticos, midiendo el porcentaje de recortes con acierto simultáneo en tipo y texto, para recortes limpios y con degradación (corrupción) del recorte:

| Metrica (val sintetico) | z29a | z40 (este modelo) |
|---|---|---|
| Global | 93,5 / 92,7 | 90,7 / 90,5 |
| tol (respecto a respuesta sin anotaciones) | 89,8 / 89,6 | 91,4 / 92,4 |
| tol con caracteres vecinos (429 casos) | — | 90,9 |
| gdt | 96,6 / 96,3 | 96,1 / 95,7 |
| dim | 86,9 / 86,1 | 84,5 / 83,7 |
| Legibles pero marcados como unreadable (casos) | 13 / 7 | 25 / 10 |

No se publican resultados de MMLU, HumanEval, GSM8K ni de ningún benchmark generalista, ni mediciones sobre planos reales. El propio autor advierte que las cifras de validación sintética pueden no corresponderse con planos reales y recomienda primar la comprobación sobre planos reales.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (16 bits): del orden de 4,4 GB de pesos más la caché KV; con una ventana de contexto no publicada, la VRAM adicional por contexto es proporcional al tamaño de esa ventana.
- Cuantización: no se han publicado pesos GGUF, AWQ ni GPTQ. En una cuantización de 8 bits, el modelo ocuparía aproximadamente 2,2 GB de pesos y en 4 bits alrededor de 1,1 GB, pero estas cifras son estimaciones proporcionales al tamaño de los pesos safetensors y no han sido verificadas por el autor.
- GPU recomendadas: por tamaño, cualquier GPU con 6-8 GB de VRAM es suficiente a 16 bits. Una RTX 4060 Ti, RTX 4070 o RTX 4090 puede ejecutar el modelo holgadamente; en entornos de servidor, una L4, A10G o A100 lo ejecutan sin problema de memoria.
- Cabe en GPUs consumer actuales: sí, al ser un modelo de 2,2B parámetros en safetensors de 4,4 GB. No se han publicado pruebas concretas en hardware específico.
- Opciones de despliegue: al publicarse solo safetensors, el despliegue natural es con vLLM, Transformers o TGI. Para CPU o consumo, el modelo necesita convertirse primero a GGUF, cuantización no publicada por el autor.
- Latencia y throughput: no disponibles. El autor prescribe temperatura 0 y el modo de razonamiento desactivado, lo que reduce el número de tokens generados, pero no se publican medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-ocr-reader-z40 | 2,21B | No disponible | OCR de planos de ingeniería con salida JSON tipada (29 tipos) | Apache 2.0 | HF (0 descargas) |
| drawing-ocr-reader-z29a | No disponible | No disponible | Mismo enfoque, versión previa del mismo autor | Apache 2.0 (según model card) | HF |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | LLM multimodal generalista | No disponible | HF |

El autor ha creado ambas variantes con la misma receta; los datos comparativos de la validación sintética indican que z40 mejora tolerancias con caracteres vecinos a costa de un ligero descenso global y en dimensiones simples. No hay modelos comparables publicados con la misma taxonomía cerrada en la información disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos derivados de Zero-to-CAD; el autor advierte explícitamente de que la validación sintética puede no trasladarse a planos reales y debe comprobarse sobre ellos.
- En la validación sintética, 25 de los recortes limpios legibles (frente a 13 en z29a) y 10 de los degradados se clasifican como `unreadable`, es decir, el modelo descarta contenido legítimo en algunos casos.
- Regresión respecto a z29a en la categoría `dim` (86,9 → 84,5 en limpio) y ligera caída global (93,5 → 90,7).
- El prompt no es un usuario libre con intención general: el modelo espera una instrucción fija muy larga que debe reproducirse literalmente. Cualquier desviación puede romper el formato JSON de salida.
- Riesgo de alucinación de texto: el modelo puede inventar caracteres ausentes en el recorte; el autor pide expresamente no inventar, pero la alucinación en OCR sigue siendo una fuente conocida de error.
- Orientación multilingüe no documentada; el texto de los planos de referencia es chino GB, y no se especifica capacidad para otros idiomas.
- Sin datos de sesgos ni de contexto máximo; no se documenta ventana de contexto ni longitud máxima de recorte.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero al ser un finetune sobre Qwen/Qwen3.5-2B debe verificarse que la licencia del modelo base sea compatible (no consta en la información proporcionada).
- Modelo recién publicado, con 0 descargas y 0 likes: no existe evidencia de terceros sobre su comportamiento en producción.
- Solo se publican pesos safetensors; no hay cuantizaciones listas para uso en CPU o en GPUs de baja VRAM.
- No se documenta pipeline de Hugging Face (campo pipeline: no disponible), por lo que la integración ha de hacerse llamando directamente al modelo con el prompt fijado.

## Enlaces

- Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z40
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Referencia mencionada en la model card: Zero-to-CAD (no se proporciona enlace)
- Repositorio, paper, blog o demo: no disponibles

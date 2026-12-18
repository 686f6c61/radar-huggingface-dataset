# todo1111/drawing-ocr-reader-z35b

## Resumen

drawing-ocr-reader-z35b es un modelo especializado en lectura de recortes de planos de ingeniería (engineering drawings), desarrollado por el usuario todo1111. Se trata de un fine-tune con LoRA (rango 32, aplicado tanto a la parte de lenguaje como a la parte de visión) sobre Qwen/Qwen3.5-2B, con los pesos fusionados en un único checkpoint. El modelo recibe un recorte de plano y devuelve un objeto JSON con dos campos: `type` (tipo de anotación) y `text` (texto leído).

El modelo resuelve un problema muy concreto: extraer de forma estructurada anotaciones técnicas de planos (tolerancias, cotas básicas, tolerancias geométricas, ajustes, cotas límite, datums, balloons, etc.) a partir de recortes individuales. Es relevante para pipelines de digitalización y automatización de documentación técnica, donde la salida JSON estricta permite integrar la lectura directamente en sistemas posteriores sin post-procesado complejo.

Con 2.213.241.664 parámetros (aproximadamente 2,2 mil millones) y un tamaño de repositorio de 4,4 GB, es un modelo pequeño que puede ejecutarse en hardware modesto. El entrenamiento se realizó exclusivamente con datos sintéticos derivados de piezas de Zero-to-CAD (26.790 líneas, 1 época).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-2B, con componente de lenguaje y componente de visión) con fine-tune LoRA fusionado |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponibles (la instrucción de uso está en inglés; la model card está en japonés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal con codificador de visión y decodificador de lenguaje. Sobre esa base se aplicó un fine-tune con LoRA de rango 32, tanto en el lado del lenguaje como en el lado de la imagen, y posteriormente se fusionaron los adaptadores en los pesos finales. El resultado es un checkpoint único en safetensors de 4,4 GB.

El entrenamiento se realizó exclusivamente con planos sintéticos generados a partir de piezas de Zero-to-CAD: 26.790 líneas durante 1 época. La versión z35b introduce cambios respecto a z32v/z33b en la composición del dataset: las tolerancias geométricas pasan de 1.594 a 3.394 líneas (priorizando símbolos similares como ⌓ ⌒ ⌯ ⌖ ○ ⌭ ∠), el 40 % de las líneas de tolerancia geométrica amplían el recorte entre 1,2 y 1,8 veces en ancho y entre 1,4 y 2,4 veces en alto para incluir cotas y notas vecinas (la respuesta sigue siendo solo el recuadro central), las líneas `unreadable` se reducen a la mitad (de 1.734 a 867), `basic_dim` pasa de 144 a 1.244 líneas y se añaden 250 líneas de `datum` y 250 de `balloon`. También se normalizó el formato de escritura: múltiples líneas unidas con « / » sin saltos de línea, espacio antes de « ± » y dos puntos de ancho medio.

## Capacidades

- Lectura de recortes de planos de ingeniería y clasificación del tipo de anotación en un campo `type`.
- Extracción del texto de la anotación en un campo `text`, con salida JSON estricta `{"type","text"}`.
- Clasificación de anotaciones en categorías como `tol`, `gdt`, `basic_dim`, `fit`, `limit_dim`, `datum`, `balloon` y `unreadable`.
- Manejo de recortes ampliados con contexto vecino (cotas y notas adyacentes) devolviendo solo el elemento central.
- Reconocimiento de símbolos de tolerancia geométrica visualmente similares.
- Instrucción de prompt fija en inglés: `Read the middle item of this drawing crop. Output JSON {"type","text"}.`
- Funcionamiento recomendado con el modo de razonamiento desactivado y temperature 0.
- No se documentan capacidades de tool calling, agentes, multilingüismo general ni otros modos especiales.

## Casos de uso

- Digitalización de planos de ingeniería: integrar el modelo en un pipeline que segmenta el plano en recortes y llama al modelo para cada uno, acumulando las salidas JSON en una base de datos estructurada de anotaciones técnicas.
- Control de calidad documental: comparar las anotaciones extraídas por el modelo con las de un plano de referencia para detectar discrepancias en tolerancias o cotas antes de liberar documentación a producción.
- Extracción de tolerancias geométricas: usar el modelo específicamente sobre recortes de marcos de tolerancia (GD&T) para obtener el símbolo y el valor en formato estructurado, aprovechando el refuerzo del dataset en esa categoría.
- Automatización de procesos de inspección: alimentar sistemas de inspección dimensional con las cotas y tolerancias leídas automáticamente, reduciendo la transcripción manual de planos.
- Indexación y búsqueda de planos: generar metadatos estructurados por anotación para permitir búsquedas por tipo de tolerancia, valor o símbolo en un archivo técnico.
- Asistencia a ingenieros en revisión de planos: mostrar al revisor la lectura automática de cada anotación junto al recorte original para acelerar la verificación.
- Prototipado de pipelines CAD/PLM: usar la salida JSON directamente como entrada de sistemas de gestión de datos de producto, dado que el formato fijo evita parsing frágil.

## Benchmarks y rendimiento

El autor publica resultados de validación sobre datos sintéticos (conjunto val sintético alineado con el formato de escritura), midiendo el porcentaje de acierto conjunto de tipo y texto, en dos variantes: recorte limpio y recorte degradado (汚した切り出し).

| Categoría | z33b limpio / degradado | z35b limpio / degradado |
|---|---|---|
| Global | 93,3 / 92,6 | 97,0 / 96,1 |
| tol | 94,1 / 92,8 | 94,7 / 93,2 |
| gdt | 98,9 / 97,5 | 98,9 / 99,4 |
| basic_dim | 93,8 / 87,5 | 100 / 93,8 |
| fit | 90,9 / 90,5 | 90,9 / 85,7 |
| limit_dim | 92,0 / 92,0 | 92,0 / 96,0 |

Recuento de errores (limpio / degradado):

| Tipo de error | z33b | z35b |
|---|---|---|
| Confusión de símbolos de tolerancia geométrica | 0 / 2 | 0 / 1 |
| Marcado como `unreadable` siendo legible | 2 / 0 | 5 / 3 |
| Tolerancia inventada en cota sin tolerancia | 0 / 1 | 1 / 3 |
| Valor 0.0x inexistente inventado | 1 / 4 | 2 / 5 |

El propio autor advierte de que las cifras de validación sintética pueden no corresponderse con el rendimiento en planos reales y recomienda validar con planos reales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación. Con 2,2 mil millones de parámetros, la inferencia en precisión completa (fp16/bf16) requiere aproximadamente 4,4 GB solo de pesos, más overhead de activaciones y del codificador de visión; en cuantización de 8 bits rondaría los 2,2-3 GB y en 4 bits alrededor de 1,5-2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: no disponibles en la documentación. Por tamaño, el modelo es apto para GPU de consumo con al menos 8 GB de VRAM en fp16 y para GPU profesionales (A100, H100) sin problema.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) en fp16, y en tarjetas de 6-8 GB con cuantización (estimación no confirmada por el autor).
- Opciones de despliegue: no documentadas. Al ser un modelo multimodal basado en Qwen3.5, los backends habituales para modelos Qwen multimodales (vLLM, transformers, llama.cpp con soporte multimodal) serían candidatos, pero el autor no especifica ninguno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos especializados en OCR de planos de ingeniería en la información proporcionada. La comparativa más directa disponible es con las versiones anteriores del mismo autor:

| Modelo | Parámetros | Base | Acierto global val sintético (limpio / degradado) | Licencia |
|---|---|---|---|---|
| drawing-ocr-reader-z35b | 2,21 B | Qwen/Qwen3.5-2B | 97,0 / 96,1 | apache-2.0 |
| drawing-ocr-reader-z33b | No disponible | No disponible | 93,3 / 92,6 | No disponible |

No se conocen alternativas comparables de la misma categoría (OCR especializado en planos de ingeniería con salida JSON) en la información disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con planos sintéticos derivados de Zero-to-CAD: el rendimiento en planos reales puede diferir de las cifras de validación sintética, como advierte el propio autor.
- El prompt debe usarse literalmente como en el entrenamiento (`Read the middle item of this drawing crop. Output JSON {"type","text"}.`); variaciones del texto pueden degradar el resultado.
- Recomendado usar el modo de razonamiento desactivado y temperature 0; no se documenta el comportamiento con otros ajustes.
- Errores documentados en validación: confusión de símbolos de tolerancia geométrica, falsos `unreadable`, invención de tolerancias en cotas sin tolerancia y valores 0.0x inexistentes (entre 1 y 5 casos por categoría en el conjunto de validación).
- La categoría `fit` empeora en recortes degradados respecto a z33b (85,7 % frente a 90,5 %).
- No se documentan sesgos conocidos ni evaluación multilingüe; la instrucción de uso está en inglés y la model card en japonés.
- Licencia apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Solo se ha validado sobre recortes individuales; no hay información sobre su comportamiento con planos completos o con anotaciones fuera de las categorías entrenadas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z35b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Zero-to-CAD (fuente de datos de entrenamiento mencionada en la model card): no se proporciona enlace en la información disponible.

# todo1111/drawing-ocr-reader-9b-z27

## Resumen

drawing-ocr-reader-9b-z27 es un modelo de lectura OCR especializado en planos de ingenieria, publicado por el usuario todo1111 en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B mediante LoRA con rango 16, cuyos pesos se han fusionado en el modelo final. La tarea concreta que resuelve es leer un recorte de un plano y devolver una estructura JSON con el tipo de elemento detectado y el texto extraido.

El modelo esta disenado para clasificar y transcribir elementos tipicos de planos tecnicos como agujeros (hole), chaflanes (chamfer), tolerancias geometricas (gdt), datums, tolerancias (tol), ajustes (fit), dimensiones limite (limit_dim), radios (radius) y vistas (view). Su relevancia radica en que automatiza la extraccion estructurada de informacion de documentacion tecnica, un cuello de botella habitual en flujos de ingenieria y manufactura.

El entrenamiento se realizo exclusivamente con planos sinteticos generados a partir de componentes de Zero-to-CAD (generador v27, 26.843 lineas, 1 epoca, aumento de datos de texto pequeno con p=0.4). El modelo tiene 9.409.813.744 parametros y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9.400 millones de parametros aproximadamente. Sobre el se aplico un ajuste fino con LoRA de rango 16, posteriormente fusionado en los pesos finales. No se especifica en la informacion disponible si el modelo base emplea atencion lineal, decodificacion especulativa u otras innovaciones tecnicas.

Los datos de entrenamiento son exclusivamente sinteticos: planos generados a partir de componentes de Zero-to-CAD con el generador v27, un total de 26.843 lineas durante 1 epoca, con aumento de datos para texto pequeno con probabilidad 0.4. La configuracion y los datos son identicos a los de la variante de 2B (z27), diferenciandose unicamente en el modelo base. No se indica en la informacion disponible si se empleo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Lectura OCR de recortes de planos de ingenieria con salida estructurada en JSON con los campos `type` y `text`.
- Clasificacion de elementos de plano en nueve categorias: hole, chamfer, gdt, datum, tol, fit, limit_dim, radius y view.
- Extraccion de texto asociado a cada elemento (cotas, tolerancias, etiquetas).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta pensado para una lectura puntual de un recorte.
- Modo de pensamiento: debe desactivarse explicitamente (enable_thinking=False) segun la model card.
- Vision: no disponible; la entrada es el texto del recorte ya procesado, no la imagen directamente.

## Casos de uso

- Digitalizacion de planos tecnicos historicos: el modelo permite extraer cotas, tolerancias y etiquetas de recortes de planos escaneados, convirtiendo documentacion en papel en datos estructurados JSON aprovechables por sistemas CAD o ERP.
- Control de calidad en manufactura: integrado en un pipeline que recorta automaticamente cada elemento de un plano, el modelo clasifica y transcribe las tolerancias para verificar que las especificaciones coinciden con las ordenes de produccion.
- Generacion automatica de tablas de caracteristicas: a partir de los JSON producidos por el modelo, se pueden construir bill of materials o tablas de inspeccion sin intervencion manual.
- Alimentacion de sistemas CAD/CAM: los datos estructurados extraidos (tipo de elemento y valor) pueden volcarse en herramientas de diseno para reconstruir o validar geometrias.
- Busqueda y recuperacion sobre archivos tecnicos: indexando las salidas JSON de cada recorte se puede construir un buscador sobre tolerancias, radios o datums en una biblioteca de planos.
- Auditoria de cumplimiento de normas: el modelo puede emplearse para revisar sistematicamente que los planos incluyen los datums y tolerancias geometricas requeridos por una norma interna.
- Asistencia a operarios: integrado en una interfaz que muestra el recorte y la lectura del modelo, sirve como apoyo para interpretar planos complejos en planta.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto de validacion sintetico (50 planos, 2.191 elementos) generado con el mismo procedimiento que el entrenamiento. La metrica es la proporcion de elementos en los que coinciden tanto el tipo como el texto.

| Tipo | z8 (2B) | z27 (2B) | 9B (este modelo) |
|---|---|---|---|
| hole | 91.3 | 95.7 | 97.1 |
| chamfer | 80.0 | 100 | 100 |
| gdt | 85.7 | 98.1 | 99.4 |
| datum | 100 | 100 | 100 |
| tol | 63.5 | 89.0 | 91.2 |
| fit | 69.6 | 95.7 | 100 |
| limit_dim | 74.1 | 92.6 | 88.9 |
| radius | 91.2 | 97.5 | 100 |
| view | 98.2 | 97.0 | 98.2 |
| Global | 90.2 | 96.8 | 98.0 |

Advertencia del autor: este conjunto de validacion se genero con el mismo procedimiento que los datos de entrenamiento, por lo que los valores no representan el rendimiento sobre planos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 9.400 millones de parametros, la inferencia en precision completa (fp16/bf16) requeriria del orden de 18-20 GB de VRAM, y en cuantizacion de 8 bits alrededor de 10 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamano, cabria esperar ejecucion en GPUs de 24 GB (RTX 3090/4090) con cuantizacion, pero no hay confirmacion.
- Opciones de despliegue: no disponible; al ser un modelo basado en Qwen3.5-9B con pesos safetensors, seria compatible con frameworks estandar de inferencia, aunque no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (val sintetico, global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-ocr-reader-9b-z27 | 9.409.813.744 | no disponible | 98.0 | Apache 2.0 | Hugging Face |
| drawing-ocr-reader-2b-z27 | no disponible | no disponible | 96.8 | no disponible | no disponible |
| drawing-ocr-reader-2b-z8 | no disponible | no disponible | 90.2 | no disponible | no disponible |

Las dos alternativas comparadas son variantes del mismo autor y misma tarea (z27 y z8 sobre base de 2B). No se dispone de informacion sobre otros modelos comparables de OCR de planos de ingenieria en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de validacion se obtuvieron sobre planos sinteticos generados con el mismo procedimiento que el entrenamiento; el rendimiento sobre planos reales no esta medido y previsiblemente sera inferior.
- El modelo esta entrenado exclusivamente con componentes de Zero-to-CAD; su generalizacion a planos de otros dominios o fabricantes es incierta.
- La categoria limit_dim muestra un rendimiento inferior en la variante de 9B (88.9) que en la de 2B z27 (92.6), lo que sugiere que el mayor tamano no mejora uniformemente todas las clases.
- Es obligatorio desactivar el modo de pensamiento (enable_thinking=False) y usar temperature 0; no hacerlo puede degradar la calidad de la salida.
- El formato de salida esperado es JSON con los campos `type` y `text`; no se documentan mecanismos de recuperacion ante salidas mal formadas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni rendimiento en textos en castellano.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-9b-z27
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B

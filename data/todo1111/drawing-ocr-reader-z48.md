# todo1111/drawing-ocr-reader-z48

## Resumen
drawing-ocr-reader-z48 es un modelo de OCR especializado en recortes de planos de ingenieria mecanica, desarrollado por el usuario todo1111 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (LoRA r16 fusionado en los pesos) sobre Qwen/Qwen3.5-2B, con 2.213.241.664 parametros, entrenado durante una epoca sobre 26.763 lineas sinteticas generadas a partir de componentes de Zero-to-CAD. El modelo recibe un recorte de un plano y devuelve un objeto JSON con dos campos: un tipo de elemento (dimension, tolerancia, rosca, rugosidad, caja de tolerancia geometrica, tabla, etc.) y el texto impreso tal cual aparece.

La relevancia del modelo radica en su enfoque muy acotado: no pretende ser un OCR generalista, sino un parser de recortes de planos con una taxonomia de 27 tipos de elemento y reglas concretas de normalizacion (simbolos como Φ, ±, ⌴ o ⌵, tolerancias apiladas, tablas con campos y registros). Esto lo hace util como componente en un pipeline de digitalizacion de planos mecanicos, aunque su alcance queda limitado a lo que la model card describe, que es una validacion exclusivamente sintetica sobre recortes generados y no un benchmark publico de planos reales.

La model card esta redactada en japones e indica explicitamente que los resultados sinteticos no garantizan la misma precision en planos reales, recomendando al usuario verificar el rendimiento sobre dibujos reales antes de adoptarlo en produccion. El repositorio ocupa 4.4 GB y no registra descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Qwen/Qwen3.5-2B), ajuste fino con LoRA r16 fusionado en los pesos (LoRA tambien en atencion, MLP y merger del lado imagen) |
| Parametros totales | 2.213.241.664 (2,21 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se publican en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (la model card no lista idiomas; la tarea es OCR de texto en planos, a menudo de estilo chino GB, con ejemplos en japones/chino/simbolos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamano del repositorio | 4.4 GB |
| Fecha de creacion | 2026-12-27 |
| Fecha de actualizacion | 2026-12-27 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B, un modelo de 2,21 B de parametros con capacidad multimodal (recibe imagen y texto). El ajuste se realiza con LoRA de rango 16 aplicado al lado del lenguaje y tambien a la atencion, MLP y merger del lado de imagen, es decir, adaptando tanto la torre visual como la componente textual. Los pesos LoRA se fusionan en el modelo final, de modo que se distribuye como un checkpoint safetensors estandar.

El entrenamiento usa un conjunto de 26.763 lineas por epoca, con una unica epoca, y proviene exclusivamente de planos sinteticos generados a partir de piezas de Zero-to-CAD. La version z48 anade sobre la z42 nuevos lotes sinteticos: 1.050 lineas con mayor espaciado entre letras, 630 con variantes de escritura de tolerancias, 210 con tolerancias C/R ("C0.5 ±0.3", "2XR5 ±0.5"), 350 con cajas de tolerancia geometrica completas, 280 con texto adyacente a la caja, 350 con texto enmarcado sin simbolo, y 560 con fragmentos en bordes. Al mismo tiempo se reducen (aproximadamente a 0,7x) categorias sobrerrepresentadas en z42 como cajas de tolerancia geometrica, valores de rugosidad, chaflanes, roscas o filas solo de tinta. La model card indica que se descarto una variante intermedia (z45-z47) que reducia las lineas contaminadas e incorporaba mas filas con Φ, porque alteraba la coherencia de etiquetado de tipos (vistas, agujeros, ajustes). No se documenta uso de RLHF ni DPO, ni el numero total de tokens de entrenamiento.

## Capacidades
- OCR de texto en recortes de planos de ingenieria mecanica, devolviendo un JSON con los campos `type` y `text`.
- Clasificacion del recorte en una taxonomia de 27 tipos: `basic_dim`, `ref_dim`, `limit_dim`, `fit`, `tol`, `hole`, `thread`, `dia`, `radius`, `angle`, `chamfer`, `dim_other`, `dim`, `general_tol`, `gdt`, `datum`, `rough`, `rough_general`, `treatment`, `weld`, `knurl_mark`, `local_note`, `note`, `title`, `bom`, `revision`, `spec_table`, `view` y `balloon` (ademas de `none` cuando no hay texto).
- Normalizacion de simbolos de plano: Φ, ±, °, ×, ↧, ⌴, ⌵ y □; tolerancias apiladas escritas como `20 +0.02/0`; rugosidad sin valor como √, √○ o √‾.
- Extraccion estructurada de tablas: para `title`, `bom`, `revision`, `spec_table` y `general_tol` devuelve un campo `table` con `fields` y `records`, manteniendo las etiquetas tal como aparecen impresas.
- Union de multiples lineas de una misma nota mediante saltos de linea en el campo `text`.
- Capacidad de descartar texto inventado (instruccion explicita de "no inventar texto").
- No se documentan capacidades de tool calling, razonamiento multi-paso ni generacion de codigo, ni modos de pensamiento (la model card recomienda usar el modelo con el pensamiento desactivado y temperature 0).

## Casos de uso
- Digitalizacion de tolerancias y cotas en planos mecanicos: cada recorte de un elemento (una cota con su tolerancia apilada, una cota entre parentesis o una cota enmarcada) se envia al modelo para obtener el tipo y el texto normalizado, que despues se carga en un sistema PLM o ERP.
- Extraccion de tablas de lista de materiales (BOM) y caja de rotulo: el modelo devuelve los campos etiqueta-valor y los registros columna-cabecera, lo que permite reconstruir la estructura de la tabla sin OCR generico adicional.
- Procesamiento de notas tecnicas y requisitos generales: el tipo `note` concatena varias lineas en un solo elemento, util para pasar requisitos tecnicos a un documento estructurado de fabricacion.
- Clasificacion automatica de recortes en pipelines de vision: antes de ejecutar un extractor especializado, el modelo asigna tipo al fragmento (por ejemplo, distinguir un `gdt` de un `datum` o un `fit` de un `tol`) y descarta fragmentos utiles solo para recuperar la caja correcta.
- Control de calidad en dibujos asistido por reglas: las salidas `rough`, `rough_general`, `treatment` y `weld` permiten comprobar si las notas de acabado, tratamiento termico o soldadura cumplen la plantilla de la empresa antes de liberar el plano.
- Reconstruccion de vistas y simbolos de corte: los tipos `view` y `balloon` sirven para indexar vistas, etiquetas de realizacion con escala y globos de plano, utiles en visores de planos con busqueda semantica.
- Pre-procesado para modelos mayores: al estar entrenado sobre el prompt exacto de la model card, se puede usar como extractor barato (2,21 B) que filtra recortes y produce JSON limpio que luego consume un modelo mayor o un validador de esquema.

## Benchmarks y rendimiento
La model card proporciona unicamente una tabla de validacion sintetica (porcentaje de aciertos cuando coinciden tipo y texto, evaluada con transformers) comparando z48 con la version z42. No hay benchmarks publicos tipo MMLU, HumanEval, GSM8K ni resultados sobre planos reales.

| Conjunto de validacion | z42 (%) | z48 (%) |
|---|---|---|
| Validacion normal completa (2.584 lineas) | 91,8 | 91,8 |
| Dimension con tolerancia `tol` | 79,5 | 79,5 |
| Tolerancia geometrica `gdt` | 96,6 | 96,6 |
| Dimension `dim` | 89,1 | 91,5 |
| Vista `view` | 95,2 | 93,3 |
| Agujero `hole` | 97,1 | 97,1 |
| Ajuste `fit` | 89,5 | 89,5 |
| Rotulo `title` | 98,8 | 81,7 |
| Validacion con ruido | 91,0 | 90,5 |
| `unreadable` en validacion con ruido | 93,7 | 93,2 |
| Fallos en validacion nueva (1.050 lineas) | 227 | 66 |
| z42val_new | 98,4 | 98,1 |
| z41val_new | 98,4 | 98,4 |
| attach40 | 93,5 | 92,8 |

La conclusion que puede extraerse es que z48 mejora notablemente en el subconjunto nuevo de validacion (fallos reducidos de 227 a 66) a costa de una caida en `title` (98,8 a 81,7) y pequenas bajadas en `view` y `attach40`. La propia model card advierte de que mejorar en validacion sintetica no implica mejorar en planos reales.

## Requisitos de hardware
- Con 2,21 B de parametros y prudencia sobre cuantizacion no documentada: en fp16/bf16 se estiman aproximadamente 4,4 GB de pesos mas el coste de activaciones y de la torre de imagen, lo que se traduce en un rango orientativo de 8-12 GB de VRAM para inferencia con imagenes de tamano moderado.
- En fp32 (pesos originales) los pesos solos rondan los 8,8 GB; no se recomienda para GPU de consumo.
- GPU recomendadas: A100 40 GB, H100 80 GB, L4 24 GB o A10G 24 GB para despliegue con imagen; turbas de consumo tipo RTX 4090 24 GB o RTX 3090 24 GB son adecuadas si se admite bf16 y el recorte no es demasiado grande.
- Cabe en GPU de consumo en bf16 (RTX 4080, RTX 4090, RTX 3090) dentro del rango estimado; no hay datos publicados de consumo real por GPU.
- Opciones de despliegue: al ser un VLM de tipo Qwen 3.5, el despliegue encaja con transformers y frameworks compatibles con VLMs (vLLM, TGI) y con llama.cpp/Ollama solo si existen conversiones GGUF del modelo base; no se documenta ninguna. La model card solo menciona evaluacion con transformers.
- Latencia y throughput estimados: no disponibles. La model card si recomienda temperature 0 y pensamiento desactivado para inferencia determinista.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / licencia | Disponibilidad | Comentarios |
|---|---|---|---|---|---|
| drawing-ocr-reader-z48 (este) | 2,21 B | no disponible | OCR de recortes de planos; Apache 2.0 | Hugging Face (0 descargas) | Ajuste LoRA sobre Qwen3.5-2B, salida JSON con taxonomia de 27 tipos |
| Qwen/Qwen3.5-2B (modelo base) | 2,21 B | no disponible | Multimodal generalista; base con licencia propia de Qwen (la del ajuste es Apache 2.0) | Hugging Face | No esta especializado en planos; su salida no es JSON con taxonomia |
| Versiones anteriores de la familia zXX (z42, z45-z47, z29a, z40) | no disponible | no disponible | Mismo OCR de planos; Apache 2.0 segun el autor | Repositorios del mismo usuario (no se detallan enlaces) | La model card cita z42 como comparativa directa y z45-z47 como intento descartado |
| Otros OCR genericos (por ejemplo, Tesseract o PaddleOCR) | no aplica (no son modelos LLM) | no aplica | OCR de texto impreso; licencias variadas | Amplia disponibilidad | No producen tipado de elementos de plano ni extraccion estructurada de tablas en el mismo formato JSON |

No se dispone de datos comparativos de benchmarks frente a estas alternativas; la unica comparacion cuantitativa publicada es contra z42.

## Limitaciones y advertencias
- El entrenamiento se realizo exclusivamente con planos sinteticos generados desde piezas de Zero-to-CAD; la model card advierte explicitamente de que mejorar en validacion sintetica no garantiza el mismo rendimiento en planos reales y recomienda validarlos.
- La caida en `title` (de 98,8 a 81,7 en la validacion normal) indica que el modelo puede degradarse en categorias que no se reforzaron en el ultimo reajuste.
- Las tolerancias (`tol`, 79,5 %) y los ajustes (`fit`, 89,5 %) siguen siendo las clases mas debiles; conviene revisar manualmente ese tipo de recortes.
- El modelo depende de prompts muy literales: la model card exige usar la frase de instruccion exacta con la que se entreno y ejecutar con temperature 0 y pensamiento desactivado; variar el prompt puede degradar el resultado.
- El texto de entrada es OCR y el modelo puede alucinar caracteres si el recorte es ambiguo, aunque la instruccion pide no inventar texto y devolver `none` cuando no hay elemento.
- Los idiomas soportados no estan documentados; la mayoria de ejemplos parecen chino de estilo GB, y los simbolos japoneses/chinos de la model card sugieren cierta cobertura CJK, pero no se garantiza multilinguismo.
- La licencia Apache 2.0 del ajuste permite uso comercial, pero conviene revisar tambien los terminos del modelo base Qwen/Qwen3.5-2B en caso de redistribucion.
- El repositorio no tiene descargas ni "likes", y la validacion es unicamente del autor; no hay terceros que hayan verificado las cifras.
- El contexto maximo y el comportamiento con recortes muy grandes o con multiples elementos por recorte no estan documentados; el modelo esta disenado para un elemento por instruccion.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/todo1111/drawing-ocr-reader-z48
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han proporcionado en la informacion disponible otros enlaces a papers, blogs, repositorios ni demos.

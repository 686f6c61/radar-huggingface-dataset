# todo1111/drawing-ocr-reader-z27

## Resumen

`drawing-ocr-reader-z27` es un modelo de OCR especializado en planos de ingenieria (engineering drawings), desarrollado por el usuario todo1111 como un fine-tune con LoRA (r16) sobre Qwen/Qwen3.5-2B. Su tarea concreta es leer un recorte (crop) de un plano y devolver una salida estructurada en JSON con la forma `{"type": ..., "text": ...}`, clasificando cada elemento detectado (taladros, chaflanes, tolerancias geometricas, notas locales, vistas, etc.) junto con su texto literal.

El modelo tiene 2.213.241.664 parametros totales, un repositorio de 4,4 GB en formato safetensors y se distribuye bajo licencia Apache 2.0. La version v27 incorpora mejoras sobre la v8 en la clasificacion de taladros (distinguiendo radio, ajuste y nota local), tolerancias geometricas (incluyendo rangos como AREA a, a-b o 全周 como nota local separada), chaflanes (C3.5, (C0.2), 2-C3, etc.) y robustez ante texto pequeno mediante aumentacion de datos (escalado 35-100 % con p=0.4).

Es relevante porque aborda un nicho muy especifico de la digitalizacion de documentacion tecnica: la extraccion estructurada de anotaciones en planos mecanicos, un paso previo habitual en pipelines de CAD, control de calidad y digitalizacion de legado industrial. El autor reporta un 96,8 % de acierto conjunto (tipo y texto) sobre un conjunto de validacion sintetico de 50 imagenes y 2.191 elementos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B como modelo base, fine-tune LoRA r16 fusionado en los pesos) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card esta en japones; el modelo base Qwen3.5-2B es multilingue, pero el fine-tune no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,4 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | LoRA r16 fusionado en los pesos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2.200 millones de parametros, y se ajusta mediante LoRA con rango 16, cuyos pesos se fusionan posteriormente en el checkpoint final (de ahi que el repo pese 4,4 GB en safetensors). La tarea es de lectura de recortes de plano con salida estructurada JSON de dos campos: `type` (categoria del elemento) y `text` (transcripcion literal).

Los datos de entrenamiento son exclusivamente sinteticos: planos generados a partir de componentes de Zero-to-CAD mediante un generador propio en su version v27. La model card detalla las mejoras de la v27 respecto a la v8: distincion entre taladros con radio (2-R5), ajustes con numero de piezas y notas locales (HOLE, 穴, 4×); separacion de rangos de tolerancia geometrica (AREA a, a-b, 全周) como nota local independiente; ampliacion del conjunto de simbolos de planitud y perfil; soporte de chaflanes en formatos C3.5, (C0.2), C2 全周, C0.5 MAX y 2-C3; mezcla de vistas y globos (balloon) de una letra en la misma imagen que los datums; y aumentacion de datos con reescalado de texto pequeno entre el 35 % y el 100 % con probabilidad 0,4.

No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El autor indica que el prompt, el formato de salida y los nombres de tipo no cambian respecto a la version v8.

## Capacidades

- Lectura OCR de recortes de planos de ingenieria con salida JSON estructurada `{"type": ..., "text": ...}`.
- Clasificacion de elementos en categorias: hole (taladro), chamfer (chaflan), gdt (tolerancia geometrica), tol (tolerancia), local_note (nota local), view (vista), balloon (globo), datum (datum) y fit (ajuste).
- Transcripcion literal de anotaciones, incluyendo simbolos de tolerancia geometrica (planitud, perfil, etc.) y notaciones dimensionales compuestas (2-R5, 2-C3, C0.5 MAX, C2 全周).
- Robustez ante texto pequeno gracias a la aumentacion de datos con reescalado.
- Manejo de caracteres japoneses (穴, 全周) y notacion tecnica en alfabeto latino y simbolos.
- Modo de pensamiento desactivado obligatoriamente (`enable_thinking=False`) y decodificacion determinista (`temperature=0`) segun la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general fuera de planos ni audio.

## Casos de uso

- Digitalizacion de planos mecanicos de legado: el modelo recibe recortes de planos escaneados y devuelve anotaciones estructuradas en JSON, lo que permite construir un indice consultable de tolerancias, chaflanes y notas sin transcripcion manual.
- Control de calidad en fabricacion: extraer automaticamente las tolerancias geometricas (gdt) y dimensionales (tol) de un plano para compararlas contra las especificaciones del proceso o contra la salida de un CMM.
- Alimentacion de pipelines CAD/CAM: el JSON de salida puede mapearse a atributos de un modelo CAD o a parametros de mecanizado (por ejemplo, convertir 2-R5 en un radio de taladro o C3.5 en un chaflan de 3,5 mm).
- Generacion de documentacion tecnica: a partir de los recortes, producir fichas de inspeccion o listas de caracteristicas con su tipo y valor literal, reduciendo el trabajo de transcripcion.
- Revision asistida de planos: senalar al ingeniero las anotaciones detectadas (notas locales, datums, vistas) para su validacion, usando el modelo como primer filtro sobre miles de recortes.
- Extraccion de notas locales y rangos de tolerancia: la v27 separa explicitamente rangos como AREA a, a-b o 全周 como notas locales, lo que facilita reconstruir el contexto de una tolerancia geometrica en la ficha final.
- Preprocesado para busqueda semantica de planos: indexar las anotaciones extraidas junto con el recorte original para permitir busquedas por tipo de elemento o por valor (por ejemplo, localizar todos los planos con chaflanes C0.5 MAX).

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto de validacion sintetico de 50 imagenes y 2.191 elementos, generado con el mismo procedimiento que el entrenamiento (no son planos reales). La metrica es la proporcion de elementos con tipo y texto correctos simultaneamente.

| Categoria | z8 | z27 |
|---|---|---|
| Global (tipo + texto) | 90,2 % | 96,8 % |
| hole | 91,3 % | 95,7 % |
| chamfer | 80,0 % | 100 % |
| gdt | 85,7 % | 98,1 % |
| tol | 63,5 % | 89,0 % |
| local_note | 55,7 % | 98,9 % |
| view | 98,2 % | 97,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte explicitamente de que estos valores corresponden a planos sinteticos con la misma distribucion que el entrenamiento y no reflejan el rendimiento sobre planos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 4,4 GB, lo que sugiere pesos en fp32 o bf16 de 2.200 millones de parametros. En bf16 se necesitan aproximadamente 4,5-5 GB de VRAM solo para los pesos; en cuantizacion de 8 bits, alrededor de 2,5-3 GB; en 4 bits, alrededor de 1,5-2 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM en bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4). En cuantizacion 4 u 8 bits cabe en GPUs consumer de 4-8 GB (RTX 3050 8 GB, RTX 3060 8 GB).
- Cabe en GPU consumer: si, en bf16 en tarjetas de 8 GB o mas y en cuantizacion en tarjetas de 4-6 GB.
- Opciones de despliegue: al ser un modelo de vision-lenguaje sobre Qwen3.5-2B, los despliegues habituales serian vLLM o TGI para servidor, y llama.cpp/Ollama si existe soporte GGUF para la arquitectura Qwen3.5 con vision. No se documenta en la informacion disponible que el autor haya publicado versiones GGUF ni instrucciones de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. La comparativa se limita al modelo base y a la version anterior del propio fine-tune:

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-ocr-reader-z27 | 2,21 B | no disponible | 96,8 % (val sintetico) | Apache 2.0 | Hugging Face (todo1111) |
| drawing-ocr-reader-z8 | no disponible (mismo base) | no disponible | 90,2 % (val sintetico) | Apache 2.0 | no disponible en la informacion |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | no evaluado en esta tarea | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente con planos sinteticos generados a partir de componentes de Zero-to-CAD; el rendimiento sobre planos reales de fabrica o escaneos de baja calidad no esta medido y el propio autor lo advierte.
- Las metricas publicadas (96,8 %) provienen de un conjunto de validacion con la misma distribucion que el entrenamiento, por lo que probablemente sobreestimen el rendimiento en produccion.
- La salida es JSON de dos campos (`type` y `text`); no se documenta validacion estricta del esquema ni comportamiento ante recortes que no contienen anotaciones.
- La model card esta redactada en japones y el entrenamiento incluye notacion japonesa (穴, 全周); el comportamiento con planos en otros idiomas o convenciones (ISO/DIN/ASME) no esta documentado.
- Requiere `enable_thinking=False` y `temperature=0`; usarlo con el modo de pensamiento activado o con temperatura alta puede degradar la salida estructurada.
- Riesgo de alucinacion en la transcripcion literal de texto pequeno o simbolos poco frecuentes: la aumentacion de datos mitiga el problema, pero la categoria `tol` aun baja al 89,0 % en validacion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base Qwen3.5-2B y de los datos sinteticos derivados de Zero-to-CAD.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de uso en produccion ni mantenimiento continuado.
- No se documentan cuantizaciones publicadas ni versiones GGUF, lo que anade trabajo de conversion para despliegues en local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z27
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Zero-to-CAD (origen de los datos sinteticos, mencionado en la model card): no disponible

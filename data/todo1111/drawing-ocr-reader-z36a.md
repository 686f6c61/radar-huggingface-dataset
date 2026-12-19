# todo1111/drawing-ocr-reader-z36a

## Resumen

drawing-ocr-reader-z36a es un modelo de OCR especializado en recortes de planos de ingenieria, desarrollado por el usuario todo1111. Se trata de un ajuste fino (fine-tuning) mediante LoRA del modelo base Qwen/Qwen3.5-2B, con adaptadores fusionados en los pesos finales. Su tarea concreta es leer un recorte de plano y devolver un objeto JSON con la estructura `{"type": ..., "text": ...}`, clasificando el tipo de elemento (tolerancia, GD&T, dimension basica, ajuste, cota limite, etc.) y extrayendo su texto.

El modelo tiene 2.213.241.664 parametros totales (aproximadamente 2,2 mil millones) y un tamano de repositorio de 4,4 GB en formato safetensors. La relevancia de este modelo radica en su enfoque vertical: en lugar de un OCR generico, resuelve una subtarea muy especifica de digitalizacion de documentacion tecnica, con normalizacion de convenciones (punto decimal en lugar de coma, simbolo Φ en lugar de Ø o ⌀) y entrenamiento sobre datos sinteticos generados a partir de piezas de Zero-to-CAD.

La version z36a mejora sobre z35b con 26.790 lineas de entrenamiento en una epoca, ampliando ejemplos de tolerancias con prefijo Φ/R, ajustes (fit) y marcas de moleteado (knurl_mark), y corrigiendo el sesgo de la version anterior a responder con coma decimal en planos dibujados con coma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B, con adaptadores LoRA en lado de lenguaje e imagen fusionados) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un modelo multimodal de 2,2 mil millones de parametros. Sobre el se aplico un ajuste fino con LoRA de rango 32 (r32) tanto en la parte de lenguaje como en la parte de imagen, y los adaptadores se fusionaron posteriormente en los pesos del modelo. El entrenamiento se realizo exclusivamente con datos sinteticos: 26.790 lineas generadas a partir de piezas de Zero-to-CAD, durante una unica epoca.

Los cambios de datos respecto a la version z35b incluyen: normalizacion del separador decimal a punto (incluso en planos dibujados con coma), unificacion de los simbolos de diametro Ø y ⌀ a Φ, 900 lineas adicionales de tolerancias con prefijo Φ o R, ampliacion del recorte en el 35% de las lineas de tolerancia dimensional, dimension, ajuste y agujero para incluir marcos o notas adyacentes (con la respuesta centrada solo en el elemento central), y ampliacion de las categorias fit (de 207 a 607 lineas) y knurl_mark (de 29 a 179 lineas). La convencion de formato de respuesta mantiene el separador " / " para multiples lineas, un espacio antes de ± y dos puntos de ancho estandar.

## Capacidades

- Lectura de recortes de planos de ingenieria y extraccion de texto estructurado en JSON con campos `type` y `text`.
- Clasificacion del tipo de elemento: tolerancia (tol), GD&T (gdt), dimension basica (basic_dim), ajuste (fit), cota limite (limit_dim), knurl_mark y la categoria `unreadable` para contenido ilegible.
- Normalizacion de convenciones tipograficas: punto decimal, simbolo Φ, formato de tolerancias con espacio antes de ±.
- Capacidad multimodal heredada del modelo base Qwen3.5-2B (entrada de imagen), aunque el ajuste se orienta a la tarea OCR de planos.
- Soporte de instruccion en un unico turno con prompt fijo: `Read the middle item of this drawing crop. Output JSON {"type","text"}.`
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Digitalizacion de planos mecanicos heredados: el modelo lee recortes de cotas, tolerancias y ajustes de planos en papel o PDF escaneados y devuelve JSON estructurado listo para volcar a una base de datos o a un sistema PLM. Es adecuado porque su entrenamiento se centra precisamente en esa taxonomia de elementos.
- Automatizacion de control de calidad documental: en un pipeline de revision de planos, el modelo puede extraer tolerancias y cotas para comprobar automaticamente que cumplen las normas internas de la empresa, gracias a la clasificacion por tipo (tol, gdt, limit_dim, fit).
- Extraccion de GD&T para inspeccion: al identificar y transcribir marcos de tolerancias geometricas (gdt), el modelo alimenta sistemas de metrologia o CMM que necesitan los simbolos y valores de tolerancia en formato texto.
- Conversion de planos a CAD: combinado con Zero-to-CAD o herramientas similares, el JSON extraido puede servir de entrada para reconstruir geometria o parametros de pieza a partir de documentacion existente.
- Indexacion y busqueda semantica de archivos tecnicos: los campos `type` y `text` permiten construir indices sobre grandes volumenes de planos para localizar piezas por cota, ajuste o tolerancia sin revisar manualmente cada documento.
- Asistencia a operarios en planta: integrado en una aplicacion que captura con camara un recorte del plano, el modelo devuelve la cota o tolerancia legible en pantalla, util en entornos donde el plano fisico esta deteriorado o la lectura es dificil.
- Normalizacion de datos de ingenieria: la conversion consistente de comas a puntos y de Ø/⌀ a Φ facilita la integracion de planos de distintos proveedores en un unico formato de datos.

## Benchmarks y rendimiento

Resultados sobre validacion sintetica (porcentaje de acierto conjunto de tipo y texto), comparando z35b con z36a en recortes limpios / recortes degradados:

| Categoria | z35b | z36a (este modelo) |
|---|---|---|
| Global | 91,5 / 91,2 | 96,7 / 95,7 |
| tol | 82,0 / 80,8 | 94,7 / 93,5 |
| gdt | 81,2 / 81,2 | 98,3 / 98,1 |
| basic_dim | 87,5 / 81,2 | 100 / 93,8 |
| fit | 90,9 / 85,7 | 95,5 / 90,5 |
| limit_dim | 76,0 / 80,0 | 92,0 / 100 |

Conteo de errores (limpio / degradado):

| Tipo de error | z35b | z36a |
|---|---|---|
| Punto decimal escrito como coma | 145 / 131 | 0 / 0 |
| Diferencia en prefijo Φ/R | 9 / 9 | 8 / 9 |
| Legible marcado como unreadable | 5 / 3 | 4 / 2 |
| Tolerancia inventada en cota sin tolerancia | 1 / 3 | 2 / 4 |

El autor advierte que estas cifras de validacion sintetica pueden no corresponderse con el rendimiento en planos reales, y recomienda verificacion sobre planos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 2,2 mil millones de parametros en safetensors (4,4 GB de repositorio), en fp16 se situaria en torno a 4-5 GB de VRAM; en cuantizacion de 4 bits, aproximadamente 1,5-2 GB. Estas cifras son estimaciones a partir del tamano de pesos, no datos publicados.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo modernas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y con GPU de datacenter (A100, H100) si se despliega en paralelo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en fp16, y en GPU de 2 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: no disponible en la informacion proporcionada. Al ser un modelo multimodal basado en Qwen3.5-2B, seria desplegable con frameworks compatibles con safetensors y modelos vision-lenguaje (por ejemplo, vLLM o Transformers), pero no se documenta configuracion concreta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Como referencia interna, la version anterior z35b del mismo autor presenta peor rendimiento en validacion sintetica (91,5% global frente a 96,7% de z36a) y el sesgo de coma decimal ya corregido. No se han encontrado en la informacion disponible alternativas publicas de OCR especializado en planos de ingenieria para comparar parametros, contexto o licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos derivados de Zero-to-CAD; el autor advierte que los resultados de validacion sintetica pueden no reflejar el rendimiento en planos reales, por lo que es imprescindible validar con planos reales antes de produccion.
- El prompt debe usarse literalmente: `Read the middle item of this drawing crop. Output JSON {"type","text"}.` Cualquier variacion puede degradar la salida.
- Se recomienda desactivar el modo de pensamiento y usar temperature 0; no se documenta el comportamiento con otros parametros de decodificacion.
- La salida esperada es JSON con campos `type` y `text`; no se garantiza el cumplimiento estricto del esquema en todos los casos.
- Persisten errores residuales en la deteccion del prefijo Φ/R (8-9 casos en validacion) y en la invencion de tolerancias en cotas que no las tienen (2-4 casos).
- El modelo esta orientado a una unica tarea y a un unico turno; no se documentan capacidades de conversacion multi-turno, tool calling ni agentes.
- Idiomas soportados no disponibles; el prompt de entrenamiento esta en ingles y la model card esta en japones, pero no se especifica cobertura multilingue.
- Licencia apache-2.0: permite uso comercial con atribucion y sin garantias; revisar las obligaciones de la licencia del modelo base Qwen/Qwen3.5-2B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z36a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Zero-to-CAD (fuente de datos sinteticos mencionada en la model card): no se proporciona enlace en la informacion disponible.

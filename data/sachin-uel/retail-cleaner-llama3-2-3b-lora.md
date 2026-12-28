# sachin-uel/retail-cleaner-llama3.2-3b-lora

## Resumen

Retail Cleaner es un adaptador LoRA (QLoRA) entrenado sobre `unsloth/Llama-3.2-3B-Instruct` que convierte titulos de productos de venta minorista mal formateados en JSON estructurado con cuatro campos: `brand`, `product`, `size` y `category`. Lo publica el usuario `sachin-uel` en Hugging Face el 27 de diciembre de 2026 y esta pensado para tareas de normalizacion y limpieza de catalogos de producto.

El modelo resuelve un problema concreto de ingenieria de datos: los titulos de producto en bases de datos de supermercado suelen contener abreviaturas, marcas truncadas y formatos de multipack inconsistentes (`KIRK ORG CREAMY PNT BTR 2X794G`), lo que dificulta el analisis, la busqueda y la conciliacion de catalogos. El adaptador aprende a reconstruir esos campos a partir de titulos generados artificialmente a partir de registros limpios de Open Food Facts.

Es relevante porque demuestra que un adaptador de ~0,1 GB sobre un modelo de 3B parametros supera en la tarea a modelos generalistas mucho mayores (segun la model card, 38% de productos con todos los campos correctos frente al 4% de Llama 3.2 3B sin entrenar y el 6% de Gemini 3.5 Flash-Lite en una muestra de 50 productos). No obstante, el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un experimento reciente y sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.2 3B Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Entrenado con QLoRA; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT); tamano del repo 0.1 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango almacenado en formato PEFT (`library_name: peft`), disenado para cargarse sobre `unsloth/Llama-3.2-3B-Instruct`. El entrenamiento se realizo con QLoRA y la libreria Unsloth, segun las etiquetas del repositorio. No se especifican hiperparametros (rango, alpha, tasa de aprendizaje, numero de pasos) ni la duracion del entrenamiento.

Los datos de entrenamiento proceden de 3.801 productos de Open Food Facts (licencia ODbL), repartidos en 55 categorias. Los titulos "sucios" se generaron a partir de registros limpios introduciendo abreviaturas, marcas truncadas y formatos de multipack. La tarea es de extraccion estructurada: dado un titulo ruidoso, devolver un objeto JSON con marca, producto, tamano y categoria. No se menciona el uso de RLHF o DPO, ni datos de evaluacion adicionales mas alla de los conjuntos de prueba descritos en la model card (50 productos reservados y 381 productos de test).

## Capacidades

- Extraccion estructurada de campos de producto (marca, nombre, tamano, categoria) a partir de titulos ruidosos.
- Generacion de JSON con un esquema fijo de cuatro claves.
- Normalizacion de abreviaturas y formatos de multipack en productos de alimentacion.
- Clasificacion en 55 categorias de productos de supermercado.
- Capacidades generales de Llama 3.2 3B Instruct (generacion de texto, razonamiento basico, codigo) potencialmente conservadas, aunque no evaluadas en la model card.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Limpieza de catalogos de supermercado: procesar titulos de producto de un ERP o base de datos minorista y enriquecerlos con marca, categoria y tamano normalizados, tarea para la que el adaptador fue entrenado especificamente.
- Conciliacion de catalogos entre proveedores: mapear descripciones heterogeneas de distintos proveedores a un esquema comun para detectar duplicados o productos equivalentes.
- Enriquecimiento de datos de Open Food Facts: completar campos faltantes en registros existentes a partir del titulo original.
- Busqueda y filtrado de productos: generar metadatos estructurados que alimenten indices de busqueda por marca, tamano o categoria.
- Analisis de cestas y categorias: obtener una taxonomia consistente de 55 categorias para agregaciones de ventas o estudios de surtido.
- Preprocesado para modelos de recomendacion: producir caracteristicas estructuradas de producto que sirvan como entrada a sistemas de recomendacion o pricing.
- Prototipado de pipelines de datos con bajo coste: al ser un adaptador de 0,1 GB sobre un modelo de 3B, se puede integrar en entornos con GPU de consumo para pruebas de concepto de extraccion estructurada.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 50 productos reservados con evaluacion estricta (todos los campos deben coincidir para contar como correcto):

| Modelo | Marca | Producto | Categoria | Todos los campos correctos |
|---|---|---|---|---|
| Llama 3.2 3B sin entrenar | 40% | 46% | 10% | 4% |
| Gemini 3.5 Flash-Lite | 44% | 72% | 12% | 6% |
| Este adaptador | 64% | 82% | 72% | 38% |

Adicionalmente, sobre los 381 productos de test completos, el 45,3% tuvo todos los campos correctos bajo evaluacion estricta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia del adaptador: al ser un LoRA sobre Llama 3.2 3B, los requisitos son los del modelo base. En FP16 se estiman aproximadamente 6-7 GB de VRAM para los pesos (3B parametros x 2 bytes) mas la cache KV; con cuantizacion de 4 bits (por ejemplo, GGUF Q4_K_M) el consumo baja a unos 2-2,5 GB.
- GPU recomendadas: A100, H100, L40S para despliegues de produccion con concurrencia; RTX 4090, RTX 3090 o incluso RTX 3060 de 12 GB para inferencia en FP16; GPUs de 8 GB pueden funcionar con cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, cualquier GPU con 8 GB o mas usando cuantizacion; con 6-8 GB en FP16 para una sola peticion.
- Opciones de despliegue: vLLM o TGI para servir el modelo base con el adaptador LoRA; llama.cpp y Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; no se documenta compatibilidad directa del adaptador PEFT con llama.cpp sin fusion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Retail Cleaner (este adaptador + Llama 3.2 3B) | 3B base + LoRA | No disponible | 38% todos los campos correctos (50 productos) | llama3.2 | Hugging Face, repo 0,1 GB |
| Llama 3.2 3B Instruct sin entrenar | 3B | No disponible | 4% todos los campos correctos | llama3.2 | Hugging Face |
| Gemini 3.5 Flash-Lite | No disponible | No disponible | 6% todos los campos correctos | Propietaria | API de Google |

No se identifican otros adaptadores publicos para limpieza de datos de producto en la informacion disponible. Las comparaciones con modelos propietarios son parciales porque la tarea es muy especifica y los modelos generalistas no estan optimizados para ella.

## Limitaciones y advertencias

- Las marcas truncadas (por ejemplo, "CEDA") a menudo no pueden recuperarse solo a partir del titulo; la model card sugiere usar una busqueda de marca adicional.
- Algunas categorias se solapan, como "meals" y "frozen foods", lo que puede generar clasificaciones ambiguas.
- Entrenado exclusivamente con productos de alimentacion (grocery items); el rendimiento en otras categorias de retail (electronica, moda, ferreteria) no esta evaluado.
- Exactitud estricta del 45,3% en el conjunto de test completo: mas de la mitad de los productos tienen al menos un campo incorrecto, por lo que no es adecuado para sustitucion automatica sin revision humana o validacion posterior.
- Sesgos conocidos: no se ha realizado un analisis de sesgos por pais, idioma o tipo de marca; los datos provienen de Open Food Facts, con la distribucion geografica y de idiomas de esa base.
- Idioma: los titulos de ejemplo estan en ingles; no se documenta soporte multilingue para titulos en castellano u otros idiomas.
- Riesgo de alucinacion en marcas y tamanos: el modelo puede inventar valores plausibles cuando la informacion no esta presente en el titulo.
- Restricciones de licencia: el adaptador hereda la licencia Llama 3.2 Community License, que impone condiciones de uso comercial (incluida la politica de uso aceptable de Meta) y umbrales de usuarios activos mensuales.
- Repositorio recien creado (27 de diciembre de 2026) con 0 descargas y 0 likes: sin evidencia externa de uso en produccion.
- No se han publicado datos sobre tamano de contexto efectivo, hiperparametros del LoRA ni evaluaciones reproducibles mas alla de las cifras de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/sachin-uel/retail-cleaner-llama3.2-3b-lora
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/sachin-uel/retail-cleaner-demo
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Conjunto de datos de origen: https://world.openfoodfacts.org

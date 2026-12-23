# saj145/catalogextract-1.5b

## Resumen

CatalogExtract-1.5B es un fine-tune mediante LoRA de Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario saj145 (Sarthak Jain), especializado en extraccion de informacion estructurada a partir de texto de catalogo con formato OCR. El modelo recibe el texto plano de una pagina de catalogo y devuelve JSON minificado con una jerarquia de productos padre, SKUs variantes con atributos y articulos sueltos sin variantes. Resuelve el problema de agrupar variantes (talla, color, pack) bajo un mismo producto padre en lugar de tratarlas como entradas independientes.

La relevancia practica del modelo esta en su enfoque: un modelo de 1.5B parametros, entrenado en una Tesla T4 en apenas 0.41 horas, que puede ejecutarse en una unica GPU de consumo y de forma privada para pequenas empresas que necesitan procesar catalogos sin enviar datos a servicios en la nube. El modelo base Qwen2.5-1.5B-Instruct aporta una ventana de contexto de 32.768 tokens y una licencia Apache-2.0, aunque el entrenamiento se realizo con max_seq_length de 2048.

El modelo se publica en formato safetensors con licencia Apache-2.0, esta etiquetado para el idioma ingles y cuenta con 59 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), fine-tune LoRA sobre Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.5B (heredados del modelo base; tamano de pesos no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento con max_seq_length de 2048 |
| Tipos de cuantizacion | No disponible (el autor indica carga en fp16; no se especifican cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.5B parametros. El ajuste se realizo con LoRA de rango r=16, alpha=32, dropout 0.0, aplicado a todas las proyecciones lineales. La tasa de aprendizaje fue 0.0002 con schedule coseno, warmup del 3 %, 2.0 epocas, batch efectivo de 16 y semilla 42. La precision de entrenamiento fue fp16 (sin carga en 4 bits), con hardware Tesla T4 y un tiempo total de 1479.9 segundos (0.41 horas). La perdida se calculo unicamente sobre los tokens del asistente.

Los datos de entrenamiento son paginas sinteticas con estilo OCR del dataset sarthak145/catalog-extraction-parent-sku (2000 de entrenamiento, 100 de validacion y 200 de test). Los conjuntos de entrenamiento y validacion cubren los layouts table, columns, bullets e inline, con 11 familias de producto. El conjunto de test anade layouts no vistos (markdown y matrix) y 3 familias de producto adicionales, lo que sirve como prueba de generalizacion. La longitud maxima de secuencia en entrenamiento fue 2048 (percentil 99.9 en 1732, maximo 1812, sin truncamientos). No se mencionan tecnicas como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Extraccion de informacion estructurada: convierte texto de catalogo en JSON con esquema fijo (vendor, parents, unmatched).
- Agrupacion de variantes: agrupa SKUs variantes de un mismo producto bajo un parent comun.
- Manejo de articulos sin variantes: clasifica productos independientes en la lista unmatched.
- Generacion de JSON valido y conforme al esquema: 100 % de JSON valido y 100 % de conformidad de esquema en el conjunto de test.
- Exclusion de ruido: no incluye precios, numeros de pagina ni pies de pagina en la salida.
- Conversacional: soporta el formato de chat de Qwen2.5 (roles system/user/assistant).
- Generacion de texto: capacidad heredada del modelo base, aunque el fine-tune esta orientado a la tarea de extraccion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de catalogos de proveedores para pymes: el modelo procesa el texto OCR de cada pagina y devuelve JSON con productos agrupados, lo que permite cargar el catalogo en un ERP o base de datos sin trabajo manual. Su tamano de 1.5B permite ejecutarlo en una GPU de consumo en local, manteniendo los datos privados.
- Enriquecimiento de bases de datos de producto (PIM): a partir de paginas de catalogo en texto, se generan registros normalizados con parent_name, categoria, SKU y atributos, listos para alimentar un sistema de gestion de producto.
- Automatizacion de la carga de tarifas y referencias: el modelo descarta precios y numeros de pagina, de modo que la salida se centra en la identificacion de productos y variantes, util para sincronizar referencias entre sistemas.
- Procesamiento por lotes en pipelines ETL: al devolver JSON minificado y valido el 100 % de las veces en test, la salida puede parsearse directamente con json.loads sin postprocesado complejo, lo que simplifica la integracion en pipelines de extraccion.
- Prototipado rapido de sistemas de extraccion documental: sirve como punto de partida para equipos que quieren evaluar la viabilidad de la extraccion de catalogos antes de invertir en modelos mayores o en datos propios.
- Clasificacion de productos en categorias: el campo category de la salida permite etiquetar productos y variantes, util para taxonomias de e-commerce o de distribucion mayorista.
- Extraccion privada en entornos con requisitos de confidencialidad: al ejecutarse en una unica GPU de consumo y no requerir servicios externos, encaja en escenarios donde los catalogos no pueden salir de la organizacion.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (200 paginas), decodificacion greedy, comparando el modelo base con el fine-tune:

| Metrica | Base | Fine-tuned |
|---|---:|---:|
| valid_json_rate | 0.8750 | 1.0000 |
| schema_valid_rate | 0.0000 | 1.0000 |
| sku_precision | 0.8457 | 1.0000 |
| sku_recall | 0.8131 | 0.9771 |
| sku_f1 | 0.8206 | 0.9862 |
| parent_f1 | 0.6447 | 0.9650 |
| attribute_accuracy | 0.0000 | 0.9673 |
| unmatched_f1 | 0.3192 | 0.9950 |
| page_exact_match | 0.0000 | 0.8500 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El modelo base tiene 1.5B parametros; en fp16 el peso ronda los 3 GB, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no se especifican. El entrenamiento se realizo en una Tesla T4.
- Cabe en GPU de consumo: si, por el tamano de 1.5B parametros y el objetivo declarado por el autor de ejecucion en una unica GPU de consumo; no se detallan modelos concretos.
- Opciones de despliegue: el ejemplo de uso emplea transformers (AutoModelForCausalLM y AutoTokenizer) con torch_dtype=torch.float16 y device_map="auto". No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de comparacion documentado es el modelo base Qwen/Qwen2.5-1.5B-Instruct, frente al cual el fine-tune mejora de forma sustancial en todas las metricas de la tarea (por ejemplo, schema_valid_rate pasa de 0.0000 a 1.0000 y page_exact_match de 0.0000 a 0.8500).

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CatalogExtract-1.5B | 1.5B | 32.768 (base), 2048 en entrenamiento | Extraccion de catalogos a JSON | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Instrucciones generales | Apache-2.0 | Hugging Face |
| Alternativas de extraccion de catalogos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos; el modelo no ha sido validado sobre catalogos escaneados reales.
- Un modelo de 1.5B tiene capacidad limitada para paginas ruidosas, de multiples columnas o con abundantes imagenes.
- El modelo esta orientado al idioma ingles; no se documenta soporte multilingue.
- El conjunto de test incluye layouts y familias no vistas en entrenamiento, pero la evaluacion se limita a ese conjunto sintetico; el rendimiento en produccion con datos reales puede degradarse.
- Riesgo de alucinacion en campos como vendor, parent_name o atributos cuando el texto de entrada es ambiguo o incompleto; no se documentan mecanismos de verificacion.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo base Qwen2.5-1.5B-Instruct tambien es Apache-2.0, por lo que no se identifican restricciones adicionales; aun asi, conviene revisar las condiciones del dataset de entrenamiento (sarthak145/catalog-extraction-parent-sku) antes de un despliegue comercial.
- La longitud de contexto usada en entrenamiento es 2048 tokens, inferior a la ventana de 32.768 del modelo base; paginas muy largas pueden superar el rango visto durante el ajuste.
- No se documentan cuantizaciones publicadas ni despliegue con motores de inferencia optimizados, lo que puede limitar el throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/saj145/catalogextract-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://www.kaggle.com/datasets/sarthak145/catalog-extraction-parent-sku

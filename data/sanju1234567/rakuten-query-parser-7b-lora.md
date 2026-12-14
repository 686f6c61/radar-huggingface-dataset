# Sanju1234567/rakuten-query-parser-7b-lora

## Resumen

rakuten-query-parser-7b-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct, desarrollado por el usuario Sanju1234567. Su funcion es convertir peticiones de busqueda en lenguaje natural en un objeto JSON estructurado con los campos keyword_ja, keyword_en, min_price, max_price y sort, pensado para alimentar el motor de busqueda de Rakuten Ichiba. El modelo resuelve el problema de normalizar consultas de compra multilingues y con mezclas de idiomas (por ejemplo, telugu o hindi con ingles) hacia un formato de parametros de busqueda consumible por API.

El adaptador se entreno con QLoRA (r=16, aplicado a todas las proyecciones de atencion y MLP) durante una sola epoca sobre 3889 peticiones sinteticas, con una perdida final de entrenamiento de 0.0739 y un tiempo de entrenamiento de 23.9 minutos. El repositorio ocupa 0.2 GB y contiene unicamente los pesos del adaptador en safetensors, por lo que requiere cargar el modelo base Qwen2.5-7B-Instruct en 4 bits (nf4) y aplicar el adaptador con PEFT.

Es relevante como ejemplo de adaptacion de bajo coste de un LLM de 7B a una tarea de extraccion estructurada muy concreta, con soporte declarado para nueve idiomas (en, ja, hi, te, ta, kn, ml, zh, ko). No obstante, el rendimiento medido en los conjuntos de prueba es muy desigual segun el idioma y los propios autores advierten que las pruebas no inglesas son traducciones automaticas, por lo que la precision en produccion sera inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | 7B en el modelo base; tamano del adaptador no disponible (repo de 0.2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Carga del base en 4 bits (nf4) segun la model card; otras cuantizaciones no disponibles |
| Idiomas soportados | en, ja, hi, te, ta, kn, ml, zh, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parametros. El entrenamiento uso QLoRA con rango r=16 sobre todas las proyecciones de atencion y MLP, es decir, una adaptacion de parametros eficiente que no modifica los pesos del modelo base. Se entreno durante una sola epoca sobre 3889 peticiones sinteticas, con una duracion de 23.9 minutos y una perdida final de 0.0739.

El conjunto de datos combina peticiones en ingles, mezclas de telugu e hindi con ingles, peticiones que mencionan 145 marcas y empresas, y ocho idiomas traducidos con NLLB-200, conservando unicamente las traducciones en las que los numeros sobrevivian intactos. La salida esperada es un unico objeto JSON con los campos keyword_ja, keyword_en, min_price, max_price y sort. No se documentan fases de RLHF o DPO especificas para el adaptador, ni detalles sobre la composicion exacta del dataset mas alla de lo indicado.

## Capacidades

- Extraccion estructurada: genera un objeto JSON con campos fijos (keyword_ja, keyword_en, min_price, max_price, sort) a partir de una consulta de busqueda en lenguaje natural.
- Normalizacion de precios: detecta y extrae rangos de precio (min_price, max_price) de la consulta.
- Deteccion de criterio de ordenacion: rellena el campo sort segun la peticion del usuario.
- Traduccion de palabras clave: produce simultaneamente palabras clave en japones (keyword_ja) e ingles (keyword_en).
- Multilingue: soporte declarado para ingles, japones, hindi, telugu, tamil, kannada, malayo, chino y coreano, incluyendo mezclas de idiomas.
- Reconocimiento de marcas: entrenado con 145 marcas y empresas, con un 95.8% de coincidencia exacta en el conjunto de prueba de marcas.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Busqueda en Rakuten Ichiba: el modelo transforma una consulta como "zapatillas nike por menos de 5000 yenes" en un JSON con keyword_ja, keyword_en, max_price y sort, listo para inyectarse en la API de busqueda del marketplace.
- Normalizacion de consultas multilingues en e-commerce: permite que usuarios que escriben en hindi, telugu o coreano obtengan parametros de busqueda coherentes en japones e ingles, reduciendo la necesidad de reglas manuales por idioma.
- Filtrado por rango de precio: extrae automaticamente min_price y max_price de la consulta, lo que permite construir filtros de precio en la interfaz de busqueda sin formularios adicionales.
- Enrutamiento de consultas con marcas: al reconocer 145 marcas y empresas, puede mapear la mencion de una marca a la palabra clave adecuada y al criterio de ordenacion mas relevante.
- Prototipado rapido de parsers de busqueda: al ser un adaptador LoRA sobre un base de 7B, sirve como base para experimentar con extraccion JSON en dominios de retail antes de invertir en un modelo propio.
- Preprocesado en pipelines de recomendacion: el JSON generado puede alimentar sistemas de ranking o de recuperacion de productos que necesiten parametros de busqueda estructurados y consistentes.
- Evaluacion de adaptadores de bajo coste: util como referencia para equipos que quieran medir cuanto rendimiento se obtiene con un entrenamiento QLoRA de una sola epoca y 23.9 minutos sobre un modelo de 7B.

## Benchmarks y rendimiento

Coincidencia exacta (exact match) en peticiones reservadas, segun la model card:

| Conjunto de prueba | Exact match |
|---|---|
| ja | 33.3% |
| hi | 66.7% |
| te | 0.0% |
| ta | 8.3% |
| kn | 33.3% |
| ml | 41.7% |
| zh | 66.7% |
| ko | 75.0% |
| en | 100.0% |
| brands | 95.8% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card advierte que las peticiones de prueba no inglesas son traducciones automaticas de peticiones sinteticas, por lo que la precision en el mundo real sera inferior a la mostrada.

## Requisitos de hardware

- VRAM estimada: el base de 7B en 4 bits (nf4) requiere aproximadamente 4-6 GB de VRAM para los pesos, mas memoria para el contexto y el adaptador; la cifra exacta no esta disponible en la informacion proporcionada.
- GPU recomendadas: no especificadas por el autor. Por tamano del base, una GPU consumer con 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070) podria ser suficiente en 4 bits; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: probablemente si, en cuantizacion 4 bits, aunque no hay confirmacion del autor.
- Opciones de despliegue: PEFT con transformers cargando el base en 4 bits (nf4) y aplicando el adaptador; otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rakuten-query-parser-7b-lora | 7B (base) + adaptador LoRA | No disponible | Extraccion JSON para busqueda en Rakuten | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en la informacion proporcionada | LLM generalista con instrucciones | Apache 2.0 | Hugging Face (modelo base ampliamente usado) |
| Otros parsers de consulta especializados | No disponible | No disponible | Extraccion estructurada de parametros de busqueda | No disponible | No disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Rendimiento muy desigual por idioma: 0.0% de exact match en telugu y 8.3% en tamil, frente al 100% en ingles; no es fiable para esos idiomas en produccion.
- Las pruebas no inglesas son traducciones automaticas de peticiones sinteticas, por lo que la precision real sera inferior a la reportada.
- Entrenado con datos sinteticos (3889 peticiones) y una sola epoca: riesgo de sobreajuste al formato y de baja generalizacion a consultas reales fuera de distribucion.
- Riesgo de alucinacion en la generacion del JSON: puede producir campos mal formados, valores inventados o palabras clave incorrectas, especialmente en idiomas con bajo rendimiento.
- Dependencia del modelo base: requiere cargar Qwen2.5-7B-Instruct en 4 bits y aplicar el adaptador con PEFT; no es un modelo autonomo.
- Especifico del dominio Rakuten Ichiba: los campos keyword_ja, keyword_en, min_price, max_price y sort estan disenados para ese motor de busqueda, no para otros catalogos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento ni sobre el cumplimiento de las condiciones de uso de Rakuten.
- Sin descargas ni likes en Hugging Face: no hay evidencia de validacion por parte de la comunidad.
- No se documentan sesgos especificos, pero al entrenar con datos sinteticos y traducciones automaticas puede heredar sesgos de esos procesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sanju1234567/rakuten-query-parser-7b-lora
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct

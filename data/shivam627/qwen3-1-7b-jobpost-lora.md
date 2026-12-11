# shivam627/qwen3-1.7b-jobpost-lora

## Resumen

El modelo `shivam627/qwen3-1.7b-jobpost-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario shivam627 sobre el modelo base Qwen/Qwen3-1.7B. Su proposito es muy concreto: convertir anuncios de empleo de India (de 80 a 200 palabras, con mezcla de ingles e hinglish y salarios expresados en LPA o lakhs per annum) en un objeto JSON estructurado con seis campos: `role_category`, `work_mode`, `company`, `location`, `min_experience_years` y `salary_lpa_max`, devolviendo `null` cuando un campo no aparece en el texto.

Se trata de una adaptacion de bajo rango (r=16, alpha=32) entrenada en fp16 sobre una GPU T4 gratuita, con un conjunto de datos sintetico de anuncios de empleo ficticios, sin empresas reales. El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato safetensors bajo la libreria PEFT, por lo que no contiene los pesos completos del modelo base y requiere descargar Qwen/Qwen3-1.7B por separado.

La relevancia de este adaptador es la de un ejemplo practico de especializacion de un modelo pequeno (1.700 millones de parametros) para una tarea de extraccion de informacion estructurada en un dominio y una variante linguistica muy especificos. No es un modelo de proposito general, sino una pieza de un pipeline de normalizacion de ofertas de empleo del mercado laboral indio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3-1.7B); rango r=16, alpha=32 |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-1.7B tiene 1.700 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible; el adaptador se entreno en fp16 |
| Idiomas soportados | Ingles e hinglish (anuncios de empleo de India); no se declara un listado formal de idiomas |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre el modelo Qwen3-1.7B, un transformer decoder de 1.700 millones de parametros. La configuracion de adaptacion es r=16 con alpha=32, lo que implica una matriz de bajo rango que modula las proyecciones del modelo base sin reentrenar sus pesos. El adaptador se fusiona con el modelo base en tiempo de carga, segun indica la model card, mediante un script `predict.py` alojado en el repositorio del proyecto del autor.

El entrenamiento se realizo sobre anuncios de empleo sinteticos y ficticios (sin empresas reales), con textos de 80 a 200 palabras que incluyen fragmentos en hinglish y salarios en LPA. Se ejecuto en fp16 sobre una GPU T4 gratuita. No se especifican el numero de ejemplos de entrenamiento, la composicion exacta del dataset, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; en el contexto de un adaptador supervisado para extraccion JSON, lo habitual seria un ajuste supervisado (SFT) sobre pares texto-JSON, pero este dato no se confirma en la informacion disponible. La innovacion tecnica destacable es la propia especializacion: un adaptador pequeno que fuerza al modelo base a producir JSON valido y a rellenar correctamente seis campos de dominio.

## Capacidades

- Extraccion de informacion estructurada: convierte un anuncio de empleo en un JSON con los campos `role_category`, `work_mode`, `company`, `location`, `min_experience_years` y `salary_lpa_max`.
- Manejo de valores ausentes: devuelve `null` cuando un campo no esta presente en el texto de entrada.
- Comprension de hinglish: entrenado con anuncios que mezclan ingles y terminos en hindi, propios del mercado laboral indio.
- Interpretacion de salarios en LPA: normaliza cifras expresadas en lakhs per annum al campo `salary_lpa_max`.
- Generacion de JSON valido: segun la model card, alcanza una tasa de JSON valido de 1,0 en el conjunto de prueba.
- No se declaran capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento extendido (etiquetas think) para este adaptador.

## Casos de uso

- Normalizacion de ofertas de empleo en portales de empleo: el adaptador toma anuncios en texto libre, incluidos los que mezclan ingles e hinglish, y los convierte en registros JSON homogeneos listos para indexar en una base de datos o motor de busqueda.
- Enriquecimiento de datasets de mercado laboral: permite procesar lotes de anuncios y extraer salario maximo, modalidad de trabajo y experiencia minima para analisis de tendencias salariales en India.
- Filtrado y clasificacion de ofertas: el campo `role_category` y `work_mode` permiten etiquetar automaticamente vacantes por categoria profesional y modalidad (presencial, remoto, hibrido) antes de mostrarlas a los usuarios.
- Deduplicacion y matching de candidatos: al estructurar empresa, ubicacion y experiencia minima, se pueden comparar ofertas entre si o con perfiles de candidatos de forma programatica.
- Automatizacion de pipelines de scraping: integrado tras un extractor de texto, el adaptador convierte el contenido crudo de cada anuncio en un objeto JSON con campos predecibles y valores nulos controlados.
- Procesamiento por lotes en hardware modesto: al ser un adaptador LoRA sobre un modelo de 1.700 millones de parametros, puede ejecutarse en GPUs de consumo o en instancias T4, lo que abarata el procesamiento masivo de anuncios.
- Prototipado de extraccion de entidades en dominios similares: sirve como plantilla para adaptar Qwen3-1.7B a otras tareas de extraccion JSON con pocos recursos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de prueba de 200 filas:

| Modelo | JSON valido | F1 por campo | Coincidencia exacta |
|---|---|---|---|
| Base (Qwen3-1.7B) | 0,935 | 0,8916 | 0,575 |
| Fine-tuned (este adaptador) | 1,0 | 1,0 | 1,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores corresponden exclusivamente a la tarea de extraccion JSON definida por el autor y deben interpretarse con cautela, ya que el conjunto de prueba es pequeno (200 filas) y procede de la misma distribucion sintetica que los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador se entreno en fp16 sobre una GPU T4 (16 GB), lo que sugiere que el modelo base en fp16 cabe en ese rango. En cuantizaciones de 4 u 8 bits, un modelo de 1.700 millones de parametros suele requerir del orden de 2 a 5 GB de VRAM, aunque este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: T4 (usada en el entrenamiento), asi como GPUs de consumo con suficiente VRAM para el modelo base; no se especifican modelos concretos adicionales.
- Cabe en GPU de consumo: probablemente si, dado el tamano del modelo base, pero no se detalla en la informacion disponible.
- Opciones de despliegue: PEFT con el script `predict.py` del repositorio del proyecto; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia, el propio autor compara el adaptador con su modelo base:

| Modelo | Parametros | Contexto | JSON valido | F1 por campo | Coincidencia exacta | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-1.7B (base) | 1.700 M | No disponible | 0,935 | 0,8916 | 0,575 | No disponible |
| Este adaptador (jobpost-lora) | 1.700 M + LoRA r=16 | No disponible | 1,0 | 1,0 | 1,0 | No disponible |

No se han identificado en la informacion disponible otros adaptadores o modelos comparables de extraccion JSON de anuncios de empleo en hinglish.

## Limitaciones y advertencias

- Entrenado exclusivamente con anuncios sinteticos y ficticios: el rendimiento en anuncios reales de empresas y portales de empleo puede degradarse respecto a las metricas reportadas.
- Conjunto de prueba de solo 200 filas: los resultados perfectos (1,0 en todas las metricas) deben tomarse con cautela por el tamano reducido y la posible similitud con los datos de entrenamiento.
- Dominio y variante linguistica muy acotados: esta especializado en anuncios de India con mezcla de ingles e hinglish y salarios en LPA; su uso fuera de ese contexto no esta validado.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar valores para campos ausentes en lugar de devolver `null`, especialmente en entradas fuera de distribucion.
- Licencia no declarada: no se especifican los terminos de uso comercial, por lo que es necesario contactar con el autor o revisar el repositorio antes de un despliegue en produccion.
- Dependencia del modelo base: el adaptador no incluye los pesos de Qwen3-1.7B; es necesario descargar el modelo base y fusionar el adaptador, con los requisitos de hardware y las condiciones de licencia que ello implique.
- Sin informacion sobre sesgos: no se documentan evaluaciones de sesgo ni de robustez frente a entradas adversarias.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivam627/qwen3-1.7b-jobpost-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B

# SuvenduK/asdkg-biolinkbert-biored-re

## Resumen

`SuvenduK/asdkg-biolinkbert-biored-re` es un modelo de extraccion de relaciones biomedicas a nivel de documento, obtenido por ajuste fino de `michiyasunaga/BioLinkBERT-large` sobre el conjunto de entrenamiento de BioRED. Lo publica el usuario SuvenduK como componente del paquete Python `asdkg` (orientado a conocimiento sobre autismo, segun las etiquetas del repositorio), no como un checkpoint generico de `transformers`: los pesos son un `state_dict` para la clase `asdkg.extract.re_model`.

El modelo resuelve un problema acotado pero critico en procesamiento de literatura cientifica: dada una pareja de entidades tipadas (por ejemplo, gen o producto genetico y farmaco) marcadas en un titulo y un pasaje, asigna puntuaciones independientes a ocho tipos de relacion de BioRED (Association, Positive_Correlation, Negative_Correlation, Bind, Drug_Interaction, Cotreatment, Comparison y Conversion) mas la clase "sin relacion", con umbral de sigmoide 0,5.

Es relevante por su tamano contenido (337,7 millones de parametros, adecuado para tarjetas de consumo en cuantizacion de 16 bits) y porque publica cifras de evaluacion honestas en el conjunto de test de BioRED, incluyendo el escenario realista en el que las entidades las detecta un reconocedor automatico (AIObioEnts) en lugar de anotaciones gold. Su licencia Apache 2.0 permite uso comercial sin restricciones de atribucion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BioLinkBERT-large, tipo BERT-large) para clasificacion de relaciones |
| Parametros totales | 337.707.017 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de BioLinkBERT-large; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (state dict para `asdkg.extract.re_model`, no checkpoint estandar de `transformers`) |

Datos adicionales del repositorio: tamano del repo de 1,4 GB, 0 descargas y 1 like en el momento de la consulta, creado el 2026-12-28 y actualizado el mismo dia.

## Arquitectura y entrenamiento

La base es `michiyasunaga/BioLinkBERT-large`, un encoder tipo BERT-large (24 capas, 1024 de dimension oculta, 337 millones de parametros aproximados) preentrenado con enlaces de documentos biomedicos como senal de preentrenamiento, lo que le aporta representaciones conscientes de relaciones entre entidades citadas en la literatura. Sobre esa base se anade una cabeza de clasificacion multietiqueta para las ocho relaciones de BioRED, de modo que cada tipo se predice de forma independiente con sigmoide y umbral 0,5 en lugar de una softmax exclusiva, lo que permite relaciones multiples o simultaneas entre la misma pareja.

El ajuste fino se realizo sobre el split de entrenamiento de BioRED y la seleccion de la mejor epoca se hizo sobre el split de desarrollo. La entrada incluye marcadores de entidad tipados (`[E1:GeneOrGeneProduct] ... [/E1:GeneOrGeneProduct]`, y el equivalente para `E2`), lo que condiciona el preprocesado: no es un modelo de texto libre sino un clasificador de pares que espera esas marcas insertadas en el titulo y el pasaje. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la longitud maxima de secuencia, la tasa de aprendizaje ni si hubo etapas adicionales de alineacion; todo ello debe considerarse "no disponible".

## Capacidades

- Extraccion de relaciones biomedicas a nivel de documento entre pares de entidades previamente marcadas.
- Clasificacion multietiqueta en ocho tipos de relacion de BioRED mas la clase implicita "sin relacion", con umbral de sigmoide 0,5.
- Manejo de entidades tipadas mediante marcadores `[E1:<tipo>]` y `[E2:<tipo>]`, lo que permite condicionar la prediccion al tipo de las entidades.
- Integracion como componente del paquete Python `asdkg` (via `asdkg.extract.re_model`).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es un encoder discriminativo.
- Capacidad multilingue limitada al ingles (`en`).
- Sin modo de pensamiento ni etiquetas think.

## Casos de uso

- Construccion de grafos de conocimiento biomedicos: a partir de articulos de PubMed procesados con un reconocedor de entidades, el modelo clasifica las relaciones entre los pares detectados y permite poblar un grafo con aristas tipadas (gen-enfermedad, farmaco-farmaco, asociacion, correlacion). Es adecuado porque devuelve etiquetas multietiqueta con umbral calibrado y esta entrenado sobre tipos de relacion anotados a nivel de documento.
- Curadurias asistidas de bases de datos (por ejemplo, variantes patogenicas o interacciones farmaco-gen): el modelo filtra y prioriza pares entidad-entidad candidatos antes de la revision humana, reduciendo el numero de abstracts que un curador debe leer. Encaja porque ofrece F1 por pareja de 0,782 con entidades gold.
- Construccion de un grafo especifico sobre autismo (`asdkg`): el propio nombre del repositorio y las etiquetas apuntan a un grafo de conocimiento sobre autismo; el modelo sirve para extraer relaciones de gen-farmaco, comparaciones entre tratamientos o correlaciones negativas entre marcadores dentro de ese dominio.
- Reutilizacion en pipelines de mineria de literatura: como el checkpoint es un `state_dict` de la clase `asdkg.extract.re_model`, puede cargarse directamente en el paquete del autor y combinarse con su reconocedor de entidades para el pipeline completo entidad-relacion.
- Investigacion sobre extraccion de relaciones a nivel de documento: sirve como linea base reproducible de BioLinkBERT-large ajustado sobre BioRED para comparar variantes (por ejemplo, cambiar el reconocedor de entidades o el marcado de entidades).
- Deteccion de asociaciones y correlaciones en revisiones sistematicas: para despistaje de pares con relacion positiva o negativa antes de una metanalisis, aunque con verificacion humana obligatoria dado que el modelo no constituye evidencia medical.
- Analisis de interacciones farmacologicas en abstracts: la clase `Drug_Interaction` permite marcar pares de farmacos con interaccion potencial para su revision posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de BioRED (100 abstracts):

| Configuracion | Pair F1 | Pair + type F1 |
|---|---|---|
| Entidades gold | 0,782 | 0,640 |
| Entidades detectadas por AIObioEnts | 0,753 | 0,603 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas oficiales con otros sistemas sobre BioRED.

## Requisitos de hardware

- VRAM estimada para inferencia: con 337,7 millones de parametros, aproximadamente 1,4 GB en fp32, unos 0,7 GB en fp16 o bf16 y en torno a 0,4 GB en cuantizacion de 8 bits, sin contar el overhead de activaciones y el lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16 para lotes pequenos; A100, H100, L4 o RTX 4090 son adecuadas para alto rendimiento con lotes grandes.
- Cabe con holgura en GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 3080/3090, RTX 4090 y GPUs de portatil con 6-8 GB en fp16.
- Opciones de despliegue: al ser un `state_dict` de una clase propia (`asdkg.extract.re_model`) y no un checkpoint estandar de `transformers`, no puede cargarse directamente con vLLM, llama.cpp, Ollama o TGI sin adaptacion previa. La via natural es cargar el `state_dict` con el paquete `asdkg` en PyTorch y exponerlo mediante un servidor propio (por ejemplo, FastAPI) o convertirlo a un `transformers` estandar anadiendo la cabeza de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 24 capas y secuencias de documento, se espera del orden de milisegundos por par en GPU moderna, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en BioRED | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SuvenduK/asdkg-biolinkbert-biored-re` | 337,7 M | No disponible | Pair F1 0,782 / Pair+type F1 0,640 (gold) | Apache 2.0 | Hugging Face, requiere `asdkg` |
| `michiyasunaga/BioLinkBERT-large` (modelo base) | ~337 M | No disponible | No publicado para BioRED en la informacion disponible | No disponible | Hugging Face |
| Otros sistemas de extraccion de relaciones en BioRED | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados con otros sistemas de extraccion de relaciones sobre BioRED en la informacion proporcionada; la unica comparacion directa es contra el propio modelo base, del que este checkpoint deriva por ajuste fino y sin cifras de partida reportadas.

## Limitaciones y advertencias

- Dominio: BioRED anota abstracts; el propio autor advierte que los pasajes de texto completo quedan fuera de dominio, con lo que la precision puede degradarse en articulos completos o notas clinicas.
- Naturaleza de las predicciones: las salidas no constituyen evidencia medica y requieren verificacion humana antes de cualquier uso en contexto clinico o regulatorio.
- Entrada restringida: el modelo espera marcadores de entidad tipados insertados en el texto; sin ese preprocesado sus predicciones no son validas.
- Idioma: solo ingles (`en`); no hay soporte multilingue.
- Dependencia de herramientas: los pesos son un `state_dict` para `asdkg.extract.re_model`, no un checkpoint `transformers`; la interoperabilidad con frameworks estandar requiere adaptacion, lo que limita su portabilidad y la reproducibilidad por terceros.
- Sesgos: al estar ajustado sobre BioRED, hereda los sesgos de cobertura de ese corpus (tipos de entidades y relaciones tipicas de la literatura biomedica, sesgo hacia relaciones bien anotadas como asociacion o correlacion).
- Riesgo de alucinacion: al ser un clasificador discriminativo no genera texto, pero si puede producir falsos positivos en pares sin relacion real, especialmente con el umbral de 0,5 y con entidades detectadas automaticamente (F1 por pareja y tipo cae a 0,603 frente a 0,640 con entidades gold).
- Reputacion y madurez: repositorio con 0 descargas, 1 like y publicado por un usuario individual sin proceso de revision visible; conviene auditar los pesos y validar el rendimiento en el subdominio concreto antes de produccion.
- Licencia: Apache 2.0, permisiva y compatible con uso comercial; sin embargo, la licencia del modelo base `michiyasunaga/BioLinkBERT-large` no se detalla en la informacion proporcionada y debe comprobarse antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SuvenduK/asdkg-biolinkbert-biored-re
- Modelo base: https://huggingface.co/michiyasunaga/BioLinkBERT-large
- No se han encontrado en la informacion disponible enlaces adicionales (papers, blogs, repositorios del paquete `asdkg` o demos).

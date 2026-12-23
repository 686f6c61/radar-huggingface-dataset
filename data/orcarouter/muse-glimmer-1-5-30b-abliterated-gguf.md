# orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-abliterated-GGUF es una version cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario orcarouter en Hugging Face. Se trata de una variante "abliterated" (sin censura), es decir, una modificacion que elimina o reduce los mecanismos de rechazo del modelo base para que responda a practicamente cualquier peticion, orientada a ejecucion local con llama.cpp.

El modelo base es un modelo de 30.000 millones de parametros (27.854.794.240 pesos segun los metadatos del Hub) con capacidades de razonamiento y vision, entrenado por meta-models y con licencia Apache 2.0. Esta version GGUF emplea cuantizacion de precision mixta con imatrix, lo que permite desplegarlo en hardware de consumo con perdidas de calidad controladas.

Su relevancia actual radica en que ofrece una alternativa local, sin restricciones de contenido y compatible con el ecosistema llama.cpp, para tareas de razonamiento multimodal, aunque con importantes advertencias sobre sesgos, alucinacion y la naturaleza de la modificacion abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | 27.854.794.240 (aproximadamente 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con precision mixta e imatrix |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en los datos proporcionados. Los tags indican que es un modelo de tipo image-text-to-text (multimodal, con entrada de imagen y texto) y que soporta razonamiento, pero no se especifica si emplea un transformer denso, MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento o si se aplicaron tecnicas de RLHF o DPO.

La version publicada por orcarouter es una cuantizacion GGUF con precision mixta y calibracion imatrix, pensada para inferencia local con llama.cpp. Ademas, ha sido sometida a un proceso de "abliteration", una tecnica que modifica los pesos para suprimir la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo deja de negarse a responder a peticiones que el modelo original rechazaria. No se documentan en la informacion disponible los detalles tecnicos de ese proceso ni las posibles perdidas de calidad asociadas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento (el modelo base incluye la capacidad de reasoning segun los tags).
- Capacidades de vision: procesamiento de imagenes y texto (pipeline image-text-to-text).
- Soporte de conversaciones multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion local mediante llama.cpp en formato GGUF.
- Comportamiento "uncensored": al estar abliterated, responde sin los filtros de rechazo habituales del modelo base.
- No se dispone de informacion sobre tool calling, function calling, uso de agentes o modo thinking en los datos proporcionados.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un equipo propio con llama.cpp para mantener conversaciones en ingles sin depender de APIs externas, aprovechando su tamano de 30B para respuestas de mayor calidad que modelos mas pequenos.
- Analisis de imagenes en local: al ser un modelo image-text-to-text, permite describir o interpretar imagenes en un flujo de trabajo privado, util en entornos donde no se pueden enviar datos a servicios en la nube.
- Investigacion sobre alineamiento y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin filtros de rechazo, comparandolo con el modelo base para analizar el efecto de la supresion de la direccion de rechazo.
- Prototipado de aplicaciones multimodales: con compatibilidad de endpoints, puede integrarse como backend en aplicaciones que combinen texto e imagen durante la fase de desarrollo.
- Generacion de contenido sin restricciones tematicas: para casos donde el modelo base rechazaria peticiones legitimas por exceso de cautela (por ejemplo, ficcion con temas sensibles), la version abliterated evita esos bloqueos.
- Evaluacion de cuantizaciones: al incluir precision mixta con imatrix, sirve para medir el impacto de distintas cuantizaciones GGUF en calidad y velocidad sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 35,8 GB, lo que corresponde al conjunto de archivos GGUF de distintas cuantizaciones; cada archivo individual sera menor.
- Con aproximadamente 30B parametros, una cuantizacion de 4 bits ronda los 16-18 GB de VRAM; una de 8 bits se acerca a los 30 GB. Son estimaciones basadas en el tamano, no datos publicados.
- GPU recomendadas para cuantizaciones de 4-5 bits: RTX 4090 (24 GB) o A6000; para 8 bits o precision mayor: A100 40/80 GB o H100.
- Cabe en GPU de consumo como la RTX 4090 con cuantizaciones de 4 bits; en GPUs de 12-16 GB solo con cuantizaciones muy agresivas o descarga parcial a RAM.
- Despliegue mediante llama.cpp (formato nativo GGUF); tambien puede servirse con Ollama u otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-GGUF | ~30B | no disponible | Apache 2.0 | GGUF | Variante abliterated multimodal en ingles |
| Muse-Glimmer-1.5-30B (base) | ~30B | no disponible | Apache 2.0 | safetensors | Modelo original con filtros de rechazo |
| Otros modelos 30B multimodal | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- La modificacion abliterated elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o inapropiado; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; la supresion de rechazos puede agravar la generacion de afirmaciones falsas presentadas con seguridad.
- Solo soporta ingles segun los metadatos; no hay garantia de calidad en castellano u otros idiomas.
- La longitud de contexto no esta documentada, por lo que no se debe asumir una ventana concreta en produccion.
- El acceso al repositorio es restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el proceso de abliteration y las posibles perdidas de calidad no estan documentados; conviene validar el comportamiento antes de un despliegue real.
- No hay informacion sobre sesgos especificos del modelo base ni sobre el impacto de la cuantizacion en ellos.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B

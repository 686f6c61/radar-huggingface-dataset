# pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF es una cuantización GGUF en formato i1 (imatrix) del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, publicada por el usuario pastdc. Se trata de una destilación de un modelo DeepSeek de gran tamano sobre una base Qwen 3.5 de 9B parametros, posteriormente sometida a un proceso de "abliteration" (eliminacion de rechazos de seguridad) que da lugar a la variante etiquetada como heretic y uncensored. El resultado es un modelo de 9.197.093.888 parametros orientado a generacion de texto, razonamiento, matematicas, STEM y uso de herramientas.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de la cadena de destilacion y cuantizacion que domina el ecosistema open source (modelo grande, destilacion sobre base pequena, abliteration y cuantizacion GGUF con imatrix); por otro, advierte de que el repositorio esta restringido (gated) y de que el proceso de decensoring elimina deliberadamente las barreras de seguridad del modelo original, lo que condiciona su uso en produccion. El contexto, los datos de entrenamiento y los benchmarks no estan publicados en la informacion disponible.

La licencia declarada es Apache 2.0, aunque conviene verificar la compatibilidad con las licencias del modelo base y del modelo docente original antes de un uso comercial. El modelo esta pensado para despliegue local mediante llama.cpp u Ollama a partir de los ficheros GGUF, y para integracion con transformers y text-generation-inference segun los tags del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen 3.5, destilada de DeepSeek); detalles no disponibles |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en formato i1 (imatrix); niveles concretos no disponibles |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 81,3 GB); se declara compatibilidad con transformers y text-generation-inference |
| Modelo base | xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Fecha de publicacion | 2026-11-17 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los tags indican una cadena de entrenamiento que incluye destilacion (distillation) desde un modelo DeepSeek, SFT, RL con GSPO, MTP (multi-token prediction) y una fase de abliteration o decensoring que da lugar a la variante heretic. La base es Qwen 3.5 de 9B parametros, sobre la que se aplica la destilacion del modelo docente DeepSeek-V4-Pro. El numero de tokens de entrenamiento, la composicion del dataset y los detalles del pipeline de RLHF/DPO no estan disponibles.

La innovacion tecnica destacable de esta publicacion concreta es la cuantizacion i1 con matriz de importancia (imatrix), que asigna precision de forma no uniforme segun la relevancia de cada peso para reducir la perdida de calidad respecto al modelo original en FP16/BF16. El proceso de abliteration, por su parte, modifica las direcciones de activacion asociadas a los rechazos de seguridad, lo que cambia el comportamiento del modelo en dominios sensibles. No se han publicado detalles sobre la decodificacion especulativa, la atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas (en, zh, ko, ja, es, ru).
- Razonamiento y modo de pensamiento (reasoning), segun los tags del repositorio; se mencionan etiquetas think en la model card del modelo base.
- Matematicas y tareas STEM, reforzadas por la destilacion desde un modelo docente de mayor capacidad.
- Generacion de codigo y soporte de tool calling / function calling.
- Uso de agentes y razonamiento multi-paso (multi-step reasoning).
- Capacidades de decensoring: el modelo no aplica los rechazos de seguridad habituales del modelo original.
- Compatibilidad declarada con transformers y text-generation-inference, ademas del formato GGUF para llama.cpp y Ollama.

## Casos de uso

- Asistente de razonamiento local: desplegado con llama.cpp u Ollama en una estacion de trabajo, el modelo puede resolver problemas de matematicas y STEM paso a paso sin depender de la nube, gracias a su tamano de 9B que cabe en GPUs de consumo con cuantizacion agresiva.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling permite integrarlo como agente que consulta APIs, ejecuta tests y propone parches dentro de un flujo automatizado.
- Investigacion sobre seguridad y alineacion: la variante abliterated es util como objeto de estudio para medir como el decensoring afecta a la tasa de respuestas daninas, la calibracion y la utilidad general, comparandola con el modelo base sin modificar.
- Procesamiento multilingue de documentacion tecnica: con soporte para espanol, chino, coreano, japones, ruso e ingles, puede resumir y traducir documentacion tecnica en entornos con equipos distribuidos.
- Agentes de automatizacion de escritorio: su capacidad de function calling y razonamiento multi-paso permite orquestar herramientas locales (ficheros, terminal, navegador) en flujos de trabajo personales.
- Prototipado rapido de chatbots especializados: al ser un GGUF ligero y con licencia Apache 2.0, sirve para validar productos conversacionales en fase temprana sin costes de API.
- Evaluacion comparativa de cuantizaciones: el formato i1 con imatrix permite estudiar la degradacion de calidad frente al modelo en BF16 en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 9,2B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 6-8 GB y las de 8 bits en torno a 10-12 GB, aunque no se confirma en el repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es apto para RTX 3090, RTX 4090, A100 y H100 con cuantizaciones adecuadas.
- GPU de consumo: previsiblemente cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB y RTX 4090 con cuantizaciones de 4 a 8 bits, aunque no se confirma.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference y transformers, segun los tags y la libreria declarada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF | 9,2B | no disponible | Apache 2.0 | GGUF, gated | Cuantizacion i1 de una destilacion abliterated |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,2B | no disponible | no disponible | modelo base, presumiblemente safetensors | Version sin cuantizar del mismo modelo |
| Qwen 3.5 9B (original) | 9B | no disponible | no disponible | pesos oficiales | Base sin destilacion ni abliteration |
| DeepSeek-V4-Pro (docente) | no disponible | no disponible | no disponible | no disponible | Modelo docente de mayor capacidad |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ofensivo o ilegal, y no es adecuado para aplicaciones orientadas al publico sin filtros externos.
- Riesgo elevado de alucinacion en tareas factuales, agravado por la cuantizacion y por la falta de benchmarks publicados que permitan calibrar su fiabilidad.
- La longitud de contexto no esta documentada, lo que impide planificar su uso en tareas de contexto largo.
- El repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face; el numero de descargas es muy bajo (3), lo que sugiere escasa validacion por parte de la comunidad.
- La licencia Apache 2.0 declarada puede no ser compatible con las condiciones del modelo docente o del modelo base; conviene verificar la cadena de licencias antes de un uso comercial.
- El soporte multilingue se limita a seis idiomas; no se garantiza un rendimiento homogeneo entre ellos.
- La fecha de creacion (2026-11-17) y la nomenclatura del modelo deben tratarse con cautela: no se dispone de documentacion oficial que verifique la procedencia de los pesos.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la busqueda web.

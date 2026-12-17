# onocloud/onoai-basalt-2.6-pro-GGUF

## Resumen

OnoAI Basalt 2.6 Pro GGUF es la distribucion cuantizada en formato GGUF del modelo OnoAI Basalt 2.6 Pro, publicado por el usuario onocloud en Hugging Face. Se trata de un modelo de generacion de texto de aproximadamente 7.600 millones de parametros, disenado para conversacion y despliegue local mediante Ollama y otros runtimes compatibles con GGUF. Los metadatos del repositorio lo etiquetan con las categorias basalt, onoai, sovereign, onocloud, onospark, zatca y flowcode, lo que sugiere un enfoque hacia flujos conversacionales y casos de uso empresariales o regulados.

El modelo declara soporte para arabe e ingles y se distribuye bajo la licencia propietaria onocloud-sovereign-license, con acceso restringido (gated) en Hugging Face. El repositorio ocupa 4,7 GB, coherente con una cuantizacion de un modelo de ~7,6B parametros. La informacion publica disponible es muy limitada: no se detallan la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha recoge unicamente los datos verificables en los metadatos del Hub y marca explicitamente como no disponible todo lo demas.

La relevancia de esta ficha radica en documentar de forma rigurosa lo que se sabe y lo que no se sabe de un modelo con licencia propietaria y acceso restringido, para que desarrolladores e investigadores puedan decidir con informacion real si merece la pena solicitar acceso y evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de libreria: basalt) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | onocloud-sovereign-license (propietaria, acceso gated) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en los metadatos disponibles. La etiqueta de libreria "basalt" y el nombre del modelo apuntan a una familia propia de OnoCloud, pero no se especifica si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o un modelo derivado de otra base. Tampoco se indica el numero de capas, dimensiones de atencion, tipo de atencion (estandar, GQA, MLA) ni mecanismo de tokenizacion.

Respecto al entrenamiento, no hay datos sobre el numero de tokens, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Cualquier afirmacion sobre estos puntos seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" y la tarea declarada text-generation.
- Soporte multilingue limitado a arabe e ingles, segun los metadatos del Hub.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integracion con la infraestructura de Inference Endpoints de Hugging Face.
- Compatibilidad con Ollama, segun la etiqueta "ollama" y el formato GGUF.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento. No disponible.
- No se documentan capacidades especificas de codigo o matematicas. No disponible.

## Casos de uso

- Asistente conversacional en arabe e ingles: el modelo declara soporte para ambos idiomas, por lo que puede emplearse en atencion al cliente o asistentes internos bilingues en mercados donde el arabe es idioma principal. La ausencia de datos de contexto impide garantizar conversaciones multi-turno largas.
- Despliegue local con Ollama: al distribuirse en GGUF y etiquetarse para Ollama, es adecuado para entornos on-premise o air-gapped donde no se permite enviar datos a la nube, algo coherente con la etiqueta "sovereign" y la licencia propietaria.
- Escenarios con requisitos regulatorios o de soberania de datos: las etiquetas "sovereign", "zatca" y "onocloud" sugieren orientacion a cumplimiento normativo en la region, por lo que encaja en despliegues empresariales con restricciones de residencia de datos.
- Integracion via Inference Endpoints: la etiqueta "endpoints_compatible" permite servir el modelo a traves de la infraestructura gestionada de Hugging Face sin montar un cluster propio.
- Procesamiento de flujos documentales o conversacionales en ingles y arabe: la etiqueta "flowcode" apunta a automatizacion de flujos, aunque no se detalla el mecanismo. Uso plausible como motor de generacion dentro de pipelines internos.
- Evaluacion comparativa en investigacion: para equipos que estudian modelos propietarios de ~7,6B en formato GGUF, el modelo sirve como objeto de analisis de rendimiento y comportamiento en arabe e ingles, siempre que se obtenga acceso gated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~7,6B parametros, una cuantizacion Q4 requiere aproximadamente 4,5-5 GB de VRAM; Q5 en torno a 5,5-6 GB; Q8 alrededor de 8-9 GB; FP16 completa unos 15-16 GB. Estas cifras son estimaciones derivadas del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: para cuantizaciones Q4-Q5 basta una GPU consumer de 8 GB (RTX 3060 Ti, RTX 4060) o superior (RTX 4070, RTX 4080, RTX 4090). Para FP16 se recomienda RTX 4090, A10, L4 o superiores. En entornos de servidor, A100 o H100 permiten mayor throughput y batching.
- Cabe en GPU consumer: si, en cuantizaciones Q4 o Q5 en tarjetas de 8 GB o mas; en Q8 requiere 10-12 GB.
- Opciones de despliegue: Ollama (etiqueta explicita), llama.cpp y derivados (llama-server, LM Studio) por el formato GGUF, y Hugging Face Inference Endpoints por la etiqueta "endpoints_compatible". No se confirma soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad frente a alternativas de tamano comparable en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OnoAI Basalt 2.6 Pro GGUF | ~7,6B | No disponible | onocloud-sovereign-license (propietaria) | Gated en Hugging Face |
| Mistral 7B Instruct GGUF | ~7,2B | 8K-32K segun version | Apache 2.0 | Abierta |
| Llama 3.1 8B Instruct GGUF | ~8B | 128K | Llama 3.1 Community License | Abierta con registro |
| Qwen2.5 7B Instruct GGUF | ~7,6B | 32K-128K | Apache 2.0 (segun variante) | Abierta |

La principal diferencia frente a las alternativas abiertas es la licencia propietaria y el acceso restringido, que limitan la inspeccion, la redistribucion y el uso comercial sin aceptacion explicita de condiciones. El soporte nativo de arabe es un punto diferencial frente a Mistral 7B y Llama 3.1 8B, cuyo soporte de arabe es limitado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No hay informacion sobre la composicion del dataset ni sobre evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado. Al no haber benchmarks publicados, no es posible estimar la fiabilidad factual del modelo.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a arabe e ingles, sin datos sobre el rendimiento relativo entre ambos idiomas.
- Restricciones de licencia: la licencia onocloud-sovereign-license es propietaria y el acceso esta restringido (gated). Es imprescindible revisar los terminos antes de cualquier uso comercial, redistribucion o despliegue en produccion. No se garantiza que el uso comercial este permitido sin autorizacion expresa.
- Caveats para produccion: la ausencia de documentacion tecnica (arquitectura, contexto, cuantizaciones disponibles, benchmarks) impide validar el modelo para cargas criticas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria. La fecha de creacion indicada (2026-12-04) es posterior a la fecha habitual de publicacion de modelos, lo que conviene verificar antes de confiar en los metadatos.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados que requieran invocacion de funciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onocloud/onoai-basalt-2.6-pro-GGUF
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo ni demos.

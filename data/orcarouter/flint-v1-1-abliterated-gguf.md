# orcarouter/Flint-v1.1-abliterated-GGUF

## Resumen

Flint-v1.1-abliterated-GGUF es una distribucion cuantizada en formato GGUF del modelo Flint v1.1, publicado por el usuario orcarouter en Hugging Face. El modelo base, RecursiveSI/flint-v1.1, es un modelo de tipo mezcla de expertos (MoE) con aproximadamente 39.800 millones de parametros totales, orientado a razonamiento, generacion de codigo y flujos agenticos. Esta version concreta aplica una tecnica de "abliteration", un procedimiento de modificacion de pesos que elimina o atenua los mecanismos de rechazo aprendidos durante el alineamiento, dando como resultado un modelo sin censura (uncensored).

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo artefacto: una arquitectura MoE de casi 40.000 millones de parametros, una cuantizacion de precision mixta generada con imatrix y lista para llama.cpp, y una licencia Apache 2.0 que permite uso comercial. El acceso esta restringido en Hugging Face (gated), por lo que es necesario aceptar las condiciones del repositorio antes de descargar los pesos.

No obstante, la informacion publica disponible es muy limitada: el repositorio no incluye model card detallada, no se han publicado resultados de benchmarks y el numero de descargas registrado es cero en el momento de la consulta. Por tanto, varias secciones de esta ficha indican explicitamente "no disponible" en lugar de especular con datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun los tags del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | 39.785.287.456 (~39,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion de precision mixta (mixed-precision) generada con imatrix; niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

Segun los metadatos del repositorio, el modelo base RecursiveSI/flint-v1.1 emplea una arquitectura de mezcla de expertos (MoE), con 39.785.287.456 parametros totales confirmados a partir de los pesos en safetensors del modelo original. Al tratarse de una arquitectura MoE, solo una fraccion de los expertos se activa por token, lo que en teoria reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano; sin embargo, el numero de parametros activos no se ha publicado en la informacion disponible.

El proceso de entrenamiento del modelo base (composicion del dataset, numero de tokens, uso de RLHF o DPO) no esta documentado en los metadatos accesibles. La version aqui descrita incorpora ademas una cuantizacion GGUF de precision mixta optimizada con imatrix, una tecnica que calibra la cuantizacion por capas usando una matriz de importancia derivada de datos de calibracion, con el objetivo de preservar la calidad en las capas mas sensibles. El prefijo "abliterated" indica que se ha aplicado una modificacion de pesos orientada a suprimir el comportamiento de rechazo, aunque el procedimiento exacto no se detalla en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento (tag "reasoning" en el repositorio); el modo de razonamiento extendido, si existe, no esta documentado.
- Generacion de codigo (tag "coding").
- Flujos agenticos y uso de herramientas (tag "agentic"), aunque no se especifica el formato de tool calling soportado.
- Inferencia local mediante llama.cpp, gracias al formato GGUF.
- Comportamiento sin censura (abliterated/uncensored): el modelo no aplica los rechazos tipicos del alineamiento original.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere despliegue en infraestructuras tipo API compatible con OpenAI, aunque no se detalla.

## Casos de uso

- Generacion de codigo en local: al distribuirse en GGUF, puede ejecutarse con llama.cpp en estaciones de trabajo sin GPU de datacenter, lo que facilita prototipado de asistentes de programacion en entornos con requisitos de privacidad.
- Investigacion sobre alineamiento y seguridad: la variante abliterated permite estudiar como la supresion de mecanismos de rechazo afecta al comportamiento del modelo en tareas sensibles, comparandola con el modelo base.
- Procesamiento de texto bilingue ingles-chino: util para pipelines de traduccion, resumen o extraccion de informacion en entornos que manejan documentacion en ambos idiomas.
- Agentes autonomos de proposito general: el tag "agentic" sugiere su uso en bucles de razonamiento multi-paso, aunque la ausencia de documentacion sobre tool calling obliga a validar el formato antes de integrarlo.
- Experimentacion con arquitecturas MoE: investigadores que necesiten un MoE de ~40.000 millones de parametros en formato cuantizado para estudiar latencia, uso de memoria y calidad frente a modelos densos equivalentes.
- Despliegue en entornos air-gapped: la licencia Apache 2.0 y el formato GGUF permiten ejecutar el modelo en infraestructura propia sin dependencia de servicios externos, siempre que se acepten las condiciones de acceso del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo MoE de ~39,8 mil millones de parametros en GGUF, una cuantizacion de 4 bits requeriria aproximadamente 20-24 GB de VRAM, mientras que una de 8 bits se acercaria a 40 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados.
- GPU recomendadas: no disponible de forma oficial; por tamano, cabria esperar viabilidad en A100 40/80 GB, H100 y RTX 4090 (24 GB) con cuantizaciones agresivas.
- GPU de consumo: probablemente ejecutable en RTX 4090 y RTX 3090 con cuantizaciones de 4 bits, sujeto a validacion empirica.
- Opciones de despliegue: llama.cpp es el soporte nativo (formato GGUF); Ollama y otros runners basados en llama.cpp serian compatibles en principio. vLLM y TGI no soportan GGUF de forma directa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint-v1.1-abliterated-GGUF | ~39,8 B (MoE) | no disponible | Apache 2.0 | GGUF | Variante sin censura, acceso restringido |
| Modelo base Flint v1.1 | ~39,8 B (MoE) | no disponible | no disponible | safetensors | Version alineada original |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, contexto maximo ni parametros activos, lo que dificulta evaluar su idoneidad en produccion.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks, no puede compararse su fiabilidad con modelos establecidos.
- Comportamiento sin censura: la abliteration elimina los rechazos del alineamiento, por lo que el modelo puede generar contenido danino, sesgado o inapropiado sin filtros; requiere moderacion externa en cualquier despliegue publico.
- Sesgos: no documentados, pero al entrenarse presumiblemente con datos web en ingles y chino, es probable que herede sesgos de esas fuentes.
- Cobertura idiomatica limitada: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado.
- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de la descarga.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y la cadena de derivacion deberian verificarse de forma independiente.
- Madurez: cero descargas y un solo "like" en el momento de la consulta; no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/Flint-v1.1-abliterated-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1

# obutov/zhar-models

## Resumen

`obutov/zhar-models` no es un modelo entrenado, sino un repositorio de distribucion (espejo de respaldo) que aloja una copia sin modificar de `gemma-4-E2B-it-Q4_K_M.gguf`, la version cuantizada a Q4_K_M en formato GGUF del modelo Gemma 4 E2B instruction-tuned de Google, producida por Unsloth. El repositorio lo mantiene el usuario obutov para la aplicacion iOS "Zhar", que descarga el archivo primero desde el repositorio original y solo recurre a esta copia si la descarga principal falla.

El modelo subyacente es Gemma 4 E2B (instrucciones), con 4.647.450.147 parametros en los metadatos del Hub y un archivo GGUF de 3.106.738.272 bytes (aproximadamente 2,9 GiB). El repositorio tiene un tamano total de 3,1 GB y se publica bajo licencia Apache 2.0 segun las etiquetas del Hub, aunque la model card remite a la licencia propia de Gemma 4 de Google.

Su relevancia es limitada desde el punto de vista de investigacion: se trata de un artefacto de infraestructura para una app movil, no de un lanzamiento de modelo. Resulta util como referencia de integracion de LLM en dispositivos (on-device) con verificacion de integridad por SHA-256 y fijado de commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B de Google; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 en el Hub; la model card remite a la licencia de Gemma 4 de Google (https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF (archivo unico `gemma-4-E2B-it-Q4_K_M.gguf`, 3.106.738.272 bytes) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base Gemma 4 E2B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). Lo unico documentado es que se trata de la variante instruction-tuned ("-it") de Gemma 4 E2B de Google y que la cuantizacion Q4_K_M fue realizada por Unsloth en el repositorio `unsloth/gemma-4-E2B-it-GGUF`, en el commit `0314792d7f1f7e229411f620751375812bb9faf2`.

La innovacion operativa del repositorio no es de modelado sino de distribucion: el archivo se publica como copia exacta e inmutable, con SHA-256 `740185b21d22ceb83a11c3aa62ad5842ef32c70f6096d756bbee85a1e4ec34b8`, y la aplicacion cliente fija la descarga al commit que lo anadio y verifica el hash antes de cargarlo. La model card indica explicitamente que el archivo no debe modificarse ni sustituirse.

## Capacidades

- Generacion de texto conversacional en modo instrucciones (el modelo base es la variante `-it`).
- Ejecucion en dispositivo (on-device) mediante GGUF, compatible con runtimes de inferencia local.
- Capacidades especificas adicionales (razonamiento, codigo, matematicas, vision, tool calling, agentes, modo thinking): no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Inferencia local en iOS dentro de la app Zhar: la aplicacion descarga el GGUF y lo ejecuta en el dispositivo; el repositorio actua como espejo de respaldo si falla la descarga desde el origen.
- Distribucion con verificacion de integridad: el pin de commit y la comprobacion SHA-256 permiten garantizar que el binario cargado es exactamente el esperado, un patron reutilizable en pipelines de despliegue de modelos en cliente.
- Prototipado de asistentes conversacionales offline: al ser un GGUF Q4_K_M de ~3 GB, puede cargarse en portatiles con llama.cpp u Ollama para pruebas sin conexion.
- Evaluacion de cuantizacion Q4_K_M: util como referencia para medir el impacto de la cuantizacion de Unsloth sobre Gemma 4 E2B-it frente al modelo original en precision completa.
- Base para aplicaciones de escritorio o movil con requisitos de privacidad: al ejecutarse localmente, los datos del usuario no salen del dispositivo.
- Referencia de empaquetado de modelos para apps moviles: el esquema de repo espejo, commit fijado y hash documentado sirve como plantilla para equipos que distribuyan pesos a clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB solo para los pesos en Q4_K_M; con overhead de contexto y runtime, del orden de 3,5 a 4,5 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU con 6 GB o mas de VRAM deberia poder cargarlo.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (por ejemplo, RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 12 GB); en Apple Silicon, en equipos con 8 GB de memoria unificada o mas.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el caso documentado es la app iOS Zhar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obutov/zhar-models (copia de Gemma 4 E2B-it Q4_K_M) | 4.647.450.147 | no disponible | GGUF Q4_K_M | Apache 2.0 en Hub / licencia Gemma 4 | Hugging Face, 0 descargas |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | licencia Gemma 4 | Hugging Face (modelo base) |
| unsloth/gemma-4-E2B-it-GGUF | no disponible | no disponible | GGUF | licencia Gemma 4 | Hugging Face (origen de la cuantizacion) |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no es un modelo original: es una copia byte a byte de un archivo de terceros; cualquier mejora o correccion debe buscarse en el repositorio de Unsloth o de Google.
- La model card prohibe modificar o sustituir el archivo; hacerlo rompe la verificacion SHA-256 de la app cliente.
- Posible conflicto de licencias: el Hub etiqueta el repo como Apache 2.0, pero la model card remite a la licencia de Gemma 4 de Google, que puede imponer condiciones adicionales para uso comercial. Conviene revisar la licencia de Gemma 4 antes de reutilizarlo.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad y con proposito exclusivamente operativo para una aplicacion concreta.
- El aviso de la model card sobre la licencia de Gemma 4 debe considerarse la fuente autoritativa frente a la etiqueta del Hub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/obutov/zhar-models
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de la cuantizacion GGUF: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

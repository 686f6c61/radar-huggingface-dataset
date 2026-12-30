# Neurobrix/Devstral-Small-2-24B-Instruct-2512-nbx

## Resumen

Devstral-Small-2-24B-Instruct-2512-nbx es un modelo de lenguaje de 24.000 millones de parametros derivado de Mistral AI y redistribuido por Neurobrix como checkpoint optimizado para inferencia local con su runtime propietario basado en Triton. El modelo base, mistralai/Devstral-Small-2-24B-Instruct-2512, es la segunda generacion de la familia Devstral orientada a agentes de programacion, tareas de ingenieria de software y razonamiento multi-paso, con la particularidad de manejar entradas de imagen y texto (pipeline image-text-to-text) ademas de generacion de codigo.

Esta variante "nbx" se publica en la libreria neurobrix, un formato propio que empaqueta los pesos para ejecucion optimizada con kernels Triton en GPU locales. El autor mantiene una etiqueta explicita de acceso restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo. Con un repositorio de 48,1 GB (compatible con pesos en precision completa o multiples cuantizaciones), esta pensado para desarrolladores que quieren correr el modelo en hardware propio sin depender de servicios en la nube.

La relevancia actual del modelo radica en su combinacion de tamano manejable (24B) con capacidad de agente de codigo y vision, bajo licencia Apache 2.0, lo que facilita su integracion comercial y su despliegue en flujos de CI/CD, asistentes de programacion o automatizacion de tareas documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only) sobre base Mistral; formato neurobrix con kernels Triton |
| Parametros totales | 24.000 millones (segun denominacion del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nbx (runtime neurobrix); pesos base originales no especificados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint mistralai/Devstral-Small-2-24B-Instruct-2512, un transformer decoder-only de 24B parametros ajustado por instrucciones para tareas de agente y codigo. La comunicacion de la model card indica que admite entradas de imagen y texto, lo que implica un adaptador de vision incorporado sobre el backbone de lenguaje, aunque no se detallan el numero de capas, dimensiones de atencion ni el tipo exacto de proyeccion visual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas (attention lineal, decodificacion especulativa u otras). La capa de optimizacion propia de Neurobrix consiste en empaquetar los pesos en formato nbx y ejecutar inferencia con kernels Triton, lo que sugiere un foco en rendimiento local y reduccion de dependencias, pero no se aportan cifras de speedup ni detalles del pipeline de conversion.

## Capacidades

- Generacion de texto y razonamiento general orientado a instrucciones.
- Generacion de codigo y resolucion de problemas de programacion (modelo base Devstral).
- Comportamiento de agente: razonamiento multi-paso, gestion de tareas y uso de herramientas segun el diseno del modelo base.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), apto para tareas que requieren leer capturas, diagramas o documentos escaneados.
- Tool calling y function calling: no confirmado explicitamente en la informacion proporcionada, pero coherente con la familia Devstral (conviene validarlo en pruebas).
- Capacidades multilingues: no disponibles; no se listan idiomas.
- Modos especiales (modo pensamiento, audio, etc.): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede autocompletar, explicar y refactorizar codigo con el contexto del proyecto, integrandose via API local contra un editor o plugin. Es adecuado por su tamano 24B, que cabe en GPU profesionales, y su foco en codigo.
- Revision automatica de pull requests: se usa para analizar diffs, detectar posibles errores y sugerir cambios en pipelines de CI/CD; el formato nbx con Triton reduce la sobrecarga de despliegue y permite ejecucion repetida en runners con GPU.
- Agente de automatizacion de tareas de desarrollo: tareas multi-paso como abrir issues, ejecutar tests, leer logs y proponer parches; el modelo base esta orientado a agentes, por lo que el patron de bucle herramienta-observacion-resultado es el esperado.
- Procesamiento de documentacion tecnica escaneada: al aceptar entradas de imagen y texto, puede extraer informacion de diagramas de arquitectura, capturas de error o manuales en PDF convertidos a imagen, resumiendo y respondiendo preguntas sobre ellos.
- Soporte tecnico interno: atender consultas sobre bases de codigo y documentacion con conversaciones multi-turno; la ventana de contexto no esta confirmada, pero el modelo puede servir con historicos acotados y recuperacion externa (RAG).
- Generacion de tests unitarios: a partir de funciones y especificaciones, produce baterias de pruebas y datos de ejemplo, integrable en un paso previo al merge en el repositorio.
- Traduccion y adaptacion de fragmentos de codigo o comentarios entre lenguajes o idiomas: util en equipos distribuidos; la cobertura idiomatica real debe validarse porque no se listan idiomas oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 24B parametros, en FP16/BF16 se requieren approximately 48-55 GB de VRAM (pesos mas KV cache); en cuantizacion de 8 bits, alrededor de 26-30 GB; en 4 bits, aproximadamente 14-18 GB. El tamano del repo (48,1 GB) es coherente con pesos en precision completa o multiples variantes.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para FP16; A10G 24 GB, RTX 4090 24 GB o RTX 6000 Ada 48 GB para cuantizaciones de 8 y 4 bits. En consumer de gama alta (RTX 4090) solo es viable con cuantizacion agresiva.
- Opciones de despliegue: runtime neurobrix con Triton (formato nbx) segun la libreria declarada; vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta variante y dependeran de que existan conversiones publicas del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Devstral-Small-2-24B-Instruct-2512-nbx (este) | 24B | No disponible | Apache 2.0 | Gated en Hugging Face; runtime neurobrix |
| mistralai/Devstral-Small-2-24B-Instruct-2512 (base) | 24B | No disponible en esta ficha | Apache 2.0 | Publico en Hugging Face (segun autor) |
| Alternativas de 24B para codigo y agentes | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos de la misma categoria no puede completarse sin datos verificados en la informacion proporcionada; el resto de alternativas queda como "no disponible".

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion proporcionada; al tratarse de un modelo entrenado principalmente con datos de codigo y texto web, cabe esperar sesgos linguisticos y de dominio habituales en modelos tipo.
- Riesgo de alucinacion: sin metricas publicas de evaluacion, no se puede cuantificar el riesgo; en tareas de codigo conviene validar las salidas con tests ejecutables antes de aplicarlas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, por lo que debe probarse antes de asumir ventanas largas o cobertura multilingue.
- Acceso restringido: el modelo es gated; es obligatorio aceptar condiciones en Hugging Face y autenticarse con un token para descargar pesos.
- Dependencia del runtime neurobrix: la inferencia optimizada con Triton requiere esta libreria; la portabilidad hacia herramientas estandar (vLLM, llama.cpp, Ollama) no esta garantizada.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los avisos de copyright y las condiciones del modelo base y del acceso gated.
- Cobertura vision: el pipeline image-text-to-text sugiere soporte visual, pero no hay documentacion en esta ficha sobre la calidad ni la resolucion de imagen admitida.
- No se dispone de cifras de rendimiento ni benchmarks; cualquier decision de produccion deberia respaldarse en evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Devstral-Small-2-24B-Instruct-2512-nbx
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Paper, blog, repositorio del runtime o demos: no disponibles en la informacion proporcionada.

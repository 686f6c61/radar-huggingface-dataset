# yusufpapurcu/Bilge-gemma3-27b-translate-mlx-4bit

## Resumen

Bilge-gemma3-27b-translate-mlx-4bit es una cuantizacion de 4 bits en formato MLX del modelo BILGEM-AI/Bilge-gemma3-27b-translate, un modelo de traduccion construido sobre la arquitectura Gemma 3 de Google y ajustado por el equipo BILGEM-AI. El autor de esta version cuantizada es yusufpapurcu, que la publica para su ejecucion eficiente en hardware Apple Silicon mediante el framework MLX. El modelo resuelve el problema de la traduccion automatica bidireccional entre turco (tr) e ingles (en) con un modelo de gran tamano optimizado para memoria unificada de Mac.

La relevancia de esta ficha radica en que combina tres elementos: la base Gemma 3 (licencia Gemma, uso comercial permitido bajo condiciones), un ajuste especifico para traduccion turco-ingles, y una cuantizacion mixta de 4 bits en MLX que reduce el peso del repositorio a 31,7 GB. Esta pensada para desarrolladores que quieran desplegar traduccion de calidad en un Mac Studio o MacBook Pro de gama alta sin depender de GPUs NVIDIA ni de servicios en la nube.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El numero de descargas es muy bajo (4) y no hay likes, lo que indica que es una publicacion reciente y poco validada por la comunidad. No se dispone de model card detallada en la informacion proporcionada mas alla de los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3), ajustado para traduccion |
| Parametros totales | no disponible (el nombre del modelo sugiere 27B, dato no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, precision mixta (mixed-precision), formato MLX |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es BILGEM-AI/Bilge-gemma3-27b-translate, un ajuste de Gemma 3 orientado a traduccion. Gemma 3 es una familia de transformers decoder-only de Google con atencion por ventanas deslizantes y attention local/global combinada, aunque los detalles exactos de la configuracion de esta variante no se detallan en la informacion disponible. El ajuste especifico para traduccion turco-ingles fue realizado por BILGEM-AI; no se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Esta version concreta es una cuantizacion de 4 bits realizada con MLX, la libreria de Apple para computacion en silicio propio. La cuantizacion es de precision mixta, lo que implica que distintas capas o tensores usan distintos niveles de bits para preservar la calidad en las partes mas sensibles del modelo. No se especifican los detalles del esquema de cuantizacion (grupos, escala, capas excluidas). El repositorio ocupa 31,7 GB, coherente con un modelo de gran tamano cuantizado a 4 bits.

## Capacidades

- Traduccion bidireccional turco-ingles, que es la tarea principal para la que fue ajustado el modelo base.
- Generacion de texto y conversacion (pipeline text-generation, tags conversational).
- Capacidades heredadas de Gemma 3 en razonamiento y generacion, aunque no estan documentadas para esta variante.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los idiomas declarados (tr, en); no se confirman otros idiomas.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica turco-ingles: el modelo puede traducir manuales, guias y articulos manteniendo terminologia consistente, aprovechando el ajuste especifico para el par de idiomas y su capacidad de contexto largo (si la hereda de Gemma 3).
- Localizacion de interfaces y contenidos web: integrado en un pipeline de CI/CD o en un CMS, permite generar versiones en turco e ingles de textos de producto con un modelo que corre en local, reduciendo costes de API y manteniendo los datos en la infraestructura propia.
- Atencion al cliente bilingue: desplegado en un Mac con MLX, puede traducir en tiempo real mensajes de soporte entre clientes turcos y agentes angloparlantes, con la ventaja de no enviar datos sensibles a terceros.
- Subtitulado y transcripcion traducida: combinado con un modelo de reconocimiento de voz, puede traducir transcripciones turcas a ingles para generar subtitulos, aprovechando la inferencia local en hardware Apple.
- Investigacion en traduccion automatica: sirve como punto de partida para comparar el rendimiento de un modelo ajustado frente a traduccion generica, y para estudiar el impacto de la cuantizacion de 4 bits en tareas de traduccion.
- Procesamiento por lotes de corpus turco-ingles: en un Mac Studio con memoria unificada suficiente, se pueden traducir grandes volumenes de texto de forma offline, util para equipos que trabajan con datos que no pueden salir de su red.
- Prototipado rapido en entornos Apple: desarrolladores que ya usan MLX pueden integrar el modelo en aplicaciones macOS o iOS mediante la libreria mlx, sin necesidad de infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 31,7 GB en disco; en MLX la inferencia requiere cargar los pesos en memoria unificada, por lo que se recomienda al menos 36-48 GB de memoria unificada para dejar margen al contexto y a los estados intermedios. Dato estimado a partir del tamano del repo, no confirmado por el autor.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia, como Mac Studio con M2 Ultra (64-192 GB) o MacBook Pro con M3/M4 Max (48-128 GB). No esta pensado para GPUs NVIDIA en su formato MLX.
- Cabe en GPU de consumo: en el ecosistema Apple, si cabe en equipos de gama alta con 48 GB o mas de memoria unificada; no cabe en Macs de 16-24 GB. En GPUs consumer NVIDIA no aplica directamente por el formato MLX.
- Opciones de despliegue: libreria MLX (mlx-lm) en macOS; para otros entornos habria que reconvertir los pesos, lo que no esta documentado en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate-mlx-4bit | no disponible (nombre sugiere 27B) | no disponible | tr, en | Gemma | MLX 4-bit |
| BILGEM-AI/Bilge-gemma3-27b-translate (base) | no disponible (nombre sugiere 27B) | no disponible | tr, en | Gemma | safetensors |
| Gemma 3 (familia original de Google) | 1B, 4B, 12B, 27B | hasta 128K en algunas variantes | multilingue amplio | Gemma | safetensors, GGUF, MLX |

La comparativa se limita a la relacion con el modelo base y la familia Gemma 3, ya que no se dispone de datos de rendimiento de esta variante ni de alternativas especificas de traduccion turco-ingles en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar los terminos en Hugging Face antes de descargar los pesos.
- Licencia Gemma: el uso comercial esta permitido bajo los terminos de Google Gemma, que incluyen obligaciones de atribucion y restricciones de uso aceptable; hay que revisarlos antes de desplegar en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar de Gemma 3, pueden persistir sesgos del modelo base y del corpus de ajuste.
- Riesgo de alucinacion: no evaluado para esta variante; en tareas de traduccion puede producir omisiones, adiciones o traducciones inventadas en textos ambiguos o especializados.
- Limitaciones de idioma: solo se declaran turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- Cuantizacion de 4 bits: puede degradar la calidad de traduccion respecto al modelo base en casos exigentes; no hay evaluacion publicada del impacto.
- Validacion escasa: solo 4 descargas y 0 likes, sin model card detallada; no se recomienda su uso en produccion sin una evaluacion propia.
- Formato MLX: los pesos estan atados al ecosistema Apple; su uso en otros entornos requiere conversion no documentada.
- Datos de arquitectura y entrenamiento incompletos: no se confirman numero de parametros, contexto ni dataset de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-gemma3-27b-translate-mlx-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Libreria MLX: https://github.com/ml-explore/mlx
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms

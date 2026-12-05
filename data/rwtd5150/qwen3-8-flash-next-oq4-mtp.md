# rwtd5150/Qwen3.8-Flash-Next-oQ4-mtp

## Resumen

Qwen3.8-Flash-Next-oQ4-mtp es una cuantizacion de 4 bits del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario rwtd5150 bajo el perfil de cuantizacion oQ4 de la herramienta oMLX. El modelo base lo desarrolla el equipo Qwen (Alibaba) y esta disenado para tareas de imagen-a-texto y conversacion multimodal. Esta variante conserva y cuantiza el cabezal MTP (multi-token prediction), lo que permite decodificacion especulativa sin configuracion adicional, y mantiene los componentes de vision para aceptar entradas de texto e imagen.

El interes de esta ficha esta en que ofrece un modelo de 180.000 millones de parametros en un formato de pesos de aproximadamente 99 GB, pensado para ejecutarse en Apple Silicon con memoria unificada amplia (el autor recomienda unos 128 GB para pesos y cache KV a contexto moderado). El contexto declarado es de 262.144 tokens. La licencia es la Qwen Community 1.0, heredada del modelo base.

Es relevante para desarrolladores que trabajan en estaciones Mac Studio o equipos con memoria unificada grande y necesitan un modelo multimodal de gran tamano con decodificacion especulativa integrada, sin depender de GPUs discretas. La cuantizacion mixta (4/5/6/8 bits por tensor) y la conservacion del bloque MTP son las aportaciones tecnicas principales de esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto), con cabezal MTP; detalles internos del modelo base no disponibles |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | oQ4: cuantizacion afin, group size 64, bits mixtos 4/5/6/8 asignados por tensor; bloque MTP cuantizado |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community 1.0) |
| Formato de pesos | safetensors (checkpoints oQ), libreria transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.8-Flash-Next (tipo de atencion, numero de capas, composicion del dataset o fases de RLHF/DPO). Lo que si se documenta es la intervencion de cuantizacion: se aplica un esquema afin con group size 64 y precision mixta de 4, 5, 6 y 8 bits asignada por tensor segun el perfil oQ4 de oMLX. El bloque MTP se cuantiza junto con el resto del modelo, de modo que la decodificacion especulativa queda operativa al cargar el checkpoint.

La innovacion destacable de esta publicacion es precisamente la conservacion del cabezal de prediccion multi-token en el proceso de cuantizacion, algo que muchas cuantizaciones descartan. Esto permite que un runtime compatible (oMLX v0.7 o posterior) active decodificacion especulativa de forma nativa. Los componentes de vision se mantienen, por lo que el modelo sigue aceptando entradas de imagen ademas de texto.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Decodificacion especulativa mediante el cabezal MTP cuantizado.
- Contexto largo de hasta 262.144 tokens.
- Compatibilidad con clientes OpenAI a traves de oMLX u otros runtimes que carguen checkpoints oQ.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac Studio: con 512 GB de memoria unificada y oMLX, el modelo puede atender conversaciones con imagenes y texto sin salir del equipo, util para entornos con requisitos de privacidad.
- Analisis de documentos con imagenes y contexto largo: la ventana de 262.144 tokens permite procesar lotes de paginas escaneadas junto con instrucciones extensas en una sola llamada.
- Generacion asistida con decodificacion especulativa: al conservar el cabezal MTP, se obtiene mayor velocidad de decodificacion en tareas de generacion larga, adecuado para resumenes o redaccion iterativa.
- Prototipado de aplicaciones imagen-a-texto en Apple Silicon: sirve para validar pipelines multimodales antes de migrar a infraestructura con GPU discreta.
- Servicio interno compatible con OpenAI: al exponerse via oMLX, se puede conectar cualquier cliente que hable el protocolo OpenAI, facilitando la integracion en herramientas existentes.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieren medir el impacto de oQ4 con MTP frente a otras cuantizaciones del mismo modelo base en tareas de vision y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de throughput en Mac Studio M3 Ultra (512 GB de memoria unificada), oMLX v0.7.3, MTP activado, valores por defecto del servidor, 256 tokens generados, media de 3 ejecuciones:

| pp (tokens de prompt) | Prefill tok/s | Decode tok/s |
|---|---|---|
| 1024 | 1125,9 | 103,6 |
| 4096 | 1339,0 | 88,1 |
| 32768 | 1358,2 | 92,1 |
| 131072 | 1317,5 | 58,2 |

El prefill se mantiene practicamente plano entre pp4096 y pp131072; la decodificacion cae a medida que crece el contexto.

## Requisitos de hardware

- Pesos de aproximadamente 99 GB; el autor recomienda presupuestar unos 128 GB de memoria unificada para pesos mas cache KV a contexto moderado, y mas para contexto largo.
- Hardware de referencia medido: Mac Studio M3 Ultra con 512 GB de memoria unificada.
- GPU discretas (A100, H100, RTX 4090): no disponible; la publicacion esta orientada a Apple Silicon.
- Cabida en GPU de consumo: no disponible; el tamano de pesos descarta GPUs con menos de 99 GB de VRAM.
- Despliegue: oMLX v0.7 o posterior (runtime que soporta checkpoints oQ y MTP); cliente compatible con OpenAI.
- Throughput estimado: ver tabla de la seccion anterior (prefill entre 1125 y 1358 tok/s; decodificacion entre 58 y 104 tok/s segun contexto).

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni especificaciones de alternativas comparables en la informacion proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- La cuantizacion a 4 bits con precision mixta puede degradar la calidad respecto al modelo base en tareas sensibles; no se aportan evaluaciones que cuantifiquen esa perdida.
- Requiere un runtime especifico (oMLX v0.7 o posterior) que soporte checkpoints oQ y MTP; no es cargable en vLLM, llama.cpp u Ollama segun la informacion disponible.
- El requisito de memoria (unos 128 GB de memoria unificada) limita su uso a equipos de gama alta.
- No se documentan sesgos conocidos, riesgos de alucinacion ni cobertura idiomatica.
- Licencia Qwen Community 1.0: es necesario revisar el texto completo en el repositorio upstream para conocer las restricciones de uso comercial.
- Modelo publicado por un tercero (rwtd5150), no por el equipo Qwen; la trazabilidad y el mantenimiento dependen del autor de la cuantizacion.
- El rendimiento medido corresponde a una unica configuracion de hardware y no es extrapolable a otros equipos.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/rwtd5150/Qwen3.8-Flash-Next-oQ4-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next

# SOTAagi2030/Harbor-Log-Transcriber-Release

## Resumen

Harbor Log Transcriber es un modelo publicado por el usuario SOTAagi2030 en Hugging Face, orientado a la transcripcion de entradas manuscritas en cuadernos de bitacora de puertos municipales. El modelo se distribuye como un paquete de pesos, ajustes de decodificacion, un esquema de transcripcion y un ejemplo de formato de manifiesto, lo que sugiere un uso en flujos de trabajo de archivo e indexacion documental.

La model card es muy escueta y no detalla la arquitectura, el tamano de parametros ni la longitud de contexto. La unica informacion tecnica disponible es que se trata de una libreria de tipo custom, con pesos en el repositorio (tamano reportado de 0.0 GB, lo que puede indicar que los pesos no estan realmente alojados o que el repositorio esta vacio), licencia CC-BY-4.0 y soporte declarado unicamente para ingles. El pipeline no esta especificado.

Su relevancia actual es limitada y debe evaluarse con cautela: no hay descargas ni likes, no se han publicado benchmarks y la documentacion disponible no permite verificar capacidades reales. Se trata, por tanto, de una publicacion de nicho cuyo interes principal es la digitalizacion de patrimonio documental portuario, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (el repositorio contiene pesos, ajustes de decodificacion y esquema de transcripcion, pero no se especifica el formato) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (transformer, MoE, SSM u otra), el numero de parametros, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card solo indica que el paquete incluye pesos, ajustes de decodificacion, un esquema de transcripcion y un ejemplo de formato de manifiesto, lo que apunta a un sistema especializado en reconocimiento de texto manuscrito (HTR) con una etapa de decodificacion guiada por esquema, pero no permite confirmar detalles tecnicos.

Tampoco se documenta el origen de los datos de entrenamiento mas alla de la mencion a una coleccion municipal cuyo acceso ha sido autorizado bajo la politica de acceso del archivo municipal. No hay informacion sobre el numero de tokens, la resolucion de las imagenes de entrada ni el preprocesamiento aplicado.

## Capacidades

- Transcripcion de entradas manuscritas en cuadernos de bitacora de puertos municipales.
- Generacion de transcripciones estructuradas segun un esquema de transcripcion incluido en el paquete.
- Soporte de un formato de manifiesto para organizar lotes de documentos (se incluye un ejemplo).
- Uso previsto en indexacion de archivo y flujos de transcripcion con revision humana.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.
- Capacidad multilingue no disponible: solo se declara ingles.

## Casos de uso

- Digitalizacion de archivos portuarios: el modelo transcribiria entradas manuscritas de libros de registro para crear indices buscables, con verificacion humana de fechas y nombres de embarcaciones.
- Indexacion de patrimonio documental: integrado en un pipeline de digitalizacion, permitiria generar metadatos estructurados a partir de imagenes de cuadernos y facilitar la consulta por investigadores.
- Revision asistida por archiveros: el esquema de transcripcion incluido permitiria presentar al revisor campos concretos (fecha, nombre de buque, incidencias) para su validacion contra la imagen original.
- Procesamiento por lotes de colecciones: el formato de manifiesto del paquete permitiria organizar la transcripcion de multiples documentos en una sola ejecucion supervisada.
- Control de calidad de transcripciones previas: el modelo podria usarse como segunda pasada para contrastar transcripciones existentes y detectar discrepancias en fechas o nombres.
- Investigacion historica y maritima: las transcripciones estructuradas servirian para construir series temporales de trafico portuario, siempre con revision humana dada la ausencia de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el tamano del modelo ni el formato de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la libreria es custom y no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Nota: el tamano del repositorio reportado es de 0.0 GB, por lo que conviene verificar que los pesos esten efectivamente alojados antes de planificar el despliegue.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de transcripcion de manuscritos portuarios, ni se dispone de datos de parametros, contexto o rendimiento del modelo para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada sobre precision de transcripcion ni sobre tasas de error en nombres de buques o fechas.
- La model card advierte explicitamente de que fechas y nombres de embarcaciones deben verificarse contra la imagen de origen, lo que implica riesgo de error en esos campos.
- Riesgo de alucinacion no cuantificado: al no documentarse el entrenamiento, no puede descartarse la generacion de entradas inexistentes.
- Solo se declara soporte de ingles, lo que limita su uso con documentacion en otras lenguas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se detallan restricciones adicionales sobre los datos de archivo municipal de origen.
- Documentacion insuficiente para produccion: sin arquitectura, parametros ni contexto publicados, la evaluacion previa a un despliegue real es obligatoria.
- Repositorio sin descargas ni likes y con tamano reportado de 0.0 GB: posible publicacion incompleta o pesos no alojados.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/Harbor-Log-Transcriber-Release
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.

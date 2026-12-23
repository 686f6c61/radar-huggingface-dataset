# OpenLLM-France/Luciole-23B-Thinking-1.1-GGUF

## Resumen

Luciole-23B-Thinking-1.1-GGUF es la version cuantizada en formato GGUF del modelo Luciole-23B-Thinking-1.1, desarrollado por LINAGORA dentro del consorcio OpenLLM-France (proyecto OpenLLM-France financiado por Bpifrance en el marco de France 2030). El modelo base es un transformer de 23.216.467.968 parametros (aproximadamente 23,2 B) orientado a generacion de texto conversacional y razonamiento con modo "thinking".

La version GGUF esta pensada para ejecucion local y despliegue en entornos con recursos limitados mediante llama.cpp y sus derivados (Ollama, entre otros), lo que permite ejecutar un modelo de 23 B en hardware de consumo o en servidores sin GPU de gran capacidad. Su relevancia actual radica en que ofrece un modelo de razonamiento de tamano medio con soporte nativo de frances e ingles y licencia Apache 2.0, un combinacion poco frecuente en modelos de esta escala.

El repositorio ocupa 204,5 GB, lo que indica que incluye multiples niveles de cuantizacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles especificos no disponibles) |
| Parametros totales | 23.216.467.968 (aproximadamente 23,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Multiples variantes GGUF (el repo de 204,5 GB sugiere varios niveles; niveles concretos no disponibles) |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un modelo transformer de 23,2 B de parametros con capacidad de razonamiento ("Thinking"). El modelo base, Luciole-23B-Thinking-1.1, fue desarrollado por LINAGORA en el consorcio OpenLLM-France. No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version GGUF es una cuantizacion del modelo base realizada con llama.cpp. El nombre "Thinking-1.1" indica soporte de modo de razonamiento, presumiblemente mediante etiquetas think en la salida, aunque la model card no ofrece detalles tecnicos sobre como se implementa dicho modo ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Razonamiento en modo "thinking" (etiquetas think), segun indica el nombre del modelo.
- Capacidad de ejecucion local mediante llama.cpp y Ollama.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni matematicas avanzadas.

## Casos de uso

- Asistente conversacional en frances para atencion al cliente: el modelo puede gestionar conversaciones multi-turno en frances e ingles, y su formato GGUF permite desplegarlo en infraestructura propia sin depender de APIs externas.
- Ejecucion local en estaciones de trabajo: al estar cuantizado en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo, lo que resulta adecuado para desarrollo y pruebas sin conexion.
- Prototipado de aplicaciones de razonamiento: el modo "thinking" permite experimentar con cadenas de razonamiento en tareas de analisis de texto antes de escalar a modelos mayores.
- Procesamiento de documentos en frances en entornos con requisitos de soberania de datos: al ser un modelo del consorcio OpenLLM-France con licencia Apache 2.0, encaja en proyectos que exigen alojamiento local y licencia permisiva.
- Generacion de contenido bilingue frances-ingles: util para traduccion asistida o redaccion en entornos editoriales que trabajan con ambos idiomas.
- Integracion en pipelines de inferencia compatibles con endpoints: el tag `endpoints_compatible` facilita su despliegue en plataformas que exponen una API compatible con los endpoints estandar de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 23,2 B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 13-15 GB de VRAM, aunque este dato no aparece en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el formato GGUF y el uso de llama.cpp estan orientados a permitir ejecucion en hardware modesto, pero no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp y Ollama (mencionados en la model card); compatibilidad con endpoints de inferencia segun los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, cuantizaciones, rendimiento) que permitan una comparativa rigurosa con modelos alternativos de la misma categoria. Los datos disponibles se limitan a parametros (23,2 B), licencia (Apache 2.0), idiomas (fr, en) y formato (GGUF).

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Luciole-23B-Thinking-1.1-GGUF | 23,2 B | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta; como todo modelo generativo de texto, es un riesgo a evaluar en produccion.
- Limitaciones de contexto o idioma: solo se declaran frances e ingles; la longitud de contexto no esta disponible, lo que impide valorar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el copyright corresponde a LINAGORA SAS (2025-2026).
- Caveats para produccion: la model card es minima y no incluye detalles de arquitectura, entrenamiento ni evaluacion; antes de usar en produccion conviene consultar la model card del modelo base (Luciole-23B-Thinking-1.1) y validar el comportamiento en el dominio de aplicacion.
- El repositorio GGUF ocupa 204,5 GB, por lo que la descarga completa es costosa; conviene seleccionar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OpenLLM-France/Luciole-23B-Thinking-1.1-GGUF
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-23B-Thinking-1.1
- Instrucciones de prueba con Ollama: https://huggingface.co/OpenLLM-France/Luciole-23B-Thinking-1.1#test-with-ollama
- llama.cpp: https://github.com/ggerganov/llama.cpp

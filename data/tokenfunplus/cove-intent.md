# TokenFunPlus/cove-intent

## Resumen

Cove Intent es un clasificador de intenciones multi-etiqueta, offline y de muy pequeno tamano, desarrollado por TokenFunPlus. Su funcion es puntuar peticiones del usuario para identificar habilidades (skills), aplicaciones instaladas y memorias guardadas relevantes, en ingles y chino. No genera respuestas ni ejecuta acciones: el sistema anfitrion aporta su propio catalogo y solicita al usuario que revise las acciones sugeridas.

Tecnicamente no es un modelo de lenguaje neuronal, sino un conjunto de tres clasificadores de regresion logistica independientes sobre caracteristicas binarias normalizadas (palabras completas y bigramas Han solapados). El modelo se serializa en un formato JSON propio de solo datos, con 2.204 filas y 6.612 pesos en 156.387 bytes, pensado para inferencia en dispositivo con una implementacion en Go.

Su relevancia radica en el nicho: un enrutador de intenciones extremadamente ligero, sin dependencias de red ni de GPU, con licencia MIT, adecuado para asistentes locales que necesitan decidir que habilidad o aplicacion invocar antes de ejecutar cualquier accion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multi-etiqueta (3 clasificadores independientes sobre caracteristicas binarias) |
| Parametros totales | 6.612 pesos (2.204 filas x 3 salidas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de bolsa de caracteristicas, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos en JSON; no se documenta cuantizacion) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | JSON propio de solo datos (`model.json` + `manifest.json`) |

## Arquitectura y entrenamiento

El modelo emplea un esquema de bolsa de caracteristicas con palabras completas y bigramas Han solapados, mas un sesgo, alimentando tres clasificadores de regresion logistica independientes que puntuan, en orden, habilidades, aplicaciones y memorias. Cada fila del JSON contiene los pesos en ese orden y la clave vacia corresponde al sesgo. La revision 1 ocupa 156.387 bytes serializados.

El entrenamiento se realizo con 3.982 ejemplos sinteticos generados a partir de semillas y plantillas redactadas por el autor, con 24 pasadas sobre caracteristicas binarias normalizadas. No se incluyeron correcciones personales ni conversaciones de usuarios. Las aplicaciones nuevas deben aportar sus propias senales de capacidad. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion multi-etiqueta de intenciones: devuelve puntuaciones independientes para habilidades, aplicaciones y memorias.
- Enrutamiento de peticiones hacia un catalogo de skills y apps definido por el anfitrion.
- Recuperacion de memorias guardadas relevantes para la peticion.
- Soporte bilingue ingles y chino.
- Inferencia totalmente offline y en dispositivo, sin llamadas de red.
- Integracion mediante implementacion en Go (Go 1.26 o superior).
- No genera texto, no ejecuta acciones y no realiza tool calling por si mismo; las sugerencias deben revisarse por el usuario.

## Casos de uso

- Enrutador de intenciones en asistentes locales: el modelo puntua la peticion del usuario y sugiere que skill o aplicacion instalada podria resolverla, permitiendo al anfitrion presentar opciones antes de actuar.
- Deteccion de memorias relevantes: ante una consulta, el clasificador identifica memorias guardadas potencialmente utiles para incluirlas como contexto en el sistema anfitrion.
- Asistentes de escritorio o moviles sin conectividad: al ser un modelo de 156 KB en JSON y sin GPU, puede ejecutarse en dispositivos con recursos minimos para decidir la siguiente accion.
- Pre-filtrado de peticiones en pipelines de agentes: como primera capa que descarta peticiones sin accion asociada (charla ordinaria) antes de invocar modelos mayores.
- Aplicaciones de productividad con catalogo de acciones: el anfitrion define sus apps y el modelo asigna puntuaciones para sugerir la accion adecuada al usuario.
- Sistemas de accesibilidad o interfaces por voz en ingles y chino: clasificacion rapida de comandos hacia funciones concretas del dispositivo.
- Prototipado de enrutadores personalizados: al ser entrenable con semillas y plantillas propias, sirve para validar un catalogo de intenciones antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. La model card reporta una evaluacion interna: sobre 266 escenarios de regresion escritos a mano, el enrutador completo (inline) acerto el conjunto de objetivos esperado en todos los casos, incluidos 122 casos de charla ordinaria sin sugerencias. El propio autor advierte que esta prueba evalua un catalogo fijo con reglas de enrutamiento y no mide la precision bruta del modelo ni predice su rendimiento en el mundo real.

## Requisitos de hardware

- VRAM estimada: 0 (modelo de 156 KB en JSON; no requiere GPU).
- GPU recomendadas: ninguna; la inferencia es puramente CPU.
- Cabe en cualquier dispositivo con Go 1.26 o superior, incluidos sistemas embebidos.
- Opciones de despliegue: implementacion en Go del repositorio `tokenfunplus/cove-intent`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al tratarse de una regresion logistica sobre caracteristicas binarias, el coste por inferencia es minimo.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de intenciones multi-etiqueta, offline y en formato JSON ligero.

## Limitaciones y advertencias

- Las peticiones ambiguas y el vocabulario no visto pueden no detectarse.
- Entrenado solo con datos sinteticos (3.982 ejemplos de plantillas); no incluye conversaciones reales ni correcciones de usuarios.
- Solo soporta ingles y chino.
- Las aplicaciones nuevas requieren aportar sus propias senales de capacidad; el modelo no generaliza automaticamente a apps desconocidas.
- Nunca debe interpretarse una puntuacion como permiso para compartir datos o ejecutar acciones; el anfitrion debe solicitar revision del usuario.
- La evaluacion publicada no mide precision bruta ni rendimiento en produccion.
- Licencia MIT: permite uso comercial con atribucion y sin garantia.

## Enlaces

- Hugging Face: https://huggingface.co/TokenFunPlus/cove-intent
- Repositorio Go y codigo de entrenamiento: https://github.com/tokenfunplus/cove-intent

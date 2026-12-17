# TaterTotterson/Tater-Dual-v1

## Resumen

Tater Dual v1 es un enrutador de decisiones (decision router) para el asistente de voz Tater, desarrollado por TaterTotterson. No es un modelo generativo: se trata de un sistema de clasificación de intenciones formado por dos codificadores (encoders) locales que evalúan de forma independiente la petición del usuario y el catálogo de herramientas disponibles, y deciden si la petición puede resolverse por vía directa, enviarse a una herramienta concreta o debe derivarse al planificador completo de Hydra.

El modelo se construye sobre dos encoders de frases: sentence-transformers/all-MiniLM-L6-v2 y BAAI/bge-base-en-v1.5, ambos exportados a ONNX en cuantización y usados sin modificar. Sobre ellos se añaden cabezas clasificadoras personalizadas que cubren 55 categorías de intención en inglés y detectan contexto, acciones múltiples, condiciones, negación y detalles ausentes. El paquete ocupa unos 102 MB de descarga y 136 MB de pesos instalados, y funciona en CPU con aceleración opcional de ONNX Runtime.

Su relevancia radica en el enfoque de enrutamiento dual con umbral de confianza: cuando ambos encoders coinciden con suficiente confianza, el asistente evita invocar el planificador completo, reduciendo latencia y coste computacional en un asistente de voz local. No produce texto ni ejecuta herramientas por sí mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder (MiniLM-L6-v2 + BGE-base-en-v1.5) con cabezas clasificadoras personalizadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (ambos encoders) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible (licencias upstream: CC BY 4.0 para MASSIVE, licencias BGE Base y MiniLM en ficheros del repo) |
| Formato de pesos | ONNX (empaquetado en tater-dual-v1.zip) |

## Arquitectura y entrenamiento

Tater Dual v1 combina dos encoders de frases preentrenados de distinta familia y tamaño: sentence-transformers/all-MiniLM-L6-v2 (modelo ligero) y BAAI/bge-base-en-v1.5 (modelo base de mayor capacidad). Ambos se exportan a ONNX cuantizado y se mantienen sin cambios; sobre sus representaciones se entrenan cabezas clasificadoras específicas para la tarea de enrutamiento. Las cabezas cubren 55 categorías de intención en inglés y comprueban señales auxiliares como contexto, múltiples acciones, condiciones, negación y falta de detalles.

El entrenamiento de las cabezas utiliza ejemplos sintéticos, descripciones de herramientas y ejemplos seleccionados en inglés del dataset Amazon MASSIVE (FitzGerald et al., 2022), bajo licencia CC BY 4.0. Los datos se filtraron, deduplicaron y reetiquetaron, y no se emplearon conversaciones privadas de usuarios. Los dos encoders comparten la misma política de enrutamiento pero evalúan la petición de forma independiente; la decisión directa solo se toma cuando ambos coinciden y superan un umbral de confianza configurable (0,70 o 0,90 en las evaluaciones publicadas).

## Capacidades

- Clasificación de intenciones en inglés en 55 categorías.
- Enrutamiento de peticiones hacia respuesta directa, herramienta concreta o planificador completo (Hydra).
- Detección de señales auxiliares: contexto, acciones múltiples, condiciones, negación y detalles ausentes.
- Evaluación dual independiente con umbral de confianza para filtrar decisiones dudosas.
- Ejecución local en CPU con aceleración opcional mediante ONNX Runtime.
- Integración automática en builds compatibles de Tater (descarga y verificación del paquete).
- No genera texto, no ejecuta herramientas y no realiza reconocimiento de voz.

## Casos de uso

- Enrutamiento de peticiones en asistentes de voz locales: el modelo decide si una frase como "pon un temporizador de cinco minutos" puede resolverse directamente o requiere el planificador completo, reduciendo la latencia percibida en el asistente.
- Filtrado previo de peticiones ambiguas: detecta solicitudes incompletas (por ejemplo, "haz un anuncio" sin mensaje) y las deriva al planificador para pedir información adicional.
- Selección de herramienta en catálogos dinámicos: compara la petición con las descripciones de herramientas disponibles y elige la más adecuada cuando la confianza supera el umbral.
- Despliegue en dispositivos con recursos limitados: al ejecutarse en CPU con ONNX cuantizado y ocupar unos 136 MB de pesos, es apto para asistentes embebidos o de sobremesa sin GPU dedicada.
- Control de permisos y argumentos en pipelines de agentes: actúa como primera capa de decisión antes de que el asistente aplique sus comprobaciones habituales de permisos y argumentos.
- Evaluación de calidad de enrutamiento en sistemas de voz: los umbrales de confianza permiten ajustar el equilibrio entre decisiones directas y derivaciones al planificador según la tasa de error aceptable.

## Benchmarks y rendimiento

| Evaluacion | Conjunto | Resultado |
|---|---|---|
| Enrutamiento primario (antes de umbral) | 96 peticiones sinteticas en ingles, 3 catalogos de herramientas | 75 rutas y herramientas correctas |
| Umbral 0,70 | 96 peticiones sinteticas | 38 decisiones directas, todas correctas; 58 derivadas a planificacion |
| Umbral 0,90 | 96 peticiones sinteticas | 13 decisiones directas, todas correctas; 83 derivadas a planificacion |
| Alineacion de tema (umbral 0,70) | 1.146 ejemplos en ingles de MASSIVE | 592 de 601 decisiones directas coinciden con el tema mapeado |

Los tests evaluan exclusivamente el enrutamiento; no miden tareas completadas ni reconocimiento de voz.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para ejecutarse en CPU.
- Memoria: unos 136 MB de pesos instalados mas memoria adicional para inferencia (no cuantificada en la informacion disponible).
- GPU recomendadas: no aplica; puede usar aceleracion ONNX Runtime si esta disponible.
- Compatibilidad con GPU de consumo: irrelevante, ya que el despliegue previsto es en CPU.
- Opciones de despliegue: runtime propio de Tater Dual con ONNX Runtime; integracion automatica en builds compatibles de Tater.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Tater Dual v1 es un enrutador especializado con cabezas personalizadas sobre dos encoders de frases, por lo que no es directamente comparable con modelos generativos ni con clasificadores de intenciones genericos sin datos de evaluacion equivalentes.

## Limitaciones y advertencias

- Solo soporta ingles; peticiones multilingues pueden requerir el planificador completo.
- Las evaluaciones se basan en conjuntos sinteticos y en MASSIVE; no garantizan comportamiento libre de errores en produccion.
- No mide ni garantiza la finalizacion de tareas ni el reconocimiento de voz.
- Peticiones incompletas, inusuales o con descripciones de herramientas nuevas pueden necesitar planificacion completa.
- No genera texto ni ejecuta herramientas: depende del runtime de Tater y de sus comprobaciones de permisos y argumentos.
- La licencia del modelo no esta declarada en la informacion disponible; deben revisarse las licencias upstream (BGE Base, MiniLM y CC BY 4.0 de MASSIVE) en los ficheros del repositorio.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TaterTotterson/Tater-Dual-v1
- Repositorio de Tater: https://github.com/TaterTotterson/Tater
- Dataset Amazon MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Exportacion ONNX de BGE Base: https://huggingface.co/Xenova/bge-base-en-v1.5
- Exportacion ONNX de MiniLM: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

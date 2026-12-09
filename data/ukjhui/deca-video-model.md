# Ukjhui/Deca-Video-Model

## Resumen

Deca Video Model es un repositorio publicado por el usuario Ukjhui bajo la marca Deca AI que se presenta explicitamente como un andamiaje de investigacion (research scaffold) para un futuro modelo de generacion de video a partir de texto. No contiene pesos entrenados, no incluye implementacion de inferencia y, segun su propia model card, no es capaz de generar video. El repositorio agrupa unicamente metadatos del proyecto, una propuesta de arquitectura, un registro de estado y un plan de entrenamiento y evaluacion.

La direccion de investigacion declarada apunta a un modelo de difusion latente de video condicionado por texto, con un primer hito centrado en reunir un dataset de investigacion con licencia clara y establecer una linea base reproducible. Como posible base de partida se menciona Wan 2.2 TI2V 5B, un modelo de terceros (Wan-AI) que no forma parte de Deca.

Su relevancia actual es limitada desde el punto de vista practico: no hay resultados verificables, ni benchmarks, ni salidas de video. Resulta util unicamente como referencia de transparencia sobre el estado de un proyecto incipiente y como plantilla de estructura para proyectos de generacion de video que quieran documentar honestamente su progreso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion latente de video condicionada por texto (propuesta, no implementada) |
| Parametros totales | no disponible (sin pesos entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (solo archivos del andamiaje) |
| Formato de pesos | no disponible (no existen pesos) |

## Arquitectura y entrenamiento

La model card describe una direccion de investigacion hacia un modelo de difusion latente de video condicionado por texto, pero no concreta detalles de arquitectura como numero de bloques, tipo de encoder de texto, diseno del VAE de video o mecanismo de atencion temporal. El archivo `config.json` se indica explicitamente que no es una configuracion de Transformers, sino una configuracion de proyecto experimental, y `generation_config.json` contiene valores propuestos de inferencia que no son ejecutables.

No se ha realizado ningun entrenamiento: el dataset no esta reunido, no se ha ejecutado ninguna corrida de entrenamiento en GPU y no existen artefactos verificables. Tampoco se documentan tecnicas de alineacion como RLHF o DPO. El plan de evaluacion propuesto cubre consistencia temporal, alineacion con el prompt, resolucion y velocidad de generacion, pero no hay resultados publicados de ninguna de estas metricas.

## Capacidades

- Generacion de video a partir de texto: no implementada ni verificada; el repositorio no produce salida de video.
- Inferencia: no disponible; no existe implementacion ejecutable.
- Tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Cliente Node.js: se incluye una plantilla (`examples/node-client.mjs`) pensada para llamar a un servicio de inferencia desplegado por separado, que debe devolver error mientras no exista un endpoint y un checkpoint compatibles.

## Casos de uso

- Referencia de transparencia en proyectos de investigacion: el repositorio puede usarse como ejemplo de como documentar el estado real de un proyecto (sin pesos, sin entrenamiento) para evitar expectativas erroneas en la comunidad.
- Plantilla de estructura de repositorio: los archivos `docs/ROADMAP.md`, `docs/BASE_MODEL_CANDIDATE.md` y `training/README.md` sirven como esqueleto para organizar un proyecto de generacion de video desde cero.
- Planificacion de datasets con licencia: la seccion de requisitos de entrenamiento puede orientar sobre procedencia de datos y verificacion de licencias antes de entrenar.
- Evaluacion de modelos base candidatos: el documento de revision de base model (Wan 2.2 TI2V 5B) puede usarse como punto de partida para comparar opciones de fine-tuning.
- Integracion en el ecosistema Deca AI: el cliente Node.js plantilla ilustra como un adaptador del lado del servidor deberia gestionar tokens y errores cuando aun no hay backend real.
- Formacion y documentacion interna: util para equipos que quieran estudiar el flujo completo desde andamiaje hasta checkpoint verificable, con criterios de aceptacion explicitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no existen pesos que cargar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplicable en el estado actual.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables; el repositorio no contiene un modelo ejecutable.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deca Video Model | no disponible | no disponible | andamiaje, sin pesos | MIT (solo andamiaje) | repositorio publico sin modelo |
| Wan 2.2 TI2V 5B | 5B (aproximado, segun nombre) | no disponible en esta ficha | modelo publicado por Wan-AI | no disponible en esta ficha | Hugging Face |
| Otros modelos text-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa es limitada porque el unico modelo alternativo mencionado en la informacion proporcionada es Wan 2.2 TI2V 5B, citado como posible base de partida y no como modelo Deca. No se dispone de datos de rendimiento de ninguno de los dos en esta ficha.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados ni implementacion de inferencia; cargarlo como modelo de generacion de video producira errores.
- No existe salida de video verificada de ningun tipo.
- No hay dataset de entrenamiento reunido ni corrida de entrenamiento en GPU realizada.
- La licencia MIT cubre unicamente los archivos del andamiaje y no concede derechos sobre futuros modelos base ni sobre datasets de entrenamiento, cuyas licencias deben verificarse por separado.
- El cliente Node.js incluido debe devolver error hasta que exista un endpoint de inferencia real y un checkpoint compatible; no debe exponerse ningun token de acceso en codigo de navegador.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones de idioma porque no hay modelo entrenado que evaluar.
- Cualquier checkpoint futuro debera identificar su modelo base y sus datos de entrenamiento; no debe describirse como entrenado sin artefactos verificables.
- No apto para produccion en su estado actual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ukjhui/Deca-Video-Model
- Modelo base candidato (Wan 2.2 TI2V 5B): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Documento de revision de base model candidato: docs/BASE_MODEL_CANDIDATE.md (dentro del repositorio)
- Hoja de ruta del proyecto: docs/ROADMAP.md (dentro del repositorio)
- Requisitos de entrenamiento y evaluacion: training/README.md (dentro del repositorio)
- Cliente Node.js de ejemplo: examples/node-client.mjs (dentro del repositorio)

# stealth-model/pixel-canary

## Resumen

Pixel Canary es el nombre en clave utilizado por Stealth Models para referirse a Callstack Apex, un modelo de codigo orientado a React Native desarrollado por la empresa polaca Callstack sobre una base Qwen. El modelo se proyecto como un misterio en la comunidad durante finales de septiembre de 2026 y fue revelado oficialmente el 1 de octubre de 2026, dos dias despues de que el estudio de razonamiento de Stealth Models identificase a Qwen3.8-Flash como el modelo mas proximo a su comportamiento.

No existe un repositorio de pesos descargables: el modelo se ofrece unicamente como API alojada por Callstack, con una ventana de contexto de 262.144 tokens y una velocidad medida de aproximadamente 255 tok/s en las pruebas de Stealth Models. Por su enfoque en React Native y su contexto extenso, resulta relevante para equipos que necesitan asistencia de codigo en aplicaciones moviles con bases de codigo grandes, aunque la ausencia de pesos limita su uso en entornos locales o air-gapped.

La informacion publica sobre arquitectura, numero de parametros y datos de entrenamiento procede de estudios externos (analisis de tokenizador y comparativas de razonamiento con la familia Qwen) y de la documentacion divulgada por Stealth Models tras la revelacion de Callstack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con base Qwen (post-entrenamiento especifico para React Native); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (solo API alojada, sin pesos publicados) |
| Idiomas soportados | no disponibles |
| Licencia | CC BY 4.0 (senalada en la model card del repositorio) |
| Formato de pesos | no disponible (no se distribuyen pesos; acceso exclusivo via API) |

## Arquitectura y entrenamiento

Pixel Canary corresponde a Callstack Apex, un modelo construido sobre una base de la familia Qwen a la que Callstack aplico un post-entrenamiento especifico para desarrollo en React Native. El analisis de tokenizador realizado el 26 de septiembre de 2026 por AI時短ラボ vinculo su vocabulario con Qwen, y el estudio de razonamiento de Stealth Models situo a Qwen3.8-Flash como el modelo cuyo patron de razonamiento guardaba mayor similitud, dos dias antes de la revelacion oficial.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, tecnicas de alineacion como RLHF o DPO ni innovaciones de atencion. Tampoco se detalla si el modelo emplea decodificacion especulativa, ya que el acceso se limita a una API alojada.

## Capacidades

- Generacion de texto y codigo, con especializacion en React Native.
- Razonamiento de multiples pasos, segun las pruebas de StealthMark en las que obtiene un score general de 46.6 y un subscore de razonamiento visual elevado (56.4).
- Contexto largo de hasta 262.144 tokens, util para repositorios y bases de codigo extensas.
- Capacidad de interaccion con personajes (subindice de interaccion de 74.8 en Raccoon y 74.1 en Selfie), que sugiere comportamiento multirrol a pesar de su enfoque en codigo.
- Entrada de texto exclusivamente; entrada multimodal no disponible.
- Soporte de tool calling / function calling: desconocido (figura como "unknown" en los datos de Stealth Models).
- Idiomas: no disponibles.

## Casos de uso

- Asistencia en desarrollo de aplicaciones React Native: el modelo puede analizar componentes, sugerir refactorizaciones y generar codigo especifico para navegacion, gestion de estado o renderizado nativo trabajando sobre una ventana de 262.144 tokens, suficiente para cargar modulos completos o el proyecto entero.
- Revision de codigo en pull requests: con tool calling si estuviera habilitado (no confirmado) o mediante integracion en pipelines, el modelo puede auditar cambios en archivos TypeScript/JSX, detectar patrones problematicos y proponer parches.
- Migracion de versiones de React Native: Callstack es conocida por su trabajo en el ecosistema React Native, de modo que el modelo puede guiar actualizaciones de version, resolver cambios de API deprecadas y explicar los ajustes necesarios.
- Generacion de tests para componentes: apoyandose en su contexto largo, puede leer el componente, sus dependencias y su documentacion para proponer pruebas unitarias y de integracion con Jest o Testing Library.
- Documentacion tecnica y chatbots de soporte: la fuerza observada en interaccion con personajes (74.8 en Raccoon) sugiere utilidad en interfaces conversacionales y en la generacion de documentacion adaptada a distintos perfiles.
- Analisis de bases de codigo mixtas: con casi 262k tokens de contexto puede resumir modulos, explicar la relacion entre archivos y responder preguntas de arquitectura de proyecto.
- Prototipado de funcionalidades en aplicaciones moviles: la velocidad reportada de aproximadamente 255 tok/s permite iteraciones de codigo rapidas dentro de una API alojada.

## Benchmarks y rendimiento

Los datos disponibles provienen exclusivamente de StealthMark 1.10.3 aplicado por Stealth Models a Pixel Canary (Callstack Apex). No hay resultados publicados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Benchmark (StealthMark 1.10.3) | Resultado |
|---|---|
| Score global | 46.6 |
| Inteligencia general | 39.6 |
| Inteligencia visual | 56.4 |
| Raccoon | 74.8 |
| Selfie | 74.1 |
| Beach | 61.4 |
| Last Hour | 46.0 |
| Mona Lisa | 45.9 |
| Ground Truth | 44.1 |
| Newton's Mirror | 32.7 |
| Latch (ejecucion parcial, 1 de 5 niveles) | 100.0 |
| Stitchlight | no completado |
| Foresight | no probado |

No se dispone de comparativa numerica publicada con modelos similares en esta misma fuente.

## Requisitos de hardware

- Inferencia local: no disponible. El modelo no publica pesos, por lo que no puede desplegarse en GPU propias.
- Despliegue: exclusivamente como API alojada por Callstack.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponibles (no aplica en esta configuracion).
- Opciones de despliegue como vLLM, llama.cpp, Ollama o TGI: no disponibles.
- Latencia y throughput: Stealth Models reporta aproximadamente 255 tok/s en sus pruebas a traves de la API; no se publica latencia p95 ni throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Acceso |
|---|---|---|---|---|---|
| Pixel Canary (Callstack Apex) | no disponible | 262.144 tokens | StealthMark global 46.6; razonamiento visual 56.4 | CC BY 4.0 en la ficha | API alojada |
| Qwen3.8-Flash | no disponible | no disponible | No comparable en StealthMark segun la informacion | no disponible | no disponible |
| Qwen3.8-27b | ~27B (segun nombre) | no disponible | no disponible | no disponible | no disponible |
| Qwen 3.8 Max (0902) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.6-27b | ~27B (segun nombre) | no disponible | no disponible | no disponible | no disponible |

La comparacion cualitativa publicada por Stealth Models situa a Qwen3.8-Flash como el modelo mas proximo en comportamiento de razonamiento a Pixel Canary, y ambos comparten una base de la familia Qwen segun los estudios de tokenizador y razonamiento.

## Limitaciones y advertencias

- Ausencia total de pesos publicados: no es posible ejecutar el modelo en local, auditarlo ni integrarlo en entornos con requisitos de privacidad estrictos.
- Propiedad y mantenimiento dependen de una API de terceros (Callstack); cualquier caida o retirada del servicio corta el acceso al modelo.
- Soporte de tool calling y function calling sin confirmar, lo que limita la planificacion de arquitecturas basadas en agentes.
- Idiomas soportados no verificados; no hay garantia de calidad multilingue fuera del ingles o de los idiomas implicados en el post-entrenamiento.
- La licencia CC BY 4.0 aplicada en la ficha del repositorio de Hugging Face no aclara los terminos de uso comercial de la API; deben consultarse con Callstack.
- El enfoque declarado es React Native; su rendimiento fuera de ese dominio es una extrapolacion basada en resultados de StealthMark y no en benchmarks publicos amplios.
- No hay datos de sesgos, alucinacion ni evaluaciones de seguridad publicados.
- La documentacion del modelo proviene en gran parte de un tercero (Stealth Models), con lo que existe un sesgo de fuente y no hay verificacion independiente de sus cifras.
- Cualquier referencia a un lanzamiento "arial" o de disponibilidad en China (region: us en la ficha) debe confirmarse con el proveedor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stealth-model/pixel-canary
- Guia de Pixel Canary en Stealth Models: https://stealthmodels.com/pixel-canary
- Estudio de razonamiento: https://stealthmodels.com/pixel-canary#reasoning-comparison
- Benchmarks completos: https://stealthmodels.com/benchmarks/models/pixel-canary
- Comparativa con familia Qwen 3.8: https://stealthmodels.com/benchmarks?models=qwen3.8-max-0902,qwen3.8-27b,pixel-canary,qwen3.8-flash,qwen3.6-27b
- Pixel Canary en StealthMark: https://stealthmark.ai/models/pixel-canary
- Leaderboard de StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Callstack (desarrollador): https://callstack.com/
- Sitio de Stealth Models: https://stealthmodels.com/

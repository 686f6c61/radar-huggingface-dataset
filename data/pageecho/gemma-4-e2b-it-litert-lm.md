# PageEcho/gemma-4-E2B-it-litert-lm

## Resumen

Gemma 4 E2B it es un modelo de lenguaje de Google diseñado para inferencia en dispositivo (on-device), y esta ficha describe concretamente el build LiteRT-LM publicado por la comunidad LiteRT. El repositorio analizado, `PageEcho/gemma-4-E2B-it-litert-lm`, es un espejo (mirror) byte a byte del fichero original `gemma-4-E2B-it.litertlm` alojado en `litert-community/gemma-4-E2B-it-litert-lm` en la revisión `361a4010ad6d88fc5c86e148e333c0342b99763d`. No se ha reconvertido ni recuantizado nada: el SHA-256 del fichero coincide con el del original.

El modelo base es `google/gemma-4-E2B-it`, la variante instruida (it) de la familia Gemma 4 con etiqueta E2B, orientada a ejecución local en hardware móvil. El espejo lo publica PageEcho, una aplicación de lectura offline para iOS e iPadOS, para garantizar que el fichero exacto con el que se verificó su asistente en dispositivo siga disponible de forma estable.

La relevancia de este artefacto es doble: por un lado, documenta un caso real de integración de un LLM en una app móvil con medidas de rendimiento concretas (tiempos de carga, memoria pico, comportamiento térmico en un iPhone 15 Pro); por otro, sirve como referencia reproducible para desarrolladores que quieran desplegar Gemma 4 en iOS mediante LiteRT-LM. El fichero ocupa 2,59 GB y el repositorio completo 2,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; detalles de arquitectura no incluidos en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el fichero `.litertlm` se distribuye tal cual, sin recuantizar) |
| Idiomas soportados | no disponible (la model card no enumera idiomas; las mediciones incluyen traduccion de ingles a coreano) |
| Licencia | Apache 2.0 (con terminos adicionales de Google para Gemma 4) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamano del fichero | 2,59 GB (repositorio: 2,6 GB) |
| Modelo base | google/gemma-4-E2B-it |
| Libreria | litert-lm |
| Pipeline | text-generation |
| SHA-256 | coincide con el del fichero upstream en la revision indicada |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/gemma-4-E2B-it`: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de parametros, capas o cabezas de atencion. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO u otras).

Lo que si se documenta es el proceso de empaquetado: el fichero `.litertlm` es un artefacto LiteRT-LM generado por la comunidad LiteRT a partir del modelo de Google, y este repositorio es un espejo sin modificaciones. El sufijo `E2B` en el nombre sugiere una variante de tamano "E2B" dentro de la familia Gemma 4, pero la model card no aclara su significado exacto ni las cifras de parametros asociadas. Cualquier dato de arquitectura o entrenamiento debe consultarse en el repositorio original de Google o en la documentacion oficial de Gemma 4.

## Capacidades

- Generacion de texto conversacional: el modelo es la variante instruida (it) del base, pensada para responder a instrucciones en formato de chat.
- Traduccion: las mediciones del autor incluyen traduccion de un capitulo en ingles a coreano, lo que evidencia capacidad multilingue practica, aunque no se enumeran los idiomas soportados.
- Procesamiento por lotes en JSON: la integracion de PageEcho envia parrafos en lotes JSON de 12, lo que indica que el modelo puede seguir instrucciones de formato estructurado, aunque con tasa de fallo documentada (3 de 22 parrafos malformados en la prueba).
- Inferencia en dispositivo: el build LiteRT-LM esta optimizado para ejecucion local en GPU movil (probado en A17 Pro).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- No se documenta un modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Asistente de lectura offline en iOS: PageEcho lo usa como asistente opcional que responde preguntas sobre la biblioteca propia del lector, sin enviar datos a la nube. El modelo cabe en memoria movil (unos 1.500 MB pico) y se carga en 7,5 s en un iPhone 15 Pro.
- Traduccion de capitulos largos en local: la prueba documentada traduce un capitulo de 7.295 caracteres en 22 parrafos por lotes JSON, lo que sirve como referencia para pipelines de traduccion por bloques con validacion de JSON.
- Resumen y Q&A sobre documentos personales: al ejecutarse en dispositivo, es adecuado para resumir o consultar textos privados sin salir del telefono, con la advertencia de gestionar el estado termico.
- Prototipado de apps moviles con LLM: sirve como referencia reproducible (hash verificado) para desarrolladores que integren LiteRT-LM en iOS o iPadOS y necesiten un artefacto estable contra el que validar.
- Procesamiento por lotes estructurado: util para tareas de extraccion o transformacion de texto en formato JSON, con la precaucion de validar la salida por la tasa de malformacion observada.
- Evaluacion de rendimiento termico en movil: el modelo y las mediciones publicadas permiten a otros equipos calibrar expectativas de latencia y gestion termica en hardware Apple de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas mediciones son las del autor en un iPhone 15 Pro (A17 Pro, 8 GB) con LiteRT-LM sobre GPU, en ejecuciones unicas y no como benchmark formal:

| Medicion | Resultado |
|---|---|
| Tiempo de carga | 7,5 s |
| Memoria pico de la app | aproximadamente 1.500 MB |
| Traduccion EN→KO de 7.295 caracteres (22 parrafos, lotes JSON de 12) | 313 s; 3 de 22 parrafos con JSON malformado |
| Estado termico durante esa ejecucion | nominal → serious |
| Una respuesta larga de chat | suficiente para llevar el telefono a estado termico `serious` |

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1.500 MB de memoria pico de app en un iPhone 15 Pro con el fichero de 2,59 GB; el modelo se carga en GPU movil.
- Hardware probado: iPhone 15 Pro (A17 Pro, 8 GB) con LiteRT-LM sobre GPU.
- GPU de escritorio: no se documentan requisitos ni pruebas en A100, H100 o RTX 4090; el artefacto esta orientado a dispositivo movil.
- Cabe en consumer GPU: no disponible (no se documenta soporte para GPUs de escritorio con este formato).
- Opciones de despliegue: LiteRT-LM (libreria declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este fichero `.litertlm`.
- Latencia y throughput: 313 s para traducir 7.295 caracteres en 22 parrafos (unos 23 caracteres/s de media en ese flujo por lotes) y carga de 7,5 s; no hay cifras de tokens/s publicadas.
- Gestion termica: el autor rechaza nueva inferencia local en estado termico `serious`; el modelo calienta rapidamente el dispositivo en generacion sostenida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B it (LiteRT-LM, este espejo) | no disponible | no disponible | `.litertlm` | Apache 2.0 + terminos Gemma 4 | Hugging Face (espejo y original) |
| google/gemma-4-E2B-it (original) | no disponible | no disponible | no disponible | Apache 2.0 + terminos Gemma 4 | Hugging Face |
| litert-community/gemma-4-E2B-it-litert-lm (upstream) | no disponible | no disponible | `.litertlm` | Apache 2.0 + terminos Gemma 4 | Hugging Face |

No se dispone de datos de otros modelos comparables (parametros, contexto o rendimiento) en la informacion proporcionada; la comparativa se limita a las tres variantes del mismo modelo.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: no aporta mejoras ni cambios respecto al original; cualquier actualizacion debe buscarse en el repositorio upstream.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado, pero el autor documenta bucles de repeticion ocasionales (unidades de 1–12 caracteres repetidas al menos 6 veces sobre 24 caracteres), lo que exige guardas en produccion.
- Salida estructurada fragil: en la prueba de traduccion, 3 de 22 parrafos devolvieron JSON malformado; conviene validar y reintentar.
- Limitaciones termicas: la generacion sostenida lleva un iPhone 15 Pro a estado `serious`; es necesario limitar la inferencia o pausarla.
- Gestion de cancelacion: liberar la conversacion antes de drenar la generacion nativa provoca el error "Failed to create conversation" en la siguiente peticion.
- Memoria compartida: en dispositivos con otros modelos (por ejemplo, voz), hay que liberar uno antes de cargar el otro.
- Idioma y contexto: no se enumeran idiomas soportados ni longitud de contexto; no asumir cobertura mas alla de lo probado.
- Licencia: Apache 2.0, pero con terminos adicionales de Google para Gemma 4 que deben revisarse antes de uso comercial.
- El espejo no esta afiliado ni respaldado por Google.

## Enlaces

- Repositorio espejo: https://huggingface.co/PageEcho/gemma-4-E2B-it-litert-lm
- Build original LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Terminos de licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- App PageEcho en App Store: https://apps.apple.com/app/id6755965837
- Web de PageEcho: https://page-echo.com

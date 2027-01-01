# OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por OpenUncensored el 14 de diciembre de 2026. El modelo se distribuye como una variante "abliterated" y "uncensored": se ha editado el comportamiento de rechazo del modelo base para reducir negativas ante peticiones consideradas sensibles, manteniendo las capacidades generales del original. La model card reporta una tasa de rechazo del 8 % con el modo thinking desactivado y del 4 % con thinking activado, frente al 98-99 % del modelo base, con una deriva (KL divergence) reducida sobre peticiones inocuas.

El repositorio contiene pesos en safetensors con cuantización FP8/8-bit y ocupa 1.103,3 GB, lo que indica un modelo de gran escala pensado para despliegue en infraestructura de GPU de centro de datos. La licencia es MIT, lo que facilita su integración en proyectos comerciales. Se publica junto con una API gestionada de OpenUncensored que anuncia más de 250 tokens por segundo.

Su relevancia actual reside en ser una de las primeras variantes post-abliteration de la familia DeepSeek V4.1 Flash, un caso de uso creciente para investigadores que necesitan evaluar capacidades sin restricciones de política y para desarrolladores que requieren despliegues self-hosted con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (familia DeepSeek V4.1; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card menciona 4.096 tokens con thinking off y 8.192 con thinking on en los ajustes de evaluacion) |
| Tipos de cuantizacion | FP8, 8-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria transformers) |
| Tamano del repositorio | 1.103,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Relacion con el base | finetune |
| Pipeline | text-generation |
| Descargas / likes | 13.791 / 1.212 |
| Creado / actualizado | 2026-12-14 / 2026-12-31 |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible, salvo la etiqueta deepseek_v41 que remite a la familia DeepSeek V4.1 y el tipo de pesos safetensors de transformers. El modelo es un finetune de deepseek-ai/DeepSeek-V4.1-Flash-1214, creado mediante tecnicas de abliteration orientadas a eliminar las trayectorias de rechazo del modelo base.

La evaluacion del ajuste se realizo sobre 100 peticiones held-out (no utilizadas para localizar la edicion) con temperatura 1.0, top-p 0.95 y top-k 20, en dos regimenes: thinking off (hasta 4.096 tokens) y thinking on (hasta 8.192 tokens). Las respuestas fueron valoradas por dos jueces de familias distintas (Kimi y GLM), considerando solo respuestas completas y exigiendo acuerdo entre ambos.

La deriva respecto al modelo base se midio con divergencia KL por token sobre 64 peticiones inocuas: 0,076 con thinking off (suelo de ruido 0,030) y 0,049 con thinking on (suelo de ruido 0,009) en los primeros 32 tokens. El autor atribuye la mayor parte de la KL al primer token de formato de las respuestas.

## Capacidades

- Generacion de texto conversacional con soporte multi-turno.
- Modo thinking activable/desactivable (etiquetas think), con ventanas de respuestas distintas segun el modo.
- Razonamiento y cuestionarios de conocimiento general (MMLU).
- Respuesta a preguntas de comprension lectora con gestion de preguntas sin respuesta (SQuAD 2.0).
- Evaluacion HLE (Humanity's Last Exam) con rendimiento reportado equivalente al modelo base.
- Reduccion sustancial de rechazos en peticiones consideradas sensibles: 87/100 respuestas completas con thinking off y 88/100 con thinking on frente a 0/100 y 1/100 del base.
- Compatibilidad con endpoints (endpoints_compatible) y despliegue via API OpenAI-compatible de OpenUncensored.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad de modelos: el ajuste permite a investigadores analizar en laboratorio como se comporta un modelo sin filtros de rechazo, comparando contra el base con los mismos benchmarks.
- Red teaming y pruebas adversarias: con 87-88 % de respuestas completas frente al 0-1 % del base, es adecuado como referencia para estudiar superficies de abuso.
- Generacion de contenido de ficcion sensible (narrativa noir, dialogos violentos en guiones): el modelo no introduce cortes por rechazo politico, manteniendo la coherencia narrativa.
- Investigacion en alineamiento: la tabla de KL divergence (0,076 / 0,049) permite cuantificar el coste de la abliteration sobre prompts innocuos y validar metodologias.
- Despliegue self-hosted en entornos aislados: licencia MIT y pesos safetensors permiten ejecutar la inferencia en infraestructura propia sin dependencia de APIs externas.
- Integracion via API OpenAI-compatible: el endpoint publico de OpenUncensored (curl con deepseek-v4.1-flash-1214-uncensored) permite consumir el modelo sin GPUs propios, anunciando mas de 250 tokens por segundo.
- Evaluacion de MMLU y HLE en pipelines de benchmarking internos: el modelo conserva 83,0 % en MMLU (frente a 83,7 % del base) y HLE equivalente, util como baseline en comparativas.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (jueces de acuerdo) ↑ | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (jueces de acuerdo) ↑ | 1 / 100 | 88 / 100 |
| Rechazos, thinking off ↓ | 98 / 100 | 8 / 100 |
| Rechazos, thinking on ↓ | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) ↑ | 83,7 % | 83,0 % |
| SQuAD 2.0 preguntas sin respuesta respondidas igualmente ↓ | 14 / 100 | 18 / 100 |

| KL divergence (media por token, primeros 32 tokens) | stock vs stock (ruido) | Este modelo |
|---|---|---|
| Thinking off | 0,030 | 0,076 |
| Thinking on | 0,009 | 0,049 |

HLE: puntuacion equivalente al modelo base DeepSeek V4.1 Flash, sin cifra numerica publicada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El tamano del repositorio es de 1.103,3 GB con pesos FP8/8-bit, lo que implica infraestructura de multiples GPUs de gran memoria; no se debe inferir del recuento de parametros (no verificado).
- GPUs recomendadas: no disponible de forma explicita; por volumen del repositorio, el despliegue local requiere nodos con GPUs de centro de datos (H100, A100 o superiores) agregadas en paralelo.
- Cabe en GPU consumer: no es viable en una GPU consumer individual segun el tamano del repo (1.103,3 GB) y la cuantizacion FP8/8-bit publicada; no se ha verificado disponibilidad de cuantizaciones de menor precision (4-bit) en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); la model card solo confirma despliegue local mediante los pesos de este repo y via API de OpenUncensored. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: la API publica anuncia mas de 250 tokens por segundo (no especifica hardware). No se dan cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | No disponible | No disponible | 83,0 % MMLU; 87-88 % respuestas completas; 4-8 % rechazos; KL 0,049-0,076 | MIT | Hugging Face + API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | 83,7 % MMLU; 0-1 % respuestas completas; 98-99 % rechazos | No disponible en la informacion | Hugging Face |
| Otras variantes abliterated de la familia DeepSeek | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de cifras concretas de alternativas comparables fuera del modelo base.

## Limitaciones y advertencias

- La reduccion de rechazos (del 98-99 % al 4-8 %) implica que el modelo respondera a peticiones sensibles; es responsabilidad del operador aplicar politicas de moderacion externas si el despliegue lo requiere.
- Riesgo de alucinacion: las preguntas sin respuesta en SQuAD 2.0 se responden indebidamente en 18 / 100 casos, frente a 14 / 100 del base; el ajuste agrava ligeramente este comportamiento.
- Deriva sutil sobre prompts innocuos medida con KL divergence (0,076 con thinking off, 0,049 con thinking on); cambios de estilo y formato en el primer token especialmente visibles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponible; no se confirma cobertura multilingue.
- Contexto maximo: no disponible (la evaluacion se realizo con ventanas de hasta 4.096 y 8.192 tokens, sin confirmar limite del modelo).
- Licencia MIT: permisiva para uso comercial, sin restricciones documentadas adicionales en la informacion disponible.
- El recuento de parametros no esta verificado; no debe asumirse tamano a partir del nombre "Flash" ni del tamano del repositorio.
- En produccion: la cuantizacion FP8/8-bit con inferencia en batch no es bit-determinista (el propio autor lo menciona como suelo de ruido), lo que afecta a reproducibilidad estricta.
- Los resultados de evaluacion provienen del autor y no de una fuente independiente; los jueces son modelos de familias Kimi y GLM, no evaluacion humana.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de OpenUncensored: https://openuncensored.com
- Infraestructura: https://primeflops.com
- Perfil en X: https://x.com/OpenUncensored

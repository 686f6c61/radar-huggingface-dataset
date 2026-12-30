# PrivateSchool/web-fact-verifier-qwen3-4b

## Resumen

`PrivateSchool/web-fact-verifier-qwen3-4b` es un ajuste fino mediante QLoRA de `Qwen/Qwen3-4B-Instruct-2507`, desarrollado por PrivateSchool.org, especializado en verificación de hechos extraídos de la web. Recibe una tupla estructurada `(Entity, Field, Claim, Verbatim Webpage Quote)` y emite JSON estricto con un veredicto de tres vías: `supported`, `revise` (con el valor corregido exacto respaldado por la cita) o `unsupported`. El problema que resuelve es detectar alucinaciones sutiles de extracción y scraping antes de que entren en directorios estructurados o bases de conocimiento.

El modelo tiene 4.000 millones de parámetros (heredados de la base Qwen3-4B) y se distribuye en aproximadamente 2,5 GB en cuantización `Q4_K_M` GGUF, más un adaptador LoRA PEFT en `lora_adapter/`. Está pensado para ejecutarse en local en hardware modesto: el autor reporta 2,95 ejemplos por segundo en una RTX 2080 Super Max-Q de 8 GB. Es relevante ahora porque ofrece una alternativa compacta, de licencia Apache 2.0 y desplegable en GPU de consumo, a los clasificadores binarios de alucinación, que no corrigen el valor erróneo ni distinguen entre afirmación respaldada, obsoleta y sin respaldo.

El entrenamiento emplea 2.952 filas equilibradas 1:1:1 sobre 2.512 escuelas, con trampas de aprendizaje activo añadidas en una segunda fase. La evaluación se hizo sobre un conjunto ciego congelado de 366 ejemplos de 315 escuelas no vistas, con prompts ChatML idénticos, temperatura 0,0 y sin decodificación restringida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste fino LoRA/QLoRA sobre Qwen/Qwen3-4B-Instruct-2507 (relación `finetune`) |
| Parametros totales | Base Qwen3-4B (4.000 millones); el recuento del repositorio figura como no verificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (`Q4_K_M` citado en la model card), safetensors con adaptador LoRA PEFT |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (`lora_adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4.000 millones de parámetros, y se ajusta mediante QLoRA, lo que produce un adaptador PEFT independiente y pesos fusionados en safetensors y GGUF. El objetivo de entrenamiento es una tarea de generación estructurada: dado un campo de entidad, una afirmación extraída y una cita textual de una página web, el modelo debe emitir JSON estricto con veredicto de tres clases (`supported`, `revise`, `unsupported`) y, cuando procede, un valor `corrected` exacto.

El conjunto de entrenamiento consta de 2.952 filas equilibradas 1:1:1 sobre 2.512 escuelas, con trampas duras incorporadas por aprendizaje activo en la fase 2; el conjunto de validación tiene 210 filas y el test ciego congelado 366 ejemplos de 315 escuelas estrictamente no vistas, sin solapamiento con entrenamiento ni validación. La evaluación se realizó con prompts ChatML idénticos, temperatura 0,0 y sin decodificación restringida. El autor reporta una auditoría de fugas TF-IDF ciega a la cita: `field_only` 37,7 % frente al 33,3 % esperado por azar, y `field+claim` sin cita 47,8 %. No se indica el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Clasificación estructurada de hechos web con salida JSON estricta de tres vías (`supported`, `revise`, `unsupported`).
- Emisión de un valor corregido exacto (`corrected`) cuando el veredicto es `revise`, respaldado por la cita textual.
- Detección de alucinaciones de scraping y extracción: trampas como "fencing" referido a vallas de campo deportivo frente a equipo de esgrima, negaciones ("do not currently participate"), lenguas habladas por alumnos frente a lenguas impartidas, textos incluidos en la matrícula frente a la matrícula base, o fechas de fundación confundidas con antigüedad del personal.
- Salida JSON válida sin decodificación restringida en el 99,5 % de los casos (364/366) según el autor.
- Uso en modo conversacional y compatible con endpoints de Hugging Face.
- Multilingüe: únicamente inglés declarado.
- Soporte de tool calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de directorios estructurados: antes de insertar un campo (por ejemplo `accredited_by`, `founded` o `size`) en una base de datos de organizaciones, se pasa la cita web textual junto con la afirmación al verificador y solo se aceptan las entradas con veredicto `supported`, o se aplica el valor `corrected` en caso de `revise`.
- Control de calidad en pipelines de scraping y extracción con LLM: el modelo actúa como filtro tras un extractor y reduce la tasa de falsos positivos antes de que las filas lleguen a producción. Su recall binario de hechos erróneos es del 93,44 % según la evaluación del autor.
- Verificación de afirmaciones en sistemas RAG: dada una respuesta generada y el fragmento recuperado, se comprueba si el texto respalda la afirmación, permitiendo descartar o corregir antes de mostrar la respuesta al usuario.
- Detección de contenido obsoleto o impreciso: al clasificar como `revise` y emitir el valor corregido, permite mantener actualizados campos que la web presenta con redacciones ambiguas o desactualizadas (por ejemplo, matrículas, ratios o acreditaciones).
- Enriquecimiento de bases de datos de entidades: sobre datos de escuelas, clubes u organismos, el modelo distingue entre afirmaciones respaldadas y no respaldadas para priorizar revisión humana solo en los casos dudosos.
- Ejecución local y privacidad: con un GGUF `Q4_K_M` de unos 2,5 GB y 8 GB de VRAM se puede desplegar en una estación de trabajo para procesar datos sensibles sin enviarlos a APIs externas.
- Evaluación y monitorización de calidad de datasets: el modelo sirve para estimar la fiabilidad de un conjunto de extracciones etiquetadas antes de reentrenar o publicar un directorio.

## Benchmarks y rendimiento

Resultados declarados por el autor en model-index y model card sobre el conjunto de test ciego congelado (n = 366, 315 escuelas no vistas), sin decodificación restringida, temperatura 0,0 y prompts ChatML idénticos.

| Metrica (test ciego, n = 366) | Base Qwen3-4B | Verifier v1 | Verifier v2 (publicado) | Ganancia vs base |
|---|---:|---:|---:|---:|
| Tasa de JSON valido (sin restriccion) | 100,0 % | 100,0 % | 99,5 % (364/366) | — |
| Exactitud del veredicto de 3 vias | 49,2 % | 73,5 % | 74,0 % | +24,9 pts |
| Macro F1 de 3 vias | 0,485 | 0,735 | 0,742 | +0,257 |
| F1 binario de hechos erroneos (`revise+unsupported`) | 0,759 | 0,850 | 0,894 | +0,135 |
| Recall binario de hechos erroneos | 70,9 % | 81,6 % | 93,4 % | +22,5 pts |
| Precision de `supported` | 53,9 % | 68,3 % | 84,7 % | +30,8 pts |
| Precision de `unsupported` | 39,1 % | 79,2 % | 83,2 % | +44,0 pts |
| Recall de `revise` | 35,2 % | 75,4 % | 89,3 % | +54,1 pts |
| Coincidencia exacta de correccion (oro `revise`) | 15,6 % | 55,7 % | 61,5 % | +45,9 pts |
| Token-F1 de correccion (oro `revise`) | 0,262 | 0,679 | 0,803 | +0,541 |
| Rendimiento (RTX 2080 Super Max-Q 8 GB) | 1,76 ex/s | 2,72 ex/s | 2,95 ex/s | +68 % |

Exactitud por campo (base frente a verifier v2):

| Campo | n test | Base Qwen3-4B | Verifier v2 | Ganancia |
|---|---:|---:|---:|---:|
| `academics` | 42 | 38,1 % | 33,3 % | -4,8 pts |
| `academics_line` | 12 | 50,0 % | 58,3 % | +8,3 pts |
| `accredited_by` | 31 | 38,7 % | 80,7 % | +41,9 pts |
| `acres` | 12 | 58,3 % | 91,7 % | +33,3 pts |
| `admissions` | 60 | 40,0 % | 75,0 % | +35,0 pts |
| `cost_line` | 31 | 25,8 % | 45,2 % | +19,4 pts |
| `founded` | 52 | 48,1 % | 88,5 % | +40,4 pts |
| `life_line` | 14 | 78,6 % | 85,7 % | +7,1 pts |
| `location_line` | 16 | 75,0 % | 75,0 % | +0,0 pts |
| `ratio` | 37 | 59,5 % | 86,5 % | +27,0 pts |
| `size` | 18 | 77,8 % | 94,4 % | +16,7 pts |
| `sports` | 41 | 56,1 % | 87,8 % | +31,7 pts |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial para pesos completos; el autor indica un GGUF `Q4_K_M` de aproximadamente 2,5 GB y reporta ejecución en una GPU de 8 GB (RTX 2080 Super Max-Q) con 2,95 ejemplos por segundo. El tamaño del repositorio es de 2,7 GB.
- GPU recomendadas: no disponibles en la información suministrada. La evidencia de ejecución remite a una GPU consumer con 8 GB de VRAM.
- Cabe en GPU de consumo: sí, según el rendimiento medido en RTX 2080 Super Max-Q de 8 GB; no se detallan otros modelos concretos.
- Opciones de despliegue: GGUF (compatible con llama.cpp y Ollama, etiqueta `ollama`), adaptador PEFT/LoRA, y endpoints de Hugging Face (`endpoints_compatible`). vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: 2,95 ejemplos por segundo en RTX 2080 Super Max-Q de 8 GB; el modelo base no ajustado rinde 1,76 ejemplos por segundo en el mismo entorno. No se publica latencia por petición.

## Comparativa con modelos similares

Los datos de la comparativa proceden de la misma evaluación del autor (test ciego de 366 ejemplos sobre 315 escuelas no vistas).

| Modelo | Parametros | Contexto | Veredicto 3 vias | F1 binario de hechos erroneos | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Qwen3-4B-Instruct-2507 (base sin ajustar) | 4.000 millones (no verificado) | No disponible | 49,2 % | 0,759 | Apache 2.0 | Hugging Face |
| Verifier v1 | 4.000 millones (no verificado) | No disponible | 73,5 % | 0,850 | Apache 2.0 | No disponible en la información suministrada |
| Verifier v2 (`PrivateSchool/web-fact-verifier-qwen3-4b`) | 4.000 millones (no verificado) | No disponible | 74,0 % | 0,894 | Apache 2.0 | Hugging Face, GGUF y LoRA |

No hay comparación frente a otros verificadores externos o clasificadores binarios de alucinación en la información disponible.

## Limitaciones y advertencias

- Sesgos: entrenado sobre un dominio concreto (directorios de escuelas privadas en Estados Unidos); su transferencia a otros dominios no está medida en la información disponible.
- Idioma: solo inglés declarado; no se garantiza el rendimiento en castellano ni en otros idiomas.
- Alucinación y errores: la exactitud de tres vías es del 74,0 % en el test ciego; el campo `academics` empeora de 38,1 % a 33,3 % frente al base, y `cost_line` solo alcanza 45,2 %. La coincidencia exacta de corrección es del 61,5 %, por lo que el valor `corrected` debe revisarse antes de aplicarlo automáticamente.
- Calidad de la salida: la tasa de JSON válido sin restricción es del 99,5 % (364 de 366), es decir, hay riesgo de salidas mal formadas y se recomienda validar el esquema en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial; se deben mantener los avisos de licencia y de autoría. No se han documentado restricciones adicionales en la información suministrada.
- Datos declarados por el autor: los métricas del model-index y de la model card están marcadas como `verified: false`; conviene reproducirlas antes de tomar decisiones críticas.
- Tamaño de parámetros no verificado: el recuento del repositorio figura como no verificado; el tamaño de los pesos y la VRAM estimada derivan de la model card y del tamaño del repositorio, no de una inspección independiente.
- Longitud de contexto: no disponible; las afirmaciones sobre citas web largas no están cuantificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrivateSchool/web-fact-verifier-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Demo ZeroGPU: https://huggingface.co/spaces/droplister/web-fact-verifier-demo
- Dataset: https://huggingface.co/datasets/PrivateSchool/us-private-school-tuition
- Organización: https://privateschool.org
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

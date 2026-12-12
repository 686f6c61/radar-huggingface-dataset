# peng12345/IF-YFXJ-58B-v1

## Resumen

IF-YFXJ-58B-v1 es un sistema de decisión empaquetado publicado por el usuario peng12345 en Hugging Face. No se trata de un modelo generativo monolitico, sino de un ensemble de dos modelos de decisión preexistentes del mismo autor: IF-YFXJ-27B-v4 e IF-YFXJ-31B-v1. El repositorio agrupa ambos checkpoints junto con una pasarela (gateway) que orquesta las inferencias y combina sus salidas mediante una media ponderada fija: `0.56 × p(27B-v4) + 0.44 × p(31B-v1)` para cada opción de respuesta.

El sistema recibe un estado textual y un conjunto de preguntas tipadas (por ejemplo, preguntas de elección múltiple con criterios definidos), y devuelve la opción con mayor probabilidad combinada, usando el orden de las opciones para romper empates exactos. Está pensado para tareas de enrutamiento y clasificación de decisiones (tickets, asignación de equipos, etc.), no para generación abierta de texto. La pasarela expone un endpoint HTTP propio (`/v1/systemone`) y requiere que ambos modelos respondan de forma válida para emitir un resultado.

La relevancia es limitada y muy específica: el modelo tiene cero descargas y cero likes en el momento de la ficha, la documentación es escasa y el despliegue exige hardware considerable (dos GPUs de 80 GB). Su interés principal es como ejemplo de patrón de ensemble con gateway y como artefacto de evaluación reproducible mediante el kit Decision Index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos modelos de decisión (IF-YFXJ-27B-v4 e IF-YFXJ-31B-v1) orquestados por una pasarela; arquitectura interna de cada miembro no disponible |
| Parametros totales | 58B nominales (27B + 31B); parametros activos simultaneamente en cada inferencia: no disponible |
| Parametros activos | No aplica (no es MoE); ambos miembros se ejecutan en paralelo |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Mixta: 27B bajo CC BY-NC 4.0, 31B bajo Apache-2.0, pasarela y blend bajo Apache-2.0; la ficha del repo figura como "other" |
| Formato de pesos | safetensors (repo de ~117,3 GB; checkpoint ~118 GB) |

## Arquitectura y entrenamiento

El sistema no entrena un modelo nuevo: compone dos modelos de decisión ya publicados por el mismo autor. La pasarela recibe el estado y las preguntas, las envía a ambos miembros, alinea las respuestas por ID de pregunta y por ID de opción proporcionado por el llamador, y calcula una probabilidad combinada por opción con pesos fijos (0,56 y 0,44). Además, mezcla directamente el campo `noul` y calcula expectativas de puntuación a partir de la distribución ponderada de niveles. La selección final es la opción de mayor probabilidad combinada, con desempate por orden de opciones.

No se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF/DPO en ninguno de los dos miembros. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El despliegue se apoya en vLLM (variable `VLLM_PORT`, `WEIGHT_LOAD_STRATEGY=eager`) para servir cada miembro en una GPU independiente, con la pasarela en un tercer proceso.

## Capacidades

- Decisión y clasificación sobre preguntas tipadas: elección múltiple con criterios definidos y alineación por ID de pregunta y opción.
- Enrutamiento de casos (por ejemplo, asignación de tickets a equipos de facturación, devoluciones o soporte técnico).
- Combinación probabilística de dos modelos mediante media ponderada fija.
- Cálculo de expectativas de puntuación a partir de distribuciones de nivel ponderadas.
- Exposición de un endpoint HTTP propio (`/v1/systemone`) con verificación de salud (`/health`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: el sistema recibe el texto del ticket como estado y una pregunta de elección con criterios (facturación, devoluciones, soporte técnico) y devuelve la categoría con mayor probabilidad combinada; el ensemble reduce la varianza frente a usar un solo miembro.
- Triaje de incidencias en producción: dado un informe de error, clasificarlo en severidad o equipo responsable mediante preguntas tipadas, aprovechando que ambos modelos deben coincidir en una respuesta válida para emitir resultado.
- Moderación o clasificación de contenido con doble verificación: la exigencia de respuesta válida de ambos miembros actúa como control de calidad implícito en decisiones sensibles.
- Evaluación reproducible de sistemas de decisión: el kit Decision Index permite ejecutar el pipeline sobre la suite Text Public y comparar artefactos de resultados publicados.
- Investigación sobre ensembles: sirve como referencia de implementación de una pasarela que alinea respuestas por ID y aplica pesos fijos, útil para estudiar calibración y desempates.
- Puntuación con niveles: cuando la pregunta devuelve una distribución de niveles (no solo una opción), el sistema calcula la expectativa ponderada, aplicable a encuestas o evaluaciones con escala.
- Despliegue interno con hardware dedicado: en entornos con dos GPUs de 80 GB, como servicio de decisión de baja concurrencia y alta latencia tolerable (hasta 1.800 s por petición en entradas largas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a artefactos de resultados del Decision Index Text 0.3, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: dos GPUs de 80 GB (una por miembro), según la model card; el checkpoint ocupa aproximadamente 118 GB.
- GPUs recomendadas: NVIDIA de 80 GB (A100 80GB, H100 80GB) con driver compatible con CUDA 13.
- Cabe en GPU de consumo: no, según los requisitos declarados (dos GPUs de 80 GB).
- Sistema operativo y software: Linux x86-64, Python 3.12, `uv`, `huggingface-hub==1.33.0`, vLLM para cada miembro, entornos virtuales separados por miembro.
- Opciones de despliegue: vLLM (usado por los lanzadores `start_member.sh`), pasarela propia en el puerto 8255; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica permitir hasta 1.800 segundos por petición en entradas largas durante la evaluación.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (ensemble de decisión con pasarela) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia mixta y restrictiva en parte: el miembro de 27B se distribuye bajo CC BY-NC 4.0, lo que impide uso comercial de ese componente; el 31B y la pasarela son Apache-2.0. La ficha del repo figura como "other", por lo que conviene revisar `components.json` y los avisos de licencia de cada miembro antes de cualquier uso en producción.
- El sistema exige que ambos modelos devuelvan una respuesta válida; si uno falla, la petición no se resuelve.
- Los pesos de blend son fijos (0,56/0,44) y no se documenta calibración ni ajuste por tarea.
- Riesgo de alucinación y sesgos: no documentados; al tratarse de modelos de decisión, el riesgo se traslada a clasificaciones erróneas sin señal de confianza calibrada publicada.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Longitud de contexto no disponible; la latencia puede ser muy alta en entradas largas (hasta 1.800 s por petición en la evaluación).
- Repositorio sin descargas ni likes y con documentación mínima: madurez y soporte comunitario muy limitados.
- El despliegue requiere hardware dedicado (dos GPUs de 80 GB) y una configuración multi-proceso relativamente compleja.

## Enlaces

- Hugging Face: https://huggingface.co/peng12345/IF-YFXJ-58B-v1
- Modelo base 27B: https://huggingface.co/peng12345/IF-YFXJ-27B-v4
- Modelo base 31B: https://huggingface.co/peng12345/IF-YFXJ-31B-v1
- Resultados Decision Index Text 0.3: https://huggingface.co/datasets/peng12345/IF-YFXJ-58B-v1-decision-index-results
- Kit de evaluación oficial: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d#quickstart-local

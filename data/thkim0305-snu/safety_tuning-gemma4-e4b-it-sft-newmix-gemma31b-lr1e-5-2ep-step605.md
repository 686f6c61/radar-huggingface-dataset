# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step605

## Resumen

Checkpoint intermedio de ajuste fino supervisado (SFT) sobre `google/gemma-4-E4B-it`, publicado por el usuario thkim0305-SNU. El modelo parte del Gemma 4 E4B instruction-tuned (revision 4ecc2ba6) y se entrena sobre un conjunto de datos de seguridad y razonamiento denominado "newmix", con trayectorias generadas por el modelo profesor Gemma-4-31B-it (61.863 ejemplos). El entrenamiento se realizo con el framework slime sobre Megatron, con un learning rate de 1e-5 y dos epocas planificadas.

Este repositorio corresponde al paso 605 de 968 (iteracion 604 de Megatron, epoca 1,25 de 2), por lo que es un checkpoint intermedio y no el modelo final de la ejecucion (que seria el checkpoint step968). Su proposito es de investigacion: evaluar el efecto del ajuste de seguridad con destilacion de trayectorias de razonamiento procedentes de un profesor de mayor tamano.

Por su tamano (aproximadamente 8.000 millones de parametros en los tensores exportados) y su contexto heredado de la familia Gemma 4, el modelo es relevante para experimentos de alineacion de seguridad en modelos de rango medio, aunque su caracter de checkpoint intermedio y su escasa difusion (4 descargas) lo hacen inadecuado para uso en produccion sin una evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (PLE, con capas de KV compartidas y torres de vision y audio heredadas del modelo base) |
| Parametros totales | 7.996.156.490 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-E4B-it`, que incluye mecanismos PLE (Per-Layer Embeddings) y capas con KV compartida, ademas de torres de vision y audio. Durante el entrenamiento SFT solo se actualizaron los tensores correspondientes al modelo de lenguaje; los tensores no producidos por el entrenamiento (torres de vision y audio, y las claves/valores de las capas con KV compartida) se conservan sin cambios respecto al modelo base, con la misma forma y dtype, segun la exportacion realizada con `gemma4_export_hf.py`.

El ajuste se llevo a cabo con el framework slime sobre Megatron, con un learning rate de 1e-5, durante dos epocas planificadas sobre el conjunto "newmix" de seguridad y razonamiento, compuesto por 61.863 ejemplos con trayectorias generadas por el profesor Gemma-4-31B-it. El checkpoint publicado corresponde al paso 605 de 968 (iteracion 604 de Megatron, epoca 1,25 de 2). No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Gemma 4 E4B instruction-tuned, orientadas a tareas de razonamiento y dialogo.
- Seguridad y moderacion: el ajuste SFT sobre datos de seguridad busca mejorar el comportamiento del modelo ante peticiones sensibles o potencialmente daninas.
- Razonamiento con trayectorias de profesor: el entrenamiento con trayectorias de Gemma-4-31B-it esta orientado a mejorar el razonamiento paso a paso.
- Capacidades multimodales heredadas: el modelo conserva las torres de vision y audio del modelo base, aunque no se documenta si el ajuste SFT modifica su comportamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion de seguridad: el checkpoint permite estudiar la evolucion del comportamiento de seguridad a lo largo del entrenamiento (epoca 1,25 de 2) comparandolo con el checkpoint final step968 y con el modelo base.
- Evaluacion de destilacion de razonamiento: al haberse entrenado con trayectorias de Gemma-4-31B-it, sirve para analizar cuanto razonamiento de un profesor de mayor tamano se transfiere a un modelo de aproximadamente 8.000 millones de parametros.
- Experimentos academicos reproducibles: el repositorio documenta el paso exacto, el learning rate y el numero de ejemplos, lo que facilita la reproduccion en entornos de investigacion.
- Analisis de regresion de capacidades: permite medir si el ajuste de seguridad degrada capacidades generales del modelo base (razonamiento, generacion de codigo o multimodalidad) en un punto intermedio del entrenamiento.
- Generacion de respuestas seguras en entornos controlados: puede emplearse en prototipos de investigacion donde se requiera un modelo de rango medio con enfasis en seguridad, siempre que se valide su comportamiento antes de cualquier despliegue.
- Comparacion de checkpoints intermedios: util para estudios de dinamica de entrenamiento que comparen el paso 605 con el paso 968 y con el modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de aproximadamente 8.000 millones de parametros, la inferencia en BF16 requeriria del orden de 16 GB de VRAM solo para pesos, y en cuantizacion de 8 bits del orden de 8 GB; estos valores son estimaciones generales y no estan confirmados en la documentacion del modelo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el modelo se distribuye en formato Hugging Face transformers (safetensors), por lo que es desplegable con la libreria transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step605 | 7.996.156.490 | no disponible | no disponible | gemma | Hugging Face (4 descargas) |
| google/gemma-4-E4B-it (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | gemma | Hugging Face |
| Checkpoint final de la misma ejecucion (...-2ep-step968) | no disponible | no disponible | no disponible | gemma | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 605 de 968 (epoca 1,25 de 2), por lo que no representa el resultado final del entrenamiento y su comportamiento puede diferir del checkpoint step968.
- Caracter de investigacion: la model card lo describe explicitamente como "Research checkpoint", sin garantias de calidad para uso en produccion.
- Escasa difusion: 4 descargas y 0 likes en el Hub, sin validacion comunitaria ni evaluaciones publicadas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: la licencia es "gemma" (Gemma Terms of Use), que impone condiciones de uso comercial y de redistribucion que deben revisarse antes de cualquier despliegue.
- Tensores no entrenados: las torres de vision y audio y las claves/valores de las capas con KV compartida se conservan del modelo base, por lo que su comportamiento multimodal no ha sido ajustado en esta ejecucion.
- Ausencia de datos de cuantizacion: no se documentan versiones cuantizadas, lo que limita el despliegue en hardware con poca memoria.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step605
- Modelo base: google/gemma-4-E4B-it (referenciado en la model card, revision 4ecc2ba6)
- Checkpoint final de la misma ejecucion: ...-2ep-step968 (referenciado en la model card, sin URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

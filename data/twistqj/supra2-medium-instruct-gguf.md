# twistqj/Supra2-Medium-Instruct-GGUF

## Resumen

Supra2-Medium-Instruct-GGUF es un repositorio de cuantizaciones GGUF del modelo SupraLabs/Supra2-Medium-Instruct, publicado por el usuario twistqj. No se trata de un modelo entrenado desde cero, sino de una conversión a formato GGUF (el formato de llama.cpp) del modelo original de SupraLabs, pensada para su despliegue en CPU y GPU de consumo mediante herramientas compatibles con GGUF. El repositorio incluye varias cuantizaciones (F16, Q8_0, Q6_K, Q4_K_M, Q4_0, Q2_K y Q2_0) y una evaluación empírica de su degradación.

El dato más llamativo es el tamaño: el modelo base declara 25.383.296 parámetros totales según los safetensors, lo que lo sitúa en la categoría de modelos pequeños (unos 25 millones de parámetros, no 25 mil millones). El repositorio completo ocupa 0,2 GB. Está etiquetado únicamente en inglés y con licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeño Instruct con licencia permisiva; por otro, aporta una comparativa de calidad entre cuantizaciones poco habitual, con datos de perplexity y de HellaSwag que permiten decidir qué quant usar en producción según el compromiso tamaño/calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SupraLabs/Supra2-Medium-Instruct) |
| Parametros totales | 25.383.296 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M, Q4_0, Q2_K, Q2_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la informacion proporcionada. El repositorio es exclusivamente de cuantizaciones: no documenta el tipo de transformer, el numero de capas, la dimension oculta ni la funcion de activacion. Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del corpus) ni si hubo fases de RLHF, DPO o ajuste instruct supervisado, mas alla de que el nombre del modelo base incluye el sufijo "Instruct".

La innovacion tecnica documentada en este repositorio no esta en el modelo, sino en la evaluacion de las cuantizaciones. El autor mide la degradacion de cada quant con dos pruebas: HellaSwag (10.000 tareas del conjunto de validacion, ejecutadas con `llama-perplexity` de llama.cpp) y perplexity sobre el conjunto wikitest-2. Los resultados muestran que F16, Q8_0 y Q6_K son practicamente indistinguibles en perplexity, que Q4_K_M introduce una degradacion moderada y que Q2_K y, sobre todo, Q2_0 destruyen la calidad del modelo.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del repositorio.
- Ajuste tipo instruct (el modelo base se denomina "Instruct"), orientado a seguir instrucciones.
- Inferencia en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No consta soporte de tool calling, function calling ni razonamiento multi-paso.
- No consta soporte de vision, audio ni modo "thinking".
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Prototipado rapido en local: al ocupar 0,2 GB el repositorio completo y caber holgadamente en RAM, permite probar pipelines de generacion de texto en un portatil sin GPU dedicada usando llama.cpp u Ollama.
- Clasificacion y etiquetado de texto en ingles: con 25 millones de parametros, es adecuado para tareas de clasificacion ligera o generacion de etiquetas donde no se requiere un modelo grande y prima la latencia baja.
- Experimentacion educativa: sirve para estudiar el efecto de la cuantizacion en la calidad, ya que el repositorio incluye mediciones de perplexity y HellaSwag por quant.
- Generacion de texto auxiliar en aplicaciones embebidas: su tamano permite integrarlo en dispositivos con recursos limitados donde un modelo de miles de millones de parametros no cabria.
- Evaluacion comparativa de cuantizaciones: util como caso de estudio para decidir umbrales de cuantizacion (por ejemplo, confirmar que Q2_0 no es viable y que Q4_K_M es el limite practico).
- Filtrado o preprocesado de texto en pipelines: puede usarse como primer paso barato antes de un modelo mayor, reduciendo coste computacional en tareas de cribado.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio, medidos con `llama-perplexity` de llama.cpp.

HellaSwag (10.000 tareas del conjunto de validacion; umbral de azar del 25%):

| Quant | acc_norm | conf_95_low | conf_95_high |
|---|---|---|---|
| F16 | 28,33 | 27,4553 | 29,2214 |
| Q4_K_M | 28,23 | 27,3563 | 29,1204 |
| Q2_K | 28,45 | 27,5741 | 29,3424 |
| Q2_0 | 25,51 | 24,6651 | 26,3737 |

Perplexity sobre wikitest-2:

| Quant | PPL | +/- |
|---|---|---|
| F16 | 38,0840 | 0,29549 |
| Q8_0 | 38,0738 | 0,29520 |
| Q6_K | 38,1863 | 0,29598 |
| Q4_K_M | 40,2710 | 0,31137 |
| Q4_0 | 42,2264 | 0,32774 |
| Q2_K | 69,6379 | 0,53682 |
| Q2_0 | 164.469,2728 | 1230,42268 |

Interpretacion: Q2_0 queda practicamente degenerado (su intervalo de confianza en HellaSwag toca el umbral del 25% y su perplexity se dispara). Q2_K mantiene HellaSwag pero duplica la perplexity respecto a F16. Q4_K_M es el punto de equilibrio razonable. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 0,2 GB; cada quant individual pesa una fraccion de eso (Q2_0 es el menor, F16 el mayor). Cabe en cualquier equipo con unos cientos de MB libres.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) puede ejecutarlo sobradamente, pero el cuello de botella no sera la memoria.
- Cabe en GPU consumer: si, en todas las gamas actuales, e incluso en sistemas integrados.
- Opciones de despliegue: llama.cpp (herramienta con la que se generaron las mediciones), Ollama y cualquier runtime compatible con GGUF. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 25 millones de parametros se espera una latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base (SupraLabs/Supra2-Medium-Instruct) no incluye en esta ficha datos de arquitectura, contexto ni benchmarks que permitan una comparacion rigurosa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Supra2-Medium-Instruct (GGUF) | 25.383.296 | no disponible | apache-2.0 | GGUF | Objeto de esta ficha |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Con 25 millones de parametros, la capacidad de razonamiento, codigo y matematicas es muy limitada; no es adecuado para tareas complejas.
- Riesgo elevado de alucinacion y de respuestas incoherentes, especialmente con cuantizaciones agresivas.
- Q2_0 esta degenerado segun las propias mediciones del autor: perplexity de 164.469 y HellaSwag en el umbral del azar. No debe usarse en produccion.
- Q2_K mantiene HellaSwag pero casi duplica la perplexity frente a F16; usar solo si el espacio es critico.
- No consta informacion sobre sesgos del modelo base ni sobre filtros de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio es una cuantizacion de un modelo de terceros; conviene verificar la licencia y condiciones del modelo base original.
- No hay datos publicados de contexto maximo, por lo que no se puede garantizar el manejo de conversaciones largas.
- El repositorio tiene muy poca traccion (412 descargas, 1 like) y fue creado en noviembre de 2026; no hay historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/twistqj/Supra2-Medium-Instruct-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2-Medium-Instruct
- llama.cpp (herramienta de evaluacion y runtime): https://github.com/ggml-org/llama.cpp
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag

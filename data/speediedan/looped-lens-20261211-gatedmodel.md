# speediedan/looped-lens-20261211-gatedmodel

## Resumen

`gated_model_U` es un artefacto de investigación publicado por el usuario `speediedan` en Hugging Face, concebido como una "lente de logits corregida y con compuerta" (gated corrected logit lens) para el reto de interpretabilidad Looped Lens (interpretune/looped-lens-dynamics, incidencia #176, variante P2-Q68b). No es un modelo de lenguaje generativo entrenado desde cero, sino un módulo de corrección de representaciones internas que se acopla a un modelo base ya existente para inspeccionar y decodificar su estado oculto en cada visita de un bucle (coda visit).

El módulo aplica correcciones de rango 64 sobre la concatenación de `rmsn(h)` y `rmsn(finished blocks)`, mezcladas mediante una compuerta softmax de régimen calculada a partir de `rmsn(h)`. Esa señal corregida se suma a la normalización final del modelo base y se decodifica con su propia cabeza de salida. La arquitectura emplea seis expertos y arranca con corrección nula en la inicialización.

El interés es fundamentalmente metodológico: el objetivo de entrenamiento es una divergencia KL entre la distribución de la propia lente de logits y la de la lente corregida sobre el mismo estado (objetivo tipo tuned-lens, sin etiqueta de referencia en la pérdida). Dado que ese objetivo es estacionario en la inicialización de corrección cero, el brazo de entrenamiento permaneció en la práctica en la lente de logits original (model-KL de hold-out 0.0002 en la época 4). El repositorio ocupa 0,1 GB y no incluye pesos de un LLM completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de logits corregida con compuerta softmax de regimen; correcciones de rango 64 sobre `[rmsn(h); rmsn(finished blocks)]`, suma a la normalizacion final del modelo base y decodificacion con su cabeza |
| Parametros totales | no disponible (repo de 0,1 GB; seis expertos de rango 64) |
| Parametros activos | no disponible (no es MoE en el sentido de un LLM; mezcla de seis expertos mediante compuerta softmax) |
| Longitud de contexto | no disponible (depende del modelo base al que se acople la lente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF ni otro) |

## Arquitectura y entrenamiento

La pieza central es una corrección por visita de coda: para cada visita se calculan correcciones de rango 64 sobre la representación normalizada del estado oculto y sobre la de los bloques ya finalizados, y una compuerta softmax de régimen derivada de `rmsn(h)` mezcla las contribuciones de seis expertos. El resultado se añade a la normalización final del modelo base y se decodifica con su propia cabeza, de modo que la lente reutiliza el vocabulario y la proyección de salida del modelo anfitrión.

El entrenamiento usó las 88.552 filas del conjunto #137 (84.122 de entrenamiento y 4.430 de hold-out) procedentes del almacén de estados de #125/#137, con semilla 139, cuatro épocas y únicamente en las visitas 42 a 47. La pérdida es una divergencia KL entre la distribución de la lente de logits original y la de la lente corregida sobre el mismo estado, sin etiqueta de oro. La innovación técnica es la compuerta por régimen sobre correcciones de bajo rango, pero el diseño tiene una propiedad crítica: el objetivo model-KL es estacionario en la inicialización de corrección cero, por lo que el brazo entrenado se quedó esencialmente en la lente de logits sin corregir (model-KL de hold-out de 0.0002 en la época 4). El perfilado se realizó en NDIF.

## Capacidades

- Interpretabilidad de estados internos: permite inspeccionar qué información es decodificable desde el estado oculto en cada visita de un modelo con bucles.
- Corrección de lente de logits: aplica correcciones de rango 64 mezcladas por compuerta sobre representaciones normalizadas.
- Mezcla de seis expertos con compuerta softmax de régimen calculada a partir de `rmsn(h)`.
- Decodificación con la cabeza del modelo base, lo que facilita comparar distribuciones entre lente original y lente corregida.
- Perfilado por visita en NDIF (variante P2-Q68b del reto Looped Lens).
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o capacidades multilingües: no disponible; el artefacto no es un LLM generativo autónomo.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar la lente para estudiar cómo evoluciona la información decodificable a lo largo de las visitas de un modelo con bucles, comparando la distribución de la lente original con la corregida.
- Reproducción del reto Looped Lens: ejecutar la variante P2-Q68b y verificar el resultado de hold-out (model-KL 0.0002) sobre las 4.430 filas reservadas.
- Análisis de la estacionariedad del objetivo: servir como caso de estudio de por qué un objetivo KL sin etiqueta de oro puede permanecer en la inicialización de corrección cero.
- Diagnóstico de estados intermedios: inspeccionar qué tokens son probables en visitas concretas (42 a 47) para detectar sesgos de representación en el modelo anfitrión.
- Comparación de metodologías de lentes: contrastar la lente de logits clásica con variantes corregidas y con tuned-lens sobre el mismo almacén de estados.
- Perfilado en infraestructura NDIF: empaquetar y ejecutar el módulo en el entorno de perfilado del proyecto para obtener trazas por visita.
- Docencia y divulgación: ilustrar con un artefacto pequeño (0,1 GB) cómo se construye una lente de logits con compuerta y qué limitaciones tiene su función de pérdida.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Model-KL de hold-out (epoca 4) | 0.0002 | Sobre 4.430 filas de hold-out; indica que la correccion quedo practicamente nula |
| Epocas de entrenamiento | 4 | Visitas 42-47 unicamente |
| Filas de entrenamiento | 84.122 | Del almacen de estados #125/#137 |
| Filas de hold-out | 4.430 | Del almacen de estados #125/#137 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo de lenguaje de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,1 GB, pero el consumo real depende del modelo base al que se acople la lente.
- GPU recomendadas: no disponible; el perfilado se realizó en NDIF, cuya infraestructura no se detalla.
- Compatibilidad con GPU de consumo: no disponible; al ser un módulo pequeño, probablemente quepa en cualquier GPU que soporte el modelo anfitrión, pero no se confirma.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gated_model_U (este) | Lente de logits corregida con compuerta | no disponible (repo de 0,1 GB) | no disponible | no disponible | Hugging Face, 0 descargas |
| Tuned-lens (Belrose et al.) | Lente afinada por bloque | Pequena (afin por bloque) | Depende del base | Codigo abierto (segun implementacion) | Repos publicos |
| Logit lens (nostalgebraist) | Lente de logits clasica | Ninguno (sin entrenamiento) | Depende del base | Codigo abierto | Repos publicos |

La comparación con alternativas concretas de la misma categoría no está disponible en la información proporcionada; las filas de tuned-lens y logit lens se incluyen solo como referencia conceptual del tipo de artefacto.

## Limitaciones y advertencias

- El objetivo model-KL es estacionario en la inicialización de corrección cero, por lo que el brazo entrenado permaneció en la práctica en la lente de logits original; las correcciones aprendidas aportan poco o nada.
- No es un modelo de lenguaje utilizable para generación, razonamiento, código o tareas de agente; es un artefacto de investigación.
- Requiere un modelo base compatible y un almacén de estados con el formato de #125/#137; no se documenta la compatibilidad con otros modelos.
- Solo se entrenó en las visitas 42 a 47, por lo que no cubre otras visitas del bucle.
- Licencia no especificada: no se puede asumir uso comercial ni redistribución.
- No se documentan sesgos, idiomas ni riesgos de alucinación del modelo anfitrión; cualquier evaluación de sesgo dependerá del base.
- Cero descargas y cero likes en el momento de la consulta; no hay validación externa del artefacto.
- El tamaño del repositorio (0,1 GB) sugiere que no contiene pesos de un LLM completo; verificar el contenido antes de intentar cargarlo como modelo.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-gatedmodel
- Incidencia del reto Looped Lens: https://github.com/interpretune/looped-lens-dynamics/issues/176 (referenciada en la model card; no verificada en la búsqueda)
- NDIF (National Deep Inference Fabric): no disponible enlace directo en la información proporcionada
- Almacén de estados #125/#137: no disponible enlace directo en la información proporcionada

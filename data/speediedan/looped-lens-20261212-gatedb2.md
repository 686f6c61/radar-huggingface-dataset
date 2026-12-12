# speediedan/looped-lens-20261212-gatedb2

## Resumen

`looped-lens-20261212-gatedb2` es un artefacto de interpretabilidad publicado por el usuario speediedan en Hugging Face, no un modelo de lenguaje completo. Concretamente, implementa una "gated corrected logit lens" (lente de logits corregida con compuerta) para el reto de interpretacion Looped Lens (interpretune/looped-lens-dynamics, incidencia #206, P2-Q76), en la forma de la v2 de prismane16 (acreditada en la incidencia #176). El repositorio ocupa 0,1 GB y contiene pesos y utilidades de analisis, no un transformer entrenado desde cero.

El sistema aplica, por cada visita del bucle (coda visit), correcciones de rango 64 sobre `[rmsn(h); rmsn(finished blocks)]` mezcladas mediante una compuerta softmax de regimen calculada a partir de `rmsn(h)`. Esa correccion se suma a la normalizacion final del modelo base y se decodifica con la propia cabeza del modelo. Se trata de seis expertos con correccion nula en la inicializacion, entrenados sobre 90.860 filas capturadas (86.092 de entrenamiento y 4.524 de validacion tras filtrado de control exacto).

Su relevancia es acotada pero tecnica: sirve para perfilar el comportamiento interno de modelos con bucles de computacion (looped transformers) en la infraestructura NDIF, y aporta un objetivo de entrenamiento (gold naming-set NLL) con un valor de perdida en validacion de 4,7491 en la epoca 4. No es un modelo para generar texto, razonar o programar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de logits corregida con compuerta softmax de regimen (seis expertos, correcciones de rango 64 por visita del bucle); no es un transformer completo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE en el sentido habitual; usa seis expertos de correccion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,1 GB; la model card no especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura no es un modelo generativo autonomo, sino un modulo de interpretacion acoplado a un modelo base con bucles. Por cada visita del bucle se calculan correcciones de rango 64 sobre la concatenacion de `rmsn(h)` y `rmsn(finished blocks)`, que se mezclan mediante una compuerta softmax de regimen derivada de `rmsn(h)`. El resultado se suma a la normalizacion final de `h` y se decodifica con la cabeza del propio modelo base. Hay seis expertos y la correccion es cero en la inicializacion, de modo que el modulo parte del comportamiento original del modelo y aprende desviaciones.

El entrenamiento uso 88.552 filas del conjunto #137 mas 2.308 filas b2 admitidas (split=train, gate_in), procedentes de `speediedan/looped-lens-training-rows@b07175568a25be00622821df21a22ee3510ae3bd`. En total se capturaron 90.860 filas, quedando 86.092 de entrenamiento y 4.524 de validacion tras filtrado de control exacto. Los estados se capturaron "a la manera de #125", con semilla 139, cuatro epocas y visitas 42-47 unicamente. El objetivo fue el NLL del conjunto de nombres gold, ponderado por el peso `w` de cada fila; para las filas b2, cuyos gold son frases, el conjunto de nombres es la union sobre `gold_terms` de los conjuntos estrictos estandar. La epoca 4 se fijo antes de leer el ajuste y presenta un NLL gold en validacion de 4,7491. El perfilado se realizo en NDIF.

## Capacidades

- Interpretacion de estados internos: calcula predicciones corregidas de logits por visita del bucle en un modelo base con bucles.
- Mezcla por compuerta de regimen: selecciona dinamicamente entre seis expertos de correccion segun el estado normalizado.
- Perfilado en NDIF: el paquete esta preparado para su ejecucion en la infraestructura NDIF.
- Evaluacion con objetivo gold naming-set NLL: permite medir la calidad de la lente frente a conjuntos de nombres de referencia.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues, al no ser un modelo de lenguaje completo.

## Casos de uso

- Investigacion en interpretabilidad de looped transformers: usar el modulo para inspeccionar como evoluciona la prediccion de logits a lo largo de las visitas del bucle, comparando la lente corregida con la lente de logits clasica.
- Analisis de dinamica de estados por visita: con visitas 42-47 como foco de entrenamiento, permite estudiar regimenes tardios del bucle y detectar cambios de comportamiento.
- Reproduccion de experimentos del reto Looped Lens: el paquete esta empaquetado para la incidencia #206 (P2-Q76) y sirve como referencia reproducible con semilla 139.
- Validacion de metodos de correccion con compuerta: util para comparar la mezcla softmax de seis expertos frente a correcciones lineales simples en tareas de nombrado.
- Perfilado en NDIF: ejecutar el modulo en la infraestructura NDIF para obtener trazas de logits corregidos sin necesidad de GPU local.
- Estudio de objetivos de entrenamiento: analizar el efecto del NLL ponderado por `w` y de la union de conjuntos de nombres en filas con golds frasales.
- Docencia y divulgacion: ilustrar como se construye una lente corregida con inicializacion nula y compuerta de regimen sobre un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el NLL gold en validacion en la epoca 4: 4,7491.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base sobre el que se aplique la lente, no del modulo en si.
- GPU recomendadas: no disponible; el perfilado previsto es en NDIF, no en hardware local.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: NDIF (perfilado previsto); vLLM, llama.cpp, Ollama y TGI no son aplicables a este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| speediedan/looped-lens-20261212-gatedb2 | Lente de logits corregida con compuerta | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Lente de logits clasica | Metodo de interpretacion | no aplica | no aplica | no aplica | Implementaciones publicas en la literatura |
| v2 de prismane16 (referencia #176) | Lente corregida | no disponible | no disponible | no disponible | Referenciada en la incidencia #176 |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no debe evaluarse con benchmarks de LLM.
- Dependencia del modelo base: los pesos de la lente solo tienen sentido acoplados al modelo y a la captura de estados concretos con los que se entreno.
- Cobertura limitada de visitas: el entrenamiento se restringio a las visitas 42-47, por lo que el comportamiento fuera de ese rango no esta validado.
- Licencia no especificada: no hay informacion sobre permisos de uso comercial ni sobre restricciones de redistribucion.
- Idiomas no declarados: no procede hablar de soporte multilingue en este artefacto.
- Riesgo de sobreajuste al objetivo gold: el NLL de validacion de 4,7491 es el unico indicador disponible y no hay comparacion con lineas base.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion futura (2026-12-12): conviene verificar la integridad y procedencia del repositorio antes de reutilizarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/speediedan/looped-lens-20261212-gatedb2
- Conjunto de filas de entrenamiento: https://huggingface.co/speediedan/looped-lens-training-rows
- Incidencia del reto Looped Lens #206 (P2-Q76): interpretune/looped-lens-dynamics#206
- Referencia de la v2 de prismane16: interpretune/looped-lens-dynamics#176
- Captura de estados "a la manera de #125": interpretune/looped-lens-dynamics#125
- Infraestructura de perfilado NDIF: https://ndif.us

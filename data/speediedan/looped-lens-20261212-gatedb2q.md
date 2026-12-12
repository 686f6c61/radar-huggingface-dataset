# speediedan/looped-lens-20261212-gatedb2q

## Resumen

Looped Lens 20261212 gatedb2q es un artefacto de interpretabilidad publicado por el usuario speediedan en Hugging Face. No es un modelo de lenguaje generativo entrenado desde cero, sino un modulo de correccion de logits (una variante de "logit lens") disenado para el reto de interpretacion Looped Lens, en concreto para el problema P2-Q76 del repositorio interpretune/looped-lens-dynamics. Su funcion es aproximar la salida final de un modelo subyacente a partir de estados ocultos intermedios, mejorando la lectura de las representaciones internas en cada visita de un modelo con capas repetidas (looped).

Tecnicamente se trata de un mecanismo de correccion gated: en cada visita (coda visit) se aplican correcciones de rango 64 sobre la concatenacion de la representacion normalizada del estado oculto y la de los bloques ya finalizados, mezcladas mediante una compuerta softmax de regimen calculada a partir de la representacion normalizada. La correccion se suma a la normalizacion final del modelo y se decodifica con la propia cabeza del modelo. Cuenta con seis expertos y arranca con correccion nula en la inicializacion.

El interes de este artefacto es acotado: sirve para investigacion en interpretabilidad mecanicista y para perfilado en la infraestructura NDIF, no como modelo de proposito general. El repositorio ocupa 0,1 GB y no declara licencia, idiomas ni pipeline, por lo que su uso esta orientado a reproducir el experimento del reto y a inspeccionar dinamicas internas de modelos con bucles de capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Corrector de logits gated sobre estados ocultos (logit lens corregido); seis expertos con compuerta softmax de regimen y correcciones de rango 64 por visita |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE de lenguaje; los seis expertos forman parte del mecanismo de correccion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,1 GB; la model card no especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modulo implementa una lente de logits corregida para modelos con capas repetidas. En cada visita del bucle, toma el estado oculto h y la representacion de los bloques ya finalizados, aplica normalizacion RMS a ambos, los concatena y aplica correcciones de rango 64 mezcladas por una compuerta softmax de regimen derivada de la representacion normalizada de h. El resultado se suma a la normalizacion final del modelo y se decodifica con la cabeza del propio modelo. La inicializacion parte de correccion cero, de modo que el modulo arranca como una lente de logits estandar y aprende desviaciones.

El entrenamiento usa 88.552 filas del conjunto del issue #137 mas 2.308 filas b2 admitidas (split train, gate_in), procedentes de speediedan/looped-lens-training-rows en la revision b0717556. Tras el filtrado de control exacto quedan 90.860 capturadas, con 86.092 de entrenamiento y 4.524 de hold-out. Los estados se capturaron segun el metodo del issue #125, con semilla 139, cuatro epocas y solo en las visitas 42 a 47. El objetivo es la NLL del conjunto de nombres gold como brazo 1, con los pesos de las filas b2 escalados por 14,2338 para que aporten un cuarto del peso total de la perdida. Se conservo la epoca 4 (fijada antes de leer el ajuste). La NLL gold de hold-out en esa epoca es 4,8653. El perfilado se realizo en NDIF dentro del issue #206.

## Capacidades

- Correccion de lecturas de logits intermedias en modelos con capas repetidas (looped), por visita.
- Mezcla adaptativa por compuerta de regimen sobre representaciones normalizadas.
- Aproximacion de la distribucion de salida final del modelo subyacente a partir de estados ocultos.
- Perfilado por visita en infraestructura NDIF.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues propias.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: permite inspeccionar como evoluciona la prediccion del modelo a lo largo de las visitas del bucle, comparando la lente corregida con la lente estandar para localizar donde se forma la decision.
- Reproduccion del reto Looped Lens P2-Q76: sirve para replicar el experimento del issue #206 y verificar la NLL gold de hold-out reportada (4,8653) sobre el mismo split.
- Analisis de dinamicas de capas repetidas: al aplicar correcciones por visita, facilita estudiar si la informacion se refina o se degrada entre visitas 42 y 47.
- Diagnostico de modelos looped en produccion de investigacion: ayuda a detectar visitas donde la representacion interna diverge de la salida final, util para depurar arquitecturas con pesos compartidos.
- Perfilado en NDIF: el paquete esta preparado para ejecutarse en esa infraestructura y medir coste y comportamiento por visita.
- Base para experimentos de destilacion de lentes: las correcciones de rango 64 y la compuerta de regimen pueden reutilizarse como punto de partida en nuevos objetivos de interpretacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL gold de hold-out (epoca 4) | 4,8653 |
| Filas de entrenamiento | 86.092 |
| Filas de hold-out | 4.524 |
| Epocas | 4 (visitas 42-47) |
| Semilla | 139 |

No se han publicado resultados comparativos con otros metodos de lente de logits en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, pero el modulo opera sobre estados de un modelo subyacente cuyo tamano no se especifica.
- GPU recomendadas: no disponible; el perfilado se realizo en NDIF, sin detallar el hardware.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Lens 20261212 gatedb2q | Corrector de logits gated | no disponible | no disponible | no disponible | Hugging Face (speediedan) |
| Lente de logits estandar | Proyeccion lineal de estados a logits | no disponible | no disponible | no aplica | Metodo publicado en literatura |
| Tuned lens | Lente afin entrenada por capa | no disponible | no disponible | no disponible | Implementaciones publicas |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto de forma autonoma ni debe usarse como tal.
- Depende de un modelo subyacente y de una captura de estados concreta (metodo del issue #125, visitas 42-47); fuera de ese rango su validez no esta documentada.
- La NLL de hold-out (4,8653) es alta en terminos absolutos y no se compara con una linea base en la informacion disponible.
- Sin licencia declarada: no se puede asumir uso comercial permitido.
- Sin idiomas ni pipeline declarados: no hay garantias de comportamiento fuera del experimento original.
- Riesgo de sobreajuste al split y a la semilla 139; la seleccion de epoca se fijo antes de leer el ajuste, lo que reduce pero no elimina el sesgo de seleccion.
- Cero descargas y cero likes: no hay evidencia de validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speediedan/looped-lens-20261212-gatedb2q
- Repositorio del reto: https://github.com/interpretune/looped-lens-dynamics
- Issue del reto P2-Q76: https://github.com/interpretune/looped-lens-dynamics/issues/206
- Dataset de filas de entrenamiento: https://huggingface.co/speediedan/looped-lens-training-rows
- Infraestructura NDIF: https://ndif.us

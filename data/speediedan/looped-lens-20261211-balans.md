# speediedan/looped-lens-20261211-balans

## Resumen

balans_U es un artefacto de interpretabilidad publicado por el usuario speediedan en Hugging Face dentro del desafío Looped Lens (referencia interpretune/looped-lens-dynamics#178, tarea P2-Q69b). No es un modelo de lenguaje generativo, sino una lente afín por visita (per-visit affine lens): un conjunto de mapas de rango completo \(A_v h + b_v\), inicializados a la identidad y entrenados, que se aplican sobre las activaciones del modelo en cada visita del bucle y se decodifican con la propia cabeza de salida del modelo. El paquete no incluye pesos de un LLM base, sino los parámetros de estas lentes.

El propósito del artefacto es experimental: probar si el sesgo de frecuencia de los tokens gold provoca el prior de distractor del mismo tipo observado en los lectores ajustados previamente. Para ello, la "arm a" reweighta las filas de entrenamiento de modo que cada token gold, dentro de su familia, reciba el mismo peso total, preservando los totales por familia. El objetivo de entrenamiento es la NLL del conjunto de nombrado gold, ponderada por ese peso balanceado.

El repositorio es muy pequeño (0,1 GB), no tiene descargas ni likes, y no declara pipeline, licencia ni idiomas. Se empaquetó el 2026-12-11 para perfilado de coda por visita en NDIF. Su relevancia es, por tanto, acotada a la comunidad de interpretabilidad mecanicista que trabaja con arquitecturas en bucle, no a desarrolladores que buscan un modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente afín por visita (mapa de rango completo \(A_v h + b_v\), inicializado a identidad) sobre un modelo en bucle no especificado; sin ruta de bloque |
| Parametros totales | no disponible (no se declara el número de parámetros de las lentes ni del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo ocupa 0,1 GB; no se detalla el formato) |

## Arquitectura y entrenamiento

La lente es un mapa afín de rango completo por cada visita entrenada, es decir, una transformación lineal más un sesgo que se aplica a las activaciones \(h\) del modelo y se decodifica mediante la normalización final y la cabeza del propio modelo. No hay ruta de bloque (block path) en esta variante. Las visitas entrenadas son 27, 29, 36, 38, 39, 43, 44, 45, 46 y 47.

Los datos de entrenamiento provienen del state store de las tareas #125/#137: 88.552 filas, con semilla 139 y 4 épocas. Se mantuvo la época 4 (fijada antes de leer el ajuste). La innovación metodológica es el reweighting de filas de la arm (a): cada token gold dentro de su familia recibe el mismo peso total, preservando los totales por familia. El objetivo es la NLL del conjunto de nombrado gold ponderada por ese peso. La justificación es una compuerta de CPU que detectó líneas de distractor nombrando un token gold del top-50 al 3,72x de la cuota base (R5), lo que motiva probar si el rebalanceo elimina ese prior de mismo tipo. El perfilado se realizó en NDIF.

## Capacidades

- No es un modelo generativo: no produce texto, código ni respuestas.
- Actúa como sonda de interpretabilidad sobre las activaciones de un modelo en bucle en visitas concretas.
- Permite analizar qué tokens gold nombra la lente en cada visita y comparar con la cuota base.
- Sirve para evaluar el efecto del rebalanceo de frecuencia sobre el prior de distractor del mismo tipo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar la lente sobre las activaciones del modelo base en las visitas 27 a 47 para inspeccionar qué tokens gold se nombran y con qué peso, comparando con la línea base.
- Validación de la hipótesis de sesgo de frecuencia: usar la arm (a) para comprobar si el reweighting por familia reduce el prior de distractor del mismo tipo observado a 3,72x la cuota base.
- Reproducción de experimentos: reentrenar o perfilar la lente con la semilla 139 y las 88.552 filas del state store para verificar los resultados de la tarea P2-Q69b.
- Análisis comparativo de arms: contrastar esta lente balanceada con otras variantes del desafío Looped Lens para aislar el efecto del rebalanceo.
- Perfilado en NDIF: ejecutar el paquete en la infraestructura NDIF para obtener curvas de coda por visita.
- Docencia y divulgación: ilustrar cómo se construye y evalúa una lente afín por visita en un modelo en bucle, con un caso concreto de control de sesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la compuerta de CPU con el dato de 3,72x la cuota base para líneas de distractor que nombran un token gold del top-50 (R5), sin tabla comparativa de rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0,1 GB, pero el modelo base sobre el que se aplica la lente no se especifica.
- GPU recomendadas: no disponible; el perfilado se realizó en NDIF, lo que sugiere ejecución en infraestructura remota.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada otras lentes afín por visita comparables con parámetros, contexto y licencia declarados. La referencia más cercana es el resto de arms del desafío Looped Lens (P2-Q69b), pero no se detallan sus especificaciones.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generación, razonamiento ni tareas de producción.
- La licencia no está declarada, por lo que no se puede confirmar el uso comercial.
- El modelo base sobre el que opera la lente no se identifica en la información disponible.
- Los resultados dependen de un state store concreto (#125/#137) y de una semilla fija (139); la reproducibilidad fuera de ese entorno no está garantizada.
- El rebalanceo solo afecta a la arm (a); no se documenta si corrige el prior de distractor en otras arms.
- Riesgo de sobreinterpretación: la lente mide nombrado de tokens gold, no capacidades del modelo subyacente.
- No hay datos de sesgos, alucinación ni cobertura idiomática porque el artefacto no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-balans
- Referencia del desafío: interpretune/looped-lens-dynamics#178 (tarea P2-Q69b)
- Perfilado: NDIF (no se proporciona URL directa)

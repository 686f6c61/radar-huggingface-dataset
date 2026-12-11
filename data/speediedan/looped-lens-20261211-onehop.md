# speediedan/looped-lens-20261211-onehop

## Resumen

`looped-lens-20261211-onehop` (identificado internamente como onehop_U, P2-Q72b) es un artefacto de investigación publicado por el usuario speediedan en Hugging Face. No se trata de un modelo de lenguaje completo, sino de una "lente afín por visita" (per-visit affine lens): un conjunto de mapas lineales de rango completo `A_v h + b_v` que se aplican sobre las activaciones de un modelo base en cada una de sus visitas de bucle, y que se decodifican mediante la propia cabeza de salida del modelo. Forma parte del reto de interpretación Looped Lens (issue #190 del repositorio interpretune/looped-lens-dynamics).

El objetivo concreto de esta variante es comprobar si un lector de coda (coda reader) entrenado únicamente con filas de un solo salto (one-hop) lee mejor las preguntas de un solo salto que el lector dividido de la variante #181. Para ello se entrenaron mapas afines inicializados en la identidad sobre 3.693 filas de un solo salto extraídas del almacén de estados #125/#137, con semilla 139 y 4 épocas en las visitas 43 a 47.

Su relevancia es acotada: es una pieza de un experimento de interpretabilidad mecanicista, no un modelo desplegable. El repositorio ocupa 0,1 GB y no declara licencia, idiomas, pipeline ni resultados de benchmarks. Cualquier uso debe entenderse en el contexto del citado reto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes afines por visita (mapas de rango completo `A_v h + b_v`, inicializados en la identidad) sobre las activaciones de un modelo base, decodificadas por la cabeza del propio modelo |
| Parametros totales | no disponible (el artefacto son los mapas afines entrenados; el tamaño del modelo base no se declara) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,1 GB; la model card no especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto no es un transformer entrenado desde cero, sino un conjunto de lentes de interpretación. Para cada visita entrenada (43, 44, 45, 46 y 47) se aprende un mapa afín de rango completo `A_v h + b_v` que transforma el estado oculto `h` del modelo base y lo pasa por la normalización final y la cabeza de salida del propio modelo. La inicialización es la identidad, de modo que la lente parte del comportamiento nativo del modelo y se desvía de él solo en la medida en que el entrenamiento lo exige. No se utiliza ruta de bloques (no block path).

Los datos de entrenamiento son exclusivamente las filas de un solo salto del conjunto #137: 3.693 de las 88.552 filas del almacén de estados #125/#137, con el gold normalizado igual a la respuesta final. La composición es 2.388 filas mostfreq, 1.303 handoff y 2 hop3. Se entrenó con semilla 139 durante 4 épocas, manteniendo la época 4 (fijada en la preregistración de #190 antes de leer el ajuste). El objetivo es la NLL del conjunto de nombres gold, ponderada por el peso `w` de cada fila. La NLL gold de validación cayó de 10,20 en la época 1 a 2,52 en la época 4 para las visitas 43 a 47. El perfilado sobre pf1/practice se realizó mediante lecturas NDIF.

## Capacidades

- No es un modelo generativo: no produce texto, código ni respuestas de forma autónoma.
- Proporciona lecturas interpretativas de las activaciones internas del modelo base en las visitas 43 a 47.
- Decodifica estados ocultos mediante la cabeza del propio modelo base, sin cabeza auxiliar independiente.
- Diseñado específicamente para evaluar la lectura de preguntas de un solo salto (formas de los datasets B y D).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: perfilado por visita sobre NDIF; sin modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar la lente sobre las activaciones del modelo base en cada visita para inspeccionar qué información codifica el estado oculto en tareas de un solo salto.
- Reproducción del experimento P2-Q72b: comparar la lectura de esta lente one-hop con la del lector dividido de #181 sobre los mismos conjuntos de evaluación.
- Perfilado de coda en NDIF: ejecutar las lecturas remotas descritas en el issue #190 para caracterizar el comportamiento de la coda del modelo.
- Validación de hipótesis sobre datos de entrenamiento: comprobar si restringir el entrenamiento a filas one-hop mejora la lectura de preguntas one-hop, midiendo la NLL gold en validación.
- Auditoría de estados internos: usar los mapas afines para detectar en qué visitas el modelo representa la respuesta final frente a representaciones intermedias.
- Base para experimentos derivados: servir de punto de partida para entrenar lentes con otras composiciones de datos (mostfreq, handoff, hop3) y comparar curvas de NLL.

## Benchmarks y rendimiento

| Metrica | Epoca 1 | Epoca 4 |
|---|---|---|
| NLL gold de validacion (visitas 43-47) | 10,20 | 2,52 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base sobre el que se apliquen las lentes, que no se especifica.
- GPU recomendadas: no disponible por la misma razón; el perfilado se realizó mediante lecturas NDIF, lo que sugiere ejecución remota sobre infraestructura del modelo base.
- Compatibilidad con GPU de consumo: no determinable sin conocer el modelo base.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el artefacto se usa con el framework de interpretación del reto Looped Lens y con NDIF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Datos de entrenamiento | Visitas | NLL gold (epoca 4) | Licencia |
|---|---|---|---|---|---|
| onehop_U (este) | Lente afín identidad por visita | 3.693 filas one-hop (#137) | 43-47 | 2,52 | no disponible |
| #181 split reader | Lector dividido | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con otras alternativas fuera del reto Looped Lens.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.
- Sesgos conocidos: el entrenamiento se limita a 3.693 filas one-hop, con fuerte predominio de mostfreq (2.388) sobre handoff (1.303) y hop3 (2), lo que puede sesgar la lente hacia ese tipo de filas.
- Riesgo de sobreajuste a las visitas 43-47 y a la semilla 139; no se reportan métricas de generalización fuera de ese rango.
- La NLL de validación de 2,52 no equivale a precisión de respuesta; no se publican métricas de exactitud.
- Licencia no declarada: no hay autorización explícita para uso comercial.
- Idiomas y contexto no declarados; cualquier uso multilingüe o de contexto largo queda fuera de lo documentado.
- El artefacto depende de un modelo base no identificado en la model card; sin él, las lentes no son utilizables.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-onehop
- Repositorio del reto: https://github.com/interpretune/looped-lens-dynamics (issue #190, P2-Q72b)
- Referencias internas citadas en la model card: issues #125, #137, #181 y #190 del repositorio anterior.

# speediedan/looped-lens-20261211-gate

## Resumen

`speediedan/looped-lens-20261211-gate` no es un modelo de lenguaje generativo, sino una lente ajustada (*fitted lens*) de tipo block-path para el reto de interpretabilidad Looped Lens (interpretune/looped-lens-dynamics, issues #162 y #171). Su funcion es mapear los estados ocultos intermedios de un transformer con bucles (visitas repetidas a los mismos bloques) hasta el espacio del `lm_head`, de modo que se pueda leer una prediccion de token en cada visita individual del bucle, no solo en la salida final.

La lente implementa la formula `lm_head(norm(A_v h + b_v + U (g_v * (D x_v + d) + c_v)))`, donde `x_v` concatena las representaciones normalizadas de los bloques completados en la visita `v`. Los terminos `A_v, b_v` son mapas congelados `ident_U` tomados de #137 y la ruta FiLM (`U, g_v, D, d, c_v`) corresponde al estado de la epoca 4 del ajuste de #162, entrenado con una KL hacia la lectura de `ident_U` cuando su top-1 ya cae en el conjunto de etiquetas validas y con NLL sobre la etiqueta gold en el resto. La lente es *label-free* en inferencia: la etiqueta solo se usa durante el entrenamiento.

El repositorio ocupa 0,6 GB y contiene pesos `bf16` para `A`/`b` y tensores FiLM en `fp32` para las 48 visitas. El autor declara explicitamente que el resultado del ajuste es "NO CANDIDATE" bajo el criterio P2-R3 (proxy fresco de 0,3428 en su lista de diez visitas y trackchat P2-R1 no cumplido), por lo que debe tratarse como un artefacto de investigacion y no como una mejora validada del interprete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente lineal/FiLM sobre estados ocultos de un transformer con bucles (block-path lens); no es un modelo base |
| Parametros totales | no disponible (repo de 0,6 GB con `A`/`b` en `bf16` y tensores FiLM en `fp32` para 48 visitas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos empaquetados en `bf16` y `fp32`) |
| Idiomas soportados | no disponible (los datos de entrenamiento incluyen principalmente ingles; no se declara cobertura multilingue) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (estado `resid_g_e4.pt` del ajuste #162 y tensores `A`/`b` de #137) |

## Arquitectura y entrenamiento

La lente proyecta el estado oculto `h` de la visita actual y las representaciones normalizadas `s_1..s_4` de los bloques completados en esa visita (`x_v = [rmsn(h); rmsn(s_1); ...; rmsn(s_4)]`) mediante una ruta residual con mapas congelados `A_v, b_v` (identidad `ident_U` de #137) mas una ruta FiLM condicionada por la visita: `U (g_v * (D x_v + d) + c_v)`. La salida se normaliza y se pasa por el `lm_head` del modelo base, reproduciendo el formato block-lens del runner del reto. Los tensores FiLM se mantienen en `fp32` y los mapas `A`/`b` en `bf16`, tal como los guardo el ajuste.

El entrenamiento usa las 88.552 filas de #137 (84.122 de entrenamiento y 4.430 de hold-out) procedentes del almacen de estados de #125/#137, con semilla 139 y 4 epocas. La funcion de perdida combina una KL hacia la lectura de `ident_U` cuando su top-1 ya pertenece al conjunto de nombres gold, y NLL sobre la etiqueta gold en el resto de casos. Las filas de texto cubren 31 familias de preguntas (aritmetica, comparaciones, calendario, seguimiento, listas, relaciones LRE, TwoHopFact, GSM8K, MuSiQue, MQuAKE, Hopping Too Late, TriviaQA, Natural Questions, ProPara, Concepticon, NorthEuraLex, etc.) y se conservan independientemente de si el modelo base las acierta. No se uso ninguna pregunta del reto para entrenar.

## Capacidades

- Lectura por visita de la prediccion de token de un transformer con bucles, mediante el `lm_head` del modelo base.
- Aplicable a las 48 visitas empaquetadas en el repositorio.
- Inferencia *label-free*: no requiere etiquetas en tiempo de ejecucion.
- Compatible con el formato block-lens del runner del reto Looped Lens.
- No genera texto por si misma: es un modulo de interpretabilidad que se acopla a un modelo base.
- No soporta tool calling, agentes, vision ni audio.
- No se declaran capacidades multilingues especificas.

## Casos de uso

- Perfilado por visita en NDIF: cargar los tensores empaquetados y ejecutar la lente sobre las 48 visitas para obtener la distribucion de prediccion en cada paso del bucle (issue #171, P2-Q66e).
- Analisis de dinamica de bucles: comparar la lectura de la lente FiLM con la de `ident_U` en cada visita para detectar en que iteracion converge o diverge la representacion.
- Investigacion de interpretabilidad mecanicista: usar las filas de 31 familias (TwoHopFact, LRE, MuSiQue, MQuAKE, Hopping Too Late) como sondas controladas para estudiar como el modelo resuelve composicion y saltos multi-hop.
- Reproduccion de experimentos: el paquete incluye semilla, numero de epocas y particiones de train/hold-out, lo que permite replicar el ajuste de la epoca 4 y verificar el proxy de 0,3428.
- Evaluacion de lentes alternativas: servir como linea base frente a otras lentes del reto bajo el criterio P2-R3 y el proxy `pair_v2`.
- Auditoria de sesgos de lectura: al conservar filas que el modelo base falla, la lente permite estudiar si la lectura por visita anticipa errores antes de la salida final.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Proxy fresco `pair_v2` (lista de diez visitas) | 0,3428 |
| Criterio P2-R3 | NO CANDIDATE |
| Trackchat P2-R1 | no cumplido |
| Filas de entrenamiento / hold-out | 84.122 / 4.430 (total 88.552) |
| Epocas | 4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el unico dato de rendimiento es el proxy `pair_v2` del reto.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 0,6 GB; la lente se suma a la memoria del modelo base sobre el que se aplique, que no se especifica.
- GPU recomendadas: no disponible; el perfilado esta pensado para ejecutarse en NDIF.
- GPU de consumo: no disponible.
- Despliegue: no es un modelo servible con vLLM, llama.cpp, Ollama ni TGI; se carga como estado `.pt` en un entorno de investigacion (por ejemplo, el runner del reto Looped Lens).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `speediedan/looped-lens-20261211-gate` | Lente block-path FiLM | no disponible (0,6 GB) | no disponible | proxy `pair_v2` 0,3428; NO CANDIDATE | no disponible | Hugging Face |
| `ident_U` (#137) | Lente identidad base | no disponible | no disponible | referencia del ajuste | no disponible | interna al reto |
| Otras lentes del reto Looped Lens | Lentes block-path | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de modelos comparables fuera del propio reto; la comparativa se limita a las variantes citadas en la model card.

## Limitaciones y advertencias

- El autor marca el ajuste como "NO CANDIDATE" bajo P2-R3 y no cumple el trackchat P2-R1: no debe presentarse como una lente validada.
- Es un artefacto de investigacion sin pipeline declarado, sin licencia explicita y sin idiomas declarados; el uso comercial no esta autorizado de forma clara.
- Depende de un modelo base y de un formato de estados concretos (block-lens del runner del reto); no es portable a otros modelos sin reajuste.
- Las filas de trivia de dominio abierto usan como etiqueta la primera palabra de respuesta del propio modelo, lo que introduce circularidad en esa parte del entrenamiento.
- El entrenamiento usa la etiqueta gold en la perdida (aunque no en inferencia), por lo que el proxy puede estar optimistamente sesgado respecto a un uso completamente no supervisado.
- Los datos de entrenamiento provienen de multiples fuentes con licencias distintas (CC0, MIT, CC BY 4.0, CC BY-SA 3.0/4.0, Apache 2.0); la redistribucion debe respetar cada una.
- No hay garantia de que la lectura por visita sea fiel al `lm_head` fuera de las 48 visitas empaquetadas.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-gate
- TwoHopFact (arXiv:2402.16837): https://arxiv.org/abs/2402.16837
- GSM8K (arXiv:2110.14168): https://arxiv.org/abs/2110.14168
- Hopping Too Late (arXiv:2406.12775): https://arxiv.org/abs/2406.12775
- Repositorio del reto (issue #162): https://github.com/interpretune/looped-lens-dynamics/issues/162

# speediedan/looped-lens-20261211-pen1

## Resumen

`speediedan/looped-lens-20261211-pen1` es un artefacto de interpretabilidad, no un modelo de lenguaje generativo al uso. Se trata de una "lens" (sonda ajustada) para el reto Looped Lens interpretation challenge (interpretune/looped-lens-dynamics, issue #172, pregunta P2-Q67), empaquetada para su perfilado por visita en NDIF. Su funcion es aproximar la lectura de un modelo base subyacente en cada visita de un bloque, mapeando el estado oculto `h` y las representaciones de los bloques completados (`s_1` a `s_4`) hasta la salida de `lm_head`.

La lens aplica una ruta FiLM sobre los mapas congelados `ident_U` (`A_v, b_v`) y combina una penalizacion sobre candidatos distractores durante el ajuste. El repositorio ocupa 0,6 GB y contiene tensores en bf16 (A/b) y fp32 (tensores FiLM) para las 48 visitas. No se publican datos de licencia, idiomas ni pipeline, y el modelo no esta pensado para inferencia generativa directa, sino para analisis mecanistico de la dinamica interna de un transformer con bloques en bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda (lens) FiLM sobre mapas congelados `ident_U`, con lectura via `lm_head(norm(A_v h + b_v + U (g_v * (D x_v + d) + c_v)))` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 para A/b y fp32 para tensores FiLM) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos del repositorio en bf16 y fp32) |

## Arquitectura y entrenamiento

La lens toma como entrada el estado oculto `h` de una visita y las representaciones `s_1` a `s_4` de los bloques ya completados en esa visita, normalizadas con RMSNorm (`x_v = [rmsn(h); rmsn(s_1); ...; rmsn(s_4)]`). Sobre esa concatenacion aplica una transformacion FiLM (`g_v * (D x_v + d) + c_v`) que se suma a la ruta congelada `A_v h + b_v` procedente de `ident_U` (issue #137). La salida pasa por `norm` y `lm_head` para producir logits.

El entrenamiento parte de las 88.552 filas del almacen de estados de #125/#137 (84.122 de entrenamiento y 4.430 de hold-out), con semilla 139 y 4 epocas. La funcion de perdida combina el NLL de la respuesta correcta, 4 veces la KL entre la lectura de `ident_U` y la de la lens, y 1 vez una penalizacion de candidatos del mismo tipo: logsumexp de los logits de la lens sobre los tokens de nombrado del gold unidos a los de sus distractores, menos el logsumexp sobre los tokens del gold. El estado conservado es `resid_p1_e4`, seleccionado con el proxy `pair_v2` (valor 0,1926). No se uso ninguna pregunta del reto para entrenar.

## Capacidades

- Aproximacion de la lectura de `lm_head` en cada visita de un bloque en bucle, con 48 visitas empaquetadas.
- Perfilado por visita en NDIF (issue #172, P2-Q67).
- Evaluacion de preguntas de texto de 31 familias (aritmetica, comparaciones, pasos de calendario, tracking, listas, relaciones, trivia, etc.).
- Soporte para analisis de atribucion y comparacion entre la lectura de la lens y la de `ident_U`.
- No es un modelo generativo: no se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Analisis mecanistico de un transformer con bloques en bucle: la lens permite inspeccionar que informacion esta disponible en `lm_head` en cada visita, comparando la lectura de la lens con la de `ident_U` para localizar cuando emerge la respuesta.
- Investigacion de atribucion de respuestas: al exponer los logits por visita, se puede rastrear en que visita concreta el modelo base "decide" el token de respuesta en tareas de aritmetica o comparacion.
- Evaluacion de fidelidad de interpretaciones: la penalizacion sobre candidatos distractores permite medir si la lens discrimina entre la respuesta gold y opciones plausibles del mismo tipo.
- Reproduccion de experimentos del reto: el empaquetado de las 48 visitas y la seleccion por proxy `pair_v2` facilitan replicar el perfilado en NDIF.
- Estudio de sesgos de lectura en dominios especificos: las 31 familias de preguntas permiten comparar el comportamiento de la lens en trivia, relaciones LRE, misspellings o cadenas de dos saltos.
- Diagnostico de alineacion entre lecturas: la KL entre `ident_U` y la lens cuantifica cuanto se desvia la sonda ajustada del mapa congelado, util para depurar mapas de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico es el valor del proxy de seleccion `pair_v2` (0,1926) sobre el split de seleccion.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,6 GB, por lo que la inferencia de la lens cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible; el perfilado se realizo en NDIF, por lo que se asume acceso a infraestructura remota.
- Cabe en GPU consumer: si, dado el tamano del repositorio (0,6 GB), aunque el modelo base subyacente sobre el que se aplica la lens no se especifica.
- Opciones de despliegue: no disponible; el artefacto esta pensado para perfilado en NDIF, no para servidores de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada otras lenses comparables del mismo reto ni alternativas publicadas con las que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para producir texto, codigo ni respuestas a usuarios finales.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion.
- Idiomas no disponibles: no se documenta cobertura linguistica.
- La lens esta ajustada a un modelo base y a un almacen de estados concretos (#125/#137); su validez fuera de ese contexto no esta garantizada.
- El proxy de seleccion `pair_v2` (0,1926) es una metrica interna del reto, no un benchmark estandar, por lo que no es comparable con MMLU, HumanEval u otros.
- Riesgo de sobreajuste a las 31 familias de preguntas de entrenamiento; no se uso ninguna pregunta del reto, pero la generalizacion a otras tareas no esta medida.
- Dependencia de NDIF para el perfilado por visita; no se documenta un flujo de ejecucion local.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-pen1
- Reto Looped Lens interpretation challenge (issue #172, P2-Q67): interpretune/looped-lens-dynamics#172 (referenciado en la model card)
- Mapas congelados `ident_U` (issue #137): interpretune/looped-lens-dynamics#137 (referenciado en la model card)
- Almacen de estados (#125/#137): referenciado en la model card
- TwoHopFact (Yang et al., ACL 2024): arXiv:2402.16837
- GSM8K (Cobbe et al.): arXiv:2110.14168
- Hopping Too Late (Biran et al., EMNLP 2024): arXiv:2406.12775

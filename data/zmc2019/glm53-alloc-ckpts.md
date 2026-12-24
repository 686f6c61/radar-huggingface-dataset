# ZMC2019/glm53-alloc-ckpts

## Resumen

`ZMC2019/glm53-alloc-ckpts` es una coleccion de checkpoints comprimidos del modelo `zai-org/GLM-5.3-Flash`, un modelo MoE de gran escala con al menos 288 expertos por capa (dato deducible de la descripcion de la capa MTP) publicado por el usuario ZMC2019. Los pesos se derivan de los pesos oficiales en FP8 y se cuantizan con el formato propietario `glm_tcq`, que combina cuantizacion con codigos trellis al estilo QTIP (trellis de desplazamiento de bits con L = 12 estados) y LUTs gaussianas aleatorias almacenadas en el `config.json`.

La linea principal es `alloc72v3kd/` (72,0 GB de tensores mas 1,27 GB de embedding en bf16), que aplica una asignacion no uniforme de bits por modulo (1,0 a 4,0 bpw por experto, 6 bpw en todas las lineales de atencion) y una destilacion con codigos congelados hacia el modelo FP8. El interes practico radica en que el checkpoint comprimido reduce la huella de memoria hasta 72 GB con una divergencia KL de 0,0656 frente al FP8 original (mejora del 49,9% sobre la referencia uniforme), lo que permite servir el modelo en un nodo de 4 GPU de 24 GB con un patch de sglang incluido en el repo.

El repositorio incluye tambien variantes de control (`alloc63`, `base`, `alt`, `mix`), estados de prefijo FP8 (`prefix/`), scripts de entrenamiento (`training/`) y un parche de servicio (`serving/`). La licencia es MIT y el tamano total del repo es de 393,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basado en GLM-5.3-Flash); la capa MTP es una capa MoE completa de 288 expertos, lo que indica al menos 288 expertos por capa en el modelo base |
| Parametros totales | No disponible (el repo almacena 72,0 GB + 1,27 GB en bf16 en la variante principal) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (la validacion de destilacion usa contextos de hasta 24k tokens) |
| Tipos de cuantizacion | TCQ trellis-coded (formato `glm_tcq`): expertos enrutados 1,0–4,0 bpw (media 1,706 bpw); lineales de atencion 6 bpw; MLPs compartidos/densos 3–6 bpw; embedding y lm_head en bf16 exacto |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizacion TCQ con codebooks en `config.json`); checkpoints auxiliares en `.pt` |

## Arquitectura y entrenamiento

El modelo base es GLM-5.3-Flash de `zai-org`, una arquitectura MoE. Los checkpoints derivados aplican una cuantizacion por modulo distinta en funcion de la sensitividad medida: cada experto enrutado recibe entre 1,0 y 4,0 bpw (media ponderada 2:1 entre w13 y w2 de 1,706 bpw en `alloc72v3`), todas las lineales de atencion se fijan a 6 bpw y los MLPs compartidos/densos se asignan entre 3 y 6 bpw. El embedding (bf16) queda fuera del presupuesto total de bytes; el lm_head tambien es bf16 exacto.

En `alloc72v3` se mide que la atencion vale aproximadamente 3 veces mas KL por byte que la asignacion basada en RD asumia: con toda la atencion exacta la KL mejora un 11,3% (o_proj sola, 5,6%). 6 bpw es el optimo para atencion: a 8 bpw solo se gana 0,2% por +0,47 GB, y a 5 bpw se pierde 2,0% por -0,76 GB.

`alloc72v3kd` anade destilacion de conocimiento con codigos congelados: se entrenan solo 140M parametros continuos (escalas por fila, vectores de signo de rotacion, pesos de RMSNorm y parametros mHC) contra la KL de vocabulario completo del modelo FP8, usando trayectorias generadas por FP8 (unos 0,4M tokens, contexto hasta 24k) y un coste de aproximadamente 4 horas-nodo en un nodo de 4 x A5000. Resultado: KL de validacion -10,7% frente a `alloc72v3`. Los codigos trellis no cambian, por lo que el tamano y los kernels de inferencia son identicos. Los vectores de signo entrenados se guardan en fp16 en lugar de int8 (+2 MB). La capa MTP (capa 45, MoE de 288 expertos mas eh_proj, enorm y hnorm) no esta incluida en ningun checkpoint y se comprimira por separado para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento: el modelo base GLM-5.3-Flash se evalua con trayectorias largas de razonamiento y codigo, lo que indica capacidad de cadena de pensamiento extendida.
- Generacion de codigo: el conjunto de evaluacion incluye trayectorias de codificacion model-generated; la destilacion se ajusta a esas trayectorias.
- Plantilla de chat: usa la plantilla de chat de GLM-5.3 con linea de sistema de esfuerzo de razonamiento (`Reasoning Effort:`).
- Estados de prefijo FP8 (`prefix/prefix_states.pt`): precacheado de la entrada de atencion de cada capa para los 8 tokens iniciales `[gMASK]<sop><|system|>Reasoning Effort:`, que acelera el arranque de cada peticion.
- Decodificacion especulativa: prevista mediante la capa MTP (no incluida en estos checkpoints).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Servicio de inferencia de bajo presupuesto en un solo nodo: desplegar `alloc72v3kd` en 4 GPU de 24 GB (por ejemplo, 4 x A5000) con el patch de sglang incluido en `serving/`; para equipos que no pueden dedicar 8 x H100 al modelo FP8 completo, esta es la ruta de produccion documentada por el autor.
- Razonamiento y codigo sobre trayectorias largas: el modelo base se evalua en trayectorias generadas de razonamiento y codigo con contextos de hasta 24k tokens, por lo que es adecuado para asistencia de programacion con contexto de repositorio.
- Evaluacion de tecnicas de cuantizacion (investigacion): el repo incluye las variantes `base`, `alloc63`, `alt` y `mix` junto con las tablas de KL por configuracion, lo que convierte este repo en un banco de pruebas reproducible para estudios de asignacion de bits por modulo.
- Reduccion de costes de memoria en segundo plano: colocar el embedding bf16 en el lado CPU (el diseno de `alloc72v3` lo deja fuera del presupuesto de GPU) para reservar los 24 GB por GPU a los tensores cuantizados.
- Despliegue con precacheado de sistema: reutilizar `prefix/prefix_states.pt` para evitar recalcular las primeras 8 posiciones en cada peticion cuando se usa la plantilla de chat con esfuerzo de razonamiento configurado.
- Ajuste fino ligero de parametros continuos: los scripts en `training/` muestran como destilar solo los 140M parametros continuos con codigos congelados, util para adaptar la asignacion a otro conjunto de datos sin recomprimir los codigos.
- Pruebas de decodificacion especulativa: cuando se publique la compresion de la capa MTP (capa 45), estos checkpoints pueden servir como modelo objetivo para la decodificacion especulativa.

## Benchmarks y rendimiento

Calidad medida como KL(FP8 ‖ estudiante) sobre tokens generados por el modelo en trayectorias largas de razonamiento y codigo.

Filas de sensitividad (64 filas, 1,1M tokens, usadas para ajustar la asignacion):

| Variante | Gen KL | vs base | IC 95% |
|---|---|---|---|
| base | 0,1439 | — | — |
| alloc63 | 0,1073 | −25,4% | [−30%, −21%] |
| alloc72 | 0,0849 | −41,0% | [−49%, −34%] |
| alloc72v3 | 0,0789 | −45,2% | — |
| alloc72v3 + prefix states | 0,0780 | −45,8% | — |
| alloc72v3kd | 0,0708 | −50,8% | — |
| alloc72v3kd + prefix states | 0,0701 | −51,3% | — |

Filas de validacion no vistas (116 filas, 2,14M tokens generados):

| Variante | Gen KL | vs base | IC 95% | Top-1 vs FP8 |
|---|---|---|---|---|
| v4 (mezcla 4/2 bits anterior) | 0,1992 | +52,2% | [+39%, +67%] | 0,882 |
| base | 0,1310 | — | — | 0,900 |
| alloc63 | 0,0998 | −23,8% | [−27%, −21%] | 0,916 |
| alloc72 | 0,0784 | −40,1% | [−45%, −36%] | 0,926 |
| alloc72v3 | 0,0734 | −43,9% | — | 0,929 |
| alloc72v3 + prefix states | 0,0726 | −44,6% | — | 0,930 |
| alloc72v3kd | 0,0656 | −49,9% | — | 0,933 |

Comprobacion greedy (argmax offline en la ultima posicion igual al token greedy del servidor): alloc72 121/121, alloc63 120/121, alloc72v3kd 120/121.

No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 72,0 GB de tensores en `alloc72v3kd` mas 1,27 GB de embedding bf16; el embedding puede alojarse en el lado CPU, lo que reduce la VRAM a unos 72 GB mas overhead de activaciones.
- GPU recomendadas: el autor documenta un nodo de 4 x 24 GB (por ejemplo, 4 x RTX A5000) con un patch de sglang incluido en `serving/`. El modelo FP8 original requeria mucha mas capacidad.
- GPU de consumo: no cabe en una unica GPU de consumo de 24 GB; si en un nodo de 4 GPU de 24 GB, o en configuraciones como 2 x 48 GB o 1 x 80 GB si el pipeline de servicio lo permite (no documentado).
- Despliegue: sglang con el patch del repositorio; llama.cpp, Ollama y TGI no estan documentados para el formato `glm_tcq` porque requiere kernels especificos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay en la informacion proporcionada modelos comparables en la misma categoria (checkpoints cuantizados de GLM-5.3-Flash) con los que contrastar parametros, contexto y rendimiento. El propio repositorio oficia de comparativa interna entre variantes (ver tabla de calidad). Frente al modelo FP8 original, la variante `alloc72v3kd` reduce el almacenamiento a 72 GB con una KL de 0,0656 y una tasa de coincidencia top-1 del 93,3%.

## Limitaciones y advertencias

- Estadisticas de adopcion nulas: 0 descargas y 0 likes en el momento de la consulta; es una publicacion experimental de un autor individual, no un checkpoint oficial de `zai-org`.
- La capa MTP no esta incluida; sin ella no hay decodificacion especulativa en estos checkpoints.
- La comprobacion greedy falla 1 de 121 veces frente al FP8 en `alloc72v3kd` y `alloc63` (121/121 solo en `alloc72`); diferencias de 1 token pueden propagarse en generaciones largas.
- Las metricas de calidad se miden como KL frente a FP8 sobre trayectorias generadas por el modelo; no son resultados de benchmarks academicos y no garantizan paridad en tareas fuera de ese dominio.
- El formato `glm_tcq` requiere kernels y un parche de sglang propio; no es compatible con vLLM, llama.cpp, Ollama ni TGI sin adaptacion.
- La asignacion de bits se ajusto con 64 filas de sensitividad; generalizacion a otros dominios o idiomas no esta validada (los idiomas soportados no se declaran).
- No se documentan sesgos ni riesgos de alucinacion especificos; al ser un checkpoint cuantizado del modelo base, hereda los del modelo GLM-5.3-Flash, no descritos en la informacion disponible.
- Licencia MIT en el repositorio; la licencia y condiciones del modelo base GLM-5.3-Flash deben verificarse antes de uso comercial en produccion.
- La cuantizacion extrema (1,0 bpw en algunos expertos) implica posible perdida de capacidad en modulos concretos; el desglose por modulo puede consultarse en `alloc72v3`, pero el impacto por tarea no esta medido.

## Enlaces

- Hugging Face: https://huggingface.co/ZMC2019/glm53-alloc-ckpts
- Repositorio de servicio (patch de sglang y script de lanzamiento): `serving/` dentro del repo
- Codigo de destilacion: `training/` dentro del repo
- Estados de prefijo FP8: `prefix/prefix_states.pt` dentro del repo
- Modelo base: zai-org/GLM-5.3-Flash (enlace directo no proporcionado en la informacion disponible)
- No se han encontrado otros enlaces relevantes en la busqueda web; los resultados devueltos se refieren a una pelicula y no guardan relacion con el modelo.

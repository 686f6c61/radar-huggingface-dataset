# yongxiao1012/DiffTiming-checkpoints

## Resumen

DiffTiming-checkpoints es el repositorio de pesos (checkpoints) del proyecto DiffTiming, un sistema de prediccion de timing fisico para diseno de circuitos integrados (EDA / VLSI) que combina modelos graficos (GNN) con difusion condicionada por fisica. Lo publica el usuario yongxiao1012 en Hugging Face y se apoya en los conjuntos de datos abiertos CircuitNet-N14 y CircuitNet-N28 y en el framework de difusion latente condicional CLDRoute.

El repositorio no contiene un modelo generativo de texto, sino un conjunto de 326 ficheros `.pt` (2,98 GiB) repartidos en dos bloques: 19 checkpoints de preentrenamiento (VAE, LDM y SupCond, mas mapas de riesgo de fase 4) y 307 checkpoints de tareas downstream (baselines, ablaciones, validacion cruzada 3-fold, LOFO y cierres experimentales de las fases 5 y 6). El repo completo ocupa 3,2 GB.

Es relevante ahora porque empaqueta de forma deduplicada y verificable (con `SHA256SUMS.txt` y `CHECKPOINT_INDEX.json`) todo el material experimental de un pipeline de prediccion de timing para nodos de 14 nm y 28 nm, lo que permite reproducir y comparar resultados sin duplicar los pesos base de CLDRoute.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente condicionada (VAE + LDM) con codificador grafico (GNN) condicionado por fisica; segun los tags: diffusion y gnn |
| Parametros totales | no disponible (el repositorio distribuye 326 ficheros `.pt`; se indica el tamano en GiB, no el numero de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en PyTorch `.pt` (float nativo del checkpoint) |
| Idiomas soportados | no disponibles (aplicacion no linguistica: datos de diseno fisico VLSI) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt`, con `SHA256SUMS.txt` para integridad y `CHECKPOINT_INDEX.json` con metadatos estructurados |

## Arquitectura y entrenamiento

Segun la model card, DiffTiming es un sistema de prediccion de timing condicionado por difusion y consciente de la fisica (physics-aware diffusion-conditioned graph timing prediction) evaluado sobre CircuitNet-N14 y CircuitNet-N28. El pipeline se compone de un VAE, un modelo de difusion latente (LDM) y un modulo de condicionamiento supervisado (SupCond), preentrenados y posteriormente ajustados para tareas downstream. El repositorio no duplica los checkpoints base de 10K de N14/N28 de CLDRoute (`kiranthorat/CLDRoute`), que se referencian externamente.

Los datos de entrenamiento derivan de CircuitNet, con caracteristicas derivadas, datos de congestion de islas en N28 y particiones (splits) publicados en el dataset complementario `yongxiao1012/DiffTiming-dataset`. Los checkpoints de preentrenamiento cubren N14 matched-4688 (VAE, LDM, SupCond), N28 en validacion cruzada 3-fold de islas con criterio doble estricto (`zero-riscy-a`, `RISCY-a`, `RISCY-FPU-a`) y la fase 4 de mapas de riesgo (VAE, LDM). Los 307 checkpoints downstream son pesos `checkpoint_best.pt` de las fases 5 y 6: conjunto Full-5069 V2, baselines externos, fases B/C, curvas de eficiencia de datos P2-1 (256, 512, 1024 y 2048), remuestreos balanceados (`draw_r1` y `draw_r2`), CV 3-fold de islas en N28, N28 LOFO, cierre ICCAD de Step 6 (ablacion espacial 2x2, controles from-scratch de 11 canales, multi-seed de `SupCond_100ep` y `LDM_4688`) y ablaciones adicionales. La model card indica que todas las suites planificadas estan completas, sin ejecuciones pendientes. No se detalla el numero de tokens, la composicion exacta del dataset ni el uso de RLHF o DPO, que no aplican a este dominio.

## Capacidades

- Prediccion de timing fisico para circuitos integrados sobre los nodos CircuitNet-N14 y CircuitNet-N28.
- Modelado con difusion latente condicionada (VAE + LDM) junto con condicionamiento supervisado (SupCond).
- Uso de representaciones graficas (GNN) para capturar estructura topologica del diseno fisico.
- Generacion de mapas de riesgo (fase 4) y estimacion de congestion de islas en N28.
- Soporte de tareas downstream con pesos especificos por experimento (baselines, ablaciones, validacion cruzada y eficiencia de datos).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Prediccion temprana de timing en flujo de diseno fisico VLSI: usar los checkpoints de `pretrain/n14_matched4688` y `downstream/n14_5069_unified_v2` para estimar timing antes del cierre de layout y reducir iteraciones de signoff.
- Comparativa de baselines en investigacion EDA: los pesos de `downstream/n14_256_baselines`, `step3_p0_2_full5069_baselines` y `step5_p0_closure` permiten reproducir baselines con las mismas particiones y medir mejoras de DiffTiming de forma justa.
- Validacion con divisiones equilibradas de datos: los remuestreos `draw_r1` y `draw_r2` sirven para estimar la varianza del rendimiento en funcion de la particion de entrenamiento.
- Estudio de eficiencia de datos: las curvas P2-1 con 256, 512, 1024 y 2048 muestras permiten analizar como escala la calidad de prediccion con pocos datos etiquetados en un nodo dado.
- Validacion cruzada entre disenos en N28: los checkpoints `n28_island_*` (zero-riscy-a, RISCY-a, RISCY-FPU-a) permiten evaluar generalizacion entre nucleos RISC-V mediante 3-fold y LOFO.
- Reproduccion de ablaciones espaciales y controles: los pesos de `step6_iccad_closure/p0_2x2_spatial_runs` y `p0_11ch_runs` permiten verificar la contribucion de las componentes espaciales y de los controles de 11 canales entrenados desde cero.
- Integracion en pipelines de evaluacion automatizada: al estar indexados en `CHECKPOINT_INDEX.json` y verificables con `SHA256SUMS.txt`, los pesos pueden cargarse en scripts de evaluacion en lotes con trazabilidad de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanos de repositorio por bloque: 19 checkpoints de preentrenamiento suman 2,33 GiB (el mayor bloque, `pretrain/n14_matched4688`, con 1,09 GiB) y los 307 checkpoints downstream suman 666,59 MiB (el mayor, `step4_p2_1_data_efficiency`, con 144,46 MiB).
- El disco necesario para descargar y verificar el repositorio completo es de aproximadamente 3,2 GB, mas el espacio para `SHA256SUMS.txt` y la expansion temporal durante la verificacion.
- No se especifican requisitos de VRAM para inferencia ni la GPU recomendada (A100, H100, RTX 4090 u otras); el sistema es un conjunto de modelos de difusion con VAE y GNN, por lo que se asume soporte CUDA de PyTorch, pero el dato no esta publicado.
- No hay informacion sobre si cabe en GPU de consumo ni en cuales.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI no son aplicables a este tipo de checkpoints); la carga se realiza con PyTorch segun el campo `library_name: pytorch`.
- No se conocen latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| DiffTiming-checkpoints | Difusion + GNN para prediccion de timing VLSI (CircuitNet N14/N28) | Apache 2.0 | Hugging Face (`yongxiao1012/DiffTiming-checkpoints`) | 326 checkpoints, 2,98 GiB; depende de CLDRoute para pesos base |
| CLDRoute (`kiranthorat/CLDRoute`) | Framework de difusion latente condicional, pesos base 10K N14/N28 | no disponible en la informacion proporcionada | Hugging Face | Referenciado como origen de los checkpoints base; no duplicado en DiffTiming |
| CircuitNet | Conjunto de datos para ML en VLSI CAD | no disponible en la informacion proporcionada | Publicacion de Chai et al. | No es un modelo, es el dataset base empleado por DiffTiming |

No se dispone de datos de rendimiento comparativo entre estos elementos en la informacion disponible.

## Limitaciones y advertencias

- Es un repositorio de checkpoints, no un modelo listo para usar mediante API: requiere PyTorch y el codigo de inferencia correspondiente, que no se distribuye aqui.
- Los checkpoints base de 10K (VAE y LDM) no estan incluidos y se referencian en `kiranthorat/CLDRoute`; sin ellos, algunos flujos pueden no ser reproducibles directamente.
- El dominio esta restringido a prediccion de timing sobre CircuitNet-N14 y CircuitNet-N28; no hay evidencia de generalizacion a otros nodos tecnologicos o tecnologias fuera de esos conjuntos.
- El conjunto dispone de 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa publica de su funcionamiento.
- No se publican benchmarks ni metricas de rendimiento en la model card, lo que impide evaluar su calidad comparativa sin ejecutar la evaluacion.
- No se documentan sesgos, riesgos de alucinacion ni restricciones de idioma aplicables, dado el caracter no linguistico del modelo.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso; no obstante, debe revisarse la licencia de los checkpoints base de CLDRoute, cuyo termino no se detalla en la informacion disponible.
- El numero de ficheros elevado (326) complica la trazabilidad manual; conviene usar `CHECKPOINT_INDEX.json` y verificar integridad con `SHA256SUMS.txt` tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/yongxiao1012/DiffTiming-checkpoints
- Dataset complementario: https://huggingface.co/datasets/yongxiao1012/DiffTiming-dataset
- Checkpoints base CLDRoute: https://huggingface.co/kiranthorat/CLDRoute

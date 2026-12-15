# wusmai/daoct_retinal_seg_prodigyra-weights

## Resumen

`daoct_retinal_seg_prodigyra-weights` es un repositorio de pesos alojado por el usuario `wusmai` que contiene los ficheros de gran tamano declarados en el `large_files.yml` del bundle de MONAI Model Zoo `daoct_retinal_seg_prodigyra`, desarrollado en el marco del DA-OCT Challenge. El bundle resuelve la segmentacion de capas de retina en imagenes de tomografia de coherencia optica (OCT), una tarea medica donde el modelo debe asignar cada pixel a una de 10 clases de capa retiniana. Los pesos corresponden a una adaptacion de SegFormer que el propio pipeline reentrena en la maquina de evaluacion.

El repositorio incluye seis estados de servicio enrutados por forma (`model.pt`, `early.pt`, `late.pt`, `late_dec.pt`, `wfgeo.pt` y `warmstart.pth`), de aproximadamente 328 MB cada uno, que el despacho del bundle selecciona segun la geometria del escaneo. La puntuacion oficial en plataforma es de 0,80158 y una reejecucion fiel del pipeline completo sobre las 658 imagenes ocultas de test alcanzo 0,80300. Es relevante ahora porque documenta un flujo de adaptacion en inferencia (adaptacion por escaneo) con trazabilidad de resultados y hashes de integridad, un patron poco comun en repositorios de pesos de segmentacion medica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer (adaptacion del pipeline `daoct_retinal_seg_prodigyra`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | BSD 2-Clause |
| Formato de pesos | PyTorch (`model.pt`, `early.pt`, `late.pt`, `late_dec.pt`, `wfgeo.pt`, `warmstart.pth`) |
| Tamano del repo | 2,0 GB |
| Numero de ficheros de pesos | 6 (328 MB cada uno) |
| Clases de salida | 10 clases de capa retiniana (mapa de etiquetas en el bundle) |
| Uso declarado | solo investigacion |

## Arquitectura y entrenamiento

El modelo es una adaptacion de SegFormer para segmentacion de capas de retina en imagenes OCT. El repositorio no describe la arquitectura interna mas alla de nombrar SegFormer, y no se proporcionan datos sobre numero de parametros, capas, cabezas de atencion ni resolucion de entrada. La innovacion operativa es que el pipeline no sirve un unico conjunto de pesos estatico: el bundle declara seis estados (`model.pt`, `early.pt`, `late.pt`, `late_dec.pt`, `wfgeo.pt`, `warmstart.pth`) y su despacho selecciona uno u otro segun la geometria del escaneo, lo que sugiere una familia de adaptacion en ejecucion con estados tempranos, tardios, decodificados y de inicializacion en caliente.

Los detalles de entrenamiento son escasos. Se sabe que el pipeline entrena sobre la propia maquina de evaluacion y que el proceso es no determinista por diseno: la acumulacion de gradientes en GPU depende del orden de las operaciones, de modo que los pesos adaptados difieren en bits de bajo orden entre ejecuciones aunque se fijen semillas y se usen kernels de convolucion deterministas. El equipo reporta que sus propias pasadas en plataforma difirieron en 0,0014 y que el Dice medio por clase concuerda dentro de 0,001 entre ejecuciones. No se especifican numero de tokens, composicion del dataset, ni si hubo RLHF o DPO (no aplica a un modelo de segmentacion).

## Capacidades

- Segmentacion de capas de retina en imagenes OCT con 10 clases de etiqueta.
- Enrutado por geometria de escaneo: el bundle selecciona el estado de pesos adecuado segun la forma del escaneo de entrada.
- Adaptacion en inferencia: el pipeline reentrena pesos sobre la maquina de evaluacion, por lo que el modelo se adapta al dominio del escaneo concreto.
- Integracion con MONAI Model Zoo: los pesos estan declarados en `large_files.yml` y se consumen a traves del bundle.
- Capacidades de texto, codigo, matematicas, vision general, tool calling, agentes y multilingue: no disponibles (el modelo es exclusivamente de segmentacion de imagen medica).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Segmentacion de capas retinianas en cohortes de investigacion OCT: el modelo asigna cada pixel a una de las 10 clases de capa, lo que permite medir espesores de capa por escaneo en estudios de retinopatia y glaucoma. Es adecuado porque el pipeline esta entrenado y evaluado especificamente sobre el DA-OCT Challenge.
- Evaluacion reproducible de pipelines de segmentacion medica: los hashes sha256 de los seis ficheros y la documentacion de determinismo permiten auditar exactamente que pesos se usaron en cada resultado. Util para comparar metodologias en publicaciones.
- Procesamiento por lotes de escaneos con geometrias heterogeneas: el despacho por geometria del bundle evita reentrenar manualmente para cada forma de escaneo; el sistema elige el estado `early`, `late`, `late_dec` o `wfgeo` segun corresponda.
- Punto de partida para transferencia a otras tareas de OCT: `warmstart.pth` actua como inicializacion en caliente para reentrenar sobre datasets propios de capas retinianas.
- Validacion de integridad en entornos clinicos de investigacion: los sha256 publicados permiten verificar que los pesos desplegados son los evaluados en plataforma (puntuacion 0,80158).
- Integracion en flujos MONAI: al ser un bundle de MONAI Model Zoo, puede cargarse con las utilidades de bundle de MONAI en pipelines de investigacion existentes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion oficial en plataforma | 0,80158 |
| Reejecucion fiel Y4 del pipeline (658 imagenes ocultas) | 0,80300 |
| Diferencia entre pasadas propias del equipo | 0,0014 |
| Concordancia de Dice medio por clase entre ejecuciones | dentro de 0,001 |
| Concordancia de Dice medio por clase en ruta bundle vs. original | dentro de 0,001 |

No se han publicado resultados desglosados por clase ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con pesos de 328 MB por estado en precision completa (FP32), la inferencia requiere del orden de 1-2 GB de VRAM mas el coste de activaciones de SegFormer, que depende de la resolucion del escaneo.
- GPU recomendadas: no disponible. El pipeline entrena sobre la maquina de evaluacion, lo que implica que el entorno de grading dispone de GPU con capacidad de retropropagacion; no se especifica el modelo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de pesos, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: MONAI Bundle (via `large_files.yml`), PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de segmentacion de capas retinianas en OCT ni con otras adaptaciones de SegFormer.

## Limitaciones y advertencias

- Uso declarado exclusivamente de investigacion ("Research use only"), aunque la licencia BSD 2-Clause permite tecnicamente uso comercial; la restriccion del autor prevalece como advertencia.
- Inferencia no determinista por diseno: los pesos adaptados difieren en bits de bajo orden entre ejecuciones; no debe esperarse reproducibilidad bit a bit.
- El pipeline reentrena en la maquina de evaluacion, por lo que el tiempo de arranque incluye entrenamiento y no solo inferencia.
- Documentacion incompleta en este repositorio: la documentacion completa, la cadena de procedencia y el mapa de 10 clases estan en el bundle `daoct_retinal_seg_prodigyra`, no aqui.
- Sin datos de sesgos, alucinacion (no aplica a segmentacion), cobertura de idiomas ni rendimiento por subpoblacion.
- Riesgo de sobreajuste al dominio del DA-OCT Challenge: el rendimiento fuera de esa distribucion de escaneos no esta documentado.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere validacion externa limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wusmai/daoct_retinal_seg_prodigyra-weights
- Bundle MONAI Model Zoo `daoct_retinal_seg_prodigyra`: no disponible como enlace directo en la informacion proporcionada; se referencia en la model card como origen de la documentacion completa.

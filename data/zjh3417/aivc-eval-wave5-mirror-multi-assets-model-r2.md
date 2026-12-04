# zjh3417/aivc-eval-wave5-mirror-multi-assets-model-r2

## Resumen

`zjh3417/aivc-eval-wave5-mirror-multi-assets-model-r2` es un repositorio de artefactos cientificos publicado en Hugging Face por el usuario zjh3417 dentro del proyecto AIVC-Eval, un conjunto de checkpoints, priors y configuraciones orientado a la reproducibilidad academica de evaluaciones de modelos de aprendizaje automatico. No se trata de un modelo de lenguaje generativo, sino de un paquete de pesos que agrupa un checkpoint CAPTAIN para datos PBMC (single-cell) y dos estados entrenados de scCLIP, junto con los terminos de atribucion de las fuentes originales.

El contenido principal son ficheros `.pt` y `.ckpt` de PyTorch (formato Lightning) con pesos de modelos de biologia computacional: un checkpoint CAPTAIN de 779.715.480 bytes (aproximadamente 780 MB) y dos estados scCLIP de unos 95 y 100 MB respectivamente. El repositorio ocupa 1,0 GB en total y esta etiquetado con licencia `other`, ya que los terminos aplican a cada artefacto de origen y no al repositorio en su conjunto.

Su relevancia es acotada: sirve como material de referencia para reproducir experimentos de benchmark sobre datos de celulas mononucleares de sangre periferica (PBMC) procedentes de 10x Genomics y del deposito SCMMIB. No es un modelo para generar texto, codigo ni para tareas de proposito general; su utilidad esta restringida a investigacion en single-cell y a la verificacion de linajes de checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los artefactos son checkpoints de modelos de single-cell CAPTAIN y scCLIP; no se detalla la arquitectura interna) |
| Parametros totales | no disponible (el tamano de los ficheros sugiere cientos de millones en el caso de CAPTAIN, pero no se confirma) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos por artefacto, ver fuentes enlazadas) |
| Formato de pesos | PyTorch `.pt` y checkpoint Lightning `.ckpt` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los modelos subyacentes. El repositorio incluye un checkpoint CAPTAIN para PBMC (linaje atribuido a los autores de CAPTAIN, publicacion en Nature Communications) y dos estados ajustados de scCLIP (atribuidos a Xiong, Chen y Kellis). Los ficheros scCLIP corresponden a estados en epochs 77 y 72 (steps 858 y 1168 respectivamente), lo que indica un entrenamiento supervisado con registro de pasos.

Los datos de entrada del benchmark proceden del deposito procesado SCMMIB (figshare, DOI 10.6084/m9.figshare.27161451.v2) y del conjunto 10x PBMC 10k Multiome, ambos publicados bajo CC BY 4.0. No se especifican en la model card el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, algo esperable dado que no son modelos de lenguaje. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Almacenamiento y distribucion de checkpoints cientificos para reproducibilidad academica.
- Carga de un checkpoint CAPTAIN para datos PBMC en formato PyTorch.
- Carga de dos estados scCLIP ajustados (epoch=77-step=858 y epoch=72-step=1168).
- Verificacion de integridad mediante SHA-256 de cada artefacto.
- Atribucion explicita de fuentes y terminos por artefacto.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Reproduccion de experimentos de benchmark single-cell: cargar los checkpoints CAPTAIN y scCLIP con las versiones y SHA-256 documentados para replicar los resultados publicados en el estudio AIVC-Eval.
- Auditoria de linajes de modelos: verificar que un checkpoint CAPTAIN PBMC coincide byte a byte con el publicado mediante la comparacion del hash SHA-256.
- Comparacion de estados scCLIP: evaluar los dos estados ajustados (epoch 77 y epoch 72) para analizar el efecto del numero de pasos de entrenamiento sobre las metricas del benchmark.
- Integracion en pipelines de evaluacion academicos: incorporar los artefactos en un framework de evaluacion que consuma checkpoints Lightning y PyTorch para tareas de single-cell.
- Docencia e investigacion en biologia computacional: usar el paquete como material de partida para practicas sobre modelos de integracion de datos de expresion genica.
- Trazabilidad de licencias: emplear la tabla de terminos por artefacto para cumplir con las obligaciones de atribucion en publicaciones derivadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint CAPTAIN de aproximadamente 780 MB en disco sugiere una huella de memoria en GPU del orden de 1-2 GB en funcion de la precision de carga, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si para los checkpoints scCLIP (unos 100 MB) y el CAPTAIN (unos 780 MB), aunque no se documenta.
- Opciones de despliegue: carga directa con PyTorch y PyTorch Lightning; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser modelos de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (paquetes de checkpoints de evaluacion single-cell con atribucion por artefacto).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe emplearse para generacion de texto, codigo ni tareas de proposito general.
- La licencia `other` implica que cada artefacto conserva los terminos de su fuente original; es responsabilidad del usuario revisar y cumplir las condiciones de CAPTAIN, scCLIP, SCMMIB y 10x Genomics antes de cualquier uso, incluido el comercial.
- No se documentan sesgos, pero al operar sobre datos biologicos de PBMC, los resultados pueden no generalizar a otras poblaciones celulares o tejidos.
- Riesgo de alucinacion no aplicable en el sentido habitual; el riesgo real es de mala atribucion o de uso de un checkpoint distinto al documentado si no se verifica el SHA-256.
- No se especifican idiomas, contexto ni cuantizaciones, por lo que no es posible evaluar su idoneidad para tareas fuera del benchmark original.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria hasta la fecha.
- La fecha de creacion (2026-12-01) es posterior a la actual, lo que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjh3417/aivc-eval-wave5-mirror-multi-assets-model-r2
- Fuentes y atribuciones del dataset: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Publicacion CAPTAIN (Nature Communications): https://www.nature.com/articles/s41467-026-72882-y
- Repositorio scCLIP: https://github.com/jsxlei/scCLIP
- Deposito SCMMIB procesado (figshare): https://doi.org/10.6084/m9.figshare.27161451.v2
- Dataset 10x PBMC 10k Multiome: https://www.10xgenomics.com/datasets/pbmc-from-a-healthy-donor-granulocytes-removed-through-cell-sorting-10-k-1-standard-1-0-0

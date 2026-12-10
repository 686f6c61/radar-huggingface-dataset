# Uuuuuuniiiiiii/goldworm-v6-shd-ccp

## Resumen

GoldWorm v6 + SHD-CCP es un artefacto experimental publicado en Hugging Face por el usuario Uuuuuuniiiiiii bajo el identificador `goldworm-v6-shd-ccp`. No se trata de un modelo de lenguaje convencional listo para produccion, sino de un paquete que combina un pequeno modelo geometrico entrenado sobre un corpus propio (`arcade_corpus.bin`) con una estructura denominada "cubo" de 101 slabs de 180x180 almacenada en `cube_uor.bin` (6,54 MB). El autor lo presenta como una variante experimental con una compuerta UOR, orientada a tareas de tipo ARC-AGI-3.

La propia model card contiene una nota de auditoria del 2026-11-01 que desmonta buena parte de las afirmaciones previas: el contenido del cubo son valores aleatorios con semilla 42 multiplicados por 0,01, no un mapeo aprendido ni verificado (`cube_mapping_result.json` reporta `not_implemented` y `verified: false`). Ademas, el autor retira las afirmaciones de "31/31 PASS identity-at-init" y "ARC-AGI-3 8/8" por falta de log reproducible o score publico.

El interes de esta ficha es, por tanto, documental y de evaluacion critica: el repositorio tiene 0,0 GB de tamano reportado, 8 descargas y 0 likes, y no dispone de pipeline, licencia ni idiomas declarados. Cualquier uso en produccion deberia considerarse no recomendable hasta que el autor publique verificaciones reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo geometrico de ~6 bloques tipo transformer (segun estimacion del autor a partir del tamano del checkpoint); no se especifica la arquitectura del "cubo" |
| Parametros totales | 4.308.096 declarados para "v6 + UOR" (no re-verificado); el checkpoint `geometric_model_arcade.pt` (424 KB) es consistente con ~0,1M parametros en fp32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 segun el tamano del checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch, `torch.load` con `weights_only=True`); `.bin` para el cubo (`cube_uor.bin`) y el corpus (`arcade_corpus.bin`); JSON para metadatos (`cube_mapping_result.json`) |

## Arquitectura y entrenamiento

Segun la model card, el componente principal es `geometric_model_arcade.pt`, descrito como un modelo de lenguaje de aproximadamente 6 bloques entrenado sobre `arcade_corpus.bin`. El autor corrige una cifra anterior de 2.759.820 parametros para el "cube agent" y la sustituye por una estimacion de ~0,1M parametros fp32 coherente con el tamano del fichero (424 KB).

El "cubo" SHD-CCP se describe como 101 slabs de 180x180 almacenadas en `cube_uor.bin` (6,54 MB). La auditoria del 2026-11-01 indica que su contenido son valores aleatorios generados con semilla 42 y escalados por 0,01 mediante `cube_mapping.py`, no un mapeo aprendido. El almacenamiento via `cube_storage.py` se declara sin perdida (XZ, bit-exact), lo cual es plausible pero no constituye una validacion funcional del cubo.

No se documentan numero de tokens de entrenamiento, composicion del dataset, ni fases de RLHF, DPO o SFT. No hay innovaciones tecnicas verificadas: la "compuerta UOR" no se describe formalmente y las supuestas capacidades ARC-AGI-3 han sido retiradas por el propio autor.

## Capacidades

- Carga del checkpoint en CPU con PyTorch (`torch.load` con `weights_only=True`), segun los comandos de la model card.
- Almacenamiento y recuperacion sin perdida del cubo mediante XZ (bit-exact), segun `cube_storage.py`.
- Entrenamiento declarado sobre un corpus tipo arcade (`arcade_corpus.bin`), sin especificar tarea concreta.
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingues: no disponibles ni documentadas.
- Modo thinking, vision o audio: no disponible.
- Cualquier capacidad de resolucion de ARC-AGI-3: retirada por el autor hasta publicar un score reproducible.

## Casos de uso

- Reproduccion de la carga del checkpoint: util para verificar que el fichero es cargable en CPU con PyTorch y comprobar el tipo de objeto devuelto, tal como indican los snippets de PowerShell y bash de la model card.
- Estudio de empaquetado sin perdida: el uso de XZ bit-exact en `cube_storage.py` puede servir como referencia para almacenar tensores o estructuras binarias de forma comprimida y verificable.
- Auditoria de repositorios de IA: este modelo es un caso practico de como una model card debe corregir afirmaciones no verificadas; util en formacion sobre rigor en publicaciones de modelos.
- Pruebas de carga segura de checkpoints: el uso de `weights_only=True` en `torch.load` es un ejemplo de buena practica frente a pickle malicioso, aplicable a pipelines de evaluacion de modelos de terceros.
- Docencia sobre ARC-AGI: el corpus arcade y el modelo geometrico pueden usarse como ejemplo minimo de entrenamiento sobre tareas tipo arcade, siempre que se trate como juguete y no como solucion.
- Evaluacion de riesgos de cadena de suministro: inspeccionar un repo de 0,0 GB con metadatos incompletos (sin licencia, sin pipeline, sin idiomas) sirve para disenar politicas de admision de modelos en una organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las afirmaciones previas de "31/31 PASS identity-at-init" y "ARC-AGI-3 8/8" han sido retiradas por el propio autor por falta de log reproducible o score publico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el checkpoint `geometric_model_arcade.pt` (424 KB en disco, ~0,1M parametros fp32); el cubo ocupa 6,54 MB en disco y puede residir en RAM.
- GPU recomendadas: no se requiere GPU; el propio autor ejecuta la carga en CPU (`map_location='cpu'`).
- Cabe en cualquier GPU consumer e incluso en CPU y en sistemas embebidos.
- Opciones de despliegue: no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI; el unico camino descrito es PyTorch nativo (`torch.load`) mas `safetensors` y `numpy` como dependencias declaradas.
- Latencia y throughput: no disponibles; no hay pipeline de inferencia definido.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (artefactos experimentales ARC-AGI con cubo SHD-CCP y compuerta UOR). Cualquier comparacion con modelos de lenguaje de proposito general seria enganosa dado el tamano (~0,1M a 4,3M parametros) y la ausencia de benchmarks.

## Limitaciones y advertencias

- El contenido del cubo son valores aleatorios con semilla 42, no un mapeo aprendido ni verificado (`verified: false`, `not_implemented`).
- Las afirmaciones de rendimiento en ARC-AGI-3 y de identidad en inicializacion han sido retiradas por el autor por falta de evidencia reproducible.
- El recuento de parametros (4.308.096) no esta re-verificado y entra en conflicto con el tamano real del checkpoint (~0,1M fp32).
- Inconsistencia de nomenclatura: el repo se llama v6 pero CARD.md y MODEL.md lo llaman v7; el autor pide borrar esos ficheros tras adoptar el README.
- Sin licencia declarada: no hay permiso explicito para uso comercial ni para redistribucion; debe tratarse como todos los derechos reservados por defecto.
- Sin pipeline, idiomas ni formato de inferencia declarados; no es desplegable como modelo de lenguaje sin trabajo adicional.
- Riesgo de cadena de suministro: repositorios con checkpoints `.pt` de origen desconocido requieren carga con `weights_only=True` y revision previa; el autor ya lo indica en sus snippets.
- No apto para produccion: 8 descargas, 0 likes, 0,0 GB reportados y metadatos incompletos.
- Riesgo de alucinacion y sesgos: no evaluables al no existir comportamiento de generacion documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Uuuuuuniiiiiii/goldworm-v6-shd-ccp
- Kernel de Kaggle citado por el autor: darkun1c0rn/goldworm-v7-arc-agi-3-submission (kernel v14), sin URL directa en la informacion proporcionada
- Ficheros citados en el repo: `cube_uor.bin`, `cube_mapping.py`, `cube_mapping_result.json`, `cube_storage.py`, `geometric_model_arcade.pt`, `arcade_corpus.bin`, `CARD.md`, `MODEL.md`
- Paper, blog o demo adicionales: no disponibles

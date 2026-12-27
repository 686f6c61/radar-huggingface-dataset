# netprojects/Ternary-Bonsai-2-27B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2-27B-mlx-1.75bit es un reempaquetado del modelo ternario Ternary-Bonsai-2-27B en formato MLX para Apple Silicon, publicado por NetProjects (Paris Michalas) a partir del build de 2 bits de PrismML. No se reentrena ni se recuantiza nada: los mismos pesos ternarios originales se almacenan con 5 pesos por byte (1,75 bits por peso incluyendo la escala de grupo en fp16), lo que reduce la descarga un 19 % (7,00 GB frente a 8,60 GB) y comprime las capas empaquetadas un 22 %.

El modelo base es multimodal (pipeline image-text-to-text): conserva intacto el vision tower y el resto de componentes no empaquetados, y añade 401 capas empaquetadas con el formato `mlx-ternary-pack`. La verificación bit a bit contra el original reporta 0 diferencias y los primeros 32 tokens en decodificación greedy coinciden con el modelo de 2 bits, por lo que las métricas de calidad publicadas por PrismML se mantienen.

Su relevancia es práctica: permite ejecutar un modelo de 27B en modo ternario en Macs con memoria unificada, mediante tres modos de ejecución (`small`, `fast` y `stock`) y una alternativa compatible con `mlx-lm` sin instalar la librería de empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; modelo multimodal (image-text-to-text) con capas empaquetadas en formato ternario (5 pesos por byte, codigos -1/0/+1 con escala por grupo en fp16) |
| Parametros totales | No disponible (identificador con 27B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (no se indica si el modelo es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 1,75 bits (reempaquetado ternario de un build MLX de 2 bits); modos de ejecucion `small`, `fast` y `stock` (este ultimo usa capas de 2 bits nativas de MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `mlx`), manifiesto `trit-manifest.json` con SHA-256 por fichero y tensor |

## Arquitectura y entrenamiento

La model card no proporciona detalles de arquitectura del modelo base (dimensiones, numero de capas, mecanismo de atencion, presencia de expertos o datos de entrenamiento). Lo que si se documenta es el esquema de almacenamiento: cada peso empaquetado es -1, 0 o +1 multiplicado por una escala por grupo, y el reempaquetado coloca 5 pesos por byte en lugar de los codigos de 2 bits de PrismML. Las 401 capas empaquetadas se reducen un 22 %, mientras que el vision tower, las normas y el resto de componentes se copian sin cambios. El informe tecnico asociado se titula "When Does Packing Ternary Weights Pay Off? Dense and Mixture-of-Experts Models on Apple Silicon".

El procedimiento es sin perdida: no hay recuantizacion, cada capa se comprueba bit a bit contra el original (0 diferencias) y los 32 primeros tokens greedy coinciden. No se documentan detalles de entrenamiento, RLHF/DPO ni composicion del dataset, porque el trabajo de entrenamiento corresponde a PrismML y no se reproduce en esta ficha.

## Capacidades

- Generacion de texto en modo conversacional, con chat multi-turno mediante `mlx-ternary-pack chat`.
- Entrada de imagen y texto (pipeline image-text-to-text): el vision tower se conserva intacto y se usa con `vlm-generate` en la instalacion con extras `[vision]`.
- Servidor con API compatible con OpenAI (`mlx-ternary-pack server --port 8080`).
- Compatible con `mlx-lm` 0.32.2 o superior sin instalar la libreria de empaquetado, siempre que se permita ejecutar codigo del checkpoint (`--trust-remote-code`).
- Tres modos de inferencia sobre los mismos ficheros: `small` (pesos empaquetados en memoria, menor huella), `fast` (desempaquetado a 2 bits al cargar con kernels propios, memoria similar al build de 2 bits) y `stock` (capas de 2 bits nativas de MLX, salida identica al build original).
- Verificacion de integridad de la descarga con `mlx-ternary-pack verify`.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento ni multilinguesimo; no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el caso principal del reempaquetado; reducir el peso en disco de 8,60 GB a 7,00 GB permite cargar el modelo en Macs con memoria unificada ajustada usando `--mode small`.
- Transcripcion descriptiva de imagenes: con el extra `[vision]` y `vlm-generate`, se pueden generar descripciones o respuestas sobre fotos sin salir del entorno local.
- Servicio de chat interno: `mlx-ternary-pack server` expone una API compatible con OpenAI, util para integrar el modelo en herramientas existentes que ya hablan ese protocolo.
- Evaluacion y reproducibilidad: el modo `stock` reproduce exactamente la salida del build de 2 bits de PrismML, lo que sirve para comparar resultados entre formatos sin variacion por redondeo.
- Integracion en pipelines con `mlx-lm`: cargando el checkpoint con `--trust-remote-code` se reutilizan utilidades de `mlx-lm` (generacion, plantillas de chat) sin dependencias adicionales.
- Verificacion de cadena de suministro: el manifiesto SHA-256 por fichero y por tensor permite auditar copias en entornos donde se exige integridad de pesos.
- Pruebas de cuantizacion ternaria en investigacion: el informe tecnico compara modelos densos y MoE en Apple Silicon, y este repositorio sirve como artefacto reproducible para ese estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las metricas de calidad del modelo original aplican sin cambios, porque el reempaquetado es sin perdida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 7,00 GB en disco; el modo `small` es el de menor huella en memoria y el modo `fast` se sitúa en el entorno de memoria del build de 2 bits (8,60 GB en disco).
- GPU recomendadas: Apple Silicon (requisito de MLX y de `mlx-ternary-pack`); no se documentan otros aceleradores.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para 7,00 GB de pesos mas vision tower, cache KV y overhead del runtime; no se especifican modelos de Mac concretos.
- Opciones de despliegue: `mlx-ternary-pack` (generate, chat, server con API OpenAI-compatible, vlm-generate, verify) y `mlx-lm` 0.32.2 o superior con `--trust-remote-code`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Formato | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-2-27B-mlx-1.75bit | 7,00 GB | 1,75 bits empaquetado (MLX) | Si (vision tower intacto) | Apache-2.0 | Este repositorio; 401 capas empaquetadas |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit | 8,60 GB | 2 bits (MLX) | Si | Apache-2.0 | Modelo base del reempaquetado; misma calidad |
| Otros modelos ternarios o de 27B | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- El recuento de parametros del identificador (27B) no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- Solo funciona en Apple Silicon con MLX; no hay soporte documentado para CUDA, ROCm u otras plataformas.
- `small` y `fast` suman en distinto orden que las capas de 2 bits de MLX, por lo que en respuestas largas pueden elegir otra palabra cuando dos estan practicamente empatadas; para salida identica al original hay que usar `stock`.
- La carga con `mlx-lm` requiere `--trust-remote-code`, ya que el repositorio incluye codigo de runtime (`mlx_ternary_pack_model.py`).
- El vision tower no se reempaqueta, por lo que su peso y requisitos de memoria no se reducen.
- No hay datos sobre sesgos, tasa de alucinacion, idiomas soportados ni longitud de contexto.
- Las notas de runtime de PrismML (`PACK-RUNTIME.md`, `quickstart.py`) se han omitido en este repositorio; deben consultarse en el repositorio original.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones habituales de atribucion y aviso; los ficheros de licencia y aviso originales se conservan.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2-27B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Repositorio de la libreria: https://github.com/internet-projects/mlx-ternary-pack
- Informe tecnico: https://doi.org/10.5281/zenodo.25680871
- Autor: https://netprojects.com

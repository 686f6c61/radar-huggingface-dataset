# rjevans/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-NVFP4 es un empaquetado en formato `safetensors` estándar de los pesos NVFP4 del modelo Muse-Glimmer-1.5-30B de Meta, publicado por el usuario rjevans bajo el proyecto `smiddy`. El repositorio no contiene un modelo nuevo, sino una redistribución compatible con la herramienta `smiddy` v3.3.0+ que incluye los pesos en cuantización NVFP4 (4 bits de punto flotante) y un cabezal de borrador DFlash-2 de 5 capas embebido para decodificación especulativa.

El modelo está pensado para su ejecución local o en servidores con aceleración NVFP4, reduciendo el peso en disco a 19,1 GB (frente a los 17.323.134.041 parámetros de los metadatos, lo que implica una compresión de aproximadamente 4,5 bits por parámetro efectivos). Su relevancia radica en que ofrece una alternativa de despliegue reproducible y de una sola descarga para hardware con soporte NVFP4, evitando la conversión manual desde los pesos INT4 originales.

Al tratarse de un empaquetado comunitario derivado de `meta-models/Muse-Glimmer-1.5-30B-INT4`, las capacidades y limitaciones del modelo subyacente son las del original; el repositorio solo documenta el formato de pesos, el tokenizador externo y el modo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta no disponible; pesos NVFP4 de Muse-Glimmer-1.5-30B, con cabezal DFlash-2 de 5 capas embebido) |
| Parametros totales | 17.323.134.041 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato de punto flotante de NVIDIA); base en INT4 |
| Idiomas soportados | no disponibles |
| Licencia | other (sujeta a la licencia y politica de uso de Meta para Muse Glimmer 1.5) |
| Formato de pesos | safetensors (`glimmer-safetensors-v1`); visor opcional en `vision.safetensors` (`glimmer-vision-safetensors-v1`) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados ni el proceso de alineacion (RLHF/DPO) del modelo original. El repositorio describe unicamente el empaquetado: un archivo `model.safetensors` de 17,43 GB en formato `glimmer-safetensors-v1` que contiene los pesos NVFP4 e incluye un cabezal de borrador DFlash-2 de 5 capas embebido, y un archivo opcional `vision.safetensors` de 1,66 GB en formato `glimmer-vision-safetensors-v1` con un `pos_embed` embebido. El tokenizador no se redistribuye: se descarga directamente de `meta-models/Muse-Glimmer-1.5-30B-INT4`.

La innovacion tecnica documentada se limita a dos aspectos: el uso de cuantizacion NVFP4 para reducir la huella de memoria, y la inclusion del cabezal DFlash-2 de 5 capas, que permite decodificacion especulativa (un modelo borrador pequeno integrado en el mismo paquete). No hay informacion sobre atencion lineal, SSM ni otras modificaciones arquitectonicas.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Muse-Glimmer-1.5-30B; el repositorio no detalla capacidades concretas.
- Vision: soportada de forma opcional mediante `vision.safetensors` (1,66 GB), que debe solicitarse expresamente con `--vision`.
- Decodificacion especulativa: el cabezal DFlash-2 de 5 capas embebido esta disenado para acelerar la generacion.
- Multilingue: no hay datos sobre los idiomas soportados.
- Tool calling, agentes, modo de razonamiento extendido y otras capacidades especiales: no disponibles en la informacion del repositorio.

## Casos de uso

- Despliegue local con `smiddy` v3.3.0+: el paquete esta pensado para ejecutarse con `smiddy run glimmer15`, evitando conversiones manuales desde los pesos INT4 y el manejo de archivos dispersos.
- Ejecucion en modo vision: con `smiddy run glimmer15 --vision` se carga el archivo `vision.safetensors` y se habilita el procesamiento de imagenes, util para tareas de descripcion de imagenes o analisis visual en entornos con GPU compatible.
- Experimentacion con cuantizacion NVFP4: el repositorio sirve como referencia reproducible para investigadores que quieran evaluar el impacto de NVFP4 frente a INT4 en un modelo de ~17.300 millones de parametros.
- Pruebas de decodificacion especulativa: el cabezal DFlash-2 embebido permite medir ganancias de velocidad sin integrar un modelo borrador externo.
- Evaluacion de licencia y redistribucion: util para equipos que necesiten verificar las condiciones de Meta antes de llevar el modelo a produccion.
- Inferencia en entornos con memoria limitada: los 19,1 GB totales del repositorio reducen los requisitos de almacenamiento frente al modelo INT4 completo.
- Integracion en pipelines de prueba: al ser un unico `safetensors` de 17,43 GB con tokenizador externo, simplifica la gestion de artefactos en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; los pesos ocupan 17,43 GB, por lo que se requiere hardware con soporte NVFP4 (GPU NVIDIA Blackwell o posterior) y al menos ~18-20 GB de VRAM para el modelo, a los que habria que sumar la cache KV.
- Vision: anade 1,66 GB si se activa `--vision`.
- GPU recomendadas: no disponibles en la informacion; NVFP4 requiere soporte nativo en la GPU, por lo que las RTX 4090 (Ada Lovelace) no ejecutan NVFP4 de forma nativa.
- Cabe en consumer GPU: no disponible; los 17,43 GB de pesos exceden la VRAM de la mayoria de GPU de consumo actuales salvo modelos con al menos 24 GB, y ademas exigen compatibilidad NVFP4.
- Opciones de despliegue: `smiddy` v3.3.0+ (unica ruta documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el cabezal DFlash-2 apunta a decodificacion especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rjevans/Muse-Glimmer-1.5-30B-NVFP4 | 17.323.134.041 | no disponible | NVFP4 | other (Meta) | Repositorio comunitario, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | no disponible | no disponible | INT4 | other (Meta) | Repositorio oficial del modelo base |
| Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | other (Meta) | Modelo original de Meta |

No se conocen otros modelos comparables en la informacion disponible; la unica comparacion relevante es con el modelo base INT4 del que deriva este empaquetado.

## Limitaciones y advertencias

- Es un empaquetado comunitario de un modelo de terceros: la calidad, el comportamiento y las capacidades dependen integramente de `meta-models/Muse-Glimmer-1.5-30B-INT4`.
- Licencia `other`: esta sujeta a la licencia y politica de uso de Meta para Muse Glimmer 1.5; es necesario revisar las condiciones antes de cualquier uso comercial.
- Falta de datos: no hay informacion sobre contexto, idiomas, benchmarks, sesgos, riesgo de alucinacion ni datos de entrenamiento.
- Dependencia de hardware: NVFP4 solo es ejecutable en GPU con soporte nativo, lo que restringe el despliegue a hardware NVIDIA reciente.
- Dependencia de software: solo esta documentada la ejecucion con `smiddy` v3.3.0+; no se garantiza compatibilidad con otros runners.
- El tokenizador no viene incluido y se descarga de otro repositorio, lo que introduce una dependencia externa en el despliegue.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rjevans/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Herramienta smiddy: https://github.com/rje/smiddy

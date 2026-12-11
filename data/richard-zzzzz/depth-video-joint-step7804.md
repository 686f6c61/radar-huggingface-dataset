# Richard-ZZZZZ/depth-video-joint-step7804

## Resumen

depth-video-joint-step7804 es un bundle experimental de pesos y estado de entrenamiento publicado por el usuario Richard-ZZZZZ, derivado del modelo base junchaoh-cs/SolarWM-H3-33B. No se trata de un modelo entrenado de forma independiente, sino de un punto de control intermedio (step 7804) de un proceso de ajuste fino orientado a estimacion de profundidad densa en video, con salidas adicionales de campos de perspectiva de camara y normales de superficie. El repositorio incluye pesos densos, estado del optimizador Adam, codigo del entrenador y un subconjunto de ejemplos de inferencia.

La relevancia de esta publicacion es limitada y de caracter tecnico: el propio autor advierte que la convergencia del objetivo de video no se ha demostrado y que el objetivo total de lote fijo aumento ligeramente en la primera actualizacion tras reanudar desde el step 7803 con la funcion de perdida de pixeles reparada. No se realizo una nueva ejecucion de 20.000 pasos para esta subida. El repositorio no contiene los arrays nativos de profundidad ni los objetivos de los enlaces simbolicos RGB, que son prerrequisitos externos.

El tamano del repositorio es de 67,3 GB, coherente con un backbone de 33.000 millones de parametros y su estado de optimizador. La licencia no esta disponible y el autor indica que se aplican los terminos del modelo y dataset upstream, sin que este repositorio asigne una licencia nueva a los medios de terceros ni al backbone preentrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backbone derivado de SolarWM-H3-33B; se describe como "expertos densos" sobre backbone congelado) |
| Parametros totales | no disponible (backbone base de 33B segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se aplican terminos upstream del backbone y dataset) |
| Formato de pesos | pesos densos PyTorch; estado Adam en `optimizer/optimizer.pt`; sin GGUF ni safetensors declarados |

## Arquitectura y entrenamiento

La informacion disponible describe un esquema de "expertos densos" entrenados sobre un backbone congelado SolarWM-H3 de 33B, con un objetivo conjunto que combina profundidad de fotograma unico, video de profundidad denoised conjuntamente, campos de perspectiva de camara y normales de superficie. El entrenamiento parte de un estado congelado (frozen release, V-JEPA-B y "silence tensor" que el loader abre) y emplea una fraccion nativa de datos `native_frac=0.5`, con la mitad OmniWorld almacenada en cache (`depth_cache` y `store_omniworld_game`). El manifiesto nativo sellado (`accepted_manifest.jsonl`) registra rutas y hashes de los arrays de profundidad, aunque estos no se incluyen en el repositorio.

El checkpoint subido es el step 7804, primera actualizacion tras reanudar desde el step 7803 con la funcion de perdida de pixeles reparada. El autor indica explicitamente que el objetivo total de lote fijo aumento ligeramente en esa primera actualizacion y que no se ejecuto una nueva tanda de 20.000 pasos. El SHA256 del entrenador archivado es `9c2c15357c1bdcdb0874416b36001627d3a2eb9e1f4fa0e4f8f8844cdccccb73`. El repositorio incluye tambien un bundle de migracion que apunta al step 7825 como ultimo estado completo de entrenamiento, con pesos densos y Adam. No se detallan el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Estimacion de profundidad densa de fotograma unico.
- Video de profundidad denoised de forma conjunta (joint depth video).
- Prediccion de campos de perspectiva de camara (camera perspective fields).
- Prediccion de normales de superficie (surface normals).
- Verificacion de invarianza RGB: el script `demo.py` comprueba la preservacion bit a bit de la ruta de generacion congelada tras cargar los expertos densos entrenados; no es una tarea adicional de generacion RGB entrenada.
- Comprobaciones independientes de profundidad, video conjunto, camara, normales e invarianza RGB mediante `demo.py`.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, matematicas, codigo ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en estimacion de profundidad en video: el bundle permite reproducir y continuar el entrenamiento desde el step 7804 o migrar al step 7825 en otra maquina, siguiendo `skills/depth-video-joint-repro/SKILL.md`, `migration/MIGRATION.md` y `migration/DATA_STAGES.md`.
- Reconstruccion 3D a partir de video: la combinacion de profundidad densa, normales de superficie y campos de perspectiva de camara es adecuada para pipelines de reconstruccion y consistencia geometrica entre fotogramas, aunque la convergencia del objetivo de video no esta demostrada.
- Calibracion de camara asistida: los campos de perspectiva permiten estimar parametros intrinsecos y extrinsecos en escenarios de vision por computador, sujeto a validacion propia por parte del usuario.
- Auditoria de reproducibilidad: el repositorio incluye `REPRODUCE.md`, `MANIFEST.json` con bytes y SHA256 por archivo, y `migration/WEIGHTS.json` con verificacion de tamanos y hashes LFS, lo que lo hace util para auditar un proceso de entrenamiento concreto.
- Pruebas de regresion de codigo de entrenamiento: `code/` y `baseline/` permiten comparar la version fija verificada con las fuentes originales de regresion.
- Docencia y experimentacion controlada: los 10 videos cortos y 90 imagenes de `examples/` sirven como subconjunto de demostracion para validar la carga del modelo y las comprobaciones de `demo.py`, no como benchmark independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que `examples/` no constituye un corpus de entrenamiento completo ni un benchmark independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 67,3 GB e incluye pesos densos y estado Adam; el backbone de 33B y el EMA de Stage0.5 son prerrequisitos externos que deben descargarse aparte.
- GPU recomendadas: no disponibles. Por el tamano del backbone (33B) se requiere un entorno multi-GPU o GPU de datacenter, pero no se especifican modelos concretos.
- Ajuste en GPU de consumo: no disponible; no se declara soporte para cuantizacion ni formatos GGUF.
- Opciones de despliegue: el unico metodo documentado es la ejecucion de `demo.py` con PyTorch y el entorno descrito en `REPRODUCE.md`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: una ausencia del backbone produce un error explicito y salida con codigo distinto de cero; el demo no omite inferencia ni sustituye predicciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, y el autor no publica cifras de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- Modelo experimental: el autor advierte que la convergencia del objetivo de video no se ha demostrado y que el objetivo total de lote fijo aumento ligeramente en la primera actualizacion tras la reparacion.
- No se ejecuto una nueva tanda de 20.000 pasos para esta subida, por lo que el checkpoint no representa un entrenamiento completo.
- Los arrays nativos de profundidad (793.791.124.736 bytes), sus archivos de camara y metadatos, y los objetivos de los enlaces simbolicos RGB no estan en el repositorio; el manifiesto solo registra rutas y hashes.
- El backbone de 33B y el EMA de Stage0.5 son prerrequisitos externos; sin ellos el demo falla.
- Licencia no disponible: se aplican los terminos upstream del backbone y del dataset, sin que este repositorio asigne una licencia nueva a medios de terceros.
- Riesgo de sesgos y alucinacion: no documentado en la informacion disponible; al ser un modelo de vision, el riesgo principal es de predicciones geometricas incorrectas no calibradas.
- Limitaciones de contexto e idioma: no disponibles.
- `examples/` es un subconjunto de demostracion de 100 archivos, no un corpus completo ni un benchmark.
- El bundle de migracion apunta a un estado posterior (step 7825) distinto del checkpoint principal (step 7804); debe prestarse atencion a que estado se carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Richard-ZZZZZ/depth-video-joint-step7804
- Modelo base: https://huggingface.co/junchaoh-cs/SolarWM-H3-33B
- Reproduccion y comandos: `REPRODUCE.md` (dentro del repositorio)
- Manifiesto de archivos: `MANIFEST.json` (dentro del repositorio)
- Procedencia de datos: `DATA_PROVENANCE.md` (dentro del repositorio)
- Guia de migracion: `migration/MIGRATION.md` y `migration/DATA_STAGES.md` (dentro del repositorio)
- Habilidad de reproduccion: `skills/depth-video-joint-repro/SKILL.md` (dentro del repositorio)
- Codigo upstream empaquetado: `vendor/SolarWM/` (dentro del repositorio)

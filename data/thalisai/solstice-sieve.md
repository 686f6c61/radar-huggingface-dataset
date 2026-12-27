# ThalisAI/solstice-sieve

## Resumen

Solstice Sieve es un clasificador de imagenes basado en una CNN residual de 954.371 parametros, desarrollado por ThalisAI (thalismind) como herramienta de curacion de datos para el entrenamiento de su modelo Solstice 62M de pixel art. Su funcion es puntuar sprites de pixel art de 32x32 segun la probabilidad de que un revisor humano los descarte de un conjunto de entrenamiento: fragmentos, sprites cortados, formas ilegibles, tiles o composiciones con varios objetos no relacionados. El modelo no elimina ni mueve archivos; solo ordena una cola de revision para que una persona examine primero los candidatos mas problemáticos.

El repositorio publica cuatro versiones de la misma red (Residual 02, 03, 04c y 05, esta ultima como predeterminada), cada una en PyTorch (Safetensors) y ONNX, en fp32 y bf16, con un unico script de carga para todas ellas. La version Residual 05 alcanza un ROC AUC de 0,98 en una evaluacion ciega sobre 504 etiquetas muestreadas de un paquete de aproximadamente 1,14 millones de sprites, y detecta unas 6,9 veces mas sprites defectuosos con p ≥ 0,95 que Residual 03. Es relevante ahora porque demuestra un caso de uso poco habitual: modelos pequenos y especializados dedicados exclusivamente a la curacion de datasets, con metricas publicadas y versionado incremental basado en las marcas de revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (cuatro escalas espaciales, una salida logit drop-or-redraw) |
| Parametros totales | 954.371 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de sprites de 32x32) |
| Tipos de cuantizacion | fp32 y bf16 (PyTorch Safetensors y ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch) y ONNX |
| Pipeline | image-classification |
| Tamano del repositorio | 0,0 GB |
| Fecha de creacion | 2026-12-09 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

La red es una CNN residual de 954.371 parametros que opera sobre sprites de pixel art de 32x32 con cuatro escalas espaciales y produce un unico logit que combina las clases drop y redraw. El preprocesamiento es identico en las cuatro versiones publicadas. La unica diferencia entre versiones reside en las etiquetas de entrenamiento: cada version incorpora las marcas de revision realizadas sobre los sprites con mayor puntuacion de la version anterior.

El entrenamiento se realizo sobre renders de Krea (Krea 2 con el LoRA de pixel art publicado por el equipo) y una coleccion adicional de pixel art. Se aplicaron volteos horizontales, el optimizador AdamW, un schedule one-cycle y entropia cruzada ponderada sobre las clases keep / drop / redraw con pesos 1:8:8. El script de carga combina drop y redraw en una unica puntuacion. Las cuatro versiones son: Residual 02 (linea base), Residual 03, Residual 04c y Residual 05 (predeterminada). No se menciona el numero de tokens ni el uso de RLHF o DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Clasificacion binaria efectiva (puntuacion continua) de sprites de pixel art de 32x32 para detectar candidatos a descarte en curacion de datos.
- Deteccion de fragmentos, sprites cortados, formas ilegibles, tiles y composiciones con varios objetos no relacionados.
- Ordenacion de colas de revision: asigna una puntuacion por sprite para priorizar la revision humana.
- Bandas de puntuacion operativas definidas en `rank.py` (`DROP_AT`, `REVIEW_AT`, `KEEP_BELOW`) para segmentar decisiones.
- Ejecucion en PyTorch (Safetensors) y ONNX, en fp32 y bf16, con un unico loader para todas las versiones.
- No realiza acciones sobre archivos: no elimina ni mueve sprites.
- No soporta tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Curacion de datasets de pixel art: puntuar lotes de sprites de 32x32 y ordenar la cola de revision para que los revisores humanos vean primero los candidatos con mayor puntuacion, reduciendo el tiempo dedicado a sprites que probablemente se conservaran.
- Control de calidad en pipelines de generacion sintetica: aplicar Sieve a renders de Krea 2 (o de cualquier generador con estilos pixel art) antes de incorporarlos a un conjunto de entrenamiento, detectando sprites cortados o fragmentados.
- Filtrado previo al entrenamiento de modelos generativos: usar las bandas p ≥ 0,95 y 0,90-0,95 para separar sprites que requieren revision inmediata de los que solo necesitan auditoria aleatoria (1 %), segun el flujo descrito en la model card.
- Auditoria de datasets ya limpios: al puntuar un paquete previamente curado, el modelo puede reordenar la revision de los casos residuales; en la evaluacion ciega, Residual 05 obtuvo un ROC AUC de 0,98 en 504 etiquetas de un paquete de 1,14 millones de sprites.
- Integracion en herramientas de etiquetado: como etapa de pre-puntuacion en una interfaz de revision, mostrando primero los sprites con p ≥ 0,90 para que el revisor confirme antes de eliminar o redibujar.
- Investigacion sobre curacion activa de datos: el repositorio documenta un ciclo de versionado en el que cada iteracion incorpora las marcas humanas de la version anterior, util como referencia metodologica para entrenar clasificadores de calidad especificos de dominio.
- Despliegue ligero en entornos con recursos limitados: con menos de un millon de parametros y formatos ONNX, el modelo puede ejecutarse en CPU o GPU modesta dentro de scripts de procesamiento por lotes.

## Benchmarks y rendimiento

Evaluacion ciega sobre una muestra estratificada aleatoria de 504 etiquetas extraidas de un paquete de aproximadamente 1,14 millones de sprites ya limpio (intervalos bootstrap del 95 %):

| Version | Marcados como malos con p ≥ 0,95 (precision) | Marcados como malos con p ≥ 0,90 | ROC AUC | Sprites malos detectados con p ≥ 0,95 |
|---|---:|---:|---:|---:|
| Residual 02 | 0,02 [0,01 - 0,05] | 0,05 [0,01 - 0,11] | 0,81 [0,57 - 0,97] | 0,5x |
| Residual 03 | 0,07 [0,03 - 0,11] | 0,07 [0,02 - 0,13] | 0,74 [0,44 - 0,98] | 1x (referencia) |
| Residual 04c | 0,03 [0,01 - 0,07] | 0,14 [0,07 - 0,22] | 0,89 [0,74 - 0,98] | 1,0x |
| Residual 05 | 0,16 [0,09 - 0,23] | 0,16 [0,09 - 0,25] | 0,98 [0,976 - 0,990] | 6,9x |

Evaluacion secundaria sobre aproximadamente 14.600 sprites de Krea con diseno reservado (3,4 % marcados como malos en revision; los datos presentan sesgo favorable porque muchos sprites se seleccionaron para revision a partir de las puntuaciones de versiones anteriores):

| Banda | R02 proporcion / malos | R03 proporcion / malos | R04c proporcion / malos | R05 proporcion / malos |
|---|---:|---:|---:|---:|
| p ≥ 0,95 | 1,9 % / 92 % | 1,8 % / 99 % | 2,3 % / 88 % | 2,2 % / 87 % |
| 0,90 - 0,95 | 0,3 % / 58 % | 0,4 % / 57 % | 0,3 % / 31 % | 0,5 % / 39 % |
| 0,05 - 0,90 | 16 % / 6,4 % | 14 % / 7,3 % | 30 % / 3,2 % | 22 % / 4,4 % |
| p < 0,05 | 82 % / 0,60 % | 84 % / 0,58 % | 68 % / 0,45 % | 75 % / 0,42 % |
| Recall con p ≥ 0,95 | 51 % | 50 % | 60 % | 57 % |
| Average precision | 0,727 | 0,756 | 0,744 | 0,743 |

Las metricas se midieron sobre pixel art propio del equipo, no sobre un benchmark independiente. La model card recomienda volver a medir sobre el arte propio antes de reutilizar los umbrales, y recuerda que la puntuacion no esta calibrada como probabilidad. Los datos completos de precision, recall, average precision y AUC estan en `residual05/metrics.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; con 954.371 parametros, los pesos en fp32 ocupan aproximadamente 3,8 MB y en bf16 unos 1,9 MB, por lo que el uso de memoria sera minimo.
- GPU recomendadas: no se especifican; cualquier GPU moderna puede ejecutar el modelo.
- Compatibilidad con GPU de consumo: cabe con holgura en cualquier GPU de consumo actual y tambien en CPU.
- Opciones de despliegue: PyTorch (Safetensors) via el script de carga del repositorio y runtime ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a una CNN de clasificacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Solstice Sieve es un clasificador especifico de dominio para curacion de sprites de pixel art de 32x32; no se dispone de datos sobre alternativas equivalentes de otros autores para comparar parametros, contexto, rendimiento, licencia o disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Sieve (Residual 05) | 954.371 | no aplica (clasificacion de imagenes) | ROC AUC 0,98 en evaluacion ciega propia | Apache 2.0 | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La puntuacion es un ranking no calibrado, no una probabilidad: un valor alto indica que conviene revisar el sprite, no que deba eliminarse.
- El modelo esta disenado para ordenar colas de revision, no para borrado automatico; la model card insiste en que una persona confirme antes de eliminar cualquier sprite.
- Precision baja en paquetes ya limpios: en la evaluacion ciega, la precision con p ≥ 0,95 es de 0,16 porque la mayoria de los problemas faciles ya habian sido retirados; los sprites que siguen puntuando alto son mayoritariamente correctos.
- Recall bajo en paquetes limpios, con intervalos amplios: los sprites malos restantes son raros y suelen puntuar bajo en las cuatro versiones.
- Los umbrales deben recalibrarse sobre el arte propio: las metricas se midieron sobre pixel art del propio equipo, no sobre un benchmark independiente.
- Sesgo conocido en la evaluacion secundaria: muchos sprites de Krea se eligieron para revision por puntuaciones de versiones anteriores (especialmente Residual 03), lo que favorece a las versiones que los seleccionaron y hace optimistas las cifras de precision a p ≥ 0,95 presentadas en esa tabla.
- Alcance restringido: clasificador de sprites de 32x32 con el preprocesamiento fijado por el equipo; no se documentan capacidades fuera de ese dominio ni soporte multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- El repositorio figura con 0 descargas y 0 likes y con un tamano de 0,0 GB en el momento de la consulta, lo que sugiere un proyecto muy reciente (creado el 2026-12-09) y poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-sieve
- Modelo relacionado (Solstice 62M): https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Autor (GitHub): https://github.com/thalismind
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Metrica completa de Residual 05: `residual05/metrics.json` (incluido en el repositorio)
- Licencia: `LICENSE` (incluido en el repositorio)

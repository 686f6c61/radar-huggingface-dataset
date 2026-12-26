# Tiiao/collab-wcadam

## Resumen

`Tiiao/collab-wcadam` es un repositorio de pesos y checkpoints de entrenamiento de modelos de lenguaje de la clase Marin de 130 millones de parametros, exportados a partir de las ejecuciones de la colaboracion «wcadam». No es un modelo publicado y listo para usar con una model card estandar: es un archivo de experimentos, con un export de pesos en FP32 dividido en dos partes (`f_d_2x`, paso 10240) y varios directorios de checkpoints completos de estado de entrenamiento (modelo, estado del optimizador y estados RNG) para las ejecuciones de referencia `plain_gf_row_130m_1x_fa3` y `plain_gf_row_130m_2x_fa3`.

El repositorio ocupa 665,3 GB y contiene ficheros `.pt` de `torch.save`, no safetensors ni GGUF, por lo que no se puede cargar directamente con las herramientas habituales de inferencia sin un script de conversion propio. Su interes es fundamentalmente de investigacion y reproducibilidad: permite reconstruir el estado exacto de entrenamiento de cada ejecucion, verificar hashes SHA-256 y volver a arrancar o auditar experimentos.

La licencia figura como `other` sin texto asociado en la informacion disponible, y no se declaran idiomas ni pipeline de inferencia. La ficha resume lo que se puede afirmar con rigor a partir de los datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (clase Marin, 130M) con atencion FlashAttention 3 (FA3) |
| Parametros totales | no disponible (clase denotada como 130M por el autor) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se exportan en FP32; el resto son checkpoints en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia disponible) |
| Formato de pesos | `.pt` (`torch.save`); en `f_d_2x` los pesos van divididos en dos ficheros; en `runs/` son checkpoints de entrenamiento completos |

## Arquitectura y entrenamiento

El autor describe los modelos como ejecuciones de la clase Marin de 130M de parametros. La ejecucion `f_d_2x` se entreno en 4 GPU H100 con semilla 0 y su checkpoint final es el paso 10240, exportado solo en pesos y en FP32, dividido en dos partes (`model_part1.pt` de 528.414.589 bytes y `model_part2.pt` de 535.756.477 bytes). Cada parte es un diccionario `torch.save` con las claves `model`, `config`, `step`, `part` y `keys`; el estado completo se reconstruye fusionando los dos diccionarios `model` y la clave `keys` contiene la lista ordenada completa de nombres de tensor.

Por lo demas, sin prefijos, capas ni funcion de activacion de ese export concreto: las ejecuciones de referencia bajo `runs/` son «R1 strong Marin baselines» con RMSNorm «gain-free plain», AdamW por filas en las tablas, inicializacion estandar y FA3. Cada `.pt` de `runs/` es un checkpoint completo de entrenamiento escrito por `torch.save` byte a byte, con modelo, estado del optimizador y estados RNG, mas el paso y la configuracion de la ejecucion; cada fichero tiene un marcador `.pt.done` de 0 bytes y un manifiesto `SHA256SUMS` verificable con `sha256sum -c`. La ejecucion `plain_gf_row_130m_1x_fa3` incluye 8 checkpoints (pasos 250 a 5120, 17.004.740.344 bytes); `plain_gf_row_130m_2x_fa3` incluye 13 checkpoints (pasos 250 a 10240, 27.630.703.059 bytes). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Exportacion y reconstruccion de pesos de modelos de lenguaje de 130M de parametros desde diccionarios `torch.save`.
- Reproduccion exacta de ejecuciones: los checkpoints de `runs/` incluyen estado del optimizador y RNG, lo que permite reanudar entrenamientos en el mismo estado.
- Verificacion de integridad mediante SHA-256 y manifiestos `SHA256SUMS` por ejecucion.
- Comparacion entre configuraciones de entrenamiento (escalado 1x frente a 2x, misma receta `plain_gf_row` con FA3).
- Capacidades de generacion de texto, razonamiento, codigo o tool calling: no disponibles en la informacion proporcionada; no hay model card funcional ni pipeline declarado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de experimentos de entrenamiento: cargar el checkpoint `.pt` con `torch.load`, recuperar modelo, optimizador y estados RNG, y continuar el entrenamiento desde el paso exacto indicado, gracias a que cada `.pt` incluye el paso y la configuracion de la ejecucion.
- Auditoria de integridad de pesos: verificar los ficheros descargados con `sha256sum -c SHA256SUMS` dentro de `runs/<run>/` y comparar los hashes listados en la model card antes de usar los checkpoints.
- Analisis de trayectoria de entrenamiento: comparar los 8 checkpoints de `plain_gf_row_130m_1x_fa3` (pasos 250 a 5120) o los 13 de `plain_gf_row_130m_2x_fa3` (pasos 250 a 10240) para estudiar la evolucion de pesos, normas o perdidas a lo largo del entrenamiento.
- Estudio del efecto del escalado en datos: las dos ejecuciones `1x` y `2x` de la misma receta permiten comparar, a igualdad de pasos, el impacto de duplicar el presupuesto de datos con los mismos pesos exportados por el autor.
- Conversion a formatos de inferencia: fusionar las dos partes de `f_d_2x` con las claves `keys` y recalcular el estado, y a partir de ahi exportar a safetensors, GGUF o un formato compatible con vLLM o llama.cpp para servir un modelo de 130M.
- Reutilizacion del esqueleto de carga para otros checkpoints Marin: los diccionarios con `model`, `config`, `step`, `part` y `keys` sirven como spec practica para escribir un loader propio en un pipeline de experimentacion.
- Arranque de linea base para ablaciones: al haber checkpoints intermedios, se puede partir de un paso temprano para probar cambios de receta (RMSNorm con o sin ganancia, AdamW por filas) sin repetir el entrenamiento desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta tamanos de fichero y hashes SHA-256, no metricas de evaluacion (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma directa; como orden de magnitud, un modelo de 130M en FP32 ocupa aproximadamente 0,52 GB en pesos, y el checkpoint completo con optimizador en `runs/` ronda los 2,1 GB por fichero `.pt`, lo que sugiere un estado de entrenamiento de ese orden.
- GPU recomendadas: no se indican para inferencia; el entrenamiento de `f_d_2x` se realizo en 4 GPU H100.
- GPU de consumo: no disponible; no hay datos de memoria de pico ni de capas, por lo que no se puede confirmar en que consumer GPU cabe con holgura.
- Opciones de despliegue: no disponibles de forma nativa; el formato `.pt` con diccionario dividido no es compatible con llama.cpp, Ollama, vLLM o TGI sin conversion previa a safetensors o GGUF.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 665,3 GB; la descarga selectiva con `hf download` permite bajar solo una ejecucion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Tiiao/collab-wcadam | 130M (clase Marin) | no disponible | other | `.pt` (FP32 y checkpoints de entrenamiento) | Coleccion de runs y pesos sin model card funcional |
| Modelos Pythia 160M | 160M | 2048 tokens (referencia del autor) | Apache 2.0 | safetensors / GGUF | no disponible en la informacion proporcionada |
| Modelos SmolLM2 135M | 135M | 8192 tokens (referencia del autor) | Apache 2.0 | safetensors / GGUF | no disponible en la informacion proporcionada |
| Modelos MobileLLM 125M | 125M | 2048 tokens (referencia del autor) | Apache 2.0 | safetensors | no disponible en la informacion proporcionada |

Los modelos de la columna comparativa se incluyen a modo de referencia por tamano; sus cifras no provienen de la informacion suministrada en esta busqueda y no se han verificado aqui. Lo unico comparable con datos propios es la ejecucion interna `1x` frente a `2x` de la misma receta Marin.

## Limitaciones y advertencias

- No es un modelo listo para produccion: falta una model card util, tokenizer, configuracion de inferencia y pipeline, y los pesos estan en diccionarios `torch.save` divididos.
- Licencia `other` sin texto disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- El formato `.pt` obliga a ejecutar `torch.load`, con el riesgo de seguridad asociado a la deserializacion de pickles de origen externo.
- El repositorio completo ocupa 665,3 GB, lo que puede exceder la cuota de disco habitual; hay que descargar por ejecucion.
- Los checkpoints de `runs/` incluyen estado del optimizador y RNG, por lo que son mucho mas pesados (~2,1 GB por paso) que los pesos que realmente se necesitan para inferir.
- No se han publicado evaluaciones de calidad, sesgos, alucinacion ni cobertura linguistica; cualquier afirmacion al respecto seria especulativa.
- La model card aparece truncada en la informacion disponible y podria faltar detalle de otras ejecuciones o de la licencia.
- Los idiomas y la longitud de contexto no constan; no se debe asumir soporte multilingue ni ventanas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiiao/collab-wcadam
- Descarga de una ejecucion concreta: `hf download Tiiao/collab-wcadam --include "runs/plain_gf_row_130m_1x_fa3/*" --local-dir <dir>`
- Descarga del export `f_d_2x`: `hf download Tiiao/collab-wcadam --include "f_d_2x/*" --local-dir <dir>`
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.

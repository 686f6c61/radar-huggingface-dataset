# WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all

## Resumen

Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all es una cuantizacion de 2 bits (precision mixta) del modelo Hy4.1-flash de Tencent, publicada por el desarrollador independiente WaveCut. El modelo original tiene 220.000 millones de parametros, de los cuales unos 63.000 millones corresponden a su tabla de consulta Engram, y activa aproximadamente 12.000 millones por token gracias a su arquitectura MoE. Esta version comprime los expertos enrutados a 2 bits por peso de media mediante OrbitQuant y codificacion en trellis STQ, reduciendo el fichero principal a 45,4 GB (42,24 GiB).

El proposito de esta cuantizacion es hacer viable la inferencia de un modelo de 220B en hardware de consumo: con el runtime NInfer-all puede ejecutarse en una sola GPU de 24 GB manteniendo los expertos en memoria de host, o en dos GPU de 24 GB con los expertos residentes en GPU (salvo la tabla Engram, que se lee de disco). Segun el autor, el error en las respuestas del propio modelo es aproximadamente la mitad que el de la version publica comparable EXL3 2.0.

Es relevante ahora porque demuestra que la combinacion de cuantizacion calibrada por capas (1,5 a 3 bits por experto, con media de 2 bits) y residencia hibrida en memoria permite servir modelos de frontera de 220B en estaciones de trabajo con dos RTX 3090/4090, algo impracticable con cuantizaciones GGUF de 45 GB segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla Engram (modelo base tencent/Hy4.1-flash) |
| Parametros totales | 220B (63B en la tabla Engram de consulta) |
| Parametros activos | ~12B por token (16 de los 20.992 expertos enrutados por capa) |
| Longitud de contexto | Hasta 65.536 tokens (--max-context 65536 en NInfer-all) |
| Tipos de cuantizacion | OrbitQuant calibrado + STQ (trellis code) de 2 bits medios; expertos a 1,5 / 1,75 / 2 / 2,5 / 3 bits; tabla Engram en IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | .ninfer (runtime NInfer-all); modelo principal 42,24 GiB, tabla Engram 33,19 GiB |

## Arquitectura y entrenamiento

El modelo base, Hy4.1-flash de Tencent, es un transformer MoE de 220B parametros con un diseno poco habitual: una tabla Engram de consulta de 63B parametros que mapea secuencias cortas de tokens y se lee dinamicamente de disco. Cada token activa unos 12B parametros, con 16 de los 20.992 expertos enrutados por capa. Los expertos contienen la mayor parte de los pesos (37,3 GB en esta cuantizacion) y las demas matrices suman 8,0 GB, conformando los 45,4 GB del fichero principal.

La cuantizacion fue calibrada por WaveCut con OrbitQuant sobre respuestas generadas por el propio modelo y texto adicional. Cada experto recibe entre 1,5 y 3 bits segun su sensibilidad al error, dentro de un presupuesto global de 2 bits. Los pesos se almacenan en STQ, un codigo trellis, y la tabla Engram en IQ4_NL. No se dispone de detalles sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO) ni sobre tecnicas de decodificacion especulativa en esta version.

## Capacidades

- Generacion de texto en modo base (pipeline text-generation).
- Razonamiento y generacion de codigo heredados del modelo base Hy4.1-flash; en esta cuantizacion, el objetivo declarado es el texto.
- Handling de contexto largo: hasta 65.536 tokens mediante --max-context en NInfer-all.
- Ejecucion con expertos residentes en host o en GPU: el autor menciona cache en GPU de los expertos mas usados en el modo de una tarjeta.
- Tensores paralelos (--tensor-parallel) para repartir los expertos entre dos GPU.
- Especializacion de cuantizacion mixta (bits por experto), que preserva mejor los expertos criticos.
- No disponible: soporte de tool calling, agentes, vision, audio, thinking mode o capacidades multilingues explicitas (idiomas no declarados).

## Casos de uso

- Servidor de inferencia local de alto rendimiento: desplegar un modelo de 220B en dos RTX 3090/4090 de 24 GB con todos los expertos en GPU (salvo Engram en disco) usando --tensor-parallel --devices 0,1, adecuado para laboratorios o equipos con equipos de consumo que quieren modelos de frontera sin cluster.
- Inferencia con una sola tarjeta de 24 GB: el modo --expert-residency host permite servir el modelo con expertos en memoria de host (35 GiB fijados) y los mas usados en cache GPU, util para prototipado y pruebas puntuales.
- Generacion de texto en lote con contexto largo: el soporte de 65.536 tokens permite tareas como resumen de documentos extensos o analisis de repositorios, aunque la model card indica max-concurrency 1 en los comandos de ejemplo, por lo que el batching concurrente queda limitado.
- Experimentacion en investigacion sobre cuantizacion extrema: comparar el error de STQ 2 bits frente a EXL3 2.0 y GGUF de 45 GB en respuestas del propio modelo, dado que el autor publica estos datos de referencia.
- Validacion de pipelines de compresion MoE: los expertos calibrados a 1,5-3 bits por relevancia al error sirven como referencia para quien investiga asignacion de presupuesto de bits en modelos de mezcla de expertos.
- Evaluacion de despliegues hibridos GPU/CPU/disco: el flujo con tabla Engram en disco y expertos en host o GPU es un caso de estudio real de offloading de memoria para inferencia de modelos que exceden la VRAM disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta comparativas de error de cuantizacion: el error en respuestas del propio modelo es aproximadamente la mitad que EXL3 2.0 y menor que dos GGUF con 45 GB de expertos; existen dos versiones con 42 GB mas precisas, y la version 2.4 bits (74,6 GB) tiene 0,58 del error en respuestas del modelo y 0,81 en otro texto.

## Requisitos de hardware

- VRAM para inferencia: dos GPU de 24 GB con todos los expertos en GPU; una sola GPU de 24 GB con expertos en memoria de host (35 GiB de RAM fijada, segun las instrucciones del autor). La version 2.4 bits reduce esto a 9 GiB de RAM en dos tarjetas de 24 GB.
- GPU recomendadas: cualquier GPU de 24 GB (RTX 3090/4090) en configuracion unica o doble. El runtime ofrece imagen Docker cuda13.4 y cuda12.9 para Pascal y Volta.
- Almacenamiento: descarga de 81 GB; el autor recomienda mantener ambos ficheros (.ninfer principal y tabla Engram) en SSD.
- Opciones de despliegue: exclusivamente NInfer-all (servidor ninfer-serve) desde 2026-12-26.7 o posterior; imagen ghcr.io/iamwavecut/ninfer-all. No compatible con vLLM, llama.cpp, Ollama ni TGI, segun el formato .ninfer y la libreria declarada.
- Latencia y throughput: no disponibles; los comandos de ejemplo indican --max-concurrency 1.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Precision relativa declarada | Runtime | Licencia |
|---|---|---|---|---|---|---|
| Esta version | 220B (12B activos) | STQ 2 bits medios | 45,4 GB + 33,19 GiB Engram | Referencia | NInfer-all | tencent-hy-license |
| Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all | 220B (12B activos) | STQ 2,4 bits | 74,6 GB total (0,58 error en respuestas) | Mejor | NInfer-all | tencent-hy-license |
| EXL3 2.0 (version publica del mismo tamano) | 220B (12B activos) | EXL3 2,0 bits | No disponible | Doble error en respuestas | No disponible | No disponible |
| GGUF 45 GB de expertos (dos versiones probadas) | 220B (12B activos) | GGUF | 45 GB de expertos | Peor que esta version | No disponible | No disponible |

## Limitaciones y advertencias

- Exclusividad de runtime: solo funciona en NInfer-all 2026-12-26.7 o posterior; sin ese software no hay forma practica de usar los pesos .ninfer.
- La tabla Engram (33,19 GiB) es obligatoria y se lee de disco, lo que condiciona el rendimiento segun el almacenamiento (el autor recomienda SSD).
- La cuantizacion a 2 bits medios introduce error de cuantizacion; el propio autor admite que la version 2.4 bits es mas precisa y que existen versiones con 42 GB de expertos aun mas exactas.
- Materia de uso: la cuantizacion esta orientada a texto; capacidades multimodales o de otro tipo del modelo base no estan verificadas aqui.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta documentado.
- Licencia tencent-hy-license (other): hay que revisar el fichero LICENSE del repositorio para condiciones comerciales, ya que no es una licencia OSI y puede imponer restricciones.
- Sin datos de benchmarks independientes que validen el rendimiento de la cuantizacion mas alla de las mediciones del autor.
- Concurrencia limitada a 1 en los comandos de ejemplo (--max-concurrency 1), por lo que el throughput en produccion puede ser bajo.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente como en todo modelo de generacion; agravado por la cuantizacion agresiva en casos de margen estrecho.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Base GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Version 2.4 bits: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all
- Runtime NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Guia Hy4-Flash en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/hy4-flash.html
- Contacto del autor (sponsorship): https://selit.ski/#contact

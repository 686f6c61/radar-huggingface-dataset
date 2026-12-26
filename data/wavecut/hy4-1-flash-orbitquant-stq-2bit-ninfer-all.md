# WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all

## Resumen
Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all es una distribucion cuantizada del modelo Hy4.1-flash de Tencent, publicada por WaveCut, orientada a inferencia local en GPU de consumo. El original es un modelo MoE de 220B parametros totales, de los cuales 64B corresponden a una tabla de busqueda Engram y unos 12B estan activos por token.

La version publicada reduce los expertos enrutados a 2 bits por peso de media mediante OrbitQuant, una calibracion sobre respuestas del propio modelo y texto adicional, y los almacena en STQ, un codigo de trellis. El archivo principal ocupa 42,24 GiB (45,4 GB) y la tabla Engram opcional 33,19 GiB (requerida), con un total de descarga de 81 GB.

Su relevancia radica en que permite ejecutar un modelo de 220B con contexto de hasta 65.536 tokens en una sola tarjeta de 24 GB manteniendo los expertos en memoria de host, o en dos tarjetas de 24 GB con todos los expertos residentes en GPU. Es, no obstante, un formato propiedad de un runtime concreto (NInfer-all), lo que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla Engram (lookup de secuencias cortas de tokens) |
| Parametros totales | 220B (64B en la tabla Engram) |
| Parametros activos | Aproximadamente 12B por token |
| Longitud de contexto | Hasta 65.536 tokens (configurable con `--max-context`) |
| Tipos de cuantizacion | STQ trellis code en expertos enrutados con precision mixta (1,5, 1,75, 2, 2,5 y 3 bits por experto, media de 2 bits); tabla Engram en IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (licencia de Tencent para la familia Hy) |
| Formato de pesos | `.ninfer` (exclusivo de NInfer-all) |

## Arquitectura y entrenamiento
Hy4.1-flash es un modelo de mezcla de expertos de 220B parametros con 20.992 redes expertas pequenas repartidas por capas, de las que se activan 16 por capa y por token. Se anade una tabla Engram de 64B parametros que funciona como lookup de secuencias cortas de tokens y que el modelo consulta desde disco en esta distribucion.

La cuantizacion se realizo con OrbitQuant, calibrando cada experto sobre respuestas del propio modelo y otros textos, y asignando entre 1,5 y 3 bits por experto segun el impacto de su error en la salida, con un presupuesto medio de 2 bits. El autor reporta que el error medido sobre respuestas del modelo es aproximadamente la mitad que el de la version publica EXL3 2.0 y menor que el de dos archivos GGUF con 45 GB de expertos, aunque senala que existen dos versiones de 42 GB mas precisas. No se dispone de datos sobre el proceso de entrenamiento original (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades
- Generacion de texto en ingles principal y posiblemente otros idiomas (no se detalla la lista de idiomas soportados).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Hy4.1-flash.
- Uso de contexto largo: hasta 65.536 tokens en la configuracion documentada.
- Ejecucion local en GPU de consumo de 24 GB mediante offload de expertos a memoria de host o disco.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso
- Asistentes conversacionales de contexto largo en estaciones de trabajo con una RTX 4090: con 65.536 tokens de ventana se pueden mantener hilos largos o cargar documentos extensos completos sin resumir.
- Prototipado de aplicaciones con modelos de 220B sin acceso a GPUs de centro de datos: el offload de expertos a host permite experimentar con arquitecturas MoE grandes en hardware de 24 GB.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores que quieran reproducir o comparar OrbitQuant/STQ frente a EXL3 o GGUF en el mismo modelo base.
- Procesamiento de documentos y corpus en modo batch: con `ninfer-serve` y concurrencia 1 se puede procesar texto secuencialmente en una sola GPU, util para pipelines nocturnos.
- Generacion de codigo y respuesta tecnica local: al derivar de un 220B con 12B activos, mantiene capacidad de generacion de codigo razonable a cambio de velocidad reducida.
- Investigacion sobre tablas de memoria Engram: la variante documenta explicitamente la lectura de la tabla desde disco, lo que facilita estudiar su efecto en calidad y latencia.
- Entornos con requisitos de confidencialidad: la inferencia es completamente local, sin llamadas a API externas, adecuada para datos sensibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una comparacion cualitativa del error de cuantizacion frente a EXL3 2.0 y frente a dos GGUF de 45 GB de expertos.

## Requisitos de hardware
- VRAM para una tarjeta: 24 GB con `--expert-residency host` (expertos en RAM de host, los mas usados en caché de GPU).
- VRAM para dos tarjetas: dos GPU de 24 GB con `--tensor-parallel --devices 0,1` (todos los expertos en GPU excepto la tabla Engram).
- RAM de host: aproximadamente 44 GiB, 35 GiB de ellos fijados (pinned), por lo que se recomienda planificar 64 GB. El autor advierte de que no se probo ningun host con menos de 503 GB, aunque `--expert-residency disk` reduce mucho el requisito.
- Disco: 81 GB de descarga total, idealmente en SSD, ya que la tabla Engram se lee desde disco.
- Opcion de residencia en disco: `--expert-residency disk` deja los expertos en el archivo y reduce drasticamente la memoria necesaria.
- Despliegue: exclusivamente con NInfer-all 2026-12-26.7 o posterior (probado con 2026-12-26.9), con binarios para Linux y Windows o imagenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta).
- No es compatible con llama.cpp, vLLM, TGI ni Ollama, al usar un formato propietario.
- Latencia y throughput: no disponibles de forma cuantificada; el autor indica que en la medicion con dos tarjetas y sin draft models, la memoria libre era escasa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash OrbitQuant STQ 2bit (NInfer-all) | 220B (12B activos) | 65.536 | STQ 2 bits mixta | tencent-hy-license | NInfer-all |
| Hy4.1-flash (original) | 220B (12B activos) | No disponible | BF16/FP | tencent-hy-license | Hugging Face |
| Xylolabs/Hy4.1-flash-GGUF | 220B (12B activos) | No disponible | GGUF (45 GB de expertos) | tencent-hy-license | llama.cpp y compatibles |
| Version EXL3 2.0 de Hy4.1-flash (publica) | 220B (12B activos) | No disponible | EXL3 2 bits | tencent-hy-license | Runtime EXL3, no especificado |

El autor indica que el error medido de la distribucion STQ es aproximadamente la mitad que el de EXL3 2.0 y menor que el de dos GGUF con 45 GB de expertos, pero admite que dos versiones de 42 GB son mas precisas.

## Limitaciones y advertencias
- Dependencia total de NInfer-all: el archivo `.ninfer` no funciona con llama.cpp, vLLM, TGI, Ollama ni otros runtimes habituales.
- La tabla Engram (33,19 GiB) es obligatoria y se lee desde disco, lo que introduce latencia y requiere almacenamiento SSD.
- La cuantizacion de 2 bits en promedio en expertos puede degradar capacidades en dominios no cubiertos por la calibracion; el autor no reporta evaluaciones estandar.
- La licencia tencent-hy-license impone condiciones que deben revisarse antes de cualquier uso comercial; no se especifican los detalles en la informacion proporcionada.
- Idiomas soportados no documentados.
- No se han publicado benchmarks estandar ni medidas de throughput o latencia, por lo que el rendimiento real es desconocido hasta ser medido.
- La configuracion de dos tarjetas con el comando documentado no ha sido probada en esa forma; el autor recomienda anadir `--spec none` o reducir `--max-context` si se agota la VRAM.
- El modelo base es del tipo MoE grande: la calidad depende del offload y de la memoria disponible, y el requisito de RAM de host puede limitar el despliegue en estaciones de trabajo modestas.
- Riesgo de alucinacion y sesgos heredado del modelo base; no hay informacion especifica.

## Enlaces
- [Hugging Face: WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all](https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all)
- [Modelo base: tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- [Modelo base GGUF: Xylolabs/Hy4.1-flash-GGUF](https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF)
- [Repositorio OrbitQuant](https://github.com/iamwavecut/OrbitQuant)
- [Repositorio NInfer-all](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Guia Hy4-flash en NInfer-all](https://iamwavecut.github.io/ninfer-all/docs/hy4-flash.html)
- [Archivo del modelo: Hy4.1-flash-OrbitQuant-STQ-2bit-ninferall-v4.ninfer](https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all/blob/main/Hy4.1-flash-OrbitQuant-STQ-2bit-ninferall-v4.ninfer)
- [Tabla Engram: Hy4.1-flash-Engram-IQ4_NL-ninferall-v4.ninfer](https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all/blob/main/Hy4.1-flash-Engram-IQ4_NL-ninferall-v4.ninfer)

# Thi2011/HPKIA-Qwen3-14B-p3c

## Resumen

HPKIA-Qwen3-14B-p3c es una version cuantizada del modelo Qwen/Qwen3-14B distribuida por el usuario Thi2011 en formato propietario `.hpkia v2.0`, un contenedor binario sin pickle y preparado para `mmap` generado por el motor de compresion HPKIA v2.0 (FWHT128, RVQ asimetrico y runtime Triton). No es un modelo nuevo: los pesos subyacentes corresponden al Qwen3-14B de Alibaba, con arquitectura Qwen3 (QK-Norm, sin bias en atencion), y la aportacion del autor es el esquema de compresion que reduce el modelo a un cartucho de 5.839,42 MB.

El perfil de compresion `p3c` asigna distinto numero de capas residuales de cuantizacion (RVQ) segun el tipo de tensor: G=4 L=3 para atencion, G=8 L=4 para el bloque 0 y la salida, L=3 para `ffn_down`, L=2 para `gate/up`, con calibracion RMS. El modelo declara resultados operativos medidos en una RTX 5060 de 8 GB bajo Windows WDDM: prefill de 433 a 623 tok/s con coseno de similitud 0,99989 en bloques de 512 tokens, y decodificacion de 16,7 a 24,1 tok/s segun el tamano de KV cache en FP8.

Su relevancia es de nicho pero concreta: permite ejecutar un modelo de 14.000 millones de parametros en una GPU de consumo de 8 GB con una perdida de calidad declarada moderada (HumanEval-40 87,50 %, GSM8K-30 76,67 %), usando un runtime nativo en Go/CUDA o una toolchain Python/Triton. La ficha debe leerse teniendo en cuenta que los datos provienen unicamente de la model card del autor y no hay evaluacion independiente publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso con QK-Norm y sin bias en atencion) |
| Parametros totales | 14B (modelo base Qwen/Qwen3-14B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | RVQ asimetrico con FWHT128 (perfil `p3c`: G=4 L=3 en atencion; G=8 L=4 en bloque 0 y salida; L=3 en `ffn_down`; L=2 en `gate/up`), mas calibracion RMS y KV cache FP8 |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen3-14B) |
| Licencia | Apache-2.0 (motor), pesos base sujetos a la licencia upstream Qwen3-14B (Apache-2.0) |
| Formato de pesos | `.hpkia` v2.0 (binario, sin pickle, mkmap-ready); cartucho de 5.839,42 MB |
| Tamano del repositorio | 6,1 GB |
| Libreria / framework | hpkia-v2 (runtime nativo Go/CUDA v3.x y toolchain Python/Triton v2_triton) |
| Modelo base | Qwen/Qwen3-14B |
| Fecha de creacion | 2026-12-01 |
| Fecha de actualizacion | 2026-12-13 |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-14B original: transformer denso con normalizacion de queries y keys (QK-Norm) y sin bias en las proyecciones de atencion. No se ha entrenado un modelo nuevo, sino que se han recomprimido los pesos mediante el motor HPKIA v2.0, que aplica una transformada de Hadamard rapida de tamano 128 (FWHT128) y una cuantizacion vectorial residual (RVQ) asimetrica con distinto numero de grupos (G) y niveles (L) en funcion del tipo de tensor. Los tensores de atencion usan la configuracion mas fina (G=4, L=3) y las proyecciones `gate/up` del MLP la mas agresiva (L=2), con una capa extra de calibracion RMS.

No se dispone de informacion sobre datos de entrenamiento, tokens vistos, composicion del dataset ni procesos de RLHF/DPO, ya que la model card solo documenta el proceso de compresion. Tampoco hay datos sobre entrenamiento con destilacion de conocimiento: el autor indica explicitamente "zero KD" al presentar las metricas de calidad, es decir, las cifras reportadas corresponden al Qwen3-14B original comprimido sin reentrenamiento posterior.

## Capacidades

- Generacion de texto en castellano y otros idiomas heredados del Qwen3-14B (la model card no lista idiomas verificados).
- Razonamiento de multiples pasos y modo de pensamiento (thinking), segun las capacidades nativas de Qwen3; la card no documenta configuracion especifica aunque el modelo base soporta etiquetas think.
- Generacion de codigo: el autor reporta 87,50 % en HumanEval-40 sobre la version comprimida.
- Resolucion de problemas matematicos: 76,67 % en GSM8K-30.
- Recuperacion exacta tipo needle-in-a-haystack: el autor cita acierto exacto en una prueba de 14 mm (Lote 412), sin detallar la configuracion.
- Ejecucion con KV cache en FP8 y kernel `gqa_sdpa_decode_kernel` para acelerar la decodificacion.
- Soporte de tool calling y function calling: heredado del modelo base, no validado de forma independiente en esta version comprimida.
- Soporte de agentes: no documentado especificamente para el cartucho `.hpkia`.

## Casos de uso

- Inferencia en GPU de consumo de 8 GB: el cartucho de 5,84 GB permite cargar un modelo de 14B en una RTX 5060 8 GB o similar, algo inviable con pesos en FP16 (unos 28 GB). Adecuado para prototipos, demostraciones locales y despliegues en estaciones de trabajo sin GPU de datacenter.
- Generacion de codigo asistida en local: con 87,50 % en HumanEval-40 y un runtime que alcanza 433-623 tok/s en prefill, sirve para autocompletado y generacion de funciones en entornos sin acceso a APIs externas.
- Razonamiento y matematicas en entornos aislados: el 76,67 % en GSM8K-30 lo hace util para resolver problemas aritmeticos y ejercicios educativos en portatiles o equipos con GPU consumer.
- Recuperacion de informacion en documentos largos: el autor reporta acierto exacto en una prueba de needle retrieval; combinado con la KV cache FP8 puede desplegarse en chat sobre documentos largos locales.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparen RVQ con otros metodos (GPTQ, AWQ, bitsandbytes) pueden usar este cartucho como referencia reproducible gracias al perfil `p3c` documentado y a la herramienta de benchmark incluida.
- Despliegue embebido con runtime nativo en Go/CUDA: la variante `hpkia.exe` y `hpkia-worker-v3.exe` elimina la dependencia de Python y Triton, lo que simplifica la distribucion en equipos Windows sin entorno cientifico instalado.
- Chat conversacional offline con multiples turnos: el soporte de KV cache FP8 en 1K y 2K tokens permite mantener contexto corto con tasas de 16-24 tok/s, suficiente para asistencia interactiva.

## Benchmarks y rendimiento

| Benchmark | HPKIA-Qwen3-14B-p3c | Otros modelos | Notas |
|---|---|---|---|
| HumanEval-40 | 87,50 % | no disponible | Medido segun el autor, sin destilacion de conocimiento |
| GSM8K-30 | 76,67 % | no disponible | Medido segun el autor sobre el cartucho comprimido |
| Needle retrieval | acierto exacto (14 mm, Lote 412) | no disponible | Prueba de recuperacion de aguja, sin descripcion detallada |
| Prefill 512 tokens (RTX 5060 8 GB WDDM) | 0,82-1,18 s (433-623 tok/s), CosSim 0,99989 | no disponible | Modo Full |
| Decode (RTX 5060 8 GB WDDM, KV FP8 2K) | 16,68-17,28 tok/s | no disponible | Con KV FP8 1K y `gqa_sdpa_decode_kernel`: 22,9-24,1 tok/s |
| Comparacion contra Qwen3-14B sin comprimir | no disponible | no disponible | La card no publica la referencia FP16/BF16 |

Los valores proceden exclusivamente de la model card del autor. No hay replicaciones independientes ni resultados de MMLU, MT-Bench ni otros benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada: el cartucho ocupa 5.839,42 MB en disco; la card reporta ejecucion completa en una GPU de 8 GB (RTX 5060 8 GB bajo Windows WDDM), lo que deja un margen reducido para KV cache y buffers de trabajo.
- GPU recomendadas: la unica configuracion medida es una RTX 5060 de 8 GB. No hay datos para A100, H100, RTX 4090 ni otras tarjetas.
- GPU consumer: si, con 8 GB siempre que se usen las configuraciones KV FP8 1K o 2K. No se documenta una cuantizacion aun menor.
- Opciones de despliegue:
  - Runtime nativo Go/CUDA (`hpkia.exe` y `hpkia-worker-v3.exe`) desde GitHub Releases, sin Python ni Triton.
  - Toolchain Python/Triton (`engine.v2_triton chat` y `bench`) tras `pip install -e .` del repositorio.
- Latencia y throughput: prefill 0,82-1,18 s para 512 tokens (433-623 tok/s); decode 16,68-17,28 tok/s con KV FP8 2K y 22,9-24,1 tok/s con KV FP8 1K.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato `.hpkia` solo lo interpreta el motor HPKIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Qwen3-14B-p3c | 14B (cartucho de 5,84 GB RVQ) | no disponible | HumanEval-40 87,50 %; GSM8K-30 76,67 % | Apache-2.0 (motor y base) | Hugging Face, runtime propio |
| Qwen/Qwen3-14B (FP16/BF16) | 14B | segun la card oficial de Qwen3-14B, no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-14B | 14B | depende del runtime (llama.cpp) | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa carece de cifras homogeneas porque el autor no publica la evaluacion del modelo base sin comprimir en la misma configuracion de test. La diferencia principal con GGUF es el ecosistema: GGUF funciona con llama.cpp, Ollama y myriad de herramientas, mientras que `.hpkia` solo con el motor HPKIA.

## Limitaciones y advertencias

- Sin evaluacion independiente: todas las metricas (HumanEval-40, GSM8K-30, needle retrieval, throughput) son reportadas por el autor; no hay verificacion externa.
- Perdida de calidad no cuantificada: la card no compara la version comprimida con el Qwen3-14B original en los mismos benchmarks, por lo que no se conoce la degradacion exacta.
- Riesgo de alucinacion: heredado de un modelo de 14B; la cuantizacion agresiva en `gate/up` (L=2) puede introducir ruido adicional no medido.
- Sesgos: dependen del Qwen3-14B base y de sus datos de entrenamiento; no se documenta analisis de sesgos en esta version.
- Idioma: la card no lista idiomas soportados ni evaluaciones en castellano.
- Contexto: no se documenta la longitud de contexto efectiva con KV FP8 1K o 2K, que en la practica limita la ventana util a esos valores en las pruebas reportadas.
- Compatibilidad: el formato `.hpkia` no funciona con vLLM, llama.cpp, Ollama, TGI ni transformers estandar; solo con el runtime HPKIA (Go/CUDA v3.x o Python/Triton v2_triton).
- Estado del repositorio: 0 descargas y 0 likes en el momento de la ficha; la libreria `hpkia-v2` es propia del autor y no aparece en el ecosistema mainstream.
- Requisitos de entorno para el runtime nativo: `hpkia.exe` y `hpkia-worker-v3.exe` se distribuyen desde GitHub Releases; no se detallan versiones de CUDA ni drivers minimos.
- Licencia: motor y pesos base son Apache-2.0, lo que permite uso comercial, pero los terminos y condiciones del proyecto HPKIA deben revisarse antes de industrializar su uso.

## Enlaces

- Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen3-14B-p3c
- Modelo base Qwen/Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio HPKIA (motor y compresor): https://github.com/thiag02011/HPKIA
- Releases del runtime nativo: https://github.com/thiag02011/HPKIA/releases

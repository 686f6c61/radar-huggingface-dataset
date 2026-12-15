# OpenSiOQ/Flint-1.1

## Resumen

Flint-1.1 (OpenSiOQ/Flint-1.1) es una distribucion cuantizada y empaquetada del modelo base RecursiveSI/flint-v1.1, publicada por el usuario OpenSiOQ bajo el formato propietario SIOQ v0.9.3 (identificador de formato `SIOQ0001`). No se trata de un modelo entrenado desde cero, sino de un release de pesos reorganizados en contenedores canonicos alineados a 16 KiB (`layout_abi = 16`) pensados para carga zero-copy en GPUs NVIDIA Blackwell (`sm_12x`) y Volta (`sm_70`) sin duplicar subidas por chip.

El repositorio ocupa 0,3 GB en disco e incluye dos paquetes: `L0/` (21,14 GiB, receta lossless `48× L0_BF16_TOP3` combinada con NVFP4 y BF16, sin ficheros `.safetensors`) y `DFlash2-5.2bpw/` (251 MiB, un drafter especulativo NVFP4 con relacion `4/6 SoScale`, SNR de 22,66 dB y SHA-256 vinculado a `L0/`). La model card reporta metricas de inferencia verificadas en GB10 (122,6 tok/s, 3.853 pp2K) y V100 (220,8 tok/s, 4.398 pp2K, 250K en NIAH), asi como paridad exacta `spec==plain` en 256 de 256 casos.

Su relevancia es de nicho: propone una alternativa a los formatos habituales (GGUF, safetensors, AWQ) para servir modelos cuantizados en entornos NVIDIA concretos, con decodificacion especulativa integrada y sin duplicacion de pesos. La ausencia de datos publicados sobre arquitectura, parametros o entrenamiento del modelo base limita su evaluacion fuera del ecosistema TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: RecursiveSI/flint-v1.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se reporta una prueba NIAH de 250K en V100) |
| Tipos de cuantizacion | NVFP4, BF16; receta lossless `48× L0_BF16_TOP3`; drafter especulativo NVFP4 `4/6 SoScale` a 5,2 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores SIOQ v0.9.3 (`SIOQ0001`, `layout_abi = 16`, alineacion 16 KiB); sin ficheros `.safetensors` en `L0/` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base RecursiveSI/flint-v1.1 (tipo de transformer, numero de capas, dimensiones, atencion, etc.), ni sobre el dataset, numero de tokens o proceso de alineacion (RLHF/DPO). Todo lo publicado en la model card se refiere al empaquetado y a la cuantizacion.

La innovacion tecnica documentada es el formato SIOQ v0.9.3: contenedores canonicos universales alineados a 16 KiB que permiten carga zero-copy en Blackwell (`sm_12x`) y Volta (`sm_70`) sin subidas duplicadas por chip. El paquete `L0/` aplica una receta lossless `48× L0_BF16_TOP3` con capas en NVFP4 y BF16, y el paquete `DFlash2-5.2bpw/` contiene un drafter especulativo NVFP4 (relacion `4/6 SoScale`, SNR 22,66 dB) vinculado criptograficamente a `L0/` mediante SHA-256, lo que habilita decodificacion especulativa con paridad exacta frente a la decodificacion plana (256/256 casos verificados).

## Capacidades

- Generacion de texto autoregresiva mediante el modelo base (capacidades especificas no documentadas).
- Decodificacion especulativa integrada mediante el drafter DFlash2 (NVFP4, 5,2 bpw) con verificacion de paridad `spec==plain`.
- Carga zero-copy en NVIDIA Blackwell (`sm_12x`) y Volta (`sm_70`) con tensor parallelism TP1 y TP2.
- Soporte de contexto largo: se reporta una prueba NIAH de 250K tokens en V100.
- Rendimiento de prompt processing elevado: 3.853 pp2K en GB10 y 4.398 pp2K en V100.
- No se documentan capacidades de vision, audio, tool calling, agentes ni multilingues.

## Casos de uso

- Inferencia en GPUs Volta (V100) heredadas: el paquete `L0/` y el drafter DFlash2 estan verificados en `sm_70` con TP1 y TP2, lo que permite desplegar el modelo en infraestructura V100 existente con 220,8 tok/s y 4.398 pp2K sin migrar a hardware mas reciente.
- Despliegue en NVIDIA GB10 (Blackwell): el formato SIOQ con alineacion de 16 KiB evita duplicar subidas de pesos por chip, lo que resulta adecuado para entornos con memoria escasa como GB10, donde se reportan 122,6 tok/s (190,2 tok/s con codigo directo) y 3.853 pp2K.
- Servicio de contexto largo: la verificacion NIAH a 250K en V100 indica que el modelo soporta ventanas muy extensas, util para resumen de documentos largos, analisis de repositorios completos o recuperacion sobre corpus extensos.
- Decodificacion especulativa en produccion: el drafter `DFlash2-5.2bpw/` (251 MiB) con paridad exacta 256/256 permite acelerar la generacion sin riesgo de divergencia respecto a la decodificacion plana, integrándose en pipelines que ya sirven `L0/`.
- Evaluacion de formatos de cuantizacion: util para investigadores que comparan NVFP4 y recetas lossless `48× L0_BF16_TOP3` frente a GGUF o AWQ en tareas de serving.
- Integracion con TensorFold: el modelo se sirve mediante `gilby/TensorFold` (`engines/flint_sioq`), por lo que encaja en despliegues que ya usan ese runtime y su CLI de descarga selectiva por subcarpeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas son de inferencia:

| Metrica | GB10 (`sm_12x`) | V100 (`sm_70`) |
|---|---|---|
| Throughput de generacion | 122,6 tok/s (190,2 tok/s en codigo directo) | 220,8 tok/s |
| Prompt processing (pp2K) | 3.853 | 4.398 |
| NIAH | no disponible | 250K |
| Paridad especulativa | 256/256 exacta | 256/256 exacta |

## Requisitos de hardware

- VRAM estimada: el paquete `L0/` ocupa 21,14 GiB en disco; el drafter `DFlash2-5.2bpw/` ocupa 251 MiB. La VRAM real de inferencia no esta documentada, pero el tamano de `L0/` sugiere un minimo en torno a 22-24 GiB para cargar los pesos completos.
- GPUs soportadas explicitamente: NVIDIA Blackwell (`sm_12x`, incluido GB10) y Volta (`sm_70`, incluido V100) con TP1 y TP2.
- GPU de consumo: no se documenta soporte para RTX 4090 u otras arquitecturas consumer; el formato esta verificado solo en `sm_12x` y `sm_70`.
- Opciones de despliegue: `gilby/TensorFold` (`engines/flint_sioq`) es el runtime servido por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la ausencia de `.safetensors` en `L0/` impide cargarlo con los runtimes habituales.
- Latencia y throughput: 122,6 tok/s en GB10 (190,2 tok/s en codigo directo) y 220,8 tok/s en V100; pp2K de 3.853 y 4.398 respectivamente.
- Se anuncia un pack futuro `4.5bpw-HSQ4/` v0.9.5 para AMD Strix Halo y Apple Silicon, no disponible aun.

## Comparativa con modelos similares

No disponible. No se dispone de datos de arquitectura, parametros ni benchmarks del modelo base RecursiveSI/flint-v1.1 que permitan compararlo con alternativas de la misma categoria, y el formato SIOQ no es compatible con los runtimes estandar donde se evaluan los modelos comparables.

## Limitaciones y advertencias

- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion: no evaluado; no se publican benchmarks de calidad.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base RecursiveSI/flint-v1.1 debe verificarse por separado.
- Dependencia fuerte del runtime: el formato SIOQ v0.9.3 solo se sirve con `gilby/TensorFold`; no hay pesos `.safetensors` en `L0/`, lo que bloquea el uso con vLLM, llama.cpp, Ollama o TGI.
- Compatibilidad de hardware limitada a Blackwell (`sm_12x`) y Volta (`sm_70`); no se documenta soporte en Ampere, Ada ni arquitecturas consumer.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.
- El pack para AMD Strix Halo y Apple Silicon esta anunciado pero no publicado.
- Las metricas de rendimiento son del autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSiOQ/Flint-1.1
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq

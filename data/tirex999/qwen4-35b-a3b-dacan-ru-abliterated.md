# tirex999/Qwen4-35B-A3B-DACAN-RU-Abliterated

## Resumen

Qwen4-35B-A3B-DACAN-RU-Abliterated es una cuantizacion GGUF publicada por el usuario tirex999 sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de 35B de parametros nominales y 3B activos, segun la nomenclatura del propio identificador. El repositorio combina tres transformaciones: una cuantizacion mixta NVFP4 + Q8_0 (denominada DACAN en el proyecto), una ablacion de 93 proyecciones (o_proj, out_proj, shexp_down y down de expertos) orientada a reducir rechazos, y la fusion de una LoRA llamada Russian-Fix en la cabeza de salida (`output.weight`, lm_head), que mejora el rendimiento en ruso.

El modelo esta pensado para inferencia local en hardware de consumo, en concreto dos GPUs RTX 2080 Ti de 22 GB, con el motor CT200 del propio autor. Su relevancia radica en que demuestra un flujo completo de cuantizacion agresiva, desbloqueo de comportamiento y especializacion linguistica sobre un MoE de Qwen4, con verificacion por sha256 de cada region modificada y mediciones publicadas de velocidad y calidad.

Los pesos ocupan 45,9 GB en el repositorio y el Hub reporta 55.518.096.512 parametros totales. La licencia declarada es Apache 2.0, con advertencias adicionales sobre los componentes NVFP4 y los adaptadores de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B; proyecciones de atencion y expertos con ablacion selectiva |
| Parametros totales | 55.518.096.512 (metadatos del Hub); 35B nominales y 3B activos segun el identificador del modelo |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos en NVFP4 y capas/vocabulario en Q8_0; se incluyen artefactos adicionales `mtp-q2` y `mtp-q8-small` |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 (base y cuantizacion); expertos NVFP4 bajo NVIDIA Open Model License; adaptadores de ablacion y Russian-Fix bajo sus propias condiciones |
| Formato de pesos | GGUF (dos shards `Qwen4-35B-A3B-Swift-NVFP4-Q8_0-00001-of-00002.gguf` y `-00002-of-00002.gguf`), mas `mmproj/`, `mtp-q2/`, `mtp-q8-small/` y `mtp-draft-vocab.bin` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 55,5B de parametros totales de los que solo 3B se activan por token, lo que permite un coste de inferencia propio de un modelo pequeno pese a la capacidad total. Sobre esa base, el autor aplica una ablacion de 93 proyecciones: `o_proj`, `out_proj`, `shexp_down` y las proyecciones `down` de los expertos. Las proyecciones ablacionadas se recuantizan desde el adaptador Heretic-LoRA en BF16, y el proceso esta documentado en `ABLITERATION.json`.

La cabeza de salida (`output.weight`, lm_head) no se ve afectada por la ablacion. El autor fusiona en ella la Russian-Fix-LoRA (rank 1, alpha 1, coeficiente 1), un transformacion determinista de la cabeza base, y verifica el resultado por sha256: la region pasa de `c0bd8d53…` en la base a `d0e5c161…` en la version RU, identica a la del repositorio `tirex999/Qwen4-35B-A3B-DACAN-RU`. El shard 2 es byte a byte identico al de `tirex999/Qwen4-35B-A3B-DACAN-abliterated`; solo cambia el shard 1, donde reside la region de la cabeza.

El repositorio incluye ademas artefactos de decodificacion especulativa: `mtp-q2/`, `mtp-q8-small/` y `mtp-draft-vocab.bin`, junto con `mmproj/` para proyeccion multimodal. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con la cabeza lm_head ajustada especificamente para ruso.
- Razonamiento y resolucion de problemas: el autor reporta 4/4 en una bateria de capacidades que incluye matematicas, codigo, ruso y logica.
- Generacion de codigo, segun la misma prueba de capacidades.
- Comportamiento "abliterated": el autor reporta 0/10 rechazos en un conjunto de prueba, es decir, reduccion deliberada de negativas.
- Artefactos MTP (multi-token prediction) y vocabulario de draft para decodificacion especulativa; el autor reporta 6/8 drafts aceptados.
- Proyeccion multimodal incluida en el repositorio (`mmproj/`), aunque no se detallan las capacidades de vision en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en ruso: la fusion de la Russian-Fix-LoRA en lm_head mejora la calidad de generacion en ruso, y el modelo esta etiquetado como conversacional con soporte ru/en, lo que lo hace adecuado para atencion al cliente o chat en ese idioma.
- Despliegue en estaciones de trabajo con GPUs de consumo: el autor lo ejecuta en 2x RTX 2080 Ti de 22 GB con carga en 45 s y unos 141 tok/s, por lo que encaja en entornos con VRAM limitada donde no hay acceso a A100/H100.
- Generacion de codigo asistida en local: la prueba de capacidades reporta resultado positivo en codigo, y el formato GGUF permite integrarlo en herramientas de desarrollo con llama.cpp u Ollama.
- Investigacion sobre tecnicas de ablacion: el repositorio publica `ABLITERATION.json` y hashes por region, lo que permite reproducir y auditar el efecto de eliminar 93 proyecciones sobre un MoE.
- Evaluacion de cuantizacion mixta NVFP4 + Q8_0: sirve como referencia practica de cuanto se puede comprimir un MoE de 55,5B de parametros manteniendo capacidades (4/4 en la bateria del autor).
- Traduccion y procesamiento bilingue ru-en: al estar entrenado y ajustado para ambos idiomas, puede emplearse en pipelines de traduccion o resumen de documentos en ruso con salida en ingles.
- Aceleracion por decodificacion especulativa: los artefactos MTP incluidos permiten montar un pipeline con draft model para aumentar el throughput en entornos de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones propias en el motor CT200 sobre 2x RTX 2080 Ti de 22 GB:

| Metrica | Valor reportado |
|---|---|
| Tiempo de carga | 45 s |
| Velocidad de generacion | ~141 tok/s |
| Drafts aceptados | 6/8 |
| Rechazos en conjunto de prueba | 0/10 |
| Capacidades (matematicas, codigo, ruso, logica) | 4/4 |

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 45,9 GB, por lo que la inferencia completa requiere al menos ~46 GB de VRAM o de memoria combinada; el autor lo ejecuta en 2x RTX 2080 Ti de 22 GB (44 GB).
- GPU recomendadas: el autor valida 2x RTX 2080 Ti de 22 GB; por tamano, tambien cabria en A100 80 GB, H100 o configuraciones multi-GPU de 24 GB o superiores.
- GPU de consumo: no cabe en una unica GPU de consumo de 24 GB con los pesos completos; requiere al menos dos GPUs o descarga parcial a RAM.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y derivados; el autor usa el motor CT200. No se confirma compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: ~141 tok/s con decodificacion especulativa (6/8 drafts aceptados) en 2x RTX 2080 Ti 22 GB; carga en 45 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DACAN-RU-Abliterated (este) | 55,5B totales / 3B activos | no disponible | ~141 tok/s en 2x RTX 2080 Ti; 4/4 capacidades, 0/10 rechazos | Apache 2.0 (+ NVIDIA Open Model License en expertos NVFP4) | GGUF en Hugging Face |
| tirex999/Qwen4-35B-A3B-DACAN-abliterated | 55,5B totales / 3B activos | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |
| tirex999/Qwen4-35B-A3B-DACAN-RU | 55,5B totales / 3B activos | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La diferencia entre este repositorio y `DACAN-RU` es la ablacion de 93 proyecciones; frente a `DACAN-abliterated`, la diferencia es la cabeza Russian-Fix fusionada en lm_head.

## Limitaciones y advertencias

- La ablacion elimina 93 proyecciones y reduce deliberadamente los rechazos (0/10 en la prueba del autor); esto puede degradar la seguridad y la coherencia en dominios sensibles, y no se han publicado evaluaciones independientes.
- Riesgo de alucinacion: no hay datos de benchmarks estandar que cuantifiquen la fiabilidad; la cuantizacion NVFP4 de los expertos puede introducir perdida adicional de precision.
- Idiomas: solo se declaran ru y en; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible, lo que impide planificar cargas de contexto largo sin medirla.
- Licencias: aunque la base y la cuantizacion son Apache 2.0, los expertos NVFP4 estan bajo NVIDIA Open Model License y los adaptadores de ablacion (nchapman) y Russian-Fix (0xHgageface) tienen sus propias condiciones; hay que revisarlas antes de uso comercial.
- El modelo procede de un autor individual con 0 descargas y 0 likes en el momento de la consulta; no hay validacion de terceros ni mantenimiento garantizado.
- El repositorio incluye direcciones de donacion en la model card; no afectan al uso tecnico, pero conviene separar el contenido tecnico de las peticiones economicas.
- El motor CT200 y las mediciones de velocidad son del propio autor; no se han replicado de forma independiente.

## Enlaces

- Repositorio principal: https://huggingface.co/tirex999/Qwen4-35B-A3B-DACAN-RU-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version abliterada sin Russian-Fix: https://huggingface.co/tirex999/Qwen4-35B-A3B-DACAN-abliterated
- Version RU sin ablacion: https://huggingface.co/tirex999/Qwen4-35B-A3B-DACAN-RU
- Adaptador Russian-Fix-LoRA: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Archivos de referencia en el repo: `ABLITERATION.json`, `SHA256SUMS`, `pack/`, `mtp-q2/`, `mtp-q8-small/`, `mmproj/`, `mtp-draft-vocab.bin`

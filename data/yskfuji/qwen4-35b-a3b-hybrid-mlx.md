# yskfuji/Qwen4-35B-A3B-Hybrid-MLX

## Resumen

Qwen4-35B-A3B Hybrid MLX es un checkpoint no oficial en formato MLX de pesos mixtos del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario yskfuji. Se trata de una cuantizacion hibrida pensada para ejecucion local en hardware Apple Silicon, que combina pesos de 4, 5 y 8 bits segun el tipo de tensor, con el objetivo de equilibrar calidad y consumo de memoria. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (image-text-to-text), desarrollado originalmente por Alibaba Cloud (Qwen).

El checkpoint ocupa 36.688.269.946 bytes (unos 34,2 GiB) repartidos en 11 shards y 3.260 tensores, y declara 56.823.261.843 parametros totales en safetensors. La propuesta de valor es ofrecer una variante de pesos mixtos que integra el modelo de lenguaje cuantizado a 4 bits con el codificador visual, las tablas PLE/Engram y el modulo MTP (multi-token prediction) tomados de otras fuentes, todo en un unico repositorio listo para cargar con la libreria MLX.

Es relevante ahora porque demuestra el ecosistema de cuantizacion comunitaria sobre modelos MoE multimodales: mezcla precisiones por tipo de tensor (4 bits en expertos enrutados, 8 bits en atencion y embeddings) y anade decodificacion especulativa mediante un modelo borrador, con mediciones de rendimiento sobre un Apple M5 Pro. No es una publicacion oficial de Qwen ni de Splash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con modulo MTP y tablas n-gram/Engram |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Hibrida: 4 bits (grupo 64) en gate/up de expertos enrutados; 5 bits (grupo 64) en down de expertos enrutados; 8 bits (grupo 64) en expertos compartidos, atencion, embeddings y lm_head; 4 bits (grupo 32) en tablas n-gram/Engram; 3 tensores del MTP a 8 bits con grupo 128. Modo affine |
| Idiomas soportados | Ingles y japones (segun la model card); no hay lista oficial de idiomas del modelo base en la informacion disponible |
| Licencia | Apache-2.0 (pesos y documentacion; copyright de los pesos: Alibaba Cloud, 2026) |
| Formato de pesos | safetensors (MLX), 11 shards, ~34,2 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con capacidades multimodales (pipeline image-text-to-text), que incluye un codificador visual, un modulo de prediccion multi-token (MTP) y tablas n-gram/Engram. El checkpoint Hybrid combina pesos de tres fuentes: los tensores del modelo de lenguaje provienen de unsloth/Qwen4-35B-A3B-MLX-4bit (commit 5bd475d), mientras que las tablas PLE/Engram, el codificador visual y el MTP provienen de mlx-community/Qwen4-35B-A3B-oQ4e-mtp (commit 1818a053). El autor no aporta datos sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esa informacion debe consultarse en la model card del modelo base.

La innovacion principal de este checkpoint es la cuantizacion mixta por tipo de tensor: los expertos enrutados usan 4 bits en las proyecciones gate/up y 5 bits en la proyeccion down, mientras que los componentes mas sensibles (expertos compartidos, atencion, embeddings y lm_head) se mantienen a 8 bits. La decodificacion especulativa se apoya en un modelo borrador (RadixArk/Qwen4-35B-A3B-Dflash2) y en el comportamiento `next_layer_mix` del motor Splash, implementado en incoai/splash#951. El checkpoint no emplea cache KV en formato NVFP4; las opciones de `--kv-format` en Splash son `int8` y `bf16`.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general.
- Procesamiento multimodal image-text-to-text (entrada de imagenes junto a texto).
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Decodificacion especulativa mediante modelo borrador, soportada por el motor Splash.
- Capacidades multilingues limitadas segun la model card a ingles y japones.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de codigo y matematicas: la model card reporta mediciones en tareas de Python y matematicas, lo que indica uso practico en ambos dominios.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Inferencia local en Apple Silicon: cargar el checkpoint con MLX en un Mac con GPU unificada de 48 GiB o superior permite ejecutar un MoE multimodal sin depender de la nube; las mediciones del autor (116,3 tok/s en decode y 2.287 tok/s en prefill) lo hacen viable para uso interactivo.
- Asistencia en programacion sobre escritorio: la model card mide generacion de codigo Python (4.021 tokens generados a 99,2 tok/s), por lo que encaja en asistentes de codigo locales con privacidad total de datos.
- Razonamiento matematico asistido: las pruebas de preguntas matematicas con entradas largas (7.787 tokens) y decodificacion sostenida muestran utilidad para resolucion paso a paso en local.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o escaneos en flujos de trabajo de escritorio.
- Prototipado e investigacion de cuantizacion: sirve como referencia para estudiar el impacto de precisiones mixtas (4/5/8 bits) en calidad y velocidad sobre un mismo modelo MoE.
- Evaluacion de decodificacion especulativa: util para medir en hardware Apple el rendimiento de MTP y modelos borrador dentro del motor Splash, comparando con checkpoints de 4 bits homogeneos.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 permite uso comercial e integracion en productos, sujeto a las obligaciones de atribucion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo incluye mediciones de velocidad realizadas en un Apple M5 Pro con GPU de 16 nucleos y 48 GiB, con cache de prefijo a cero:

| Tarea | Metrica | Valor | Rango |
|---|---|---|---|
| Pregunta matematica | decode | 116,3 tok/s | entrada 7.787, generacion 1.013 |
| Codigo Python | decode | 99,2 tok/s | generacion 4.021 (LRU con limite) |
| 4 tipos de reproduccion | prefill | 2.287 tok/s | entrada ~7,8K-16,5K |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint pesa ~34,2 GiB, por lo que se necesita al menos 40-48 GiB de memoria unificada en Apple Silicon; el autor lo midio en un M5 Pro con 48 GiB.
- GPU Apple recomendadas: chips M-series Pro/Max/Ultra con 48 GiB o mas de memoria unificada (M5 Pro medido; M4/M3 Max y Ultra serian candidatos por capacidad, sin datos de rendimiento).
- GPU NVIDIA: el formato MLX no es compatible de forma nativa con CUDA; para A100/H100/RTX 4090 habria que usar el modelo base en otro formato (por ejemplo GGUF o safetensors de Transformers), no disponible en este repositorio.
- Cabe en GPU de consumo: en el ecosistema Apple si (Mac con memoria suficiente); en NVIDIA consumer (RTX 4090 con 24 GB) no cabria este checkpoint tal cual.
- Opciones de despliegue: libreria MLX y motor incoai/splash con soporte de decodificacion especulativa; Transformers puede cargarlo pero requiere trust remote code por el `auto_map` del tokenizador.
- Latencia y throughput: 116,3 tok/s en decode y 2.287 tok/s en prefill medidos en M5 Pro de 48 GiB; no hay datos para otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yskfuji/Qwen4-35B-A3B-Hybrid-MLX (este) | 56,8B totales | no disponible | Mixta 4/5/8 bits MLX | Apache-2.0 | Hugging Face, 0 descargas |
| unsloth/Qwen4-35B-A3B-MLX-4bit | mismo base | no disponible | 4 bits homogenea MLX | Apache-2.0 (heredada) | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | mismo base | no disponible | 4 bits optimizada con MTP | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | no disponible | sin cuantizar | Apache-2.0 | Hugging Face |

Las diferencias de calidad y velocidad entre estas variantes no estan documentadas en la informacion disponible; el checkpoint Hybrid se distingue por la mezcla de precisiones y por integrar modulos de dos repositorios distintos.

## Limitaciones y advertencias

- Checkpoint no oficial: no lo publica Qwen ni Splash; el autor no garantiza equivalencia funcional con el modelo base.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones de fidelidad en la informacion disponible.
- Idiomas: la model card solo declara ingles y japones; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada en este repositorio; debe consultarse en el modelo base.
- Requiere trust remote code en Transformers por el `auto_map` del tokenizador (`tokenization_qwen4.py`, `processing_qwen4.py`, `encoding_qwen4.py`, `qwen4_detector.py`); el autor recomienda revisar esos ficheros antes de habilitarlo.
- Dependencia de un modelo borrador externo (RadixArk/Qwen4-35B-A3B-Dflash2) para la decodificacion especulativa, que no se redistribuye en este repositorio.
- El comportamiento `next_layer_mix` depende de una version concreta del motor Splash (PR #951); cambios en el motor pueden romper la compatibilidad.
- Sin cache KV en NVFP4: solo `int8` y `bf16` en Splash, lo que limita el ahorro de memoria en contextos largos.
- Licencia Apache-2.0 permite uso comercial, pero el copyright de los pesos sigue siendo de Alibaba Cloud (2026); revisar NOTICE, LICENSE y SECURITY.md.
- Cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria.
- El formato MLX restringe el despliegue a hardware Apple; no es portable a CUDA sin conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yskfuji/Qwen4-35B-A3B-Hybrid-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Origen de pesos del lenguaje: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit/tree/5bd475d476564d08547250ef48373f5faf387e62
- Origen de pesos auxiliares (PLE/Engram, vision, MTP): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/tree/1818a053e7a73515b84be7661dd628c4db7e375f
- Modelo borrador usado en las mediciones: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Motor de inferencia Splash: https://github.com/incoai/splash
- Implementacion de `next_layer_mix`: https://github.com/incoai/splash/pull/951

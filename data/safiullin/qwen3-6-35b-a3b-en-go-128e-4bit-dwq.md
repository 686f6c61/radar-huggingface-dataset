# Safiullin/Qwen3.6-35B-A3B-En-Go-128E-4bit-DWQ

## Resumen

Qwen3.6-35B-A3B-En-Go-128E-4bit-DWQ es una variante podada (expert pruning) y cuantizada a 4 bits en formato DWQ del modelo MoE Qwen/Qwen3.6-35B-A3B, publicada por el usuario Safiullin en Hugging Face y pensada para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`. El autor ha eliminado fisicamente el 50 % de los expertos enrutados (de 256 a 128 expertos por capa en las 40 capas) y ha retirado el codificador de vision, manteniendo intactos los pesos del `shared_expert`, las capas de atencion, los embeddings, las normas y el `lm_head`.

La seleccion de expertos se hizo con perfilado contrastivo del router y ponderacion por norma de `down_proj` (metodo REAP), priorizando los expertos asociados a codigo Go idiomatico y a ingles, y penalizando dominios no ingleses (ruso, CJK, arabe, tailandes, hindi, etc.). El resultado especializa el modelo en generacion y depuracion de codigo Go y texto en ingles, a cambio de degradar el multilinguismo. El repositorio ocupa unos 11,6 GB y el autor indica una huella en disco y memoria de aproximadamente 10,8 GB frente a los ~20,4 GB del modelo original.

Su relevancia actual es practica: reduce casi a la mitad el consumo de memoria respecto al modelo base sin reentrenar ni recuantizar, lo que permite ejecutar un MoE de 35B parametros totales con 3B activos en Macs de 18 GB de RAM unificada dentro del limite por defecto de memoria Metal cableada (12.288 MB). Es, por tanto, un ejemplo de especializacion agresiva de un modelo abierto para un caso de uso concreto (desarrollo en Go) en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_5_moe`), 40 capas, solo texto (vision eliminada) |
| Parametros totales | 35B (nomenclatura del modelo base; recuento sin verificar por el autor) |
| Parametros activos | 3B (nomenclatura del modelo base, `top_k` = 8 expertos activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits DWQ (los escalas y sesgos del tensor se conservan; los expertos podados se recortan sin recuantizar) |
| Idiomas soportados | Ingles (los idiomas no ingleses como ruso, CJK, arabe, tailandes o hindi quedan degradados o podados) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.6-35B-A3B) |
| Formato de pesos | safetensors (formato MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos (`qwen3_5_moe`) de 40 capas con 256 expertos enrutados por capa en su version original, de los cuales se activan 8 por token (`top_k = 8`). La variante publicada conserva 128 expertos enrutados por capa, todos los pesos del `shared_expert`, y ha eliminado la torre de vision y el proyector multimodal (`--drop-vision`, ~0,85 GiB ahorrados), convirtiendo el VLM original en un modelo solo texto. No hubo fine-tuning ni recuantizacion: el recorte se realizo mediante slicing en el eje 0 de los tensores `switch_mlp.{gate_proj, up_proj, down_proj}.{weight, scales, biases}` y de las filas correspondientes del router `mlp.gate.{weight, scales, biases}`.

La seleccion de expertos combinó perfilado contrastivo del router con ponderacion por norma de `down_proj` (REAP). Se puntuaron los expertos sobre conjuntos de calibracion en ingles y Go (`go_core`, `go_systems_web`, `go_tooling_sql`, `go_en_debugging`) y se penalizaron dominios no ingleses (`foreign_russian`, `foreign_cjk_other`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre fases de RLHF o DPO del modelo base dentro de los datos proporcionados. La cuantizacion 4-bit DWQ procede del modelo intermedio `mlx-community/Qwen3.6-35B-A3B-4bit-DWQ`.

## Capacidades

- Generacion de texto y conversacion en ingles con plantilla de chat y soporte de etiquetas think (`enable_thinking`) para tareas complejas de depuracion y arquitectura.
- Generacion de codigo Go idiomatico, incluidos ejemplos de concurrencia, `context.Context`, biblioteca estandar, sistemas, web, tooling y SQL.
- Depuracion y analisis de codigo en Go y en ingles, con razonamiento paso a paso opcional.
- Modo de razonamiento activable o desactivable mediante `enable_thinking` en la plantilla de chat (por defecto se recomienda desactivado para tareas rapidas).
- Cuantizacion KV a 4 bits (`--kv-bits 4`) recomendada para contextos largos.
- No dispone de capacidades de vision: el codificador visual fue eliminado.
- El soporte multilingue esta degradado deliberadamente; no se recomienda usar con idiomas distintos del ingles.

## Casos de uso

- Desarrollo de servicios en Go: el modelo esta calibrado especificamente con conjuntos de calibracion de Go (`go_core`, `go_systems_web`, `go_tooling_sql`, `go_en_debugging`), por lo que puede generar codigo de servidor, clientes HTTP, utilidades de concurrencia y gestores de contexto con alta fidelidad idiomatica.
- Limitadores de tasa y patrones de concurrencia: el propio autor incluye como ejemplo un limitador de tasa con `context.Context` y apagado ordenado usando solo la biblioteca estandar, un escenario recurrente en revisiones de codigo de produccion en Go.
- Asistente de depuracion local en un Mac de 18 GB: con ~10,8 GB de huella cabe dentro del limite por defecto de memoria Metal cableada (12.288 MB) sin modificar `iogpu.wired_limit_mb`, lo que permite ejecutar un modelo de 35B en un portatil.
- Autocompletado y asistencia en IDE: con `--kv-bits 4` y modo sin razonamiento (`enable_thinking=false`) se mantiene margen para contextos largos y flujos de edicion interactiva.
- Generacion de tests unitarios y revisiones de codigo en Go dentro de pipelines locales de CI: el modelo puede analizar fragmentos de codigo y proponer correcciones en ingles, el idioma para el que fue preservado.
- Documentacion tecnica y explicaciones en ingles: al conservarse el `shared_expert` y las capas de atencion, el modelo mantiene capacidad generativa general en ingles para resumenes, comentarios de codigo y explicaciones de arquitectura.
- Prototipado offline sin conexion en entornos Apple Silicon: el formato MLX permite ejecutar inferencia local sin servidores ni dependencias de nube, util en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla comparativa de tamano y arquitectura frente al modelo original:

| Metrica | Original (`mlx-community/Qwen3.6-35B-A3B-4bit-DWQ`) | Podado (`Qwen3.6-35B-A3B-En-Go-128E-4bit-DWQ`) | Delta |
|---|---|---|---|
| Arquitectura | `qwen3_5_moe`, 40 capas, VLM | `qwen3_5_moe`, 40 capas, solo texto | Vision eliminada |
| Expertos enrutados por capa | 256 | 128 | -128 (-50 %) |
| Shared expert | Intacto | Intacto | Igual |
| Expertos activos por token (`top_k`) | 8 | 8 | Igual |
| Cuantizacion | 4-bit DWQ | 4-bit DWQ | Recorte sin recuantizar |
| Huella en disco / memoria | ~20,4 GB | ~10,8 GB | ~-9,6 GB (-47 %) |
| Especializacion | VLM multilingue general | Ingles + Go | Especializado |
| Idiomas no ingleses | Soportados | Degradados o podados | Sacrificados por RAM |

## Requisitos de hardware

- VRAM o memoria unificada estimada: ~10,8 GB segun el autor (el repositorio ocupa 11,6 GB); el modelo original requeria ~20,4 GB.
- Recomendacion concreta del autor: Macs Apple Silicon de 18 GB, donde el modelo cabe dentro del limite por defecto de 12.288 MB de memoria Metal cableada sin ajustar `iogpu.wired_limit_mb`.
- Se recomienda activar `--kv-bits 4` para mantener margen con contextos largos y cargas de trabajo de IDE.
- Opciones de despliegue: exclusivamente `mlx-lm` (Python y CLI), dado que la libreria declarada es `mlx` y los pesos estan en formato MLX safetensors.
- No se dispone de datos de latencia ni de throughput en la informacion proporcionada.
- No se dispone de informacion sobre despliegue en GPU NVIDIA (vLLM, TGI) ni en llama.cpp u Ollama, dado que el formato MLX no es directamente compatible.
- No cabe en GPUs de consumo con menos de ~12 GB de VRAM en su cuantizacion actual; no se han publicado variantes GGUF para tamaños inferiores.

## Comparativa con modelos similares

| Modelo | Arquitectura / parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-En-Go-128E-4bit-DWQ | MoE 40 capas, 128 expertos enrutados, 4-bit DWQ | No disponible | Apache 2.0 | MLX, repositorio 11,6 GB | Especializado en ingles y Go |
| mlx-community/Qwen3.6-35B-A3B-4bit-DWQ | MoE 40 capas, 256 expertos enrutados, 4-bit DWQ | No disponible | Apache 2.0 | MLX, ~20,4 GB | Multilingue, conserva el VLM original |
| Qwen/Qwen3.6-35B-A3B | MoE qwen3_5_moe, 35B totales, 3B activos, VLM | No disponible | Apache 2.0 | Hugging Face y ecosistema MLX | Modelo base completo en precision original |

## Limitaciones y advertencias

- La poda elimina expertos dedicados a idiomas no ingleses: el rendimiento en ruso, CJK, arabe, tailandes e hindi esta degradado de forma deliberada. No debe usarse en aplicaciones multilingues.
- Es un modelo solo texto: la torre de vision y el proyector multimodal han sido eliminados, por lo que no acepta imagenes ni tareas multimodales.
- El recorte de expertos se realizo sin fine-tuning ni reentrenamiento: no se han publicado evaluaciones de calidad que cuantifiquen la perdida real en ingles y Go frente al original. La unica garantia es arquitectonica (pesos recortados sin recuantizar), no empirica.
- Los parametros totales y activos (35B / 3B) provienen de la nomenclatura del modelo base; el autor advierte de que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos o VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, siempre que se cumplan los terminos de la licencia heredada del modelo base, incluida la atribucion correspondiente y el aviso de licencia en la distribucion.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia comparativa de rendimiento frente a alternativas del mismo tamano.
- El modelo esta ligado al ecosistema MLX y no dispone de variantes GGUF o safetensors para vLLM/TGI, lo que limita su despliegue a entornos Apple Silicon.
- Riesgo de alucinacion y sesgos propio de los modelos de lenguaje de su tamano: no se dispone de informacion sobre mitigaciones aplicadas en el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Safiullin/Qwen3.6-35B-A3B-En-Go-128E-4bit-DWQ
- Modelo intermedio cuantizado: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit-DWQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE

# omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX

## Resumen

Qwen4-35B-A3B-AppleSilicon-24GB-MLX es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token. La build la publica el usuario omko-ai dentro de su familia "Omko MLX", orientada a ejecutar el modelo en Macs con Apple Silicon y un minimo de 24 GB de memoria unificada mediante el runtime oMLX.

El repo ocupa 23,7 GB en disco y aplica una receta de cuantizacion a 3 bits ("Omko Fit v1") que, segun la model card, obtiene una divergencia KL media de 0,241 frente al modelo original y un 86,1 % de coincidencia en el token top-1. Con SSD N-gram Offload activado, oMLX mantiene unos 15 GB en memoria (17 GB con prompts largos), lo que permite cargar el modelo en equipos de 24 GB.

Su relevancia practica es que ofrece una via para ejecutar localmente un MoE de 35B en hardware de consumo Apple sin GPU dedicada, con una API compatible con OpenAI servida por oMLX. Esta build concreta es solo de texto; las variantes de 36 GB y 48 GB del mismo autor anaden entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun el tag `qwen4_moe` del repo |
| Parametros totales | 35.000 millones (denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones por token (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (receta Omko Fit v1) |
| Idiomas soportados | No disponible |
| Licencia | OOML (licencia propia del autor, `license: other`) |
| Formato de pesos | MLX (`safetensors`, libreria `mlx`) |
| Tamano en disco | 23,7 GB |
| Entrada | Solo texto en esta build |
| Runtime | oMLX 0.8.5 o superior, macOS 15 o superior, Apple Silicon |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta ficha corresponde a una build cuantizada de ese modelo base, no a un entrenamiento nuevo: el autor aplica una receta de cuantizacion propia ("Omko Fit v1") a 3 bits sobre los pesos del checkpoint original y los empaqueta en formato MLX para su ejecucion en Apple Silicon.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta build tampoco detalla innovaciones de arquitectura internas del modelo base. El unico mecanismo tecnico especifico de esta build es el SSD N-gram Offload de oMLX, que descarga parte de los pesos a SSD para reducir la memoria residente a unos 15 GB (17 GB con prompts largos). El tokenizador se distribuye como codigo Python, por lo que el runtime requiere activar "Trust Remote Code".

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Qwen4-35B-A3B, aunque la model card de esta build no las detalla.
- Entrada solo texto en esta build; las builds de 36 GB y 48 GB del mismo autor admiten texto e imagen.
- Servidor con API compatible con OpenAI en `http://localhost:8000/v1`, lo que habilita integracion con clientes y agentes que hablen ese protocolo.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (thinking) o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en un Mac de 24 GB: el modelo se sirve con oMLX y se consume desde una app o agente mediante la API compatible con OpenAI, sin depender de la nube. Es adecuado porque la build esta dimensionada para caber en 24 GB con SSD N-gram Offload.
- Automatizacion de tareas de desarrollo en local: con el endpoint `http://localhost:8000/v1` se puede conectar un cliente de codigo o un agente que envie peticiones de generacion y edicion de codigo al modelo, manteniendo los datos en la maquina.
- Prototipado de aplicaciones conversacionales: la API compatible con OpenAI permite sustituir un backend remoto por este modelo local cambiando la URL base, util para probar prompts y flujos multi-turno antes de desplegar.
- Evaluacion de cuantizacion en Apple Silicon: investigadores que comparan builds MLX pueden usar esta version, con KLD media de 0,241 y 86,1 % de coincidencia top-1, como referencia de compromiso entre tamano (23,7 GB) y fidelidad al modelo original.
- Procesamiento de documentos de texto en local: para resumenes, extraccion y clasificacion de texto en entornos con requisitos de privacidad, el modelo se ejecuta integramente en el Mac sin salida de datos a terceros.
- Banco de pruebas de agentes con API local: al exponer un endpoint estandar, se pueden ejecutar frameworks de agentes contra el modelo en un Mac mini con M5 Pro, donde la model card reporta 75 tokens por segundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye una comparativa de fidelidad de cuantizacion frente al modelo original:

| Build | Tamano (GB) | KLD media | Coincidencia top-1 |
|---|---|---|---|
| VisualInference 3bit-32GB | 22,40 | 0,277 | 84,6 % |
| Omko MLX 24GB (esta build) | 23,68 | 0,241 | 86,1 % |
| VisualInference 2bit-24GB | 24,82 | 0,498 | 78,5 % |

Rendimiento medido en un Mac mini con Apple M5 Pro (48 GB) en oMLX: 75 tokens por segundo para esta build. Las builds de 36 GB y 48 GB del mismo autor reportan 89 y 84 tokens por segundo respectivamente, con KLD medias de 0,080 y 0,060 y coincidencias top-1 de 91,9 % y 93,0 %.

## Requisitos de hardware

- Memoria: Mac con Apple Silicon y 24 GB o mas de memoria unificada. Con SSD N-gram Offload activado, oMLX mantiene unos 15 GB en memoria (17 GB con prompts largos); el autor recomienda cerrar otras aplicaciones en un Mac de 24 GB.
- GPU: no aplica GPU dedicada; la ejecucion es sobre la GPU integrada de Apple Silicon mediante MLX. La build se probo en un Mac mini con Apple M5 Pro (48 GB).
- Cabe en hardware de consumo Apple: si, en Macs de 24 GB o mas (Apple Silicon). No esta pensada para GPU NVIDIA ni AMD.
- Despliegue: oMLX 0.8.5 o superior (app con interfaz grafica o `omlx-cli serve --port 8000`), con API compatible con OpenAI. Requiere activar Trust Remote Code y SSD N-gram Offload. Existe una build GGUF del mismo autor para llama.cpp en GPUs, CPUs y Macs desde 12,95 GB.
- Latencia y throughput: 75 tokens por segundo en Mac mini con M5 Pro (48 GB) en oMLX, segun la model card.
- Sistema operativo: macOS 15 o superior (se probo en macOS 27.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AppleSilicon-24GB-MLX (esta build) | 35B totales, 3B activos | No disponible | MLX / oMLX | OOML | 23,7 GB, solo texto, KLD 0,241, 75 tok/s |
| Qwen4-35B-A3B-AppleSilicon-36GB-MLX | 35B totales, 3B activos | No disponible | MLX / oMLX | OOML | 30,9 GB, texto e imagen, KLD 0,080, 89 tok/s |
| Qwen4-35B-A3B-AppleSilicon-48GB-MLX | 35B totales, 3B activos | No disponible | MLX / oMLX | OOML | 34,9 GB, texto e imagen, KLD 0,060, 84 tok/s |
| Qwen4-35B-A3B-llama_cpp-GGUF | 35B totales, 3B activos | No disponible | GGUF / llama.cpp | No disponible | Desde 12,95 GB, para GPUs, CPUs y Macs |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | No disponible | Safetensors | No disponible | Checkpoint sin cuantizar del que derivan las builds |

## Limitaciones y advertencias

- Es una build cuantizada a 3 bits: la KLD media de 0,241 y el 86,1 % de coincidencia top-1 implican perdida de fidelidad respecto al modelo original, con mayor riesgo de degradacion en tareas sensibles.
- Esta build es solo de texto; si se necesita entrada de imagen hay que usar las variantes de 36 GB o 48 GB.
- La licencia OOML es una licencia propia del autor (`license: other`); deben revisarse sus terminos antes de cualquier uso comercial.
- El tokenizador es codigo Python y requiere activar Trust Remote Code en oMLX, lo que implica ejecutar codigo remoto del repositorio.
- Sin SSD N-gram Offload el consumo de memoria es mayor; en un Mac de 24 GB es necesario cerrar otras aplicaciones.
- El modelo esta restringido a Apple Silicon con macOS 15 o superior y al runtime oMLX (o, en su variante GGUF, a llama.cpp); no hay soporte documentado para vLLM ni TGI.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas con prompts largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX de 36 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Build MLX de 48 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Runtime oMLX: https://github.com/jundot/omlx
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Descarga oMLX 0.8.5 para macOS 26/27: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos26-27.dmg
- Descarga oMLX 0.8.5 para macOS 15: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos15-sequoia.dmg
- Instalador de uv: https://docs.astral.sh/uv/

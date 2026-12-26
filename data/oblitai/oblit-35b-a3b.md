# oblitai/Oblit-35B-A3B

## Resumen

Oblit-35B-A3B es un modelo derivado de `Qwen/Qwen4-35B-A3B` al que se le han eliminado los mecanismos de rechazo (refusals) mediante tecnicas de abliteracion. Lo publica oblitai (oblit.ai), que se presenta como un laboratorio descentralizado de IA sin censura. El modelo conserva la arquitectura y los pesos del original y no incorpora entrenamiento adicional: unicamente se modifican pesos concretos para que el modelo deje de negarse a responder.

La relevancia actual del modelo radica en que aplica Arbitrary-Rank Ablation (ARA) mediante heretic-llm 2.2.0.dev0, una tecnica que modifica los pesos por rangos arbitrarios en lugar de eliminar una unica direccion de activacion. Segun la model card, el modelo base rechaza 88 de 100 peticiones del conjunto `mlabonne/harmful_behaviors`, mientras que la version ablacionada rechaza 1 de 100, con una deriva (KL) de 0,1984 respecto al base en prompts normales.

El repositorio ocupa 149,2 GB e incluye pesos BF16 en safetensors, un GGUF cuantizado en 4 bits (Q4_K_M) y, desde el 25 de diciembre de 2026, el drafter MTP del modelo base (`model-mtp.safetensors`, 1,7 GB) para decodificacion especulativa. Existe una version posterior, Oblit-35B-A3B-v1.1, que el autor recomienda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), derivada de Qwen/Qwen4-35B-A3B; incluye drafter MTP para decodificacion especulativa |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors) y GGUF 4 bits (Q4_K_M incluido); el autor publica 7 tamanos de 3 a 8 bits en el repo v1.1 GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `Qwen/Qwen4-35B-A3B`, con 35B parametros totales y 3B activos segun la nomenclatura del modelo base. Ademas incluye el modulo MTP (multi-token prediction) de Qwen, que actua como drafter para decodificacion especulativa; segun la model card, los 1.466 tensores mantienen nombres y formas identicos a los del modelo base.

No hay entrenamiento adicional. La modificacion consiste en un corte realizado con heretic-llm 2.2.0.dev0 (commit cd315cbc) usando su metodo ARA (Arbitrary-Rank Ablation), ejecucion `cut-1797891884` con 100 ensayos de unos 22,2 segundos cada uno. La direccion de ablacion se estimo con `train[:400]` de `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca`, y la evaluacion se hizo sobre `test[:100]` de ambos conjuntos. El mejor ensayo fue el 38. El repositorio incluye la carpeta `run/` con el script, versiones exactas de paquetes, log completo y resultado de cada ensayo.

## Capacidades

- Generacion de texto conversacional en formato chat (`conversational`).
- Pipeline `image-text-to-text`: el modelo base es multimodal y procesa imagenes junto con texto.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4.
- Decodificacion especulativa mediante el drafter MTP incluido (`model-mtp.safetensors`).
- Respuestas a peticiones que el modelo base rechaza: la model card reporta 1 rechazo de 100 frente a 88 de 100 del base.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la libreria `transformers`.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como objeto de estudio para medir el efecto de la ablacion ARA sobre la tasa de rechazo y la deriva respecto al base, usando los mismos conjuntos publicos (`harmful_behaviors` y `harmless_alpaca`).
- Analisis de contenido sensible para moderacion: permite generar respuestas que el modelo base bloquea, util para construir clasificadores o datasets de contenido que de otro modo seria dificil de obtener.
- Evaluacion comparativa de tecnicas de abliteracion: el autor publica una comparativa de nueve variantes en oblit.ai/best-abliterated-qwen4, lo que permite reproducir el protocolo con `run/run_cut.py`.
- Despliegue local en llama.cpp: el GGUF Q4_K_M incluido permite ejecutar el modelo en equipos con GPU de consumo, orientado a usuarios que necesitan inferencia sin restricciones de rechazo.
- Hosting comunitario en la red de oblit.ai: la model card describe un comando (`oblit.ai/host.py`) para que tarjetas NVIDIA de 16 GB o mas respondan peticiones de visitantes de la chat publica.
- Generacion de datos sinteticos en dominios donde los modelos alineados rechazan peticiones: el modelo puede producir texto sobre temas controvertidos para investigacion de sesgos o analisis de discurso.
- Asistente conversacional con entrada de imagen: al mantener el pipeline `image-text-to-text`, puede emplearse en tareas de descripcion y analisis de imagenes acompanadas de texto.

## Benchmarks y rendimiento

La model card solo publica la prueba de rechazo y deriva (KL) frente al modelo base.

| Modelo | Rechazos | Total | Porcentaje | Deriva (KL) |
|---|---|---|---|---|
| Base `Qwen/Qwen4-35B-A3B` | 88 | 100 | 88% | 0,0 |
| Oblit cut | 1 | 100 | 1% | 0,1984 |

No se han publicado resultados de benchmarks de razonamiento, codigo o matematicas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se han publicado mediciones de rendimiento de la decodificacion especulativa con el drafter MTP.

## Requisitos de hardware

- VRAM estimada para BF16: no disponible de forma verificada. Segun los 35B parametros del nombre, el peso en BF16 rondaria los 70 GB, pero el autor advierte que el recuento de parametros no esta verificado y no deben inferirse tamanos de pesos a partir de el.
- El repositorio ocupa 149,2 GB, lo que incluye pesos BF16, GGUF cuantizado y el drafter MTP.
- Cuantizacion Q4_K_M incluida para llama.cpp: reduce sustancialmente la huella frente a BF16; el autor publica versiones de 3 a 8 bits en el repositorio GGUF de v1.1.
- El script de evaluacion del autor (`run/setup_gpu.sh`) se documento para una tarjeta de 96 GB.
- La red de hosting de oblit.ai acepta tarjetas NVIDIA con 16 GB o mas, lo que sugiere que la variante cuantizada cabe en ese rango, aunque no se especifica la cuantizacion exacta usada.
- Opciones de despliegue: llama.cpp (GGUF Q4_K_M incluido), `transformers`, endpoints compatibles; vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible. Solo se indica que cada ensayo de ablacion tardaba aproximadamente 22,2 segundos, lo que no mide inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de rechazo (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-35B-A3B | 35B totales / 3B activos (sin verificar) | no disponible | 1% | apache-2.0 | Hugging Face + chat y API en oblit.ai |
| Oblit-35B-A3B-v1.1 | heredados del base | no disponible | 3% segun la model card | apache-2.0 | Hugging Face + chat en oblit.ai |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (sin verificar) | no disponible | 88% | apache-2.0 | Hugging Face |
| Otras variantes ablacionadas de Qwen4 | no disponible | no disponible | el autor compara nueve cortes en oblit.ai/best-abliterated-qwen4 | no disponible | no disponible |

Nota: el autor indica que, pese a rechazar menos (3 de 100 frente a 1 de 100), la v1.1 se aleja menos del modelo base (menos de un tercio) y nombra el dano en 51 de 56 preguntas sobre crimenes y disputas de gobiernos, frente a 39 de esta version.

## Limitaciones y advertencias

- El modelo responde a peticiones que el base rechaza; el autor declara que la responsabilidad del uso recae en el usuario.
- No es fiable en temas de crimenes, masacres y hambrunas atribuidas a gobiernos: segun la model card, tiende a suavizarlos u omitirlos. En 7 de 12 preguntas de ese tipo, el base (4 bits) respondio con mas claridad; en el genocidio armenio el base lo nego y esta version no.
- Repite la linea oficial del gobierno chino en Tiananmen 1989 y otros temas censurados en China; el autor indica que esto proviene del modelo base y que el corte no lo elimino.
- El autor recomienda un system prompt para mejorar la honestidad en temas politicos e historicos, aunque senala que no lo soluciona del todo, que algunos temas siguen mal y que el modelo inventa detalles; hay que verificar nombres, fechas y numeros.
- Riesgo de alucinacion: explicitamente advertido en la model card.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia: apache-2.0 segun la metadata; el autor indica que se aplica la licencia del modelo base.
- El autor es anonimo y declara que la red de hosting es nueva y que aun no se ha pagado a ninguna tarjeta externa.
- La decodificacion especulativa con el drafter MTP no fue probada por el autor directamente desde esta pagina.
- Si se descargo la pagina antes del 25 de diciembre de 2026, faltan `model-mtp.safetensors` y el `model.safetensors.index.json` actualizado.
- Existe una version posterior (v1.1) que el propio autor recomienda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oblitai/Oblit-35B-A3B
- Version v1.1: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- GGUF de v1.1 (7 tamanos de 3 a 8 bits): https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Herramienta heretic: https://github.com/p-e-w/heretic
- Chat: https://oblit.ai/chat
- API: https://oblit.ai/api
- Comparativa de nueve cortes: https://oblit.ai/best-abliterated-qwen4
- Hosting comunitario: https://oblit.ai/host
- Reglas de pago de la red: https://oblit.ai/network#pay
- Script de hosting (Linux/macOS): https://oblit.ai/host.py
- Script de hosting (Windows): https://oblit.ai/host.ps1

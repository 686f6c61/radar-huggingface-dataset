# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix es una cuantizacion del modelo de lenguaje Nanbeige4.3-33B, desarrollado por el equipo Nanbeige, adaptada por Xylolabs para ejecutarse sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base es un transformer de 33.000 millones de parametros orientado a generacion de texto en ingles y chino, y esta version emplea cuantizacion de bloque en coma flotante (block-floating-point, BFP4) sobre las capas de atencion y MLP, manteniendo el resto en bf16.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: traduce los pesos del modelo base a un formato (bfloat4_b) que las NPU Tensix de Tenstorrent pueden consumir directamente mediante las librerias tt-metal y ttnn. El repositorio empaquetado ocupa 22,07 GB en la carpeta `bfp4/`, frente a los 66,3 GB del repo completo, lo que reduce de forma sustancial los requisitos de memoria del acelerador.

La licencia es Apache 2.0, heredada del modelo base, y el autor declara una divergencia KL media de 0,0702 frente a bf16 sobre 16.220 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks de calidad en la informacion disponible, y el propio autor indica que aun no hay resultados principales sobre Blackhole (TT-QuietBox 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama, segun tags del repo); cuantizacion block-floating-point |
| Parametros totales | 33.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16 |
| Idiomas soportados | en, zh (ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json e index.json) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer autoregresivo de 33.000 millones de parametros, etiquetado en el repositorio como familia Llama, con atencion y capas MLP convencionales. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo block-floating-point (BFP4) sobre las matrices de atencion y MLP, dejando el resto de tensores en bf16. El formato bfloat4_b de Tenstorrent agrupa valores en bloques con un exponente compartido, lo que permite representar pesos de 4 bits con mayor rango dinamico que una cuantizacion entera uniforme.

El proceso de cuantizacion se documenta en el repositorio `tensix-bfp-gptq` (version v0.1.0), que incluye las herramientas `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en la NPU. La model card reporta una divergencia KL media de 0,0702 frente a bf16, calculada sobre 16.220 posiciones de WikiText-2 (test) y Wikipedia en coreano. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la ficha del modelo original.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a preguntas de conocimiento general (el ejemplo de la model card es "cual es la capital de Francia").
- Ejecucion sobre NPU Tensix de Tenstorrent mediante ttnn, con conversion directa de tensores a `ttnn.bfloat4_b` y layout TILE.
- Compatibilidad con Transformers 5.22.2 o superior para carga en bf16 con `device_map="auto"`.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar un modelo de 33B en NPU Tensix (por ejemplo, TT-QuietBox) usando los pesos ya empaquetados en `bfp4/`, evitando la conversion manual de cada matriz con ttnn.
- Investigacion en cuantizacion de bajo bit: sirve como referencia reproducible para estudiar el impacto de BFP4 en la calidad, ya que el repo incluye la divergencia KL frente a bf16 y las herramientas de verificacion (`verify_grid.py`).
- Evaluacion de infraestructura NPU frente a GPU: util para comparar latencia y throughput de un 33B cuantizado en Tensix frente a alternativas en A100 o H100, aunque el autor aun no publica resultados principales en Blackhole.
- Generacion de texto en ingles y chino en entornos con memoria limitada: los 22,07 GB empaquetados permiten alojar el modelo en aceleradores con DRAM moderada, algo inviable con los 66,3 GB del repo completo en bf16.
- Integracion en pipelines de Transformers: la carga con `AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16")` permite usar el modelo desde codigo Python estandar para prototipos y pruebas de chat.
- Verificacion de integridad de pesos cuantizados: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar que los valores empaquetados en la NPU coinciden con los tensores originales, util en procesos de CI de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado es la divergencia KL frente a bf16:

| Metrica | Valor |
|---|---|
| Divergencia KL media (BFP4 vs bf16) | 0,0702 |
| Posiciones evaluadas | 16.220 |
| Corpus de evaluacion | WikiText-2 (test) y Wikipedia en coreano |
| Tamano empaquetado | 22,070 GB |
| Resultado principal en Blackhole (TT-QuietBox 2) | no disponible |

## Requisitos de hardware

- VRAM/DRAM estimada: 22,07 GB para los pesos empaquetados en BFP4; en bf16 el repo completo ocupa 66,3 GB.
- Acelerador objetivo: NPU Tenstorrent con arquitectura Tensix (soporte declarado para Blackhole; el autor indica que aun no hay resultado principal en TT-QuietBox 2).
- GPU consumer: no disponible de forma oficial; la carga via Transformers en bf16 requeriria del orden de 66 GB, fuera del alcance de GPUs consumer de 24 GB sin cuantizacion adicional.
- GPUs de datacenter: A100 (80 GB) o H100 (80 GB) podrian alojar el modelo en bf16; no confirmado en la informacion disponible.
- Opciones de despliegue: Transformers 5.22.2+ con `device_map="auto"`; ttnn/tt-metal para ejecucion en Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix (este) | 33B | no disponible | BFP4 (bfloat4_b) | Apache 2.0 | Hugging Face, 188 descargas |
| Nanbeige4.3-33B (base) | 33B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Alternativas de 33B en formato Llama | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoria; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a bf16 (KL media de 0,0702); no se han publicado evaluaciones de calidad aguas abajo (MMLU, HumanEval, etc.) que cuantifiquen el impacto real.
- El modelo solo declara soporte para ingles y chino; el rendimiento en castellano no esta documentado.
- No hay resultados principales publicados en Blackhole (TT-QuietBox 2), por lo que el rendimiento en el hardware objetivo no esta validado de forma publica.
- El repositorio incluye 66,3 GB totales, pero solo la carpeta `bfp4/` (22,07 GB) contiene los pesos utiles; descargar el repo completo consume espacio innecesario.
- Requiere Transformers 5.22.2 o superior para el quickstart; versiones anteriores pueden fallar al cargar el formato.
- Riesgo de alucinacion y sesgos del modelo base: no evaluado en la informacion disponible; debe asumirse el comportamiento del modelo original.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia del modelo base y a `NOTICE` para los cambios; conviene revisar ambos antes de produccion.
- Las herramientas `pack_tensix.py` y `verify_grid.py` provienen de tensix-bfp-gptq v0.1.0 y comparten licencia; su mantenimiento no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repo: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix/blob/main/LICENSE

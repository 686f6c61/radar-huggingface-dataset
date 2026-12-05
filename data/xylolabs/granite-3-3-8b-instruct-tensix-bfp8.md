# Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8

## Resumen

Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8 es una cuantizacion del modelo ibm-granite/granite-3.3-8b-instruct de IBM, optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No es un modelo nuevo: es un artefacto de despliegue que transforma los pesos originales en formato block-floating-point bfloat8_b (BFP8) para que puedan ejecutarse de forma nativa sobre el hardware de Tenstorrent mediante las pilas tt-metal, ttnn y tt-forge. Lo desarrolla Xylolabs, un estudio independiente que mantiene el repositorio tensix-bfp-gptq con las herramientas de empaquetado y verificacion.

El modelo base Granite 3.3 8B Instruct es un transformer denso de IBM orientado a instrucciones, con 8.372.219.904 parametros (8.37B) y licencia Apache 2.0. Esta version cuantizada reduce el peso empaquetado de 16,34 GB (BF16) a 8,871 GB, aplicando BFP8 a las matrices de atencion y MLP mientras mantiene el resto en bf16. La divergencia respecto al original es muy baja: un KL medio de 0,00262 sobre 15.840 posiciones de texto en ingles y coreano, frente a un KL de 0,33915 para una cuantizacion Q4_K_M de llama.cpp.

Su relevancia es de nicho pero clara: permite ejecutar un modelo instruct de 8B en aceleradores Tenstorrent sin pasar por GPU convencionales, con una perdida de calidad practicamente despreciable y un formato que el runtime ttnn entiende de forma nativa. Es util para laboratorios y equipos que ya trabajan con hardware Tenstorrent y necesitan un checkpoint listo para desplegar, no para quien busque un modelo nuevo o una mejora de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de ibm-granite/granite-3.3-8b-instruct) |
| Parametros totales | 8.372.219.904 (8,37B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b) en atencion y MLP; resto en bf16; referencia Q4_K_M para comparacion |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp8/`), con `quant4.json` e index de shards para empaquetado Tensix |

## Arquitectura y entrenamiento

El checkpoint no introduce cambios arquitectonicos: replica la red del Granite 3.3 8B Instruct de IBM, un transformer denso con atencion multi-cabeza y bloques MLP estandar. La intervencion de Xylolabs es puramente de compresion y empaquetado. Las matrices de atencion y de las capas MLP se almacenan en block-floating-point bfloat8_b, un formato de bloque con exponente compartido que el silicio Tensix procesa de forma nativa; el resto de tensores permanece en bf16. El repositorio incluye un archivo `quant4.json` que describe, capa por capa, el formato aplicado (bfp4 o bfp8) y un mapa de shards para reconstruir los tensores.

No se documenta en la informacion disponible ningun reentrenamiento, ajuste fino adicional ni proceso de RLHF/DPO sobre esta version: es una cuantizacion post-entrenamiento del modelo original, por lo que hereda el entrenamiento y las capacidades del Granite 3.3 8B Instruct. La innovacion tecnica destacable es la calibracion del formato BFP8 especifico para Tensix, con verificacion de round-trip mediante `pack_tensix.py` y `verify_grid.py`, y una validacion de calidad medida como divergencia KL contra el BF16 de referencia.

## Capacidades

- Generacion de texto e instrucciones en formato chat, con plantilla de conversacion (`apply_chat_template`).
- Razonamiento y respuesta a preguntas de proposito general, heredados del modelo base.
- Generacion de codigo y matematicas, en la medida en que lo soporte el Granite 3.3 8B Instruct original.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no detalladas; la evaluacion KL cubre ingles y coreano, lo que sugiere soporte al menos para esos idiomas.
- Capacidad especial de despliegue: ejecucion nativa en NPU Tensix (Wormhole, Blackhole) mediante ttnn, con conversion directa de tensores a `ttnn.bfloat8_b`.
- Sin vision ni audio: el pipeline declarado es text-generation.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar el checkpoint en una NPU Wormhole o Blackhole y servir generacion de texto con ttnn, aprovechando el formato bfloat8_b nativo y evitando la conversion en tiempo de ejecucion.
- Inferencia de bajo consumo en edge o laboratorio: el peso empaquetado de 8,871 GB permite alojar el modelo en dispositivos con memoria limitada, frente a los 16,34 GB del BF16.
- Sustitucion de un checkpoint BF16 en pipelines existentes: al mantener un KL medio de 0,00262, se puede reemplazar el modelo original en tareas de generacion de texto sin recalibrar prompts ni plantillas de chat.
- Evaluacion de hardware: usar el modelo como carga de referencia para medir throughput y latencia de las NPU Tensix en cargas instruct reales, comparando contra la referencia Q4_K_M.
- Prototipado de asistentes conversacionales: la plantilla de chat y el formato instruct permiten construir dialogos multi-turno con `apply_chat_template` en entornos de investigacion.
- Validacion de cuantizacion: emplear `pack_tensix.py` y `verify_grid.py` con `--device` para verificar round-trip de pesos en el silicio y auditar la fidelidad del empaquetado antes de produccion.
- Investigacion en compresion: servir como caso de estudio de cuantizacion BFP8 con metrica KL documentada frente a Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion:

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| `bfp8/` (atencion y MLP bfloat8_b, resto bf16) | 8,871 | 0,00262 |
| BF16 (modelo base) | 16,34 | 0 |
| Q4_K_M (llama.cpp) | 4,943 | 0,33915 |

La evaluacion KL cubre 15.840 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat, con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 8,9 GB para los pesos empaquetados en BFP8; en BF16 serian unos 16,3 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, a traves de tt-metal, ttnn y tt-forge.
- GPU convencionales: la model card muestra carga con `transformers` y `device_map="auto"` en bfloat16, por lo que puede ejecutarse en GPU con al menos 16-17 GB de memoria (por ejemplo, RTX 4090 de 24 GB, A100, H100); no se documentan requisitos especificos para esas GPU.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas si se mantiene bf16; el formato BFP8 esta pensado para Tensix, no para CUDA.
- Opciones de despliegue: ttnn sobre Tensix (soporte nativo), transformers con `AutoModelForCausalLM` en bf16, y scripts propios `pack_tensix.py` y `verify_grid.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8 | 8,37B | no disponible | BFP8 safetensors | Apache 2.0 | Cuantizacion para NPU Tensix |
| ibm-granite/granite-3.3-8b-instruct (BF16) | 8,37B | no disponible | safetensors bf16 | Apache 2.0 | Modelo instruct original |
| Q4_K_M de granite-3.3-8b-instruct (llama.cpp) | 8,37B | no disponible | GGUF | Apache 2.0 | Cuantizacion para CPU/GPU |

La comparativa se limita al mismo modelo base en distintos formatos; no se dispone de datos de benchmarks de tareas para comparar con otras familias de 8B.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda todos los sesgos, riesgos de alucinacion y limitaciones del Granite 3.3 8B Instruct original.
- El formato BFP8 esta orientado a Tensix; en GPU convencionales se carga en bf16, con lo que se pierde la ventaja de tamano y no se aprovecha el formato comprimido.
- No se documentan resultados de benchmarks de tareas, por lo que la calidad en tareas concretas debe validarse por cuenta propia.
- Idiomas soportados no declarados en la ficha; la evaluacion KL solo cubre ingles y coreano.
- Longitud de contexto no indicada en la informacion proporcionada; conviene consultar la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (`NOTICE`) y citar el modelo base de IBM.
- El repositorio tiene muy poca traccion (167 descargas, 0 likes) y fue renombrado el 2026-11-27; verificar rutas y nombres de archivo antes de integrarlo en produccion.
- Depende del ecosistema ttnn/tt-metal, cuya version debe coincidir con la esperada por los tensores empaquetados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia del checkpoint: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix/blob/main/LICENSE

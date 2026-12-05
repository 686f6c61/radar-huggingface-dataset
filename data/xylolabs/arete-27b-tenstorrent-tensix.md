# Xylolabs/Arete-27B-Tenstorrent-Tensix

## Resumen

Arete-27B-Tenstorrent-Tensix es una version cuantizada del modelo NousResearch/Arete-27B, un ajuste supervisado (SFT) de Qwen/Qwen3.8-27B desarrollado por Nous Research. La publica Xylolabs y esta especificamente optimizada para las NPU Tensix de Tenstorrent, usando formatos de coma flotante por bloques (block floating point, BFP) que son nativos del hardware Tensix a traves de las librerias tt-metal, ttnn y tt-forge. El modelo base tiene 27.000 millones de parametros y una arquitectura hibrida que combina atencion con capas DeltaNet, segun se deduce de los nombres de modulo presentes en los ficheros de cuantizacion.

El interes de esta publicacion es doble. Por un lado, ofrece una via practica para ejecutar un modelo de 27B en aceleradores Tensix sin depender de GPU convencionales, con dos niveles de cuantizacion (BFP4 y BFP8) empaquetados en carpetas independientes. Por otro, documenta de forma cuantitativa la perdida de calidad de cada formato mediante la divergencia KL frente al modelo BF16 original, lo que permite elegir el formato segun el compromiso entre tamano y fidelidad. El repositorio ocupa 106 GB en total porque incluye ambas variantes y sus metadatos.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. No obstante, la model card no detalla los datos de entrenamiento del modelo original ni los idiomas soportados, y la informacion disponible se centra casi por completo en el proceso de cuantizacion y despliegue en hardware Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y capas DeltaNet (derivada de Qwen/Qwen3.8-27B) |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b), BFP8 (bfloat8_b), BF16, Q4_K_M (llama.cpp) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado Tensix), BF16 original, GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo base, NousResearch/Arete-27B, es un ajuste supervisado de Qwen/Qwen3.8-27B. La model card de esta version cuantizada no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponderia al modelo original y no se incluye aqui. Lo que si se explicita es que la arquitectura contiene modulos de atencion, capas DeltaNet y bloques MLP, todos ellos sujetos a cuantizacion en esta release.

La innovacion tecnica principal es el uso de formatos block floating point (bfloat4_b y bfloat8_b) nativos del hardware Tensix. En la variante BFP4 se cuantizan atencion, DeltaNet y MLP a bfloat4_b, mientras que la LM head se mantiene en bfloat8_b y el resto en bf16; en BFP8, atencion, DeltaNet y MLP pasan a bfloat8_b y el resto queda en bf16. El repositorio incluye scripts (`pack_tensix.py` y `verify_grid.py`) para empaquetar las matrices en el formato Tensix y verificar el round-trip de valores, y se apoya en tt-metal v0.81.1 para la ejecucion en dispositivo.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat compatible con el tokenizador de Qwen.
- Razonamiento y respuesta conversacional multi-turno, heredados del ajuste SFT de Nous Research.
- Capacidad de codigo y matematicas propia del modelo base Qwen3.8-27B (no verificada en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la evaluacion KL usa texto en ingles y coreano, lo que sugiere cobertura al menos de esos idiomas, pero no se declara una lista oficial.
- Capacidad especial de thinking mode: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Permite ejecutar un modelo de 27B en NPU Tensix usando los formatos BFP4 o BFP8 y las herramientas ttnn/tt-forge, evitando depender de GPU NVIDIA.
- Prototipado en hardware no convencional: equipos que ya trabajan con tarjetas Tenstorrent pueden integrar este modelo en sus pipelines de inferencia usando el demo `qwen38_27b_qb2` incluido en tt-metal.
- Inferencia con restricciones de memoria: la variante BFP4 ocupa 17,596 GB empaquetados frente a los 53,79 GB del BF16, lo que la hace adecuada para entornos con DRAM limitada en el acelerador.
- Evaluacion de calidad de cuantizacion: la tabla de divergencia KL (0,02909 para BFP4 y 0,00071 para BFP8) permite a investigadores medir el impacto de la cuantizacion block floating point en tareas de generacion.
- Generacion de texto en ingles y coreano: la evaluacion KL sobre WikiText-2 y Wikipedia en coreano respalda su uso en esos idiomas, aunque sin garantias formales de calidad.
- Investigacion en compresion de modelos: sirve como referencia para estudiar como afectan bfloat4_b y bfloat8_b a distintas partes de la red (atencion, DeltaNet, MLP, LM head).
- Despliegue mixto con llama.cpp: la existencia de una variante Q4_K_M (16,547 GB, KL 0,02036) permite comparar el rendimiento de la cuantizacion Tensix frente a una cuantizacion GGUF estandar en CPU/GPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato cuantitativo es la divergencia KL frente al modelo BF16, medida sobre 16.240 posiciones de texto en ingles y coreano:

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| BFP4 | 17,596 | 0,02909 |
| BFP8 | 30,963 | 0,00071 |
| BF16 (original) | 53,79 | 0 |
| Q4_K_M (llama.cpp) | 16,547 | 0,02036 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP4 requiere unos 17,6 GB empaquetados; BFP8 unos 31 GB; BF16 unos 53,8 GB. El repositorio completo ocupa 106 GB en disco.
- Hardware objetivo: NPU Tensix de Tenstorrent, con soporte a traves de tt-metal v0.81.1, ttnn y tt-forge.
- GPU convencionales: la model card muestra un ejemplo de carga con `transformers` y `device_map="auto"` en bfloat16, lo que implica que puede ejecutarse en GPU, pero no se especifican modelos concretos ni requisitos minimos. Para BF16 harian falta al menos 54 GB de memoria, es decir, una A100 80GB, H100 80GB o varias GPU.
- Cabe en GPU de consumo: no para BF16 completo; la variante Q4_K_M (16,5 GB) podria caber en GPU con 24 GB (RTX 3090/4090) usando llama.cpp, aunque no se confirma en la model card.
- Opciones de despliegue: ttnn/tt-metal (Tensix), transformers (BF16), llama.cpp (Q4_K_M). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tenstorrent-Tensix | 27B | no disponible | BFP4, BFP8, BF16, Q4_K_M | Apache 2.0 | Hugging Face |
| NousResearch/Arete-27B (base) | 27B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (ancestro) | 27B | no disponible | BF16 y otras | no disponible en esta ficha | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas de la misma categoria. No disponible para una comparacion cuantitativa con otros modelos de 27B.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se heredan los de NousResearch/Arete-27B y Qwen3.8-27B, no evaluados aqui.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- La cuantizacion BFP4 introduce una divergencia KL de 0,02909 frente a BF16, notablemente superior a la de BFP8 (0,00071); para tareas sensibles a la precision conviene usar BFP8 o BF16.
- Idiomas oficialmente soportados no declarados; la evaluacion KL solo cubre ingles y coreano.
- Longitud de contexto no especificada en esta ficha.
- El despliegue en Tensix requiere tt-metal v0.81.1 y seguir el procedimiento de instalacion; no es un proceso plug-and-play con frameworks estandar.
- Aunque la licencia es Apache 2.0, conviene revisar el fichero NOTICE y la licencia del modelo base para confirmar obligaciones de atribucion.
- El repositorio incluye unicamente pesos y scripts de empaquetado; no se proporcionan garantias de soporte ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo ancestro: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix/blob/main/LICENSE

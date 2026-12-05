# Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-mini-reasoning, un transformer denso de 4.450.618.368 parametros especializado en razonamiento, adaptada por Xylolabs para su ejecucion sobre las NPU Tensix de Tenstorrent. El modelo original lo desarrolla Microsoft dentro de la familia Phi-4; esta version concreta aplica cuantizacion de bloque en punto flotante (block floating point, BFP) sobre las capas MLP en formato bfloat4_b, mantiene la atencion en bfloat8_b y deja el resto de tensores en bf16.

La relevancia de esta ficha no esta en las capacidades del modelo base, sino en el empaquetado para hardware alternativo: permite ejecutar un modelo de razonamiento de 4,45 mil millones de parametros en aceleradores Tenstorrent con un peso empaquetado de 3,444 GB, frente a los 7,67 GB del checkpoint BF16 original. El autor reporta una divergencia media de KL de 1,162884 respecto a BF16 sobre 16.192 posiciones de texto en ingles y coreano, ligeramente superior a la de la cuantizacion Q4_K_M de llama.cpp (1,147011).

Se distribuye bajo licencia MIT, igual que el modelo base, con pesos en safetensors y scripts auxiliares en Apache-2.0. Esta pensado para desarrolladores que despliegan inferencia en hardware Tenstorrent mediante tt-metal, ttnn o tt-forge, no para GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-reasoning) |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLP, bfloat8_b en atencion, bf16 en el resto |
| Idiomas soportados | en (segun model card; la evaluacion KL incluye texto en coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta bfp4/, 3,444 GB empaquetados) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4-mini orientado a razonamiento, con 4,45 mil millones de parametros. Esta version no reentrena el modelo: aplica un esquema de cuantizacion post-entrenamiento (GPTQ con cuantizacion de bloque en punto flotante, segun el repositorio tensix-bfp-gptq) que asigna bfloat4_b a las matrices de las capas MLP, bfloat8_b a las proyecciones de atencion y mantiene en bf16 el resto de tensores. El resultado se empaqueta en el formato de bloque que consumen las NPU Tensix a traves de ttnn.

La innovacion tecnica es el uso de block floating point (bfloat4_b y bfloat8_b) en lugar de cuantizacion entera: cada bloque de valores comparte un exponente, lo que reduce el error frente a esquemas de 4 bits convencionales en el mismo rango dinamico. El autor incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices y verificar el round-trip contra los valores originales en el dispositivo. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base Phi-4-mini-reasoning.
- Razonamiento matematico y resolucion de problemas, segun la orientacion del modelo base.
- Generacion de codigo, segun las capacidades del modelo base.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Inferencia en hardware Tenstorrent Tensix mediante ttnn (bfloat4_b, bfloat8_b, TILE_LAYOUT).
- Ejecucion tambien en transformers con `device_map="auto"` y dtype bfloat16.
- Soporte de tool calling, agentes o thinking mode: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible (el pipeline declarado es text-generation).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Permite ejecutar un modelo de razonamiento de 4,45 mil millones de parametros en NPU Tensix con 3,444 GB de pesos empaquetados, usando ttnn para cargar las matrices en DRAM y el layout TILE.
- Razonamiento en el borde con hardware no GPU: en entornos donde se dispone de tarjetas Tenstorrent en lugar de NVIDIA, esta cuantizacion ofrece una alternativa de 4 bits con error KL medido frente a BF16, lo que permite validar la calidad antes de desplegar.
- Evaluacion comparativa de cuantizaciones: el autor publica la KL media frente a BF16 (1,162884) y frente a Q4_K_M (1,147011), lo que permite usar el modelo para estudiar el impacto de BFP4 en tareas de razonamiento.
- Prototipado de pipelines de inferencia en tt-metal: los scripts `pack_tensix.py` y `verify_grid.py` sirven para validar el empaquetado de matrices y el round-trip en dispositivo antes de integrar el modelo en un servicio.
- Investigacion sobre cuantizacion de bloque: util para estudiar como afecta bfloat4_b en MLP frente a bfloat8_b en atencion a la fidelidad de las salidas en un modelo de razonamiento pequeno.
- Generacion de texto asistida en ingles: con licencia MIT y pesos safetensors, puede integrarse en herramientas internas de generacion y razonamiento en ingles sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta la divergencia de KL respecto a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4/ (MLP bfloat4_b, atencion bfloat8_b, resto bf16) | 3,444 | 1,162884 |
| BF16 (microsoft/Phi-4-mini-reasoning) | 7,67 | 0 |
| Q4_K_M (llama.cpp) | 2,486 | 1,147011 |

La KL se calcula sobre 16.192 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Requisitos de hardware

- VRAM equivalente: los pesos empaquetados ocupan 3,444 GB; el checkpoint BF16 de referencia ocupa 7,67 GB. El requisito real de memoria depende del runtime y de las activaciones, no disponible en la informacion proporcionada.
- Hardware objetivo: NPU Tenstorrent Tensix, mediante ttnn (bfloat4_b, bfloat8_b) y tt-metal; tambien compatible con tt-forge segun las etiquetas del repositorio.
- GPU consumer: no es el objetivo del empaquetado; puede cargarse en transformers con dtype bfloat16 y `device_map="auto"`, pero el autor no publica requisitos de VRAM para GPU.
- Opciones de despliegue: transformers (carga directa de la carpeta bfp4/), ttnn sobre dispositivo Tensix, scripts de empaquetado y verificacion del propio repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP | 4,45 mil millones | no disponible | BFP4/BFP8 (3,444 GB) | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-mini-reasoning (BF16) | 4,45 mil millones | no disponible | BF16 (7,67 GB) | MIT | GPU/convencional |
| Phi-4-mini-reasoning en Q4_K_M (llama.cpp) | 4,45 mil millones | no disponible | Q4_K_M (2,486 GB) | MIT | CPU/GPU via llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos, ya que la informacion disponible no incluye datos de rendimiento frente a otros modelos de razonamiento de tamano similar.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: la KL media a BF16 es 1,162884, superior a la de Q4_K_M (1,147011), por lo que en tareas sensibles a la precision puede degradar mas que una cuantizacion entera de 4 bits.
- El modelo esta pensado para hardware Tenstorrent; fuera de Tensix, el empaquetado BFP4 no aporta ventaja y la carga en transformers se hace en bfloat16, con el coste de memoria del modelo base.
- Idioma declarado: solo ingles. Aunque la evaluacion KL incluye coreano, no se garantiza soporte multilingue en produccion.
- Riesgo de alucinacion inherente a los modelos de razonamiento de este tamano; no se publican evaluaciones de fiabilidad en la informacion disponible.
- Licencia MIT, igual que el modelo base, lo que permite uso comercial; los scripts `pack_tensix.py` y `verify_grid.py` son Apache-2.0 y los cambios respecto al original se documentan en el archivo NOTICE.
- El repositorio cambio de nombre el 2026-11-27 (antes Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4) y los archivos se movieron a la carpeta bfp4/, lo que puede romper rutas en scripts antiguos.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto ni rendimiento en tareas estandar; conviene validar el modelo en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix/blob/main/LICENSE

# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4

## Resumen
Este repositorio contiene los pesos de Qwen3-4B-Instruct-2507 cuantizados especificamente para las NPU Tensix de Tenstorrent, mediante la tecnica de block floating point (BFP) implementada en la herramienta tensix-bfp-gptq de Xylolabs. El modelo base Qwen3-4B-Instruct-2507, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de 4.411 millones de parametros (4,4 B) con capacidad de generacion de texto y razonamiento, publicado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una adaptacion de despliegue para hardware de aceleracion especifico (Tenstorrent Tensix, ecosistema tt-metal/ttnn/tt-forge). El autor ofrece dos variantes de cuantizacion: bfp4 (attention y MLP en bfloat4_b, resto en bf16, 2,822 GB empaquetados, KL medio de 0,04267 frente a BF16) y bfp8 (bfloat8_b, 4,639 GB, KL de 0,00092), ademas de los pesos BF16 originales y una referencia Q4_K_M de llama.cpp (2,497 GB, KL de 0,04194).

El modelo resuelve el problema de ejecutar un LLM de 4 B en silicio Tensix con un equilibrio controlado entre compresion y degradacion de calidad, algo relevante para despliegues en edge y en aceleradores no-GPU. La informacion disponible sobre el modelo base (idiomas, contexto, benchmarks) no se detalla en la model card de esta adaptacion, por lo que se marca como no disponible cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507); pesos adaptados a block floating point para Tensix |
| Parametros totales | 4.411.424.256 (4,4 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4 (bfloat4_b en attention y MLP, resto bf16) y bfp8 (bfloat8_b en attention y MLP, resto bf16); referencia Q4_K_M de llama.cpp |
| Idiomas soportados | no disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json / indice de shards); carpetas bfp4/ y bfp8/ |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de Qwen3 en su variante Instruct-2507, con 4,4 B de parametros. Esta ficha no incluye datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO); esa informacion corresponde al Qwen3 Technical Report (arXiv:2505.09388), citado por el autor pero no reproducido en la model card.

La innovacion tecnica de esta adaptacion es la cuantizacion en block floating point (BFP) orientada a las NPU Tensix. Se aplica bfloat4_b o bfloat8_b a las matrices de attention y MLP, manteniendo el resto en bf16. El repositorio incluye utilidades (pack_tensix.py y verify_grid.py, de tensix-bfp-gptq v0.1.0) para empaquetar matrices, verificar la rejilla y hacer round-trip de los valores empaquetados contra el dispositivo. La calidad se mide con divergencia KL sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

## Capacidades
- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3-4B-Instruct-2507.
- Instrucciones en formato chat mediante apply_chat_template.
- Ejecucion en hardware Tenstorrent Tensix a traves de ttnn (bfloat4_b / bfloat8_b) y del ecosistema tt-metal / tt-forge.
- Compatibilidad con transformers para inferencia en GPU/CPU usando los pesos empaquetados (dtype bfloat16 en carga).
- Capacidades multilingues: no documentadas en esta ficha; la evaluacion KL incluye ingles y coreano.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada para esta adaptacion.

## Casos de uso
- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp4/ o bfp8/ en una NPU Tensix mediante ttnn para servir generacion de texto sin GPU, usando el script pack_tensix.py para empaquetar las matrices en el formato nativo.
- Prototipado en edge con presupuesto de memoria ajustado: la variante bfp4 ocupa 2,822 GB empaquetados, lo que permite alojar el modelo completo en memoria de dispositivo reducida manteniendo una KL de 0,04267 frente a BF16.
- Evaluacion de calidad de cuantizacion: usar las metricas KL publicadas (bfp4, bfp8, Q4_K_M) para decidir que formato emplear segun la tolerancia a degradacion en una aplicacion concreta.
- Investigacion en hardware alternativo: comparar el rendimiento de BFP4/BFP8 en Tensix frente a Q4_K_M en llama.cpp para estudiar el impacto del formato de cuantizacion en la calidad del modelo.
- Chatbot de asistencia en ingles o coreano: el modelo base es conversacional y la evaluacion KL cubre ambos idiomas, lo que respalda su uso en esos entornos tras validacion propia.
- Integracion en pipelines de transformers: ejecutar el modelo con AutoModelForCausalLM y device_map="auto" para tareas de generacion de texto en entornos estandar antes de portarlo a Tensix.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento disponible es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| bfp4 (bfloat4_b) | 2,822 | 0,04267 |
| bfp8 (bfloat8_b) | 4,639 | 0,00092 |
| BF16 original | 8,04 | 0 |
| Q4_K_M (llama.cpp) | 2,497 | 0,04194 |

La KL se calcula sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware
- VRAM/DRAM estimada: 2,822 GB para bfp4 y 4,639 GB para bfp8 (tamanos empaquetados); el repo completo ocupa 16,1 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (ttnn, tt-metal, tt-forge). No es un formato pensado para GPU convencional.
- GPU consumer: no aplica de forma nativa; los pesos pueden cargarse en transformers con dtype bfloat16, pero el beneficio de tamano solo se materializa en Tensix.
- Opciones de despliegue: ttnn sobre dispositivo Tensix; transformers para carga y pruebas; llama.cpp solo como referencia Q4_K_M, no con los pesos BFP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507-Tenstorrent-Tensix (BFP4/BFP8) | 4,4 B | no disponible | safetensors BFP para Tensix | Apache 2.0 | Hugging Face (149 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,4 B | no disponible | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 GGUF Q4_K_M (llama.cpp) | 4,4 B | no disponible | GGUF, CPU/GPU | Apache 2.0 | Comunidad llama.cpp |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de 4 B comparables ni datos de rendimiento en tareas.

## Limitaciones y advertencias
- La cuantizacion BFP4 introduce degradacion medible (KL 0,04267 frente a BF16); para aplicaciones sensibles a la calidad conviene usar bfp8 (KL 0,00092) o BF16.
- El formato esta disenado para NPU Tensix; no es portable directamente a GPU ni a llama.cpp, y requiere el ecosistema ttnn/tt-metal.
- La model card no documenta sesgos, idiomas soportados ni riesgos de alucinacion del modelo base; deben consultarse en la ficha de Qwen/Qwen3-4B-Instruct-2507.
- La longitud de contexto no se especifica en esta adaptacion.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con los cambios realizados.
- La evaluacion KL se limita a ingles y coreano; el comportamiento en castellano no esta verificado en esta ficha.
- El repositorio tiene pocas descargas (149) y cero likes, lo que sugiere una validacion comunitaria limitada.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388

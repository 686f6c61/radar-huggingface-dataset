# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix es una cuantizacion del modelo Qwen3.6-35B-A3B de Alibaba Qwen, adaptada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a tareas de codigo agentico, razonamiento y comprension de imagen y texto. Esta version concreta aplica cuantizacion en bloque de coma flotante (block floating point, BFP4) sobre las capas de atencion, DeltaNet y los expertos enrutados y compartidos, manteniendo el resto en bf16.

El resultado empaquetado ocupa 20,991 GB frente a los aproximadamente 70 GB de pesos en bf16, lo que permite desplegar el modelo completo en memoria DRAM de un unico acelerador Tensix. La divergencia respecto al modelo original es reducida: la KL media frente a BF16 es de 0,05013 sobre 8.188 posiciones de texto en ingles y coreano. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

La relevancia de esta ficha radica en que documenta una ruta poco habitual de despliegue: no es un GGUF para GPU de consumo ni un checkpoint para vLLM, sino un formato especifico para tt-metal y ttnn que exige compilar el stack de Tenstorrent y ejecutar demos concretos. Es relevante para equipos que ya trabajan con hardware Tenstorrent o que evaluan alternativas de inferencia fuera del ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal DeltaNet y atencion completa; multimodal image-text-to-text |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible (la demo menciona variantes de 128 y 128k, sin confirmar el maximo oficial) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion, DeltaNet y expertos enrutados/compartidos; bf16 en el resto |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json); compatible con ttnn bfloat4_b |
| Tamano empaquetado | 20,991 GB (carpeta bfp4/) |
| Divergencia KL media vs BF16 | 0,05013 (8.188 posiciones, WikiText-2 test y Wikipedia en coreano) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Stack de ejecucion | tt-metal v0.81.1, ttnn, tt-forge |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B combina capas de atencion completa con capas de atencion lineal DeltaNet dentro de una estructura MoE. Los pesos cuantizados de esta ficha distinguen explicitamente entre pesos de atencion, pesos de DeltaNet y pesos de expertos enrutados y compartidos, lo que confirma esa organizacion interna. El pipeline declarado es image-text-to-text, por lo que el modelo base incorpora capacidad multimodal de entrada de imagen junto a texto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO) del modelo base en la informacion proporcionada. La innovacion tecnica de esta ficha es la cuantizacion BFP4 con calibracion GPTQ (repositorio tensix-bfp-gptq): se aplica formato de bloque bfloat4_b a las matrices de mayor coste computacional y se conserva bf16 en las capas sensibles, con un limite de divergencia fijado en 1,5 veces la KL de la referencia Q4_K_M. La verificacion se realiza mediante los scripts pack_tensix.py y verify_grid.py, que empaquetan las matrices en el layout TILE de ttnn y comprueban la ida y vuelta de valores.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredadas del modelo base Qwen3.6-35B-A3B.
- Generacion y edicion de codigo, con orientacion a flujos de trabajo agenticos segun la documentacion del modelo base.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Soporte de plantilla de chat mediante apply_chat_template del tokenizer.
- Capacidad de ejecucion en aceleradores Tensix a traves de ttnn, incluyendo empaquetado de matrices en DRAM del dispositivo.
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano, lo que confirma soporte efectivo de ambos idiomas; el resto no esta documentado.
- No se documenta en esta ficha soporte especifico de tool calling, function calling ni modo de razonamiento explicito con etiquetas think; deben verificarse en la model card del modelo base.

## Casos de uso

- Despliegue en hardware Tenstorrent: equipos con aceleradores Wormhole o Blackhole pueden ejecutar el modelo completo en 20,991 GB de pesos empaquetados, evitando la dependencia de GPU NVIDIA en entornos de inferencia on-premise.
- Investigacion en cuantizacion de bajo bit: el par de scripts pack_tensix.py y verify_grid.py permite reproducir el empaquetado BFP4 y medir la divergencia KL frente a BF16, util para estudiar el impacto de bfloat4_b en modelos MoE.
- Asistentes de codigo en pipelines internos: el modelo base esta orientado a codigo agentico y esta version puede integrarse en flujos de revision o generacion de parches siempre que el stack tt-metal este disponible.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, sirve para tareas de extraccion o descripcion sobre capturas y documentos escaneados en entornos con NPU Tenstorrent.
- Evaluacion comparativa de backends: util para contrastar latencia y calidad frente a la referencia Q4_K_M en el mismo modelo base, ya que la model card fija un limite de KL de 1,5 veces esa referencia.
- Prototipado de inferencia multimodal en laboratorio: la demo text_demo.py de tt-metal permite lanzar pruebas con contextos de 128 y hasta 128k tokens, adecuada para validar cargas de trabajo de contexto largo antes de produccion.
- Formacion y docencia: el repositorio incluye instrucciones de descarga selectiva (--include "bfp4/*") y un ejemplo minimo con transformers, lo que facilita su uso en cursos sobre cuantizacion y aceleradores alternativos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| KL media vs BF16 | 0,05013 | 8.188 posiciones de ingles y coreano (WikiText-2 test, Wikipedia coreano) |
| Limite de divergencia aceptado | 1,5 x KL de referencia Q4_K_M | Definido por el autor |
| Tamano empaquetado | 20,991 GB | Carpeta bfp4/ |
| Descargas | 326 | En el momento de la consulta |
| Likes | 1 | En el momento de la consulta |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- Acelerador: NPU Tenstorrent Tensix, arquitecturas Wormhole o Blackhole. No es un formato para GPU convencional.
- Memoria: los pesos empaquetados ocupan 20,991 GB; se necesita DRAM suficiente en el dispositivo para alojarlos junto con las activaciones y el contexto.
- GPU de consumo: no aplica; el formato bfloat4_b y el layout TILE son especificos de ttnn.
- Stack de software: tt-metal v0.81.1 (compilacion segun el README de la demo), ttnn y tt-forge; la demo se ejecuta con pytest sobre models/demos/blackhole/qwen36/demo/text_demo.py.
- Variable de entorno MESH_DEVICE obligatoria para el entorno Tensix.
- Inferencia alternativa: es posible cargar los pesos con transformers en bfloat16 y device_map="auto", pero en ese caso se pierde la ventaja de tamano de la cuantizacion y se requiere hardware con memoria suficiente para el modelo completo.
- Opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix | 35B totales / 3B activos | no disponible | safetensors BFP4 para ttnn | Apache 2.0 | Hugging Face, 326 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M del mismo modelo base | 35B totales / 3B activos | no disponible | GGUF cuantizado | Apache 2.0 | Ecosistema llama.cpp |

La comparativa se limita al mismo modelo base en distintas representaciones, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables. No disponible para alternativas MoE de otros fabricantes.

## Limitaciones y advertencias

- Dependencia de hardware: el formato esta disenado para NPUs Tenstorrent; no se ejecuta en GPU NVIDIA o AMD sin reconvertir los pesos.
- Dependencia de version: la demo exige tt-metal v0.81.1 y variables de entorno como MESH_DEVICE; cambios de version pueden romper la compatibilidad.
- Divergencia de cuantizacion: aunque la KL media es baja (0,05013), existe degradacion respecto a BF16 y el autor fija un limite de 1,5 veces la KL de Q4_K_M, no una equivalencia exacta.
- Cobertura de evaluacion limitada: la medicion KL solo cubre ingles y coreano sobre texto plano; no hay evidencia publicada sobre rendimiento en tareas de codigo, matematicas o vision con esta cuantizacion.
- Idiomas: no se documenta la lista completa de idiomas soportados; el soporte fuera de ingles y coreano debe validarse empiricamente.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; se aplican los riesgos generales del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero el NOTICE recoge los cambios introducidos por Xylolabs y debe conservarse la atribucion.
- Madurez: el repositorio tiene 326 descargas y 1 like, con dos actualizaciones de nombre y estructura de carpetas en menos de un mes, lo que indica un proyecto joven y en cambio.
- Soporte de agentes y tool calling: no confirmado en esta ficha; depende de las capacidades del modelo base y de la integracion con el stack tt-forge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog del modelo base Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Comparativa de benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE

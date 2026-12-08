# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix

## Resumen

Gemma 4 26B-A4B es un modelo de lenguaje y vision desarrollado por Google (Gemma Team) y publicado bajo licencia Apache 2.0. Esta ficha concreta corresponde a la version cuantizada del modelo base `google/gemma-4-26B-A4B`, preparada por Xylolabs para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, nucleos Tensix). El modelo original es un transformer con mezcla de expertos (MoE) de 26 mil millones de parametros totales y 4 mil millones activos por token, con capacidades multimodales de entrada imagen-texto.

La relevancia de esta publicacion reside en que traslada un modelo MoE multimodal de gran tamano al ecosistema de hardware abierto de Tenstorrent mediante cuantizacion en block floating point (BFP4 y BFP8), formatos nativos de los tensores Tensix. Xylolabs distribuye dos carpetas independientes con pesos ya empaquetados, cada una con su propio nivel de compresion y su correspondiente divergencia KL respecto a BF16, lo que permite elegir el equilibrio entre calidad y huella de memoria en funcion del hardware disponible.

El repositorio ocupa 102,1 GB e incluye scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`), ademas de metadatos de cuantizacion por capa (`quant4.json`). El modelo base conserva su naturaleza de modelo preentrenado sin plantilla de chat, por lo que esta pensado para continuacion de texto y para ser integrado en pipelines propios de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto |
| Parametros totales | 26 mil millones (26B) |
| Parametros activos | 4 mil millones (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion, MLP y expertos enrutados; resto en bf16 |
| Idiomas soportados | no disponible en la model card; la evaluacion KL cubre texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn), con `quant4.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: de los 26B parametros totales solo se activan 4B por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. La arquitectura incluye atencion, un MLP compartido y expertos enrutados, y acepta entradas de imagen y texto (pipeline `image-text-to-text`). Los detalles de composicion del dataset de entrenamiento, numero de tokens y fases de alineacion (RLHF/DPO) no se detallan en la informacion disponible; la referencia tecnica es el informe "Gemma 4 Technical Report" (arXiv:2607.02770).

La innovacion de esta publicacion no esta en el entrenamiento sino en la cuantizacion para hardware Tenstorrent. Xylolabs aplica block floating point, el formato nativo de los tensores Tensix, a las matrices de atencion, MLP y expertos enrutados, manteniendo el resto de pesos en bf16. Se ofrecen dos variantes: BFP4, con 15,271 GB empaquetados y una divergencia KL media de 0,04541 frente a BF16; y BFP8, con 27,513 GB y una KL media de 0,00268. La evaluacion KL se realiza sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M. El repositorio incluye herramientas para empaquetar matrices en tensores ttnn y verificar el round-trip en dispositivo.

## Capacidades

- Generacion de texto y continuacion de secuencias (modelo preentrenado, sin plantilla de chat).
- Procesamiento multimodal de entrada imagen-texto, segun el pipeline declarado.
- Razonamiento y conocimiento general heredados del modelo base Gemma 4.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante tt-metal y ttnn.
- Cuantizacion selectiva por capa y por modulo (atencion, MLP compartido, expertos) configurable en el runtime.
- Verificacion de precision numerica por capa mediante scripts incluidos.
- Soporte de inferencia en transformers estandar ademas del runtime Tensix.
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para NPUs Wormhole y Blackhole, de modo que equipos con aceleradores Tensix pueden ejecutar un MoE de 26B sin depender de GPUs NVIDIA, usando la carpeta BFP8 para maxima fidelidad o BFP4 para reducir la huella de memoria a 15,3 GB.
- Servicio de continuacion de texto y generacion en lote: al ser un modelo preentrenado sin plantilla de chat, encaja en tareas de completado, resumen extractivo o generacion de borradores dentro de pipelines por lotes donde no se requiere dialogo estructurado.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y describir contenido de capturas, diagramas o formularios combinando entrada visual y textual en la misma peticion.
- Investigacion en cuantizacion: los metadatos `quant4.json` y los scripts `pack_tensix.py` y `verify_grid.py` permiten estudiar el impacto de BFP4 y BFP8 por capa y reproducir la comparacion KL frente a BF16, util para trabajos sobre block floating point.
- Evaluacion de hardware abierto: el repositorio sirve como banco de pruebas para medir throughput y latencia de un MoE multimodal en Tensix frente a implementaciones en GPU, con dos niveles de precision comparables.
- Integracion en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base y de los scripts permite uso comercial y modificacion, lo que facilita su incorporacion en productos propietarios.
- Prototipado de asistentes multimodales en ingles y coreano: la evaluacion KL cubre ambos idiomas, por lo que son los mejor caracterizados para despliegues en esas lenguas.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Limite de referencia |
|---|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 15,271 | 0,04541 | 1,5 x Q4_K_M |
| Xylolabs BFP8 (`bfp8/`) | 27,513 | 0,00268 | 1,5 x Q4_K_M |

La evaluacion KL cubre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros); la model card remite a `BENCHMARKS.md` del repositorio para la comparacion completa con modelos rivales.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole con nucleos Tensix; el runtime requiere tt-metal y ttnn.
- Memoria en dispositivo: la variante BFP4 ocupa 15,271 GB empaquetados y la BFP8 27,513 GB, cifras que marcan el minimo de DRAM del acelerador para alojar los pesos.
- Inferencia en GPU: los pesos pueden cargarse con transformers en bfloat16 mediante `device_map="auto"`, lo que exige memoria proporcional a los 26B parametros totales del MoE; no se especifica la VRAM exacta en la informacion disponible.
- GPU consumer: no disponible; no se documenta si el modelo cabe en tarjetas como RTX 4090 en ninguna de sus variantes.
- Opciones de despliegue: runtime Tensix de Tenstorrent (ttnn/tt-metal), transformers con safetensors y scripts propios de empaquetado y verificacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix | 26B (MoE) | 4B | no disponible | Apache 2.0 | NPU Tenstorrent (BFP4/BFP8) |
| google/gemma-4-26B-A4B (base) | 26B (MoE) | 4B | no disponible | Apache 2.0 | GPU/CPU en bf16 |
| Alternativas de otros MoE multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con modelos de la misma categoria (MoE multimodales de tamano similar) no esta disponible en la informacion proporcionada; la model card remite a `BENCHMARKS.md` para el detalle de rivales.

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste de instrucciones, por lo que no debe usarse directamente como asistente conversacional sin un post-entrenamiento adicional.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,04541 frente a BF16, muy superior a la de BFP8 (0,00268); en tareas sensibles a la precision conviene validar la variante BFP8.
- La evaluacion de calidad se limita a texto en ingles y coreano; el comportamiento en castellano no esta caracterizado en la informacion disponible.
- Riesgo de alucinacion y sesgos: inherentes al modelo base; no se documentan analisis especificos de sesgo en esta publicacion.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso `NOTICE` con los cambios realizados respecto al modelo base.
- El repositorio tiene 102,1 GB, aunque solo es necesario descargar la carpeta de la variante elegida (`bfp4/` o `bfp8/`).
- El rendimiento real depende del runtime Tensix y de la configuracion de formatos por modulo; una configuracion incorrecta en el fichero de formato del runtime puede degradar la precision o impedir la carga.
- No se dispone de datos de longitud de contexto, latencia ni throughput, lo que limita la planificacion de capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix/blob/main/LICENSE

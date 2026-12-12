# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs, especificamente empaquetada para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack de software tt-metal, TT-NN y tt-forge. No se trata de un modelo nuevo, sino de una conversion de pesos que aplica cuantizacion en bloque de punto flotante (block floating point, BFP4) sobre las capas de atencion, DeltaNet y los expertos enrutados y compartidos, manteniendo el resto de los tensores en bf16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.951.822.704 parametros totales y 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Incorpora atencion hibrida con DeltaNet y capacidad multimodal image-text-to-text, tal como indica el pipeline declarado en Hugging Face. La cuantizacion resultante ocupa 23,586 GB en el repositorio, lo que supone una reduccion sustancial frente a los aproximadamente 71 GB que ocuparian los pesos en bf16.

La relevancia de esta ficha radica en su caracter de artefacto de despliegue: permite ejecutar un modelo de 35B parametros en hardware NPU de Tenstorrent con una degradacion de calidad medida (KL medio de 0,05013 frente a bf16 sobre 8.188 posiciones de texto en ingles y coreano). Es un ejemplo de cuantizacion especifica de hardware, no de un modelo fundacional nuevo, y su interes es practico para quienes trabajan con aceleradores Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con DeltaNet (modelo base Qwen3.6-35B-A3B) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3.000 millones (aproximado, segun sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion, DeltaNet y expertos; resto en bf16; empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles TT-NN (tensix_pack.json, quant4.json); descomprimibles a bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con componentes de atencion lineal DeltaNet, disenado por el equipo Qwen (Alibaba) y publicado en abril de 2026 bajo el titulo "Agentic Coding Power, Now Open to All". Esta cuantizacion no reentrena el modelo: parte de los pesos del modelo base y aplica una cuantizacion de punto flotante en bloque de 4 bits (bfloat4_b) sobre las capas de atencion, DeltaNet y los expertos enrutados y compartidos, dejando el resto de tensores en bf16. El resultado se almacena como bytes de tiles Tensix, un formato nativo de las NPU de Tenstorrent que se carga mediante tensix-runner.

La innovacion tecnica principal es el pipeline de cuantizacion tensix-bfp-gptq, que produce pesos empaquetados directamente consumibles por el runtime TT-NN y descomprimibles a un checkpoint bf16 para su uso con Transformers. La calidad de la cuantizacion se mide con divergencia KL frente al modelo en bf16 sobre 8.188 posiciones de WikiText-2 (test) y Wikipedia en coreano, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen3.6-35B-A3B.
- Capacidad multimodal image-text-to-text, segun el pipeline declarado en Hugging Face.
- Razonamiento multi-paso y modo agente, dado el enfoque del modelo base en "agentic coding".
- Generacion de codigo y matematicas, coherente con el perfil del modelo base.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque es esperable en la familia Qwen3.
- Capacidades multilingues: no disponibles como lista cerrada; la evaluacion KL incluye ingles y coreano.
- Etiquetas think: no se mencionan en la model card proporcionada.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner (version e4361257 o posterior).

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso de uso principal es ejecutar un modelo de 35B parametros en NPU Wormhole o Blackhole, aprovechando el empaquetado en tiles Tensix para minimizar la latencia de carga y el uso de memoria (23,6 GB empaquetados).
- Investigacion en cuantizacion de hardware: sirve como referencia para estudiar el impacto de BFP4 sobre un MoE hibrido, con metrica KL publicada frente a bf16 y frente a Q4_K_M.
- Servicio de inferencia multimodal en entornos con NPU: al ser image-text-to-text, puede emplearse para tareas de descripcion de imagenes o respuesta a preguntas visuales en infraestructura Tenstorrent.
- Generacion de codigo en pipelines internos: el perfil "agentic coding" del modelo base lo hace adecuado para asistentes de codigo y tareas de refactorizacion, siempre que el runtime soporte las herramientas necesarias.
- Prototipado de agentes multi-paso: con 3.000 millones de parametros activos, el coste por token es bajo en comparacion con un modelo denso de 35B, lo que facilita bucles de razonamiento largos.
- Evaluacion comparativa de runtimes: util para medir throughput y latencia de tensix-runner frente a vLLM o llama.cpp en el mismo modelo base.
- Educacion y demostraciones: permite mostrar un modelo de gran tamano funcionando en hardware no-GPU con un comando unico de tensix-runner.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio frente a bf16 (BFP4) | 0,05013 |
| Cobertura de la evaluacion KL | 8.188 posiciones (WikiText-2 test y Wikipedia en coreano) |
| Limite de KL aceptado | 1,5 veces la referencia Q4_K_M |
| Tamano empaquetado | 23,586 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica de calidad publicada es la divergencia KL descrita arriba.

## Requisitos de hardware

- VRAM o memoria NPU estimada: 23,586 GB para el formato empaquetado BFP4; el checkpoint bf16 descomprimido rondaria los 71 GB.
- GPU recomendadas: no aplica directamente, ya que el formato esta pensado para NPU Tenstorrent Wormhole y Blackhole. Para ejecutar el modelo base en GPU se necesitarian A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: el modelo base en bf16 no cabe en GPU de consumo; la version BFP4 empaquetada no esta pensada para GPU, sino para NPU Tenstorrent.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para el formato empaquetado; Transformers tras descomprimir a bf16 con tensix_bfp.packed; para el modelo base, vLLM, llama.cpp, Ollama o TGI segun el formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 | 35,95B (3B activos) | no disponible | Tiles Tensix BFP4 | Apache 2.0 | Hugging Face, requiere tensix-runner |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B (3B activos) | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF Q4_K_M del modelo base | 35,95B (3B activos) | no disponible | GGUF | Apache 2.0 | Comunidad |

La comparativa se limita al modelo base y a sus cuantizaciones comunitarias, ya que no se dispone de datos de rendimiento de tareas para situar esta version frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una degradacion medible: KL medio de 0,05013 frente a bf16, aceptable segun el autor pero no nula.
- El formato empaquetado solo es cargable con tensix-runner e4361257 o posterior; no es compatible con Transformers sin descomprimir.
- La evaluacion de calidad KL se limita a ingles y coreano; el comportamiento en castellano no esta verificado.
- No se publican benchmarks de tareas, por lo que el rendimiento real en codigo, matematicas o razonamiento no esta cuantificado.
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta cuantizacion.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial, pero el aviso NOTICE debe conservarse y las modificaciones deben documentarse.
- El autor elimino la carpeta descomprimida `bfp4/` el 2026-12-12; solo queda `bfp4-packed/`, lo que obliga a descomprimir para usar Transformers.
- La diferencia de signo del cero (-0.0 se carga como +0.0) es un detalle de implementacion sin impacto practico conocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo

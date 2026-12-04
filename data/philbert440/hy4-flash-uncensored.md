# philbert440/Hy4-Flash-Uncensored

## Resumen

Hy4-Flash-Uncensored es una cuantizacion de 4 bits del modelo Tencent Hy4-flash, publicada por el usuario philbert440 bajo el identificador `philbert440/Hy4-Flash-Uncensored`. Se trata de un checkpoint W4A16 en formato AWQ con group size 32, disenado especificamente para ejecutarse en cuatro GPU Tesla V100 de 32 GB (128 GB de VRAM total) mediante un motor de inferencia propio del autor. El modelo base es un transformer de tipo MoE (mezcla de expertos) con 220.251.201.958 parametros totales, segun los datos reales de los safetensors.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de gran tamano en hardware relativamente antiguo (arquitectura Volta, SM70), que no dispone de soporte nativo para FP8 ni para las instrucciones de las GPU modernas. Para ello, el autor cuantiza los expertos enrutados a uint4 asimetrico, recodifica las tablas Engram a E4M3 y anade un sidecar int8 para el experto compartido, preservando atencion, MLP densa, router, normas, embeddings, LM head y el drafter DFly2 en la precision original del modelo base.

El nombre "Uncensored" del repositorio no viene acompanado de ninguna modificacion documentada del comportamiento del modelo en la model card: la unica intervencion descrita es la cuantizacion. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento originales ni resultados de benchmarks propios del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con tablas Engram y drafter especulativo DFly2 |
| Parametros totales | 220.251.201.958 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 AWQ (uint4 asimetrico, group size 32, escalas FP16) en expertos enrutados; E4M3 con escalas BF16 por fila en tablas Engram; int8 simetrico g32 en sidecar del experto compartido |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors (layout AWQ-g32 compatible con `leoncca/Hy4-flash-AWQ-g32`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer de mezcla de expertos con 220.251 millones de parametros totales, que incorpora tablas Engram en las capas 1, 11, 21 y 31, un experto compartido y un drafter especulativo DFly2 integrado para decodificacion especulativa con `k=5` borradores. La model card no detalla el numero de tokens de entrenamiento original, la composicion del dataset del modelo base ni si hubo RLHF o DPO.

El proceso de cuantizacion se aplico de forma secuencial capa por capa mediante GPTQ con busqueda de recorte ponderada por la diagonal del Hessiano y damping 1e-5. Los expertos enrutados de las capas 1 a 41 se cuantizaron a uint4 asimetrico con puntos cero enteros y empaquetado AWQ GEMM; las tablas Engram se recodificaron a E4M3 replicando el round trip FP8 de Tencent con un error relativo normado de 6e-15; y el experto compartido se expone como sidecar int8 opcional para los perfiles rapidos del motor V100. El resto de componentes se mantiene en la precision de origen. La calibracion uso 581.183 tokens en ventanas de hasta 2.048 tokens, con un 62% procedente de sesiones privadas de asistente de codificacion (anonimizadas y no publicadas), un 12,4% de Magicoder-OSS-Instruct-75K, un 10,4% del dataset Aya, un 8,3% de Glaive function calling v2, un 5,2% de GSM8K y un 1,8% de OASST2.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas, segun la presencia de GSM8K en el conjunto de calibracion y las capacidades heredadas del modelo base.
- Generacion de codigo, con calibracion especifica sobre Magicoder-OSS-Instruct-75K y sesiones de asistente de codificacion.
- Tool calling y function calling, con calibracion sobre Glaive function calling v2.
- Capacidades multilingues, con calibracion sobre el dataset Aya.
- Decodificacion especulativa integrada mediante el drafter DFly2, con aceptacion medida de 1,7564 tokens aceptados por verificacion en regimen `k=5`.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible, aunque la calibracion incluye sesiones agenticas de codificacion.
- Vision, audio y modo thinking: no disponible.

## Casos de uso

- Asistente de codificacion en produccion: el modelo puede integrarse en pipelines de CI/CD o en editores para autocompletado y generacion de parches, aprovechando la calibracion sobre sesiones reales de asistente de codificacion y sobre Magicoder.
- Atencion al cliente automatizada: adecuado para conversaciones multi-turno con contexto amplio, aunque la longitud exacta de contexto no esta documentada y debe validarse contra el modelo base.
- Despliegue en infraestructura V100 existente: permite reutilizar granjas de Tesla V100 de 32 GB sin migrar a hardware Hopper o Ada, gracias al motor SM70 publicado por el autor.
- Herramientas y agentes con function calling: la calibracion sobre Glaive function calling v2 lo hace apto para orquestacion de herramientas en asistentes internos.
- Procesamiento multilingue: util para tareas de traduccion o resumen en varios idiomas, con la cautela de que la lista de idiomas soportados no esta publicada.
- Razonamiento matematico asistido: puede emplearse en tutoria o resolucion de problemas paso a paso, apoyandose en la calibracion sobre GSM8K.
- Experimentacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion W4A16 en la fidelidad de logits y en la aceptacion de decodificacion especulativa frente al modelo BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card unicamente reporta metricas de fidelidad de cuantizacion frente al modelo base BF16:

| Metrica | Resultado |
|---|---|
| KL media (W4A16 frente a BF16), forward FP32 offline | 0,0409 nats |
| KL p95 (W4A16 frente a BF16) | 0,201 nats |
| Acuerdo top-1 con BF16 (forward FP32 offline) | 95,16% |
| KL media en motor V100 (`fast15`, chunk 4096) | 0,0407 nats |
| Acuerdo top-1 con BF16 en motor V100 | 95,04% |
| Tokens aceptados DFly2 `k=5` (BF16 frente a W4A16) | 1,7975 frente a 1,7564 (retencion 97,71%) |
| Aceptacion DFly2 `fast15` var@0,45 | 1,7186 frente a 1,6852 (retencion 98,05%) |
| Acuerdo top-1 en decodificacion (W4A16 frente a BF16) | 93,09% (2.383 / 2.560) |

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 167,3 GB en disco; el autor lo disena para 4 GPU Tesla V100 de 32 GB (128 GB de VRAM total) con tensor parallelism TP4 y cache KV FP8 (`fp8_ds_mla`).
- GPU recomendadas: 4x Tesla V100-SXM2-32GB con NVLink a 300 W, configuracion validada por el autor. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo individual; requiere al menos 128 GB de VRAM agregada en la configuracion probada.
- Opciones de despliegue: motor propietario del autor (`hy4-flash-v100`, wheel SM70 `hy4-fast15-20261129`) con variable `HY4_W8_SHARED_SIDECAR=1`. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada; el autor indica que cualquier loader que soporte el layout AWQ-g32 de `leoncca/Hy4-flash-AWQ-g32` deberia cargarlo sin cambios.
- Latencia y throughput: la model card incluye una tabla de velocidad (`fast14` frente a `fast15`), pero el contenido proporcionado se corta antes de mostrar las cifras, por lo que no estan disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored (este) | 220,25 B | no disponible | W4A16 AWQ g32 | tencent-hy-license | Hugging Face, 0 descargas |
| tencent/Hy4-flash (base) | 220,25 B | no disponible | BF16 | tencent-hy-license | Hugging Face |
| leoncca/Hy4-flash-AWQ-g32 | 220,25 B | no disponible | AWQ g32 | no disponible | Hugging Face |

Las alternativas de otros fabricantes con tamano o tarea comparable no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- El nombre "Uncensored" no va acompanado de ninguna modificacion documentada del comportamiento; no debe asumirse que el modelo carece de filtros o sesgos respecto al base.
- La licencia `tencent-hy-license` es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegarlo en produccion.
- La cuantizacion introduce una perdida medible de fidelidad: KL media de 0,0409 nats y acuerdo top-1 del 95,16% frente a BF16, con degradacion adicional en decodificacion (93,09%).
- El checkpoint esta disenado y validado unicamente para 4x V100 de 32 GB; no hay evidencia de funcionamiento en otras GPU ni con otros motores de inferencia.
- El sidecar int8 del experto compartido no aparece en el indice del modelo, por lo que algunos loaders lo ignoraran y usaran el experto compartido en BF16.
- La longitud de contexto, los idiomas soportados y los parametros activos no estan publicados; deben consultarse en la model card del modelo base.
- Riesgo de alucinacion: inherente al modelo base, no cuantificado en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad.
- La calibracion incluye un 62% de sesiones privadas no publicadas, lo que limita la reproducibilidad del proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/Hy4-Flash-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Revision del modelo base usada: https://huggingface.co/tencent/Hy4-flash/tree/d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959
- Layout AWQ de referencia: https://huggingface.co/leoncca/Hy4-flash-AWQ-g32
- Repositorio del motor V100: https://github.com/philbert440/hy4-flash-v100
- Release del wheel SM70: https://github.com/philbert440/hy4-flash-v100/releases/tag/hy4-fast15-20261129
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Glaive function calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2

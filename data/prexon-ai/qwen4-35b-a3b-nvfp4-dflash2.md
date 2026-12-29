# prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2

## Resumen

Qwen4-35B-A3B-NVFP4-DFlash2 es una cabeza de borrador (draft head) para decodificacion especulativa del algoritmo DFlash2, disenada para acelerar la inferencia del modelo Qwen4-35B-A3B-NVFP4 en SGLang. Lo publica prexon-ai, el equipo que coordina la subred 137 de Bittensor (Prexon), donde mineros compiten por entrenar la mejor cabeza de borrador para un modelo objetivo publico y cada ganador se libera bajo licencia Apache 2.0.

No es un modelo independiente: es un adapter que debe cargarse junto a RadixArk/Qwen4-35B-A3B-NVFP4. La version v15, ganadora el 27 de diciembre de 2026 (UID 116), alcanza una puntuacion de aceptacion de 4,202 frente a 3,208 de la cabeza base v0 en el benchmark propio de Prexon (2.000 prompts), lo que supone una mejora del +31,0%. En tareas concretas como ToolMind (conversaciones con llamada a herramientas) la ganancia llega al +76,1%.

Su relevancia ahora es doble: por un lado, reduce el coste por token de un modelo MoE de 35B con 3B activos en produccion; por otro, demuestra un mecanismo de entrenamiento competitivo continuo sobre pesos publicos donde cada mejora es verificable y reutilizable por el siguiente participante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de borrador (draft head) DFlash2 para decodificacion especulativa; se acopla a un transformer MoE base |
| Parametros totales | No disponible (el recuento de parametros del modelo base es 35B, pero el repo de la cabeza ocupa 12,1 GB) |
| Parametros activos | No disponible (el modelo base es 35B-A3B, es decir, 3B activos) |
| Longitud de contexto | No especificada para la cabeza; el ejemplo de despliegue usa --context-length 8192 |
| Tipos de cuantizacion | NVFP4 en el modelo base; la cabeza se ejecuta con KV cache en bf16 |
| Idiomas soportados | No disponible (el benchmark incluye prompts en varios idiomas, incluido FineWeb-2 no ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La cabeza DFlash2 es un modulo auxiliar que predice varios tokens futuros por cada paso del modelo objetivo, de modo que SGLang puede verificar en bloque las propuestas generadas y aceptar las correctas. La arquitectura exacta de la cabeza (numero de capas, dimension, atencion) no se detalla en la informacion disponible; si se indica que su forma afecta al coste por paso, que se penaliza en la competicion con un factor de step cost (0,808 en v14 y v15 frente a 1,000 en v0).

El entrenamiento es competitivo y continuo sobre la subred 137 de Bittensor: los mineros entrenan nuevas cabezas, cada una se evalua contra la vigente con 2.000 prompts extraidos frescos en cada sesion (chats reales, documentos, codigo, matematicas y tareas de agente), y solo gana si supera al ganador actual por mas del 1% con un 95% de confianza y no es mas de un 2% mas lenta en ningun tipo de prompt. Los tres ultimos ganadores se reparten las recompensas. La composicion del dataset de entrenamiento de la cabeza no se publica; si se detalla la del benchmark de evaluacion (30% chat, 25% documentos y codigo, 25% instrucciones, 10% matematicas, 10% agentes) y que los mineros entrenan sobre los mismos datasets publicos.

## Capacidades

- Aceleracion de decodificacion especulativa del modelo base Qwen4-35B-A3B-NVFP4 en SGLang mediante el algoritmo DFLASH y verificacion por bloques.
- Generacion de texto multilingue heredada del modelo base (el benchmark propio incluye prompts no ingleses).
- Soporte de razonamiento con parser qwen4 y de tool calling con parser qwen4 (segun el comando de despliegue del autor).
- Compatibilidad con prompts de chat multi-turno, documentos, codigo, matematicas y sesiones de agente de terminal.
- Mejora especialmente marcada en conversaciones con llamada a herramientas (ToolMind, +76,1% en aceptacion).
- No es un modelo autonomo: no genera por si solo, solo propone tokens que el modelo objetivo verifica.

## Casos de uso

- Servicio de chat en produccion sobre Qwen4-35B-A3B-NVFP4: desplegar la cabeza con SGLang y --speculative-algorithm DFLASH reduce el coste por token generado gracias a un mayor numero de tokens aceptados por paso (4,020 en WildChat-4.8M frente a 2,858 de v0, +40,7%).
- Agentes de terminal y automatizacion de operaciones: en AgentTrove la aceptacion sube a 4,713 (+37,3%), lo que abarata sesiones de agente largas con muchas llamadas a herramientas.
- Asistentes con tool calling: en ToolMind la aceptacion alcanza 5,570 (+76,1%), ideal para pipelines que encadenan peticiones a APIs.
- Generacion de codigo asistida: en The Stack la aceptacion pasa de 3,500 a 4,406 (+25,9%), util en editores con autocompletado de multiples lineas.
- Analisis de documentos web: en FineWeb y FineWeb-2 se mejora +30,4% y +39,8%, adecuado para RAG sobre paginas y documentos.
- Servicios de matematica ligera: en WebInstructSub y FineMath se mejora +15,2% y +22,6%, para tutores o validadores de problemas.
- Despliegue sobre una sola GPU de centro de datos: el autor valida la configuracion con 24 peticiones concurrentes y mem-fraction-static 0,85 en una RTX PRO 6000 Blackwell, escenario tipico de servidores de inferencia moderados.
- Experimentacion en la subred 137 de Bittensor: usar v15 como referencia base para entrenar una cabeza mejor y optar a recompensas.

## Benchmarks y rendimiento

Resultados de la decodificacion especulativa (aceptacion media con greedy decoding, 1.024 tokens de salida, 24 peticiones concurrentes):

| Dataset | Prompts | v0 | v15 | Ganancia |
|---|---:|---:|---:|---:|
| WildChat-4.8M | 540 | 2,858 | 4,020 | +40,7% |
| Arena human preference | 60 | 2,781 | 3,690 | +32,7% |
| FineWeb | 160 | 3,202 | 4,175 | +30,4% |
| FineWeb-2 | 100 | 2,838 | 3,966 | +39,8% |
| The Stack | 160 | 3,500 | 4,406 | +25,9% |
| FineMath | 80 | 3,436 | 4,213 | +22,6% |
| WebInstructSub | 200 | 3,859 | 4,443 | +15,2% |
| Infinity-Instruct 7M | 300 | 3,645 | 4,367 | +19,8% |
| Infinity-Instruct Gen | 100 | 2,813 | 3,663 | +30,2% |
| Orca AgentInstruct | 100 | 3,358 | 4,102 | +22,1% |
| AgentTrove | 160 | 3,433 | 4,713 | +37,3% |
| ToolMind | 40 | 3,163 | 5,570 | +76,1% |
| Total | 2.000 | 3,208 | 4,202 | +31,0% |

Step cost: 1,000 en v0 y 0,808 en v14 y v15. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) del modelo base en la informacion disponible.

## Requisitos de hardware

- El autor valida el despliegue en una RTX PRO 6000 Blackwell (VRAM total no indicada en la ficha; el paquete base NVFP4 mas la cabeza ocupa 12,1 GB en disco, y la memoria efectiva depende del modelo base y del contexto).
- Configuracion de referencia: --context-length 8192, --max-running-requests 24, --mem-fraction-static 0,85, KV cache de la cabeza en bf16.
- Requiere GPU con soporte de NVFP4 en el modelo base; no se confirma compatibilidad con GPUs de consumo en la informacion disponible.
- Motor de inferencia: SGLang, version probada lmsysorg/sglang:v1.0.1.
- Latencia y throughput absolutos no disponibles; la metrica publicada es la aceptacion relativa por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2 (v15) | Cabeza de borrador DFlash2 | No disponible (base 35B-A3B) | No disponible (ejemplo 8.192) | Aceptacion 4,202 (+31,0% vs v0) | Apache-2.0 |
| RadixArk/Qwen4-35B-A3B-Dflash2 (v0) | Cabeza de borrador DFlash2 | No disponible | No disponible | Aceptacion 3,208 (baseline) | No disponible |
| RadixArk/Qwen4-35B-A3B-NVFP4 | Modelo base MoE cuantizado | 35B totales / 3B activos | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otras cabezas de borrador comparables en la documentacion facilitada.

## Limitaciones y advertencias

- Es un adapter, no un modelo autonomo: hay que cargarlo junto a RadixArk/Qwen4-35B-A3B-NVFP4.
- Las mejoras del benchmark se miden sobre los mismos datasets publicos usados en entrenamiento; en tareas distintas (como test estandar de matematicas y codigo) las ganancias pueden ser menores, segun el propio autor.
- La aceptacion media no garantiza mejora en todos los casos extremos; el fallo de aceptacion introduce latencia adicional de verificacion.
- Dependencia estricta de SGLang y del algoritmo DFLASH; no hay soporte documentado para llama.cpp, Ollama, vLLM o TGI.
- No hay datos sobre sesgos, idiomas exactos soportados ni evaluacion de alucinacion en la informacion disponible.
- La licencia Apache 2.0 del adapter no exime de verificar la licencia del modelo base RadixArk.
- El recuento de parametros del modelo no aparece verificado en la ficha y no debe inferirse el tamano de pesos del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Cabeza de borrador v0 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Dashboard de Prexon: https://dashboard.prexonai.com
- Repositorio Prexon en GitHub: https://github.com/prexon-ai/prexon-subnet
- Web de Prexon: https://prexonai.com
- SGLang: https://github.com/sgl-project/sglang
- Datasets citados: WildChat-4.8M (https://huggingface.co/datasets/allenai/WildChat-4.8M), Arena human preference (https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k), FineWeb (https://huggingface.co/datasets/HuggingFaceFW/fineweb), FineWeb-2 (https://huggingface.co/datasets/HuggingFaceFW/fineweb-2), The Stack (https://huggingface.co/datasets/bigcode/the-stack-dedup), FineMath (https://huggingface.co/datasets/HuggingFaceTB/finemath), WebInstructSub (https://huggingface.co/datasets/TIGER-Lab/WebInstructSub), Infinity-Instruct (https://huggingface.co/datasets/BAAI/Infinity-Instruct), Orca AgentInstruct (https://huggingface.co/datasets/mlabonne/orca-agentinstruct-1M-v1-cleaned), AgentTrove (https://huggingface.co/datasets/open-thoughts/AgentTrove), ToolMind (https://huggingface.co/datasets/Nanbeige/ToolMind)

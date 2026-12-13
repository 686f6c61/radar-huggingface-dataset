# zyMaViewer/Llama-2-7b-chat-OPQSpec-PQD-3bpw

## Resumen
Llama-2-7b-chat-OPQSpec-PQD-3bpw es un checkpoint cuantizado en formato EXL2 del modelo meta-llama/Llama-2-7b-chat-hf, publicado por el usuario zyMaViewer. No se trata de un modelo nuevo entrenado desde cero, sino de un draft (modelo borrador) de 7B destinado a decodificacion especulativa junto a un target mayor, en este caso Llama-2-70B-chat en FP16. La innovacion principal es el esquema OPQSpec (Outlier-Preserved Quantization for Speculative Decoding) combinado con PQD (post-quantization scale calibration), descrito en el paper arXiv:2612.16478, asociado a AAAI 2027.

El checkpoint almacena el cuerpo del draft a 3.000 bits por peso (3.066 bpw incluyendo cabeza de salida empaquetada), con un peso total de safetensors de 2.603 GiB. La cuantizacion preserva valores atipicos y calibra las escalas contra el draft original en FP16, de modo que las propuestas del draft se acepten con mas frecuencia durante la verificacion por el target.

Su relevancia es practica: en decodificacion especulativa, la calidad del draft determina directamente la tasa de aceptacion y, por tanto, el throughput del sistema. Los autores reportan una mejora del 6,7 % en MAT (media de tokens aceptados) frente a un control EXL2 de 3 bpw bajo el mismo esquema PEARL, con un throughput de 1,033x respecto a EXL2+PEARL. Es, por tanto, una pieza de infraestructura de inferencia mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), cuantizado en EXL2 |
| Parametros totales | 7B (heredados de Llama-2-7b-chat-hf) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 2: 4.096 tokens) |
| Tipos de cuantizacion | EXL2 mixed-precision; cuerpo a 3.000 bpw, cabeza de salida con opcion de 6 bits; 3.066 bpw empaquetado total |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 2 Community License (con Acceptable Use Policy) |
| Formato de pesos | EXL2 (output.safetensors, cargable con el loader nativo de ExLlamaV2) |

## Arquitectura y entrenamiento
El modelo base es Llama-2-7b-chat-hf, un transformer decoder-only denso de 7B parametros afinado con RLHF para conversacion por Meta. Sobre el se aplica una cuantizacion post-entrenamiento en formato EXL2, que permite precision mixta por capa. El esquema OPQSpec introduce preservacion de valores atipicos (outliers) durante la cuantizacion y una calibracion de escalas post-cuantizacion (PQD) contra el draft original en FP16, con el objetivo de minimizar la divergencia entre las distribuciones del draft cuantizado y el draft de referencia.

El conjunto de calibracion declarado es Salesforce/wikitext. No se especifica el numero de tokens de calibracion ni detalles del dataset de entrenamiento original de Llama 2 mas alla de lo publicado por Meta. La innovacion tecnica destacable es el uso del draft cuantizado dentro de un pipeline de decodificacion especulativa con ventana de propuesta de 19 tokens y verificacion por un target de 70B; el paper describe tambien un modo de pre-verificacion con M=4 que alcanza 1,219x de throughput.

## Capacidades
- Generacion de texto conversacional en ingles, heredada de Llama-2-7b-chat.
- Razonamiento basico y respuesta a instrucciones en formato chat.
- Funcion como draft en decodificacion especulativa: propone tokens que un target mayor verifica.
- Compatibilidad con el runtime ExLlamaV2 y con el repositorio OPQSpec para reproduccion de experimentos.
- Soporte de configuraciones con target Llama-2-13B y Llama-2-70B (el repositorio incluye configuraciones para 13B).
- No incluye vision, audio, tool calling nativo ni modo de razonamiento extendido (etiquetas think) mas alla de lo que ofrece el modelo base.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso
- Aceleracion de inferencia en produccion con Llama-2-70B: usar este checkpoint como draft en un sistema de decodificacion especulativa permite aumentar el throughput del target sin cambiar el modelo servido, gracias a la mayor tasa de aceptacion reportada.
- Servicio de chat a gran escala sobre Llama 2: desplegar el 70B como target y este 7B como draft reduce el coste por token generado en comparacion con decodificacion autoregresiva pura.
- Investigacion en cuantizacion para decodificacion especulativa: el checkpoint sirve como referencia reproducible para comparar OPQSpec+PQD frente a EXL2 estandar bajo el mismo esquema PEARL.
- Despliegue en entornos con VRAM limitada para el draft: con 2,8 GB de repositorio, el draft cabe comodamente en GPUs de consumo mientras el target reside en hardware de datacenter.
- Evaluacion de pipelines de verificacion: util para medir MAT, tasas de aceptacion y latencia con ventanas de propuesta configurables (por ejemplo, ventana 19 o pre-verificacion M=4).
- Prototipado de asistentes conversacionales en ingles: el modelo base chat puede usarse directamente para dialogos de baja latencia cuando no se requiere la calidad del 70B.
- Benchmarking de infraestructura multi-GPU: el protocolo del autor emplea nueve RTX 3090 (un draft y ocho target), replicable para validar configuraciones propias.

## Benchmarks y rendimiento

| Draft | Esquema | MAT | Throughput relativo a EXL2+PEARL |
|---|---|---:|---:|
| EXL2 3bpw | PEARL | 4,784 | 1,000x |
| OPQSpec+PQD 3bpw | PEARL | 5,105 | 1,033x |
| OPQSpec+PQD 3bpw | Pre-verificacion, M=4 | 5,154 | 1,219x |

Protocolo declarado: 80 primeros turnos de MT-Bench, batch size 1, decodificacion greedy, ventana de propuesta 19, 1.024 tokens de salida por pregunta y una pasada de timing en nueve RTX 3090. MAT cuenta propuestas aceptadas del draft y excluye tokens correctivos o bonus del target. No se han publicado en la informacion disponible resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) especificos de este checkpoint.

## Requisitos de hardware
- VRAM para el draft: aproximadamente 2,8 GB para los pesos empaquetados; reservar margen adicional para cache KV y overhead del runtime.
- El draft cabe en GPUs de consumo como RTX 3090, RTX 4090 o incluso modelos con 8-12 GB de VRAM.
- El target (Llama-2-70B en FP16) requiere hardware de datacenter: A100 80GB, H100 o multiples GPUs; el protocolo del autor usa ocho RTX 3090 para el target.
- Despliegue mediante ExLlamaV2 con el backend fijado por el repositorio OPQSpec; el loader nativo es obligatorio para output.safetensors.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato EXL2 es especifico de ExLlamaV2.
- Latencia y throughput: 1,033x sobre EXL2+PEARL con el esquema PEARL y 1,219x con pre-verificacion M=4, medidos en el protocolo descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | bpw | Contexto | Licencia | Uso |
|---|---|---|---|---|---|---|
| Llama-2-7b-chat-OPQSpec-PQD-3bpw | 7B | EXL2 | 3,066 | No disponible | Llama 2 | Draft para decodificacion especulativa |
| Llama-2-7b-chat-EXL2-3bpw (control del autor) | 7B | EXL2 | 3,0 | No disponible | Llama 2 | Draft para decodificacion especulativa |
| meta-llama/Llama-2-7b-chat-hf | 7B | safetensors FP16 | 16,0 | 4.096 | Llama 2 | Modelo chat de proposito general |

La comparativa se limita a los modelos referenciados en la informacion disponible; no se dispone de datos de otros drafts cuantizados comparables.

## Limitaciones y advertencias
- El checkpoint es un draft para decodificacion especulativa; no esta pensado para usarse como modelo autonomo de proposito general.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion a 3 bpw introduce perdida de calidad respecto al draft FP16; el esquema OPQSpec+PQD la mitiga, pero no la elimina.
- Riesgo de alucinacion inherente al modelo base Llama-2-7b-chat, especialmente en tareas factuales y de razonamiento complejo.
- Sesgos heredados de los datos de entrenamiento de Llama 2, no evaluados especificamente en este checkpoint.
- La licencia Llama 2 Community License impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy; es necesario revisar los terminos antes de un despliegue en produccion.
- Dependencia estricta del runtime ExLlamaV2 y del repositorio OPQSpec; no es portable a otros motores de inferencia sin conversion.
- Los resultados de MAT y throughput provienen de un unico protocolo (MT-Bench, batch 1, greedy); el rendimiento puede variar con otras cargas, temperaturas o ventanas de propuesta.
- El contexto maximo no se documenta en la model card; se asume el del modelo base, pero no esta confirmado para este checkpoint.

## Enlaces
- Hugging Face: https://huggingface.co/zyMaViewer/Llama-2-7b-chat-OPQSpec-PQD-3bpw
- Codigo y guia de reproduccion: https://github.com/whucs21Mzy/OPQSpec
- Paper en arXiv: https://arxiv.org/abs/2612.16478
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Checkpoint de control EXL2 3bpw: https://huggingface.co/zyMaViewer/Llama-2-7b-chat-EXL2-3bpw
- Guia de inicio rapido de OPQSpec: https://github.com/whucs21Mzy/OPQSpec#quick-start
- Dataset de calibracion: https://huggingface.co/datasets/Salesforce/wikitext

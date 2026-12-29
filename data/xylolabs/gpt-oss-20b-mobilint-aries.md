# Xylolabs/gpt-oss-20b-Mobilint-ARIES

## Resumen

Xylolabs/gpt-oss-20b-Mobilint-ARIES es una cuantizacion empaquetada en formato `.mxqpack` del modelo `openai/gpt-oss-20b`, preparada por Xylolabs para ejecutarse sobre aceleradores NPU Mobilint ARIES (MLA100). El paquete usa precisiones mixtas: expertos en 6 bits, el resto de pesos en 8 bits y activaciones en 16 bits, con un tamano de repositorio de 17,7 GB.

El problema que resuelve es la ejecucion local de un modelo MoE de 20b parametros totales sobre hardware NPU con memoria limitada (14,85 GiB de DRAM reportados en la NPU), manteniendo una fidelidad alta frente al original FP32 (KL de 0,0159 en WikiText-2 y 0,0072 en chat). Al estar construido sobre `openai/gpt-oss-20b`, hereda la licencia Apache 2.0 y la politica de uso de OpenAI, lo que facilita su adopcion en entornos de desarrollo e investigacion.

Es relevante ahora porque ilustra el ecosistema emergente de packs cuantizados especificos para NPU (formato `.mxqpack` + runtime `aries-rt`), una alternativa a GGUF/vLLM orientada a eficiencia energetica (23,7 W en decodificacion) en lugar de a GPUs de datacenter. La model card no detalla la arquitectura subyacente ni los idiomas soportados, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (heredada de openai/gpt-oss-20b); detalles internos no disponibles |
| Parametros totales | 20b (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en 6 bits, resto de pesos en 8 bits, activaciones en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con la politica de uso de OpenAI |
| Formato de pesos | `.mxqpack` (formato propietario para NPU Mobilint ARIES MLA100) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `openai/gpt-oss-20b` (revision `6cee5e81ee83917806bbde320786a8fb61efebee`) con arquitectura Mixture-of-Experts segun la etiqueta `moe` de la model card. Xylolabs empaqueta los pesos en `.mxqpack` con expertos a 6 bits, el resto a 8 bits y activaciones a 16 bits, un esquema de precision mixta pensado para encajar en la DRAM de 14,85 GiB de la NPU MLA100 mientras se mantiene la fidelidad al modelo original en FP32.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales del empaquetado mas alla de la cuantizacion por capas y el runtime `aries-rt` v0.7.0+ que ejecuta el pack. La model card menciona el modo de razonamiento interno del modelo base ("piensa antes de responder"), sin detallar su implementacion.

## Capacidades

- Generacion de texto en un pipeline `text-generation`, segun los metadatos del repositorio.
- Razonamiento previo a la respuesta, segun la model card ("The model thinks before it answers"), aunque no se especifica el modo ni el formato de razonamiento.
- Capacidades de codigo y agentes: no disponibles de forma explicita en la model card.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado).
- Capacidades especiales (vision, audio, thinking mode detallado): no disponible.
- Inferencia exclusivamente sobre NPU Mobilint ARIES MLA100 mediante `aries-rt`; no se documenta soporte en GPU o CPU.

## Casos de uso

- Inferencia local en borde con NPU: ejecutar un MoE de 20b parametros en un sistema con acelerador ARIES MLA100 y 14,85 GiB de DRAM, aprovechando el consumo de 23,7 W en decodificacion para despliegues con restricciones energeticas.
- Prototipado de asistentes conversacionales: el pack expone un modo `--chat` en `aries-rt`, adecuado para pruebas de dialogos multi-turno en entornos de desarrollo con presupuesto de memoria limitado.
- Investigacion sobre cuantizacion de MoE: el empaquetado (6 bits en expertos, 8 bits en resto, 16 bits en activaciones) sirve como referencia reproducible con metricas de KL frente al FP32 original (0,0159 en WikiText-2, 0,0072 en chat).
- Evaluacion de fidelidad de cuantizacion: los datos de KL y top-1 (89,1% WikiText-2 / 96,9% chat) permiten comparar esquemas de cuantizacion para el mismo modelo base antes de optar por GPUs o NPU.
- Despliegue de text-generation sin GPU: para equipos o laboratorios que tienen hardware Mobilint ARIES en lugar de GPUs NVIDIA, este pack es una via directa para ejecutar el modelo base con un comando (`aries-rt pack-llm`).
- Integracion en pipelines de generacion en lote: el script de instalacion y el comando `pack-llm` permiten automatizar la descarga (`hf download`) y ejecucion del pack en maquinas Linux x86-64 sin pasos manuales complejos.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad y velocidad del pack, no benchmarks estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible. Los datos propios del pack son:

| Metrica | Valor |
|---|---|
| Tamano del fichero | 17,65 GB |
| NPU DRAM | 14,85 GiB |
| KL WikiText-2 / chat (256 tokens vs FP32) | 0,0159 / 0,0072 |
| Top-1 WikiText-2 / chat | 89,1% / 96,9% |
| Velocidad de decodificacion | 15,51 tok/s |
| Tiempo hasta el primer token | 6.984 ms |
| Potencia en decodificacion | 23,7 W |

La velocidad se mide para 512 tokens generados tras un prompt de 128 tokens; la potencia cubre solo la decodificacion. No se han publicado comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- Acelerador NPU Mobilint ARIES (MLA100), con 14,85 GiB de DRAM ocupados por el pack.
- Software: driver `aries-open-driver` y runtime `aries-rt` v0.7.0 o superior (`mblt-open-runtime`), instalado en Linux x86-64.
- Espacio en disco: 17,65 GB para el fichero `.mxqpack` (repositorio de 17,7 GB).
- No se documenta ejecucion en GPU consumer (RTX 4090), datacenter (A100, H100) ni despliegue via vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput reportados: 6.984 ms hasta el primer token y 15,51 tok/s en decodificacion, con 23,7 W de consumo.
- Proceso de instalacion del runtime mediante script `install.sh --prebuilt --version v0.7.0` en Linux x86-64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-Mobilint-ARIES | 20b (MoE) | no disponible | 15,51 tok/s, top-1 89,1%/96,9%, KL 0,0159/0,0072 | Apache 2.0 + politica de uso OpenAI | Hugging Face (NPU ARIES) |
| openai/gpt-oss-20b | 20b (MoE) | no disponible | no disponible | Apache 2.0 + politica de uso OpenAI | Hugging Face |
| Quantizaciones GGUF de gpt-oss-20b | 20b (MoE) | no disponible | no disponible | Apache 2.0 + politica de uso OpenAI | disponibles en la comunidad |

No se dispone de datos de benchmarks comparativos entre el pack y estas variantes en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y plataforma objetivo.

## Limitaciones y advertencias

- El pack solo funciona en aceleradores Mobilint ARIES MLA100 con `aries-rt` v0.7.0+; no es portable a GPU ni a formatos como GGUF.
- La cuantizacion (6/8 bits en pesos) introduce desviacion frente al original FP32, reflejada en KL de 0,0159 en WikiText-2.
- La model card no documenta sesgos conocidos, idiomas soportados ni contexto maximo; no hay informacion suficiente para evaluarlos.
- Riesgo de alucinacion: no evaluado en la model card; se desconoce su comportamiento en tareas abiertas.
- Restricciones de licencia: Apache 2.0 con la politica de uso de OpenAI heredada del modelo base; es necesario revisarla antes de un uso comercial en produccion.
- La model card indica que es un proyecto comunitario independiente, no afiliado ni patrocinado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint, Inc.
- El repo tiene 0 descargas y 0 likes, sin senales de adopcion publica ni validacion independiente.

## Enlaces

- Hugging Face del pack: https://huggingface.co/Xylolabs/gpt-oss-20b-Mobilint-ARIES
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mobilint-aries/
- Repositorio mblt-open-suite: https://github.com/XylolabsInc/mblt-open-suite
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Runtime mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix

## Resumen

Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix es una version cuantizada en block-floating-point del modelo instructivo `microsoft/Aion-1.0-Instruct-2.3B` (revision `28902cbf`), publicada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (arquitecturas Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn`. Resuelve un problema muy concreto: permitir que un modelo de 2.3B de parametros se ejecute de forma nativa en hardware Tenstorrent, cuyas unidades Tensix consumen matrices lineales pre-cuantizadas en rejillas BFP4/BFP8 en lugar de los formatos habituales de GPU.

El repositorio no contiene pesos nuevos en BF16 puro, sino dos carpetas (`bfp4/` y `bfp8/`) con safetensors en BF16 cuyas matrices lineales cuantizadas caen de forma bit-exacta en la rejilla `ttnn.bfloat4_b` o `ttnn.bfloat8_b`. La variante BFP4 ocupa 2.111 GB empaquetados con una KL media frente a BF16 de 0.037496 (top-1 del 90.37%); la BFP8 ocupa 2.816 GB con KL media de 0.000716 (top-1 del 98.69%). El repo completo pesa 9.2 GB.

La relevancia ahora es doble: por un lado demuestra un flujo de cuantizacion especifico para Tensix (tensix-bfp-gptq + tensix-runner), y por otro da una via de despliegue reproducible con `tt-model` sobre Linux x86-64 con Blackhole P150 y TT-KMD 2.11 o superior. El proyecto es independiente y no esta afiliado ni patrocinado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `microsoft/Aion-1.0-Instruct-2.3B`); detalle de capas y atencion no disponible en la informacion proporcionada |
| Parametros totales | 2.3B (segun nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block-floating-point: `ttnn.bfloat4_b` (BFP4) y `ttnn.bfloat8_b` (BFP8) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors en BF16 con matrices lineales cuantizadas en rejilla BFP4/BFP8 |
| Pipeline | text-generation |
| Modelo base | `microsoft/Aion-1.0-Instruct-2.3B` (relacion: quantized, revision `28902cbf`) |
| Tamano del repositorio | 9.2 GB |
| Hardware objetivo | Tenstorrent Tensix (Blackhole P150; se menciona Wormhole como marca asociada) |
| Stack de ejecucion | tt-metal, ttnn, tt-model, tensix-bfp-gptq, tensix-runner |

## Arquitectura y entrenamiento

Este repositorio es una redistribucion cuantizada, no un modelo entrenado desde cero. La arquitectura subyacente es la del modelo base `microsoft/Aion-1.0-Instruct-2.3B`, sobre el que no se detallan en la informacion proporcionada el numero de capas, el tipo de atencion, la ventana de contexto ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: las matrices lineales del decoder se re-expresan en las rejillas block-floating-point nativas de Tensix, `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, de modo que la carga en TT-NN sea bit-exacta sin conversion en tiempo de inferencia.

La estrategia de cuantizacion es mixta y depende de la carpeta. En `bfp4/` se cuantizan MLP y expertos a `bfloat4_b`, la atencion a `bfloat8_b`, y se mantienen normas y embeddings en `bf16`; el resultado empaquetado es de 2.111 GB con una divergencia KL media de 0.037496 y un top-1 del 90.37% respecto al BF16. En `bfp8/` todas las capas lineales del decoder pasan a `bfloat8_b` con normas y embeddings en `bf16`, ocupando 2.816 GB con KL media de 0.000716 y top-1 del 98.69%. Las herramientas asociadas son `tensix-bfp-gptq` (cuantizacion) y `tensix-runner` (ejecucion directa).

## Capacidades

- Generacion de texto en modo instructivo, heredada del modelo base `microsoft/Aion-1.0-Instruct-2.3B`.
- Soporte de tool calling: la guia de inicio rapido incluye el comando `tt-model check --tools`, lo que indica que el despliegue expone y verifica capacidades de llamada a herramientas.
- Servido mediante API local: `tt-model serve` levanta un endpoint en el puerto indicado (por ejemplo, 20000).
- Ejecucion nativa en Tenstorrent Tensix con carga directa de pesos BFP4/BFP8 en TT-NN.
- Dos perfiles de precision/rendimiento intercambiables (BFP4 y BFP8) para ajustar huella de memoria frente a fidelidad respecto a BF16.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio, modo de razonamiento extendido y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un LLM de 2.3B en hardware Tenstorrent: el modelo esta pre-cuantizado en rejillas `bfloat4_b`/`bfloat8_b`, de forma que TT-NN lo carga sin conversion, lo que reduce el trabajo de integracion en placas Blackhole P150 en entornos Linux x86-64 con TT-KMD 2.11 o superior.
- Servicio local de asistente conversacional: `tt-model serve` expone un endpoint compatible con el pipeline text-generation, adecuado para prototipos de chat y tareas instructivas en una estacion de trabajo con acelerador Tensix.
- Integracion con agentes de codigo: la model card propone explicitamente pasar una instruccion a un agente de programacion para ejecutar el modelo en `tt-model`, un flujo util para automatizar pruebas de despliegue de extremo a extremo.
- Validacion de tool calling en pipelines propios: el comando `tt-model check --tools` permite comprobar de forma reproducible que el modelo emite llamadas a funciones correctamente antes de conectarlo a herramientas internas.
- Comparacion de precisiones en produccion: disponer de BFP4 (2.111 GB, top-1 90.37%) y BFP8 (2.816 GB, top-1 98.69%) permite elegir el punto de equilibrio segun el presupuesto de memoria y la tolerancia a perdida de calidad.
- Investigacion en cuantizacion block-floating-point: el repositorio sirve como referencia reproducible para estudiar el impacto de BFP4/BFP8 en modelos instructivos pequenos, con metricas KL y top-1 ya publicadas frente al BF16.
- Evaluacion de portabilidad Tenstorrent frente a GPU: util para equipos que quieran medir el coste real de migrar un modelo de 2.3B desde CUDA a TT-NN manteniendo el mismo checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son de fidelidad de la cuantizacion frente al modelo en BF16:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 | Top-1 |
|---|---|---:|---:|---:|
| `bfp4/` | MLP/expertos `bfloat4_b`, atencion `bfloat8_b`, normas/embeddings `bf16` | 2.111 | 0.037496 | 90.37% |
| `bfp8/` | Lineales del decoder `bfloat8_b`, normas/embeddings `bf16` | 2.816 | 0.000716 | 98.69% |

## Requisitos de hardware

- Acelerador: Tenstorrent Tensix, con Blackhole P150 como objetivo documentado en la guia de inicio rapido; Wormhole aparece mencionado como marca del ecosistema Tenstorrent, sin confirmacion de soporte en la informacion disponible.
- Sistema anfitrion: Linux x86-64 con el driver TT-KMD 2.11 o superior.
- VRAM/huella de pesos: 2.111 GB empaquetados en la variante BFP4 y 2.816 GB en la BFP8; el repositorio completo ocupa 9.2 GB, por lo que conviene descargar solo la carpeta necesaria.
- GPU convencionales (A100, H100, RTX 4090): no disponible; el repositorio esta orientado a Tensix y no se documenta ejecucion en GPU. No se confirma que quepa en GPU de consumo.
- Opciones de despliegue: `tt-model` (pull, serve, check, stop) sobre el paquete `Xylolabs/Aion-1.0-Instruct-2.3B-tt-model`; carga directa con `tensix-runner` y `tensix-bfp-gptq` para Transformers o TT-NN BFP4/BFP8.
- vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix | 2.3B | No disponible | Safetensors BFP4/BFP8 | MIT | Tenstorrent Tensix |
| microsoft/Aion-1.0-Instruct-2.3B | 2.3B | No disponible | BF16 (modelo base) | No disponible en esta ficha | Uso general |
| Otras alternativas de 2-3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de terceros del mismo rango de parametros no esta disponible en la informacion proporcionada; la unica referencia directa es el modelo base de Microsoft, del que este repositorio es una cuantizacion orientada a Tensix.

## Limitaciones y advertencias

- La variante BFP4 sacrifica calidad de forma apreciable: top-1 del 90.37% y KL media de 0.037496 frente a BF16, muy por encima del 0.000716 de BFP8. Para tareas sensibles conviene usar `bfp8/`.
- El modelo esta atado al ecosistema Tenstorrent (tt-metal, ttnn, TT-KMD 2.11+, Blackhole P150); no se documenta portabilidad a GPU ni a otros aceleradores.
- El nombre del paquete de despliegue (`Xylolabs/Aion-1.0-Instruct-2.3B-tt-model`) difiere del nombre del repositorio de pesos; hay que respetar la nomenclatura exacta de los comandos de `tt-model`.
- La longitud de contexto, los idiomas soportados y las capacidades de vision o audio no estan documentados en la informacion disponible.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; conviene evaluarlos sobre el modelo base de Microsoft.
- Licencia MIT en este repositorio, pero las condiciones del modelo base `microsoft/Aion-1.0-Instruct-2.3B` no se detallan aqui y deben verificarse antes de un uso comercial.
- El proyecto es comunitario e independiente, sin afiliacion ni patrocinio de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model (Tenstorrent): https://github.com/tenstorrent/tt-model-manager

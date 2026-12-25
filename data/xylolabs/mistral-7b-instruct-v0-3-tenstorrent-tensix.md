# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix es un empaquetado de pesos cuantizados del modelo mistralai/Mistral-7B-Instruct-v0.3, preparado por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent (familias Wormhole y Blackhole). El modelo base es un transformer denso de 7.240 millones de parametros con 32.768 tokens de contexto, y esta version conserva la funcionalidad de generacion de texto y chat del original.

El paquete no es un modelo nuevo: es una cuantizacion en block floating point (BFP) con dos variantes, BFP4 (atencion y MLP en `bfloat4_b`, resto en `bf16`) y BFP8 (`bfloat8_b` en atencion y MLP, resto en `bf16`), disenadas para el stack software de Tenstorrent (tt-metal, TT-NN y tt-forge). Su relevancia radica en que permite desplegar un modelo de 7B en hardware NPU alternativo a las GPU, con metricas publicadas de latencia, consumo y fidelidad (KL) frente al modelo en BF16.

El tamano del repositorio es de 11,9 GB e incluye las carpetas `bfp4-packed/` (4,466 GB) y `bfp8-packed/` (7,956 GB), ademas de instrucciones de ejecucion mediante `tensix-runner` y herramientas de desempaquetado a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-7B-Instruct-v0.3) con pesos cuantizados en block floating point para NPU Tensix |
| Parametros totales | 7.240 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (modelo base Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atencion y MLP, resto `bf16`) y BFP8 (`bfloat8_b` en atencion y MLP, resto `bf16`) |
| Idiomas soportados | No disponible en la informacion proporcionada (la evaluacion KL incluye texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`); posibilidad de desempaquetar a BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.3: un transformer denso de 7.240 millones de parametros con atencion por ventanas deslizantes y RoPE, entrenado originalmente por Mistral AI y ajustado para instrucciones. Esta version no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento basada en GPTQ adaptada a block floating point para el formato de datos nativo de los nucleos Tensix (`bfloat4_b` y `bfloat8_b`).

Segun la model card, la fidelidad de la cuantizacion se mide con KL sobre 16.288 posiciones en texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat): KL media de 0,03221 para BFP4 y 0,00070 para BFP8. Este dato indica que BFP8 preserva practicamente la distribucion del modelo en BF16, mientras que BFP4 introduce una desviacion mayor pero acotada, a cambio de reducir el peso empaquetado de 7,956 GB a 4,466 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat de Mistral Instruct.
- Razonamiento y generacion de codigo, heredados del modelo base Mistral-7B-Instruct-v0.3.
- Capacidad multilingue del modelo base (la evaluacion de cuantizacion cubre ingles y coreano); el listado oficial de idiomas no esta disponible en la informacion proporcionada.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner` con kernels `tensix-kernels` sobre TT-NN 0.83.0.
- Desempaquetado a BF16 mediante `tensix-bfp-gptq` para inspeccion o reutilizacion fuera del empaquetado Tensix.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible para esta version empaquetada.

## Casos de uso

- Despliegue de chat sobre hardware Tenstorrent: usar `tensix-runner` con la carpeta `bfp4-packed/` o `bfp8-packed/` para servir un asistente conversacional en Wormhole o Blackhole sin depender de GPU NVIDIA o AMD.
- Inferencia de bajo consumo en Blackhole p300c: con el limite de placa de 180 W, la variante BFP4 a un chip alcanza 72,07 tokens/s en `tg128` con 0,995 J/tok, lo que permite nodos de inferencia energeticamente eficientes.
- Servicio de generacion con contexto largo: aprovechar los 32.768 tokens del modelo base para resumir documentos extensos o mantener conversaciones con historial prolongado.
- Evaluacion comparativa de cuantizacion: usar las carpetas BFP4 y BFP8 junto con los datos KL publicados para medir el compromiso entre tamano (4,466 GB frente a 7,956 GB) y fidelidad en tareas propias.
- Escalado multi-chip con tensor parallelism: ejecutar con 2 o 4 chips (TP2/TP4) para aumentar el prefill, pasando de 2.276,13 a 8.029,99 tokens/s en `pp512` con BFP4 en Blackhole.
- Prototipado en entornos de investigacion con TT-Metal: integrar los pesos empaquetados en pipelines tt-metal/tt-forge para experimentar con kernels propios sin volver a cuantizar el modelo.
- Aplicaciones de generacion asistida en servidores de baja potencia: usar BFP8 a un chip (43,47 tokens/s en `tg128`, 0,00070 de KL media) cuando la fidelidad prima sobre la velocidad.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.276,13 | 72,07 | 69,33 | 82,47 | 82,0 | 0,995 |
| `bfp4-packed/` | 2 | 5.706,69 | 125,54 | 108,36 | 133,62 | 149,3 | 1,118 |
| `bfp4-packed/` | 4 | 8.029,99 | 124,11 | 119,51 | 126,84 | 208,0 | 1,640 |
| `bfp8-packed/` | 1 | 2.160,43 | 43,47 | 38,73 | 53,81 | 86,3 | 1,605 |
| `bfp8-packed/` | 2 | 5.006,02 | 90,87 | 81,31 | 94,42 | 149,6 | 1,584 |
| `bfp8-packed/` | 4 | 7.260,29 | 107,32 | 96,91 | 113,42 | 245,5 | 2,165 |

Fidelidad de cuantizacion (KL media sobre 16.288 posiciones, ingles y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto `bf16` | 4,466 | 0,03221 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 7,956 | 0,00070 |

La coincidencia con transformers en decodificacion greedy-32 se cumple en 31 de 32 tokens para BFP4 a 1 chip y en 32 de 32 para BFP4 a 2 chips y para BFP8 en 1, 2 y 4 chips. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: NPU Tenstorrent Wormhole y Blackhole; el stack `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0 es requisito.
- Memoria de dispositivo: el empaquetado BFP4 ocupa 4,466 GB y el BFP8 7,956 GB, por lo que BFP4 cabe en configuraciones de un solo chip Blackhole y BFP8 requiere margen adicional.
- No cabe en GPU de consumo (RTX 4090, etc.) en su formato empaquetado, porque los pesos usan tipos `bfloat4_b`/`bfloat8_b` propios de Tensix; para GPU habria que usar `tensix-bfp-gptq` para desempaquetar a BF16 y cargar el modelo base con vLLM, llama.cpp u Ollama.
- Escalado: soporte documentado para 1, 2 y 4 chips en Blackhole (TT-QuietBox 2) con TP2 y TP4.
- Latencia y throughput medidos en Blackhole: de 43,47 a 125,54 tokens/s en `tg128` segun carpeta y numero de chips; `pp512` de 2.160,43 a 8.029,99 tokens/s.
- Consumo medido: entre 82,0 W (BFP4, 1 chip) y 245,5 W (BFP8, 4 chips), con 0,995 a 2,165 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix | 7,24B | 32.768 | BFP4/BFP8 empaquetado para Tensix | Apache 2.0 | Hugging Face, 19 descargas |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7,24B | 32.768 | BF16, GPU/CPU | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Cuantizaciones GGUF (Q4_K_M, Q8_0) de Mistral-7B-Instruct-v0.3 | 7,24B | 32.768 | GGUF, CPU/GPU | Apache 2.0 | Amplia disponibilidad en la comunidad |
| Cuantizaciones AWQ/GPTQ de Mistral-7B-Instruct-v0.3 | 7,24B | 32.768 | INT4, GPU | Apache 2.0 | Disponibles en Hugging Face |

La diferencia clave frente a las alternativas es el backend: este paquete solo se ejecuta en NPU Tenstorrent, mientras que las cuantizaciones GGUF, AWQ y GPTQ estan orientadas a CPU y GPU. En fidelidad, la KL media publicada para BFP8 (0,00070) y BFP4 (0,03221) permite comparar con cuantizaciones INT4/INT8, aunque no hay datos equivalentes en la informacion proporcionada para el resto de formatos.

## Limitaciones y advertencias

- Dependencia total del ecosistema Tenstorrent: sin una NPU Wormhole o Blackhole y sin `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0, los pesos no son utilizables directamente.
- Proyecto comunitario independiente: la model card indica explicitamente que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas mencionadas pertenecen a dicha empresa.
- La cuantizacion BFP4 introduce una desviacion medible (KL media 0,03221) y, en la prueba greedy-32 a un chip, un token discrepante frente a transformers; para tareas sensibles conviene BFP8 o BF16.
- Riesgo de alucinacion heredado del modelo base Mistral-7B-Instruct-v0.3, no evaluado en esta ficha.
- No se documentan sesgos conocidos, idiomas oficialmente soportados ni resultados en benchmarks estandar en la informacion disponible.
- Adopcion muy baja (19 descargas, 0 likes) y fecha de creacion reciente (11 de noviembre de 2026), por lo que el soporte y la estabilidad de las herramientas asociadas pueden cambiar.
- El rendimiento publicado esta medido en condiciones concretas (batch 1, decodificacion trazada, MTP desactivado, limite de 180 W en Blackhole p300c); otros entornos pueden diferir.
- Licencia Apache 2.0 compatible con uso comercial, pero las modificaciones deben reflejarse segun indica la model card en el archivo `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kereneles Tensix: https://github.com/XylolabsInc/tensix-kernels

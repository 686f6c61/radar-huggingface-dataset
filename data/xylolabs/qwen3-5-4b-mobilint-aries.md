# Xylolabs/Qwen3.5-4B-Mobilint-ARIES

## Resumen

Qwen3.5-4B-Mobilint-ARIES es un paquete compilado (`.mxqpack`) del modelo Qwen3.5-4B de Alibaba para ejecutarse sobre aceleradores NPU Mobilint ARIES (MLA100). Lo distribuye Xylolabs y se genera con su compilador abierto `mblt-open-compiler`, pensado para el runtime `mblt-open-runtime` y el driver `aries-open-driver`. No es un modelo nuevo: es una cuantizacion y compilacion del Qwen3.5-4B original, orientada a inferencia en hardware NPU en lugar de GPU.

El repositorio ofrece tres variantes con precisiones distintas: W8A16 (5,56 GB), W6A16 con Hadamard+GPTQ (4,52 GB) y W4A16 con W8 mixto y Hadamard+GPTQ (4,48 GB). La motivacion es reducir el consumo energetico y de memoria en despliegues de borde: en la variante de 4 bits se miden 24,2 W y 1,44 J/token, con 16,83 tok/s y un primer token de 556 ms sobre una MLA100.

Es relevante porque demuestra un flujo completo de cuantizacion agresiva y empaquetado para NPU manteniendo calidad cercana al modelo FP32 de referencia (KL media de 0,0016 en el archivo de 8 bits y MMLU del 72,90 % en el de 4 bits). Su licencia, sin embargo, es propietaria de Xylolabs sobre los archivos compilados, aunque el modelo base siga bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hbrida Gated Delta Networks (GDN) con Mixture-of-Experts disperso (segun la model card de Qwen3.5) |
| Parametros totales | 4B (modelo base Qwen3.5-4B); no se detalla el reparto exacto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16, W6A16 Hadamard+GPTQ, W4A16 mixed-W8 Hadamard+GPTQ |
| Idiomas soportados | en, zh, ko, multilingue (la card del modelo base indica 201 idiomas y dialectos) |
| Licencia | xylolabs-proprietary-1.0 (archivos compilados y textos); modelo base Apache 2.0 |
| Formato de pesos | `.mxqpack` (Mobilint ARIES); no safetensors ni GGUF |
| Tamano del repositorio | 14,6 GB |
| Libreria | mobilint (`mblt-open-runtime` v0.5.0 o superior) |
| Hardware objetivo | NPU Mobilint MLA100 (PCIe 4.0 x8) |
| Modelo base | Qwen/Qwen3.5-4B (commit `851bf6e806`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hbrida que combina Gated Delta Networks con Mixture-of-Experts disperso, segun la model card del propio Qwen3.5. Esta combinacion busca alto rendimiento de inferencia con baja latencia y coste. Qwen3.5 tambien integra fusion temprana de tokens multimodales (vision-lenguaje) y un entrenamiento de RL a escala de entornos multiagente, segun su documentacion.

Sobre esa base, Xylolabs aplica cuantizacion post-entrenamiento con GPTQ y, en las variantes de 6 y 4 bits, transformaciones de Hadamard previas. El empaquetado se realiza con `mblt-open-compiler` para ejecutarse en el runtime `mblt-open-runtime` con el driver `aries-open-driver`. No se publican datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni detalles del proceso de RLHF/DPO especificos de esta compilacion; la informacion disponible corresponde a la del modelo base y a metricas de calidad frente a FP32.

## Capacidades

- Generacion de texto en ingles, chino, coreano y multilingue.
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.5-4B.
- Capacidades de vision-lenguaje: la model card de Qwen3.5 indica fusion multimodal temprana, aunque esta compilacion se etiqueta como `text-generation`.
- Modo chat (`--chat` en el ejemplo de `aries-rt pack-llm`).
- Inferencia en NPU con batching de prefill (`Global8`, 8 nucleos, `M=64`).
- No se mencionan soporte de tool calling, agentes multi-paso ni thinking mode en la informacion proporcionada.

## Casos de uso

- Inferencia en borde con bajo consumo energetico: el archivo de 4 bits consume 24,2 W y 1,44 J/token sobre MLA100, adecuado para dispositivos alimentados por bateria o con restricciones termicas.
- Asistentes conversacionales locales en coreano y chino: la compilacion soporta los idiomas del modelo base y se puede arrancar en modo chat con `aries-rt`.
- Procesamiento de texto en tiempo real con latencia acotada: la variante W8A16 ofrece TTFT de 252,6 ms a 12 tokens de contexto, util para aplicaciones interactivas.
- Despliegue en entornos con memoria limitada: los archivos de 4 y 6 bits usan 2,94 y 2,99 GiB de DRAM del NPU, dentro de presupuestos de memoria reducidos.
- Evaluacion comparativa de cuantizaciones: los tres archivos permiten medir el compromiso entre tamano, KL y throughput (de 12,95 a 16,83 tok/s) en el mismo hardware.
- Integracion en pipelines de agentes de codigo: la card incluye un prompt de arranque para agentes que ejecutan el modelo en `aries-rt`, indicando que esta prevista su uso automatizado.

## Benchmarks y rendimiento

Mediciones publicadas en la card sobre Mobilint MLA100 (PCIe 4.0 x8, firmware `1.2.8`, Ryzen 5 9600X, 64 GB DDR5, decodificacion greedy, `Global8`) evaluadas en WikiText-2 de 256 tokens y prompts de chat EN+KO frente a Hugging Face FP32:

| Archivo | Precision | Tamano | DRAM NPU | Calidad | Rendimiento MLA100 |
|---|---|---|---|---|---|
| `qwen35_4b_w8a16o16_global8.mxqpack` | W8A16 | 5,56 GB | 3,95 GiB | Wiki KL 0,0016 (97,66 % top-1); Chat KL 0,0016 (98,44 % top-1) | 12,95 tok/s; TTFT@12 252,6 ms |
| `qwen35_4b_w6a16o16_had_gptq_global8.mxqpack` | W6A16 Hadamard+GPTQ | 4,52 GB | 2,99 GiB | Wiki KL 0,0085 (95,31 % top-1); Chat KL 0,0079 (96,88 % top-1) | 16,11 tok/s (128 tokens tras prompt de 128), primer token 744 ms, 24,0 W, 1,49 J/token |
| `qwen35_4b_w4a16o16_had_gptq_mixedw8_global8.mxqpack` | W4A16 mixed-W8 Hadamard+GPTQ | 4,48 GB | 2,94 GiB | Wiki KL 0,0307 (93,36 % top-1); Chat KL 0,0367 (89,84 % top-1); MMLU 72,90 % | 16,83 tok/s (128 tokens tras prompt de 128), primer token 556 ms, 24,2 W, 1,44 J/token |

No se han publicado resultados de benchmarks del modelo base en la informacion disponible; las metricas anteriores corresponden a la cuantizacion frente a FP32 en NPU.

## Requisitos de hardware

- NPU Mobilint MLA100 con PCIe 4.0 x8 y firmware `1.2.8` (archivo de 6 bits `1.2.9`).
- DRAM del NPU: 3,95 GiB (W8A16), 2,99 GiB (W6A16) y 2,94 GiB (W4A16).
- Tamano en disco de los paquetes: 5,56 GB, 4,52 GB y 4,48 GB respectivamente; el repositorio completo ocupa 14,6 GB.
- CPU y memoria del host del ejemplo: Ryzen 5 9600X y 64 GB DDR5.
- No cabe en GPU de consumo como RTX 4090: el formato `.mxqpack` esta destinado a NPU Mobilint ARIES.
- Opciones de despliegue: `mblt-open-runtime` v0.5.0 o superior con `aries-open-driver` y la herramienta `aries-rt pack-llm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos archivos.
- Consumo y latencia: 24,0 W y 16,11 tok/s en W6A16; 24,2 W y 16,83 tok/s en W4A16; 12,95 tok/s y TTFT de 252,6 ms en W8A16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Mobilint-ARIES (W8A16) | 4B | no disponible | 12,95 tok/s en MLA100; KL 0,0016 | propietaria Xylolabs 1.0 | Hugging Face |
| Qwen3.5-4B-Mobilint-ARIES (W4A16) | 4B | no disponible | 16,83 tok/s en MLA100; KL 0,0307; MMLU 72,90 % | propietaria Xylolabs 1.0 | Hugging Face |
| Qwen/Qwen3.5-4B (FP32) | 4B | no disponible | referencia (baseline) | Apache 2.0 | Hugging Face |
| Mobilint ARIES alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables en formato `.mxqpack` documentados en la informacion proporcionada; la unica referencia directa es el modelo base sin cuantizar.

## Limitaciones y advertencias

- La licencia de los archivos `.mxqpack` y textos es propietaria (`xylolabs-proprietary-1.0`); el uso comercial esta sujeto a sus terminos, aunque el modelo base Qwen3.5-4B permanezca bajo Apache 2.0.
- Es un proyecto comunitario independiente, no afiliado a Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Requiere hardware NPU Mobilint MLA100; no es ejecutable en GPU de consumo con los runtimes habituales.
- La cuantizacion a 4 bits degrada la calidad frente a FP32: KL de 0,0367 en chat y 89,84 % de top-1, con MMLU de 72,90 %.
- El repositorio indica 0 descargas y 0 likes en la fecha de creacion, por lo que no hay validacion comunitaria extensa.
- No se detalla longitud de contexto maxima ni parametros activos exactos en la informacion disponible; los casos de uso de contexto largo no se pueden dimensionar con certeza.
- La compilacion esta etiquetada como `text-generation`, pero el modelo base admite vision; no se confirma que las capacidades de vision funcionen en el paquete NPU.
- Historial de cambios reciente (reconstruccion de archivos el 28 y 29 de diciembre de 2026); conviene verificar hashes con `MANIFEST` antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-mobilint-aries/
- Compilador: https://github.com/XylolabsInc/mblt-open-compiler
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la transformacion GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq

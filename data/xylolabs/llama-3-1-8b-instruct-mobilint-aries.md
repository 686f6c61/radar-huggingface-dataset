# Xylolabs/Llama-3.1-8B-Instruct-Mobilint-ARIES

## Resumen
Llama-3.1-8B-Instruct-Mobilint-ARIES es un conjunto de paquetes cuantizados y compilados a formato `.mxqpack` por Xylolabs Inc. a partir de `meta-llama/Llama-3.1-8B-Instruct`, pensados para ejecutarse sobre la NPU Mobilint ARIES (MLA100) mediante el runtime `aries-rt`. No es un modelo nuevo: es una distribucion optimizada del transformer Llama 3.1 de 8.000 millones de parametros, que mantiene la arquitectura y la ventana de contexto originales, pero sustituye los pesos BF16 por pesos cuantizados W8A16 y W8A8 empaquetados y compilados para los kernels del acelerador.

Su relevancia es practica: permite sacar el modelo de la GPU y llevarlo a un acelerador NPU de bajo consumo. Segun las mediciones del autor, el paquete Global8 obtiene una divergencia KL de 0,0011 en ejecucion real frente al modelo BF16 (98,68 % de coincidencia en top-1) y un MMLU del 69,3 %, todo ello con un consumo de 25,22 W y 3,178 J/token durante la decodificacion.

El paquete incluye variantes de 8 cores (Global8, con prefill en lotes de 64 filas) y de 4 cores (prefill token a token), con tamanos de 8,60-8,63 GB y un uso de DRAM de la NPU de en torno a 7.200 MiB. La licencia del modelo base es la Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (Llama 3.1 de 8B), compilado para NPU Mobilint ARIES MLA100 |
| Parametros totales | 8.000 millones (8B), segun el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1, sin cifra explicitada en el repo) |
| Tipos de cuantizacion | W8A16 (Global8 y 4-core) y W8A8 (4-core); pesos en formato propietario `.mxqpack` |
| Idiomas soportados | en, ko, multilingue |
| Licencia | Llama 3.1 Community License Agreement (con Acceptable Use Policy) |
| Formato de pesos | `.mxqpack` (paquetes compilados para ARIES), no safetensors ni GGUF |
| Tamano del repositorio | 25,8 GB |
| Libreria / runtime | `mobilint`, `aries-open-runtime` >= v0.1.5, `aries-open-driver`, dispositivo `/dev/aries0` |
| Compilador | `aries-open-compiler` (Global8: v0.1.1; 4-core: v0.1.0) |
| Modelo base | `meta-llama/Llama-3.1-8B-Instruct` (commit `0e9e39f249`) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Llama 3.1 Instruct de 8B: un transformer denso de decodificacion autoregresiva con normalizacion RMSNorm, atencion con RoPE y contexto alargado propio de la familia 3.1. Este repositorio no reentrena el modelo: aplica cuantizacion post-entrenamiento con GPTQ y tecnicas de Hadamard (el nombre de archivo del Global8 incluye `hadamard_global8_m64_h4`), y compila los grafos con `aries-open-compiler` para los kernels de la NPU MLA100. No se aportan datos nuevos de entrenamiento ni de alineacion mas alla de los que ya tenia el modelo base de Meta.

La diferencia tecnica clave esta en los paquetes: el fichero Global8 ejecuta los 8 cores con prefill por lotes de 64 filas y decodificacion mas rapida que las variantes 4-core, que hacen el prefill token a token. Los paquetes 4-core requieren runtime >= v0.1.4 y fallan al cargar con versiones anteriores por un error de 56 MiB de DDR por banco. El autor recomienda runtime >= v0.1.5 porque versiones anteriores tokenizaban mal tailandes, hindi y scripts similares.

## Capacidades
- Generacion de texto en modo chat instructivo (`aries-rt pack-llm ... --chat`).
- Razonamiento, codigo y matematicas heredados del modelo base Llama-3.1-8B-Instruct (sin datos especificos publicados en el repo).
- Soporte multilingue: ingles, coreano y multilingue segun etiquetas; el runtime v0.1.5 corrige la tokenizacion de tailandes, hindi y similares.
- Ejecucion sobre NPU ARIES (MLA100) con el runtime `aries-rt`, a traves de `aries-open-driver` y `/dev/aries0`.
- Flujo de trabajo pensado para agentes de codigo (el prompt de quickstart pide ejecutar el modelo en `aries-rt` siguiendo las instrucciones de la tarjeta).
- No consta soporte de tool calling, function calling, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso
- Despliegue en edge con NPU y consumo reducido: el paquete Global8 rinde 7,93 tokens/s con 25,22 W y 3,178 J/token en la MLA100, lo que permite montar un asistente de chat local en un mini-PC con Ryzen 5 9600X y 64 GB DDR5-5200 sin gasta GPU.
- Chat asistencial basado en Llama 3.1 Instruct: al ser la variante instruct del 8B, sirve para conversacion multi-turno con el modelo base como referencia, ejecutado via `aries-rt pack-llm --chat`.
- Prototipado en laboratorio de cuantizacion: los paquetes W8A16 y W8A8 4-core y Global8, junto con `accuracy-by-size.csv` y `BENCHMARKS.md`, permiten evaluar la perdida de calidad (KL 0,0008-0,0289; top-1 91,94-98,68 %) frente a BF16 en un banco reproducible de 2.048 tokens de WikiText-2.
- Integracion en pipeline de CI/CD para agentes: el repositorio incluye un prompt de quickstart para agentes de codigo que descargan y ejecutan el paquete en `aries-rt`, por lo que se puede automatizar la validacion del despliegue de un bundle.
- Evaluacion de aceleradores NPU en entornos de investigacion: el proyecto `npu-benchmarks` (en GitHub de XylolabsInc) y el registro de 96,3 % de ocupacion NPU permiten comparar MLA100 con alternativas como H100 o RTX 4090 a nivel de rendimiento energetico y latencia.
- Despliegue en entornos con restos de licencia Llama 3.1: al conservar la licencia comunitaria de Meta, aplica a proyectos que ya aceptan los terminos de la Llama 3.1 Community License y el Acceptable Use Policy.

## Benchmarks y rendimiento

| Paquete | Precision | Tamano | DRAM NPU | Calidad | MLA100 (prefill / tg128) | Otros datos |
|---|---|---:|---:|---|---|---|
| `llama31_8b_w8a16_hadamard_global8_m64_h4.mxqpack` | W8A16, Global8 | 8,63 GB | 7.208 MiB | KL 0,0009 (0,0011 en vivo), top-1 98,68 %, MMLU 69,3 % | pp128 802 ms / 7,93 tok/s | 96,3 % NPU, 25,22 W, 3,178 J/tok |
| `llama31_8b_w8a16_4core.mxqpack` | W8A16, 4-core | 8,60 GB | 7.199 MiB | KL 0,0008 (0,0010 en vivo), top-1 98,68 %, 8/8 QA | pp74 9.593 ms / 6,97 tok/s | 93,3 % NPU |
| `w8a8/llama31_8b_w8a8_4core.mxqpack` | W8A8, 4-core | 8,60 GB | 7.199 MiB | KL 0,0289, top-1 91,94 %, 7/8 QA | pp74 9.402 ms / 7,15 tok/s | 93,5 % NPU |

Mediciones sobre 2.048 tokens de WikiText-2 comparadas contra BF16, en MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, greedy `tg128`). No se publican resultados de MMLU completos por variante salvo el 69,3 % del Global8, ni HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware
- NPU Mobilint ARIES (MLA100) obligatoria; no es ejecutable en GPU generica con este formato `.mxqpack`.
- DRAM de la NPU: 7.208 MiB (Global8) o 7.199 MiB (4-core).
- Dependencias: `aries-open-driver` y `aries-open-runtime` v0.1.5 o superior sobre `/dev/aries0`; los paquetes 4-core requieren runtime >= v0.1.4.
- Host de referencia en las mediciones: Ryzen 5 9600X (6C/12T), placa B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, PCIe 4.0 x8.
- Latencia y throughput medidos: 802 ms de prefill (128 tokens) y 7,93 tok/s de decodificacion en Global8; 9.593 ms de prefill (74 tokens) y 6,97 tok/s en 4-core W8A16; 9.402 ms y 7,15 tok/s en 4-core W8A8.
- No cabe en GPU de consumo tipo RTX 4090 porque el formato no es compatible; para su uso en GPU habria que recurrir a los pesos originales safetensors del modelo de Meta (no incluidos en este repo).
- No se contemplan en la informacion disponible opciones como vLLM, llama.cpp, Ollama o TGI: el unico backend documentado es `aries-rt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Calidad | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Mobilint-ARIES | 8B denso | no disponible | `.mxqpack` / NPU MLA100 | Llama 3.1 Community | MMLU 69,3 %; KL 0,0009-0,0011 | 0 descargas, 0 likes en el repo |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B denso | propio de Llama 3.1 | safetensors / GPU (vLLM, TGI…) | Llama 3.1 Community | referencia BF16 frente a la que se mide la perdida | ampliamente disponible |
| `llama31_8b_w8a16_4core.mxqpack` | 8B denso | no disponible | `.mxqpack` / MLA100 | Llama 3.1 Community | KL 0,0008, top-1 98,68 %, 8/8 QA | mismo repo |
| `llama31_8b_w8a8_4core.mxqpack` | 8B denso | no disponible | `.mxqpack` / MLA100 | Llama 3.1 Community | KL 0,0289, top-1 91,94 %, 7/8 QA | mismo repo |

No se dispone de comparativas con otros modelos de 8B (Qwen, Mistral, Gemma) en la informacion proporcionada; solo se compara contra el modelo base BF16 y contra las otras dos variantes del mismo repositorio.

## Limitaciones y advertencias
- Es un bundle para hardware especifico: no ejecuta en GPU ni CPU con llama.cpp, vLLM u Ollama; el formato `.mxqpack` solo es interpretable por `aries-rt`.
- Requiere `aries-open-runtime` v0.1.5 o superior; versiones anteriores tokenizan mal tailandes, hindi y scripts similares. Los paquetes 4-core requieren >= v0.1.4 por el error de 56 MiB de DDR por banco.
- Dependencia de firmware y driver (fw 1.2.8 y `aries-open-driver`): versiones futuras o pasadas no estan garantizadas.
- Las cifras de calidad son de evaluacion parcial (2.048 tokens de WikiText-2, MMLU 69,3 %, 8/8 QA), no de una bateria completa de benchmarks.
- Los sesgos y riesgos de alucinacion inherentes a Llama 3.1 Instruct se heredan sin cambios; la cuantizacion anade una perdida adicional (mayor en la variante W8A8, con top-1 91,94 %).
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones, incluyendo la atribucion "Built with Llama", la incorporacion del Acceptable Use Policy y el cumplimiento de los umbrales de usuarios mensuales del modelo base.
- No es un proyecto oficial de Mobilint: Xylolabs aclara que no esta afiliado, respaldado ni patrocinado por Mobilint Inc.; "Mobilint" y "ARIES" son marcas de Mobilint.
- El repo no documenta la longitud de contexto efectiva soportada por el runtime; no debe asumirse el contexto completo de Llama 3.1 sin verificacion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Commit del modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Compilador / repo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentos en el repo: BENCHMARKS.md, MANIFEST, accuracy-by-size.csv, LICENSE, USE_POLICY.md, NOTICE (en la raiz del repo de Hugging Face)
- Imagenes de evaluacion: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Mobilint-ARIES/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Mobilint-ARIES/resolve/main/accuracy-top1-dark.png

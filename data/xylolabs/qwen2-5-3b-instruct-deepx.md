# Xylolabs/Qwen2.5-3B-Instruct-DEEPX

## Resumen

Qwen2.5-3B-Instruct-DEEPX es una conversion en grafos DXNN de 8 bits del modelo Qwen2.5-3B-Instruct (Alibaba Cloud) preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo reentrenado: los pesos derivan del checkpoint oficial de Qwen2.5-3B-Instruct, cuantizados a 8 bits y compilados en 134 grafos que permanecen residentes en 2,90 GiB de DRAM de la NPU. El host x86 se encarga de embeddings, normalizaciones, atencion, muestreo y, en las capas 1 a 7, de los 8 inputs mayores de cada matriz `down` por token.

El modelo base es un transformer causal de 3,09B parametros (2,77B sin embeddings), 36 capas, 16 cabezas de consulta y 2 de clave/valor (GQA), con RoPE, SwiGLU y RMSNorm. Su relevancia esta en que demuestra inferencia de un LLM de 3B en aceleracion edge especializada: 11,5 tok/s de decodificacion con una fidelidad de 98,0% top-1 frente al modelo FP32 en WikiText-2 y 94,8% en un conjunto de chat.

La licencia es Qwen Research License, solo para investigacion y evaluacion, no para uso comercial. El proyecto es independiente y no esta afiliado a DEEPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5) con RoPE, SwiGLU, RMSNorm, attention QKV bias y embeddings atados; 36 capas; GQA 16 Q / 2 KV; 134 grafos DXNN de 8 bits para NPU |
| Parametros totales | 3,09B (2,77B sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; tabla RoPE de la conversion DXNN cubre 4.096 posiciones; generacion hasta 8.192 tokens en el base. Ejecucion de referencia con `--ctx 512` |
| Tipos de cuantizacion | 8 bits en los grafos DXNN; pesos/cuantizacion efectiva no detallada mas alla de "8-bit" |
| Idiomas soportados | El base declara mas de 29 idiomas (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe y otros). La conversion no lista idiomas propios |
| Licencia | Qwen Research License (solo investigacion y evaluacion, no comercial) |
| Formato de pesos | Grafos DXNN 8-bit (`graphs/`) + paquete host (`pack/`), descarga total 5,4 GB (2,3 GB de `pack/`) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-3B-Instruct es una arquitectura transformer de decodificacion causal con positional encoding rotatorio (RoPE), activacion SwiGLU, normalizacion RMSNorm, sesgo QKV en la atencion y embeddings atados. Usa Grouped Query Attention con 16 cabezas de consulta y 2 de clave/valor, 36 capas y un vocabulario tokenizado propio de Qwen.

Sobre los datos de entrenamiento del modelo base: la model card oficial no detalla numero de tokens, composicion del dataset ni si hubo RLHF/DPO en esta informacion. Si se menciona que Qwen2.5 incorpora mejoras de conocimiento, codigo y matematicas gracias a modelos expertos especializados, mejor seguimiento de instrucciones, generacion de texto largo (mas de 8K tokens) y comprension de datos estructurados como tablas y JSON. El pipeline oficial indica pretraining y post-training.

La innovacion de esta conversion es la particion heterogenea host/NPU: los 134 grafos se cargan y permanecen residentes en 2,90 GiB de DRAM de la DX-M1 y la carga tarda 1,9 s. Algunas operaciones (embeddings, normas, atencion, muestreo y los mayores inputs de las capas 1 a 7) se ejecutan en la CPU x86 (AVX2/FMA), lo cual condiciona la latencia. El prompt se procesa token a token, por lo que prompts largos incurren en un prefijo de espera importante.

## Capacidades

- Generacion de texto en modo chat con plantilla ChatML (etiquetas `im_start`/`im_end`).
- Razonamiento, codigo y matematicas mejorados frente a Qwen2 segun la model card del base.
- Seguimiento de instrucciones y generacion de textos largos (mas de 8K tokens).
- Comprension de datos estructurados (tablas) y generacion de JSON.
- Multilingue: mas de 29 idiomas en el base.
- Role-play y condicionamiento de sistema mas robusto segun Qwen.
- Funciona con runtime de agentes: la model card incluye un prompt de "quickstart con agentes" para ejecutarlo via dx-open-runtime.
- Tool calling / function calling y capacidades de vision o audio: no confirmadas en la informacion disponible para esta conversion.

## Casos de uso

- Pruebas de concepto de LLM en edge con NPU: validar un 3B en una DX-M1 M.2/U.2 con 2,90 GiB de DRAM en un equipo x86-64 para medir latencia real (11,5 tok/s) antes de comprometer un despliegue mayor.
- Investigacion academica sobre cuantizacion 8-bit y particionado host/accelerator: usar los datos de fidelidad (KL 0,0017 top-1 98,0% en WikiText-2) para estudiar perdida por cuantizacion y split.
- Asistente de codigo offline para entornos sin nube: con el qwen2.5-3b-instruct base se cubren tareas de autocompletado, generacion de scripts y explicacion de codigo; su utilidad en esta conversion depende del contexto practico de 4.096 posiciones RoPE.
- Extraccion y generacion de JSON estructurado en pipelines internos de investigacion: el modelo base destaca en salida JSON y comprension de tablas; encaja en flujos locales de prototipado sin coste de API.
- Chatbot multilingue de baja latencia en kioscos o dispositivos de laboratorio: 29 idiomas y ChatML con system prompt, sobre hardware embebido.
- Evaluacion de agentes locales con razonamiento en varios pasos: la disponibilidad de un prompt de arranque para agentes permite montar un bucle simple de planificacion y ejecucion en una estacion de trabajo.
- Benchmark de capa: medir degradacion del modelo completo respecto a FP32 en respuestas de chat (KL 0,0111, top-1 94,8%) para calibrar politicas de cuantizacion en otros modelos.

## Benchmarks y rendimiento

Datos publicados en la model card de la conversion (DX-M1 M.2, Ryzen 5 9600X, dx-open-runtime v0.5.0):

| Metrica | Valor |
|---|---:|
| Decodificacion | 11,5 tok/s (87,0 ms/tok) |
| Primer token con prompt de 128 tokens | 10,1 s |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0017 / 98,0% |
| Chat KL / top-1 (444 filas) | 0,0111 / 94,8% |
| Verificacion de respuestas (33 items, EN/KO) | 27/33 (FP32: 27/33, sin perdida) |
| Memoria NPU | 2,90 GiB (134 grafos, 1,9 s de carga) |
| Descarga | 5,4 GB (2,3 GB para el host, `pack/`) |

Notas de version: el 2026-12-24 se reemplazaron los ficheros; el KL de WikiText-2 bajo de 0,0337 a 0,0017 y la decodificacion paso de 81,78 a 87,01 ms/tok, con primer token mas lento. No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K para esta conversion.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 (form factor M.2 probado en benchmarks). Memoria NPU residente: 2,90 GiB para los 134 grafos.
- Host: Ubuntu 26.04 x86-64 con AVX2/FMA y curl; se recomienda 6 hilos (`--threads 6`) y `--spin-us 2000` en la linea de comandos de referencia.
- No cabe en GPU de consumo de forma relevante: los grafos DXNN son especificos de la NPU DX-M1 y dependen de dx-open-runtime; no hay version GGUF ni safetensors listada en esta informacion.
- Despliegue: dx-open-runtime v0.7.4 (binario `dx_open_llm`), instalacion con script oficial; descarga con `hf download`; runtime instalado con `uv`.
- Rendimiento estimado: 11,5 tok/s de generacion, 10,1 s para primer token con prompt de 128 tokens, 1,9 s de carga de grafos. El procesamiento de prompt es token a token, por lo que prompts largos penalizan el arranque.
- Opciones de despliegue alternativas como vLLM, llama.cpp, Ollama o TGI: no disponibles para esta conversion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime / hardware |
|---|---|---|---|---|
| Qwen2.5-3B-Instruct-DEEPX | 3,09B | 4.096 posiciones RoPE en la conversion (32K en el base) | Qwen Research (solo investigacion) | dx-open-runtime / NPU DX-M1 |
| Qwen/Qwen2.5-3B-Instruct (original) | 3,09B | 32.768 tokens | Qwen Research | Transformers / GPU, CPU o edge con wrappers |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 en las versiones pequenas | Transformers, GGUF, vLLM, Ollama |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens | Qwen Research | Transformers, GGUF, vLLM, Ollama |

No disponible: resultados comparativos de rendimiento (MMLU, HumanEval, GSM8K) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research: solo investigacion y evaluacion; no se permite uso comercial sin acuerdo adicional con Qwen.
- Contexto practico reducido: la tabla RoPE de la conversion cubre 4.096 posiciones, mucho menos que los 32K del modelo base. El ejemplo usa `--ctx 512`.
- Latencia de arranque: el prompt se lee token a token; 128 tokens de entrada tardan 10,1 s antes del primer token.
- Calidad reducida frente a FP32: KL 0,0111 y top-1 94,8% en el set de chat; las verificaciones de respuestas no pierden aciertos en una muestra pequena (33 items), pero no garantiza paridad total.
- Dependencia de hardware concreto: requiere una DX-M1 y x86-64 con AVX2/FMA; no hay soporte documentado para GPU ni otro accel.
- Heterogeneidad del pipeline: parte del calculo (embeddings, normas, atencion, muestreo y columnas de las capas 1-7) se ejecuta en CPU, lo que introduce variabilidad segun el host.
- Estructura de descarga: `pack/` y `graphs/` deben descargarse juntos en una carpeta vacia; ficheros mixtos pueden fallar.
- No afiliado a DEEPX: proyecto comunitario de Xylolabs; las marcas DX-M1 y DEEPX pertenecen a DEEPX Co., Ltd.
- No se detalla corpus de entrenamiento, datos de RLHF/DPO ni posibles sesgos del modelo base en la informacion disponible.
- Riesgo de alucinacion no cuantificado especificamente para esta conversion; se hereda del modelo base Qwen2.5-3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/tree/aa8e72537993ba99e69dfaafa59ed015b17504d1
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-3b-instruct-deepx/
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de instalacion v0.7.4: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Instalador de uv 0.14.0: https://astral.sh/uv/0.14.0/install.sh
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado (arXiv 2407.10671): https://arxiv.org/abs/2407.10671

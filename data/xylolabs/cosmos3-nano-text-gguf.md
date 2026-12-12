# Xylolabs/Cosmos3-Nano-Text-GGUF

## Resumen

Cosmos3-Nano-Text-GGUF es una cuantizacion en formato GGUF del modelo de lenguaje de nvidia/Cosmos3-Nano, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base Cosmos3-Nano es un modelo multimodal de NVIDIA del que Xylolabs ha extraido unicamente la torre de texto, la ha convertido a GGUF y la ha cuantizado en cuatro niveles (Q8_0, Q6_K, Q5_K_M e IQ4_XS). El resultado es un modelo de generacion de texto de 8.190.735.360 parametros (aproximadamente 8,2 mil millones) con licencia OpenMDW-1.1.

El modelo parte originalmente de Qwen3-VL-8B, segun indica la propia model card, por lo que hereda la arquitectura transformer de esa familia y su tokenizador y plantilla de chat originales. La relevancia practica de esta publicacion radica en que permite ejecutar un modelo de 8B con ventana de contexto de hasta 256K tokens en hardware de consumo (una RTX 4090 de 24 GB puede cargar el Q8_0 de 8,71 GB con 64K de contexto), algo que el modelo original en BF16 no permite de forma tan directa.

La cuantizacion IQ4_XS se ha generado con una matriz de importancia (imatrix) de 10,70 MB, y el autor publica metricas de divergencia KL y acuerdo top-1 frente a BF16 en texto en ingles y coreano. El modelo esta disenado para generacion de texto conversacional en ingles y coreano, con soporte de plantilla Jinja para chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-VL-8B, torre de texto extraida) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (segun hardware); 64K en GPU de 24 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS (IQ4_XS con importance matrix) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | OpenMDW-1.1 (incluye Apache License 2.0 del Qwen Team en APACHE_LICENSE) |
| Formato de pesos | GGUF (un archivo por cuantizacion; incluye tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El modelo es un transformer de 8,2 mil millones de parametros obtenido a partir de Qwen3-VL-8B, del que se ha aislado la torre de texto. Xylolabs no entrena el modelo, sino que extrae la componente de lenguaje del modelo multimodal de NVIDIA, la convierte a GGUF y la cuantiza. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponderia al informe tecnico de Cosmos 3 enlazado desde la model card original de nvidia/Cosmos3-Nano, que no se incluye en la informacion disponible.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se ha generado una importance matrix (imatrix) de 10,70 MB que se emplea en el nivel IQ4_XS, y el autor publica metricas de fidelidad frente al modelo en BF16. Los pesos cuantizados conservan el tokenizador y la plantilla de chat originales, y el autor recomienda usar el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` de llama.cpp o posterior para garantizar compatibilidad. No se documentan tecnicas como decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y respuesta multi-turno con plantilla de chat Jinja (`--jinja` en llama.cpp).
- Ventana de contexto larga: hasta 256K tokens segun el hardware empleado.
- Ejecucion en llama.cpp sobre CUDA, Metal o CPU.
- Compatible con `llama-cli` y `llama-server` (endpoints compatibles con la API de chat).
- Capacidades de vision, audio o tool calling: no disponibles en esta version, ya que se ha extraido unicamente la torre de texto.

## Casos de uso

- Asistente conversacional local en ingles o coreano: con `llama-server` y la plantilla Jinja, el modelo gestiona conversaciones multi-turno; el Q8_0 de 8,71 GB cabe en una RTX 4090 con 64K de contexto.
- Procesamiento de documentos largos en una sola GPU de consumo: con 64K a 256K tokens de contexto, permite resumir o extraer informacion de contratos, informes o transcripciones sin trocear el texto.
- Despliegue en estaciones de trabajo sin GPU dedicada: el nivel IQ4_XS (4,56 GB) puede ejecutarse en CPU mediante llama.cpp, adecuado para prototipos y entornos de desarrollo.
- Traduccion y generacion de contenido bilingue ingles-coreano: el modelo esta entrenado y evaluado en ambos idiomas, lo que lo hace util para localizacion de contenidos y atencion al cliente en coreano.
- Chatbot embebido en aplicaciones de escritorio o moviles: el formato GGUF de archivo unico y la compatibilidad con llama.cpp facilitan la integracion en aplicaciones nativas sin infraestructura de servidor.
- Analisis de conversaciones y clasificacion de texto a escala: el throughput de llama.cpp con Q5_K_M o IQ4_XS permite procesar lotes de textos en hardware modesto para tareas de etiquetado o moderacion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo en BF16, evaluadas en texto en ingles y coreano:

| Cuantizacion | Tamano | KL media vs BF16 | Mismo top-1 vs BF16 |
|---|---|---|---|
| Q8_0 | 8,71 GB | 0,0013 | 97,84% |
| Q6_K | 6,73 GB | 0,0044 | 96,10% |
| Q5_K_M | 5,85 GB | 0,0090 | 94,79% |
| IQ4_XS | 4,56 GB | 0,0222 | 92,26% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,71 GB (Q8_0), 6,73 GB (Q6_K), 5,85 GB (Q5_K_M), 4,56 GB (IQ4_XS), sin contar la memoria para el contexto KV.
- GPU recomendadas segun el autor: RTX 4090 o RTX 3090 (24 GB) con Q8_0 y 64K de contexto; RTX 5090 (32 GB) con Q8_0 y 64K; RTX 6000 Ada o 2 x 24 GB (48 GB) con 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB unificada) y B300 (288 GB HBM3e) con 256K de contexto.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 con el nivel Q8_0; los niveles inferiores reducen el requisito de memoria.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior) mediante `llama-cli` y `llama-server`, con soporte CUDA, Metal y CPU. No se mencionan vLLM, TGI, Ollama ni otros motores en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-GGUF (esta ficha) | 8,19B | Hasta 256K | en, ko | OpenMDW-1.1 | GGUF |
| nvidia/Cosmos3-Nano (base) | No disponible | No disponible | No disponible | OpenMDW-1.1 | No disponible |
| Qwen3-VL-8B (origen de la torre de texto) | 8B (aprox.) | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo incluye la torre de texto: no conserva capacidades de vision del modelo Cosmos3-Nano original.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- La cuantizacion introduce perdida de fidelidad: incluso Q8_0 presenta una KL media de 0,0013 y un 97,84% de acuerdo top-1, por lo que IQ4_XS (92,26% de acuerdo top-1) puede degradar tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar como Apache 2.0 o MIT; el modelo incorpora ademas la Apache License 2.0 del Qwen Team en el archivo APACHE_LICENSE.
- Requiere una version concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no cargar el modelo correctamente.
- El contexto maximo de 256K depende del hardware; en GPU de 24 GB el autor limita a 64K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Licencia del modelo: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF/blob/main/LICENSE
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (commit recomendado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

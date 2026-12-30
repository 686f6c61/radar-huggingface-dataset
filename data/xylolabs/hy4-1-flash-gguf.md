# Xylolabs/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash-GGUF es la version cuantizada en formato GGUF de Hy4.1-flash, un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Tencent y empaquetado por Xylolabs para su uso con llama.cpp. El modelo base es una arquitectura MoE (mezcla de expertos) de 220B parametros totales, con 64B de ellos correspondientes a parametros Engram, y una activacion de 12B parametros por token, lo que lo convierte en una opcion orientada al coste computacional en inferencia.

La relevancia de este paquete reside en que permite ejecutar localmente un modelo de 220B en hardware de consumo y estaciones de trabajo mediante cuantizacion de 2 a 8 bits, con una tabla publicada de divergencia KL frente a BF16 y soporte multimodal mediante un proyector de imagenes separado (`mmproj`, de 714 MB en Q8_0). El soporte de contexto llega hasta 256K tokens segun el cuantizador y la memoria disponible.

El repo acumula 239.295 descargas, con 10 variantes de cuantizacion que van de 91,9 GB (IQ2_M) a 201,5 GB (Q8_0) y un tamano total de 1189,4 GB. El modelo soporta ingles y chino, y emplea una licencia propia de Tencent (Tencent Hy License 1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal, con parametros Engram |
| Parametros totales | 218.938.353.741 (220B, incluidos 64B de parametros Engram) |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 256K tokens (segun cuantizacion y memoria); 64K, 96K o 128K en configuraciones menores |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, IQ2_M; proyector de imagenes en Q8_0 o BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Tencent Hy License 1.0 (license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base `tencent/Hy4.1-flash`) |
| Metodo de cuantizacion | Imatrix (tabla de importancia) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Hy4.1-flash es un modelo de mezcla de expertos multimodal que incorpora una capacidad denominada Engram, asociada a una tabla de n-gramas de 35,6 GB por archivo que llama.cpp lee desde disco y que se carga opcionalmente mediante `--ple FILE` (hay cinco tamanos disponibles en la carpeta `engram/`). Esta tabla no se cuenta en el tamano de los ficheros GGUF. La arquitectura combina el modelo de lenguaje con un proyector de imagenes para el procesamiento visual.

El paquete GGUF ha sido cuantizado por Xylolabs con imatrix, y la model card documenta la fidelidad de cada cuantizacion respecto a BF16 mediante divergencia KL y coincidencia Top-1. Segun la informacion disponible, el modelo base incluye un modo de razonamiento configurable, con la opcion de desactivarlo (`reasoning_effort: no_think`). En la model card de Tencent se menciona soporte para decodificacion especulativa mediante DFly2.1 y despliegue en vLLM y SGLang. No se detallan en la informacion proporcionada el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto como entrada (pipeline image-text-to-text) mediante el proyector `mmproj-Hy4.1-flash-Q8_0.gguf` o la variante BF16.
- Razonamiento: dispone de modo de razonamiento configurable mediante etiquetas think, desactivable con `reasoning_effort: no_think`.
- Desarrollo frontend y uso de ordenador (computer use): la model card del modelo base destaca mejoras en estas areas.
- Tareas de conocimiento cotidiano (everyday knowledge work), segun la model card del modelo base.
- Conversacion multi-turno con plantilla de chat compatible con Jinja (`--jinja`).
- Soporte multilingue limitado a ingles y chino.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente multimodal local con imagenes: el modelo puede procesar capturas de pantalla o fotografias junto a texto para responder preguntas, extrayendo texto o describiendo contenido; el proyector de imagenes se carga de forma independiente y admite Q8_0 o BF16.
- Generacion de codigo de frontend: la model card del modelo base cita mejoras especificas en desarrollo frontend, y el paquete GGUF funciona con llama.cpp, por lo que puede integrarse en flujos de desarrollo local sin conexion a API externa.
- Automatizacion de computer use: para agentes que interpretan capturas de pantalla y generan acciones, el modelo combina entrada visual con razonamiento; la ventana de contexto de hasta 128K-256K permite mantener el historial de una sesion extensa.
- Sesiones de programacion de contexto largo: la model card reporta 20,7 tokens/s en sesiones de codigo con contextos de 20K a 75K en una RTX 3090 con IQ3_XXS, lo que lo hace viable para asistentes de codigo con contexto extenso.
- Atencion al cliente bilingue ingles-chino: el modelo cubre ambos idiomas y permite conversaciones multi-turno con una ventana de contexto que en configuraciones de 80 GB o mas alcanza 128K-256K tokens.
- Despliegue en estaciones de trabajo con memoria limitada: con IQ3_XXS (100,5 GB) y contexto de 96K puede ejecutarse en un sistema con 24 GB de VRAM y 64 GB de RAM, colocando parte de los expertos en RAM.
- Inferencia de alta fidelidad en servidores: en una H200 con 141 GB la variante Q6_K ofrece 256K de contexto con una divergencia KL de 0,0057 en respuestas propias y un 98,4% de Top-1.
- Procesamiento de documentos largos en chino e ingles: con variantes Q4_K_M o superiores y contexto de 128K, el modelo puede analizar documentos extensos junto con imagenes asociadas.

## Benchmarks y rendimiento

La model card del paquete GGUF publica una tabla de fidelidad respecto a BF16 (divergencia KL menor es mejor; Top-1 es la coincidencia de token elegido):

| Cuantizacion | Tamano (GB) | KL, respuestas propias | KL, WikiText-2 | KL, held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 201,5 | 0,0048 | 0,0098 | 0,0189 | 98,6% |
| Q6_K | 165,5 | 0,0057 | 0,0114 | 0,0194 | 98,4% |
| Q5_K_M | 149,0 | 0,0066 | 0,0140 | 0,0208 | 98,3% |
| Q4_K_M | 133,5 | 0,0095 | 0,0171 | 0,0258 | 98,0% |
| Q4_K_S | 128,9 | 0,0121 | 0,0228 | 0,0287 | 97,7% |
| IQ4_XS | 122,6 | 0,0164 | 0,0298 | 0,0340 | 97,3% |
| Q3_K_M | 114,2 | 0,0186 | 0,0355 | 0,0450 | 97,1% |
| IQ3_S | 107,9 | 0,0268 | 0,0460 | 0,0473 | 96,7% |
| IQ3_XXS | 100,5 | 0,0437 | 0,0730 | 0,0701 | 95,6% |
| IQ2_M | 91,9 | 0,1084 | 0,1554 | 0,1379 | 93,6% |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros); las cifras de la model card son exclusivamente de fidelidad de cuantizacion y de velocidad de inferencia.

## Requisitos de hardware

- VRAM y memoria recomendadas por fichero (tabla de la model card):

| Memoria | Fichero | Contexto |
|---|---|---:|
| 24 GB VRAM, 64 GB RAM | IQ3_XXS (100,5 GB) | 96K |
| 32 GB VRAM, 64 GB RAM | IQ3_S (107,9 GB) | 96K |
| 80 GB (H100) | IQ3_S (107,9 GB) | 128K |
| 96 GB (RTX PRO 6000) | IQ4_XS (122,6 GB) | 128K |
| 128 GB (DGX Spark) | Q5_K_M (149,0 GB) | 64K |
| 141 GB (H200) | Q6_K (165,5 GB) | 256K |
| 180 GB (B200) y superiores | Q8_0 (201,5 GB) | 256K |

- Cabe en GPU de consumo: si, con IQ3_XXS en una RTX 3090 (24 GB) y 64 GB de RAM, colocando parte de los expertos en RAM; la model card documenta 27,1 tokens/s en prompts cortos y 20,7 tokens/s en sesiones de codigo de 20K a 75K de contexto.
- Con `-np 1` la velocidad de una peticion sube de 57 a 77 tokens/s (IQ2_M en H200); `-fitt 4096` reserva 4 GiB por GPU.
- Tamano del proyector de imagenes: 714 MB (Q8_0) o 1,04 GB (BF16).
- Opciones de despliegue: llama.cpp b13681 o anterior con `llama-server` y `--jinja`; para el modelo base se mencionan vLLM, SGLang y decodificacion especulativa con DFly2.1. No se indica soporte de Ollama ni TGI en la informacion proporcionada.
- Intel AMX sin GPU: requiere anadir `--no-repack`.
- La tabla de n-gramas Engram (35,6 GB por fichero) se lee desde disco si se usa la caracteristica `--ple`.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables de la misma categoria, por lo que esta comparativa no esta disponible. Los datos disponibles permiten comparar unicamente variantes de cuantizacion del propio modelo (ver seccion de benchmarks y requisitos de hardware).

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion: es un modelo de lenguaje y razonamiento, con los riesgos habituales; en las cuantizaciones mas bajas la divergencia KL respecto a BF16 es notable (IQ2_M llega a 0,1084 en respuestas propias y un Top-1 de 93,6%), lo que puede degradar la calidad.
- Restricciones de licencia: Tencent Hy License 1.0; debe revisarse el texto completo antes de cualquier uso comercial.
- Ficheros reemplazados: el 25 y 26 de diciembre de 2026 se sustituyeron Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS e IQ2_M (KL entre 19 y 38% menor en respuestas propias; Q3_K_M perdio 0,4 puntos de held-out Top-1), por lo que conviene volver a descargar si la copia es anterior.
- Requiere llama.cpp b13681 o posterior; la imagen necesita cargar el proyector `mmproj` de forma separada.
- El modo de razonamiento hay que desactivarlo explicitamente con `--chat-template-kwargs '{"reasoning_effort": "no_think"}'` si no se desea.
- Con 24 o 32 GB de VRAM parte de los expertos se ejecuta desde RAM, lo que reduce la velocidad.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni restricciones de uso en produccion mas alla de la licencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/hy4.1-flash-gguf/
- Otros formatos de Xylolabs: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- README en chino: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/blob/main/NOTICE
- Benchmarks del paquete: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/blob/main/BENCHMARKS.md

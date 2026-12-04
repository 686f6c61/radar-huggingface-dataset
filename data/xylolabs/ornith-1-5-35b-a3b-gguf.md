# Xylolabs/Ornith-1.5-35B-A3B-GGUF

## Resumen

Ornith-1.5-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Ornith Team, distribuido originalmente en formato BF16 por ornith-ai y cuantizado a GGUF por Xylolabs para su uso con llama.cpp. Con 35.505.251.456 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B), está disenado para generación de texto conversacional y despliegue en entornos con recursos limitados gracias a su arquitectura de expertos dispersos.

Esta ficha concreta corresponde a la versión cuantizada Q4_K_M publicada por Xylolabs, un único archivo de 21,71 GB que incluye el modelo completo, el tokenizador original y la plantilla de chat. La cuantización permite ejecutar el modelo en GPUs de consumo como la RTX 4090 (24 GB) con offload parcial de expertos a RAM del sistema, o en una RTX 5090 (32 GB) con hasta 128K de contexto.

La relevancia de esta publicación radica en la documentación detallada de precisión de la cuantización: Xylolabs publica métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en inglés y coreano, además de comparativas con cuantizaciones de otros publicadores (AtomicChat, bartowski, mradermacher). El modelo base se distribuye bajo licencia MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y atención no disponibles |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | hasta 256K según tabla de hardware del autor; 128K en RTX 5090; 32K con offload en 24 GB |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repo) |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B emplea una arquitectura Mixture of Experts con 35.500 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La model card del repositorio cuantizado no detalla el número de capas, el número de expertos, la dimensión de los embeddings ni el mecanismo de atención empleado; esa información debe consultarse en la model card del modelo original.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. El título de la cita del modelo original ("From Self-Scaffolding to Self-Improvement") sugiere un enfoque de entrenamiento orientado a auto-mejora, pero no se proporcionan detalles técnicos en la información disponible. La cuantización Q4_K_M realizada por Xylolabs mantiene una divergencia KL media de 0,079160 y un acuerdo top-1 del 87,63 % respecto a la referencia BF16, con resultados ligeramente mejores en inglés (88,32 %) que en coreano (86,93 %).

## Capacidades

- Generación de texto conversacional multi-turno, segun la pipeline declarada (text-generation) y la etiqueta conversational.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y coreano segun el campo language del repositorio.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el repositorio solo declara text-generation.
- Integracion con llama.cpp mediante plantilla de chat Jinja (flag --jinja).

## Casos de uso

- Asistente conversacional en ingles o coreano: el modelo puede mantener dialogos multi-turno con contexto de hasta 32K tokens en una RTX 4090 con offload de expertos, adecuado para chatbots de soporte en esos dos idiomas.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: gracias al comando de offload documentado (--n-cpu-moe 40), se pueden mantener los pesos de los expertos en RAM del sistema y reservar la VRAM para las capas densas y el KV cache.
- Procesamiento de documentos largos en coreano: con 128K de contexto en una RTX 5090 o 256K en GPUs de 48 GB o mas, el modelo puede resumir o extraer informacion de contratos, informes o transcripciones extensas.
- Servicio de inferencia local con llama-server: la publicacion incluye instrucciones para compilar llama.cpp en un commit concreto y lanzar llama-server con la misma configuracion, lo que facilita montar una API compatible con endpoints en infraestructura propia.
- Evaluacion de cuantizaciones en pipelines de investigación: las metricas de divergencia KL y acuerdo top-1 publicadas permiten comparar la fidelidad de esta cuantizacion frente a alternativas de otros publicadores antes de adoptarla en produccion.
- Prototipado en hardware Apple Silicon: la tabla de requisitos incluye Mac Studio M5 Max y M5 Ultra con memoria unificada de 128 a 512 GB, lo que permite ejecutar el modelo en entornos macOS con Metal sin GPU dedicada.
- Experimentacion en DGX Spark con 128 GB de memoria unificada: util para equipos que quieran validar el modelo en un formato compacto antes de escalar a despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Publicador | Cuantizacion | Tamano | KL media | Top-1 | KL ingles | Top-1 ingles | KL coreano | Top-1 coreano |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs | Q4_K_M | 21,71 GB | 0,079160 | 87,63 % | 0,080474 | 88,32 % | 0,077846 | 86,93 % |
| AtomicChat | AD-Q5_K-IQ4_XS | 21,47 GB | 0,032230 | 91,34 % | 0,035208 | 91,62 % | 0,029252 | 91,06 % |
| bartowski | Q4_K_S | 21,07 GB | 0,047878 | 90,25 % | 0,051625 | 91,21 % | 0,044132 | 89,30 % |
| mradermacher | Q4_K_S | 20,37 GB | 0,085931 | 86,93 % | 0,086862 | 87,71 % | 0,085000 | 86,15 % |
| mradermacher | Q4_K_S (i1) | 20,37 GB | 0,059021 | 88,80 % | 0,059352 | 89,55 % | 0,058691 | 88,06 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 21,71 GB para el archivo Q4_K_M completo en VRAM; con offload de expertos a RAM del sistema se puede ejecutar en GPUs de 24 GB.
- GPU recomendadas segun el autor: RTX 4090 o RTX 3090 (24 GB) con offload y contexto de 32K; RTX 5090 (32 GB) con contexto de 128K; RTX 6000 Ada, 2 x 24 GB, H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con contexto de hasta 256K.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con offload parcial, y en RTX 5090 sin offload con 128K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior, con soporte CUDA, Metal o CPU. No se documenta compatibilidad con vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Hardware Apple Silicon y memoria unificada: Mac Studio M5 Max (128 GB) y M5 Ultra (256 GB o 512 GB) con contexto de 256K; DGX Spark (128 GB unificada) con contexto de 256K.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas del modelo base Ornith-1.5-35B-A3B ni de modelos comparables de la misma categoria en la informacion proporcionada. La unica comparativa disponible es entre cuantizaciones del mismo modelo (ver seccion de benchmarks), donde la publicacion de AtomicChat (AD-Q5_K-IQ4_XS, 21,47 GB) obtiene mejor fidelidad que la Q4_K_M de Xylolabs, y la Q4_K_S de bartowski (21,07 GB) se situa en un punto intermedio con menor tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; el modelo base no incluye una seccion de sesgos en esta ficha.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks de tareas publicados, no se puede estimar su fiabilidad en dominios factuales.
- Limitaciones de idioma: solo se declaran ingles y coreano; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion con atribucion; conviene revisar el archivo LICENSE del repositorio y la licencia del modelo base original.
- La cuantizacion Q4_K_M introduce una divergencia KL media de 0,079160 y un acuerdo top-1 del 87,63 % frente a BF16; para tareas sensibles a la precision puede ser preferible una cuantizacion de mayor fidelidad como la de AtomicChat o una Q5/Q6.
- El contexto maximo depende del hardware: 32K en GPUs de 24 GB con offload, 128K en 32 GB y 256K en 48 GB o mas; no se debe asumir 256K en todos los entornos.
- La compilacion requiere un commit concreto de llama.cpp; versiones anteriores pueden no cargar correctamente el modelo.
- No se documenta soporte para tool calling, agentes ni modos de razonamiento extendido, por lo que no se debe asumir su disponibilidad en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Pagina del proyecto Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit recomendado de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
- Grafico de divergencia KL media: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de precision top-1: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF/resolve/main/accuracy-top1-dark.png
- Licencia MIT del repositorio: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF/blob/main/LICENSE

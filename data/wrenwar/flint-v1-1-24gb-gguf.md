# wrenwar/flint-v1.1-24gb-gguf

## Resumen

Flint v1.1 24GB GGUF es una cuantización no oficial de Flint 1.1, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por RecursiveSI, publicada por el usuario wrenwar. El objetivo de esta build es hacer que el modelo completo quepa en una GPU de 24 GB manteniendo una ventana de contexto de 128k tokens, algo que la build NVFP4 original (22,9 GB, ~22,4 GiB a solo 32k de contexto) no permite.

El modelo cuenta con 39.785.323.896 parámetros totales y está orientado a generación de texto, código y flujos de agentes. La cuantización se aplica únicamente a los expertos enrutados (aproximadamente el 95 % de los pesos, de los cuales solo 6 de 256 se activan por token), dejando intactas las capas de atención, expertos compartidos, embeddings y cabezal de salida en NVFP4/BF16/F32. El resultado son dos ficheros GGUF de 17,8 GB y 19,1 GB que caben en tarjetas de 24 GB con contexto de 131.072 tokens.

Es relevante ahora porque permite ejecutar localmente un modelo MoE de casi 40B parámetros con contexto largo en hardware consumer de gama alta (RTX 3090 Ti, RTX 4090, RTX PRO 6000) mediante llama.cpp, sin necesidad de infraestructura de centro de datos. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; 256 expertos enrutados, 6 activos por token; expertos compartidos; attention sinks |
| Parametros totales | 39.785.323.896 |
| Parametros activos | no disponible (6 de 256 expertos enrutados por token, sin cifra oficial de parámetros activos) |
| Longitud de contexto | 262.144 tokens soportados por el modelo; 131.072 tokens probados en estos ficheros |
| Tipos de cuantizacion | IQ3_S, IQ4_XS (expertos enrutados), NVFP4 (atención, FFN denso, expertos compartidos, cabezal), BF16 (embeddings, routers), F32 (escalas, normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Flint 1.1 es un transformer MoE con 256 expertos enrutados por capa, de los que se activan 6 por token, además de expertos compartidos y mecanismos de attention sinks. Las capas 0 y 1 usan FFN denso y las capas 2 a 48 contienen los expertos enrutados (`ffn_{gate,up,down}_exps`). El modelo base fue entrenado por RecursiveSI mediante destilación con conciencia de cuantización (quantization-aware distillation) directamente en NVFP4, por lo que los valores NVFP4 son los pesos efectivamente aprendidos por el modelo y no una cuantización posterior.

Esta build de wrenwar no reentrena ni modifica el modelo: solo recuantiza los expertos enrutados con una matriz de importancia (imatrix) generada con `llama imatrix` sobre 483 fragmentos de 512 tokens, con texto de calibración mixto (calibration_datav3 de bartowski) más unos 450 KB de Python y 250 KB de C++ CUDA del repositorio de llama.cpp para activar los expertos de código. El resto de tensores se copia byte a byte desde la build NVFP4 original. La matriz de importancia se incluye en el repositorio (451 MB) para permitir mezclas propias. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Generación y asistencia de código (etiquetas `code` y calibración específica con Python y CUDA C++).
- Flujos de agentes y razonamiento multi-paso (etiqueta `agent`).
- Ventana de contexto larga: hasta 131.072 tokens probados en estos ficheros, 262.144 soportados por el modelo.
- Compatibilidad con endpoints (`endpoints_compatible`) y modo servidor de llama.cpp con `--jinja`.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Sin entrada de imagen: texto entra, texto sale.
- No se documentan en la información disponible capacidades de tool calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de programación local: el modelo puede generar y revisar código en un entorno sin conexión a servicios en la nube, con la ventaja de que la calibración de la imatrix incluyó código Python y CUDA C++ para preservar los expertos de programación. Adecuado para equipos que trabajan con código propietario y no pueden enviarlo a APIs externas.
- Agentes autónomos de múltiples pasos: la etiqueta `agent` y la ventana de 128k tokens permiten mantener el historial completo de una tarea larga (lectura de repositorios, edición de ficheros, ejecución de comandos) sin truncar el contexto.
- Análisis de documentos extensos: con 131.072 tokens de contexto probados, se pueden procesar informes, contratos o bases de código completas en una sola pasada, útil para resumen, extracción de datos y preguntas y respuestas sobre el documento.
- Servidor de inferencia local en estación de trabajo: desplegado con `llama-server` y `--jinja` sobre una GPU de 24 GB, puede servir a un equipo pequeño mediante una API compatible con OpenAI, con el modelo cargado de forma persistente.
- Prototipado e investigación de MoE: la inclusión de la matriz de importancia y los scripts de cuantización permite a investigadores generar sus propias mezclas de cuantización y estudiar el impacto de cuantizar expertos enrutados frente a otros tensores.
- Evaluación de calidad de cuantización: los datos de KL y coincidencia de token superior (94,4 % en la variante recomendada) sirven para estudiar la degradación de modelos MoE cuantizados a 3-4 bits en expertos.
- Chat conversacional de propósito general: el modelo está etiquetado como conversacional y puede usarse como asistente local para tareas de redacción y preguntas, con los ajustes de muestreo recomendados (temperature 1, top-p 0,95, top-k 20).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de fidelidad de la cuantización frente al modelo completo:

| Fichero | Tamano | Expertos enrutados | KL medio vs. modelo completo | Mismo token superior | Memoria GPU a 128k |
|---|---|---|---|---|---|
| `flint-v1.1-IQ3_S-IQ4_XS.gguf` (recomendado) | 19,1 GB | gate/up IQ3_S, down IQ4_XS | 0,027 | 94,4 % | 21.906 MiB |
| `flint-v1.1-IQ3_S.gguf` | 17,8 GB | todos IQ3_S | 0,039 | 93,2 % | 20.684 MiB |

Según la model card, en pruebas de tareas ambas variantes son equivalentes entre sí y al modelo completo dentro del ruido de medición.

## Requisitos de hardware

- VRAM estimada: 21.906 MiB para la variante IQ3_S-IQ4_XS a 128k de contexto; 20.684 MiB para la variante IQ3_S a 128k. La build NVFP4 completa necesita unos 22,4 GiB a solo 32k de contexto.
- GPU recomendadas: RTX 3090 Ti 24 GB (probada en tests funcionales y de código/matemáticas), Tesla V100-SXM2 32 GB (probada en todos los tests de tareas), RTX PRO 6000 Blackwell (usada para cuantización y medición de KL).
- Cabe en GPU consumer de 24 GB (RTX 3090, 3090 Ti, 4090) con contexto de 128k; la variante IQ3_S deja 1,2 GiB extra para una tarjeta que además gestione pantalla.
- Opciones de despliegue: llama.cpp con soporte de Flint y NVFP4, probado con `ghcr.io/ggml-org/llama.cpp:server-cuda` (builds b12004, b12949 y b13537). Backends CPU, Metal y ROCm no fueron probados.
- Configuración de ejemplo: `-ngl all -c 131072 -np 1 -fa on -ctk f16 -ctv f16 --jinja`. En GPUs con soporte BF16 (Ampere y posteriores) se puede usar `-ctk bf16 -ctv bf16`, que es como RecursiveSI evaluó el modelo y consume la misma memoria.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Flint v1.1 24GB GGUF (esta ficha) | 39,8B totales, MoE 6/256 | 262k soportados, 131k probados | Apache 2.0 | Hugging Face, GGUF | Cuantización no oficial, requiere llama.cpp con soporte NVFP4 |
| wrenwar/flint-v1.1-nvfp4-gguf | 39,8B totales | 262k | Apache 2.0 | Hugging Face, GGUF | 22,9 GB; ~22,4 GiB a 32k, no cabe holgadamente en 24 GB con contexto largo |
| RecursiveSI/flint-v1.1-nvfp4 | 39,8B totales | 262k | Apache 2.0 | Hugging Face, NVFP4 | Modelo original; benchmarks y convenciones de chat en su model card |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es una build no oficial: los créditos del modelo son de RecursiveSI y cualquier problema de calidad debe contrastarse con la model card original.
- Solo se probaron backend CUDA de llama.cpp; CPU, Metal y ROCm no están verificados.
- Requiere una build de llama.cpp con soporte de Flint y NVFP4; versiones sin ese soporte no cargarán los tensores NVFP4.
- La cuantización de expertos a IQ3_S/IQ4_XS introduce una pérdida medible frente al modelo completo (KL 0,027-0,039; 93,2-94,4 % de coincidencia en token superior), aunque la model card indica que no se aprecia en pruebas de tareas.
- El modelo base fue entrenado en NVFP4; no existe un checkpoint BF16 de referencia para comparar.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- La model card menciona que Flint 1.1 a veces repite contenido (el texto está truncado en la información disponible); conviene controlar el presupuesto de salida.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Los ficheros están pensados para 24 GB; con contexto de 128k y una tarjeta que además maneje pantalla, puede ser necesario usar la variante IQ3_S.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrenwar/flint-v1.1-24gb-gguf
- Modelo base NVFP4: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Model card de Flint 1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- Build NVFP4 GGUF completa: https://huggingface.co/wrenwar/flint-v1.1-nvfp4-gguf
- Dataset de calibración de bartowski: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8

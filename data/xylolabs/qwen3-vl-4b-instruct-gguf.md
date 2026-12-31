# Xylolabs/Qwen3-VL-4B-Instruct-GGUF

## Resumen

Xylolabs/Qwen3-VL-4B-Instruct-GGUF es una colección de cuantizaciones GGUF del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un modelo de visión-lenguaje (image-text-to-text) de 4.022.468.096 parámetros (aproximadamente 4 mil millones) que acepta imágenes y texto como entrada y genera texto como salida.

La aportación de esta publicación no es un modelo nuevo, sino un conjunto de pesos cuantizados calibrados con imatrix que cubren desde IQ1_S (1,06 GB) hasta Q8_0 (4,28 GB), lo que permite ejecutar el modelo en hardware muy modesto, incluidos equipos de consumo. La model card incluye métricas de fidelidad (divergencia KL y acuerdo top-1 frente a la referencia BF16) para cada cuantización, lo que facilita elegir el equilibrio entre tamaño y precisión.

Es relevante ahora porque demuestra que un modelo de visión-lenguaje de 4B puede desplegarse localmente con llama.cpp y llama-mtmd-cli, con el formato Q4_K_M ocupando solo 2,50 GB y Q8_0 cabiendo en una GPU de 12 GB con contexto de 32K. Su licencia Apache 2.0 permite uso comercial sin restricciones habituales de los modelos abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de tipo transformer; detalles de la arquitectura del modelo original no figuran en la información proporcionada) |
| Parámetros totales | 4.022.468.096 (según metadatos del Hub; el modelo base declara 4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la sección de hardware menciona que Q8_0 cabe en 12 GB con contexto de 32K |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj en Q8_0 y BF16 para entrada multimodal |

## Arquitectura y entrenamiento

La información proporcionada corresponde a la publicación de las cuantizaciones, no al entrenamiento del modelo base. La arquitectura concreta, el número de tokens de entrenamiento, la composición del dataset y si se emplearon técnicas de RLHF o DPO no están disponibles en la información proporcionada. El pipeline declarado es image-text-to-text, lo que confirma que el modelo procesa entradas de imagen y texto y genera texto.

Lo que sí se detalla es el proceso de cuantización: las conversiones GGUF están calibradas con imatrix a partir del checkpoint `ebb281ec` de Qwen/Qwen3-VL-4B-Instruct, y se publican métricas de fidelidad frente a la referencia BF16 GGUF sobre WikiText-2 y texto reservado. Destaca el consejo del autor de preferir IQ3_XXS (1,67 GB) frente a Q2_K (mismo peso aproximado, KL de 0,223 frente a 0,337 en WikiText-2). Se incluyen también ficheros mmproj (Q8_0 y BF16) necesarios para el procesamiento multimodal.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (image-text-to-text).
- Conversación de tipo instructivo (el tag `conversational` y el sufijo Instruct lo indican).
- Lectura y descripción de imágenes mediante llama-mtmd-cli con el fichero mmproj correspondiente.
- Ejecución en llama.cpp, con compatibilidad con endpoints (tag `endpoints_compatible`).
- Despliegue local y offline en hardware de consumo, gracias a la amplia gama de cuantizaciones.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada. La model card menciona un "Quickstart with agents" y un "Slowstart for humans", pero no detalla capacidades específicas de razonamiento o uso de herramientas.

## Casos de uso

- Atención al cliente multimodal: recibir capturas de pantalla o fotos de tickets y generar respuestas descriptivas; el formato Q4_K_M (2,50 GB) permite ejecutar el modelo en una GPU de 12 GB con contexto de 32K.
- Accesibilidad: describir imágenes a usuarios con discapacidad visual mediante una integración local con llama.cpp, sin dependencia de APIs externas.
- Etiquetado y clasificación de imágenes en pipelines internos: automatizar la generación de descripciones textuales para bases de imágenes del producto, eligiendo Q5_K_M o Q6_K según la tolerancia a errores.
- Procesamiento de documentación con capturas: extraer texto y contexto de capturas de pantalla en una herramienta de soporte técnico, ejecutando llama-mtmd-cli con el mmproj en Q8_0.
- Despliegue en edge o equipos con poca VRAM: usar IQ3_XXS (1,67 GB) cuando el presupuesto de memoria impide Q4_K_M, aceptando la pérdida de precisión indicada en las métricas de KL.
- Prototipado y evaluación de modelos multimodales: comparar la divergencia KL y el acuerdo top-1 publicados para cada cuantización antes de integrar una versión concreta en producción.
- Generación de descripciones en herramientas de automatización doméstica o de oficina: usar Q8_0 (4,28 GB) en una GPU de 12 GB con contexto de 32K cuando la fidelidad sea prioritaria.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Proporciona métricas de fidelidad de las cuantizaciones frente a la referencia BF16 GGUF:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,06 GB | 2,790621 | 30,01 % | 3,201127 | 21,18 % |
| IQ1_M | 1,13 GB | 1,837741 | 42,93 % | 2,014792 | 38,32 % |
| IQ2_XXS | 1,25 GB | 0,991356 | 59,08 % | 1,138719 | 55,83 % |
| IQ2_XS | 1,35 GB | 0,581805 | 68,42 % | 0,639814 | 66,99 % |
| IQ2_S | 1,42 GB | 0,491058 | 70,79 % | 0,539476 | 69,16 % |
| IQ2_M | 1,51 GB | 0,362293 | 74,77 % | 0,414050 | 72,99 % |
| Q2_K | 1,67 GB | 0,336552 | 76,05 % | 0,353277 | 75,66 % |
| IQ3_XXS | 1,67 GB | 0,223205 | 79,95 % | 0,230852 | 80,12 % |
| IQ3_S | 1,90 GB | 0,116309 | 85,41 % | 0,115448 | 85,91 % |
| IQ3_M | 1,96 GB | 0,113538 | 85,72 % | 0,107317 | 85,93 % |
| Q3_K_M | 2,08 GB | 0,109679 | 86,50 % | 0,107540 | 86,75 % |
| IQ4_XS | 2,27 GB | 0,040277 | 91,82 % | 0,036905 | 91,78 % |
| IQ4_NL | 2,38 GB | 0,037630 | 91,76 % | 0,036000 | 91,61 % |
| Q4_K_S | 2,38 GB | 0,037197 | 91,94 % | 0,037601 | 91,64 % |
| Q4_K_M | 2,50 GB | 0,034793 | 92,48 % | 0,031710 | 92,32 % |
| Q5_K_M | 2,89 GB | 0,014166 | 95,50 % | 0,012058 | 95,50 % |
| Q6_K | 3,31 GB | 0,005376 | 96,76 % | 0,005425 | 96,53 % |
| Q8_0 | 4,28 GB | 0,001742 | 98,22 % | 0,001975 | 98,19 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,06 GB (IQ1_S) y 4,28 GB (Q8_0) solo para los pesos; hay que añadir la memoria del contexto KV y, si se usa entrada multimodal, el fichero mmproj.
- GPU recomendadas: el autor indica que Q8_0 cabe en una GPU de 12 GB con contexto de 32K. No se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí; con Q4_K_M (2,50 GB) incluso en tarjetas de gama media, y con las cuantizaciones IQ1/IQ2 en equipos muy limitados en memoria.
- Opciones de despliegue: llama.cpp (llama-cli y llama-mtmd-cli con mmproj), con el soporte de GGUF y cuantizaciones imatrix de llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.
- Comando de inicio rápido documentado: `llama-cli -hf Xylolabs/Qwen3-VL-4B-Instruct-GGUF:Q4_K_M`, añadiendo `--mmproj mmproj-Qwen3-VL-4B-Instruct-Q8_0.gguf` (o BF16) para entrada multimodal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Nota |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-GGUF | 4,02B | no disponible | GGUF (18 cuantizaciones) | Apache 2.0 | Cuantizaciones imatrix con métricas de fidelidad publicadas |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | 4B | no disponible | no disponible | Apache 2.0 (según la publicación derivada) | Referencia BF16 frente a la que se miden las cuantizaciones |
| Otras alternativas de modelos VL de ~4B | no disponible | no disponible | no disponible | no disponible | No hay modelos comparables identificados en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; son los heredados del modelo base Qwen3-VL-4B-Instruct.
- Riesgo de alucinación: no se documenta; aplica el riesgo habitual de modelos generativos de texto, que las métricas de KL no miden.
- Limitación de idiomas: no disponible; el Hub no declara idiomas soportados.
- Comportamiento en cuantizaciones agresivas: en IQ1_S e IQ1_M la divergencia KL es alta (2,79 y 1,84 en WikiText-2) y el acuerdo top-1 cae al 30 % y 43 %; estas versiones no son adecuadas para tareas precisas.
- Licencia: Apache 2.0; deben revisarse también los ficheros LICENSE y NOTICE del repositorio, que el autor remite explícitamente.
- Tamaño del repositorio: 38,3 GB en total, por lo que conviene descargar solo la cuantización necesaria y no clonar el repositorio completo.
- Uso multimodal: requiere cargar el fichero mmproj adicional; sin él, el modelo no procesa imágenes.
- Advertencia de la model card: se recomienda IQ3_XXS en lugar de Q2_K por tener el mismo tamaño con una divergencia KL notablemente menor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guía de ejecución (Model Zoo de Xylolabs): https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de referencia de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg

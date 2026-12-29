# WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all

## Resumen

Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all es un artefacto de inferencia empaquetado en formato `.ninfer` (v3) derivado del modelo Qwen3.8-27B de 27.000 millones de parametros cuantizado en precision mixta a 3,5 bits por peso (receta GSQ-RCO), publicado por el usuario WaveCut. No es un modelo entrenado desde cero: es una conversion de los pesos GGUF publicados por ISTA-DASLab, combinada con el adaptador DFlash2 de z-lab y el proyector de vision en BF16, todo ello fusionado en un unico fichero de 15.017.456.896 bytes (13,99 GiB).

El artefacto resuelve un problema de despliegue concreto: ejecutar un modelo multimodal de 27B con una ventana de contexto de 262.144 tokens en tarjetas de consumo de NVIDIA (RTX 3090, RTX 4090, RTX 5090), con solo 10,95 GiB de pesos de texto residentes. Incorpora cabezal MTP (multi-token prediction) y un cabezal de propuestas para decodificacion especulativa, gestionados por el motor NInfer.

La relevancia ahora mismo es de nicho pero marcada: solo funciona en **NInfer-all**, un fork de NInfer mantenido por el propio autor (rama `master` de iamwavecut/ninfer-all), porque los formatos `gguf_*` no existen en NInfer upstream. Con 30.659 descargas y licencia Apache 2.0, es una pieza practica para quien quiera un modelo multimodal grande en GPU local, pero con una dependencia de motor muy especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas GDN (gated delta network), proyecciones de texto de 64 capas; cabezal MTP y adaptador DFlash2 como componentes auxiliares |
| Parametros totales | 27B (nominal del modelo base Qwen3.8-27B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Precision mixta (~3,5 bits/peso): IQ3_S, IQ3_XXS, IQ4_XS, Q4_K, IQ2_S, Q2_K, IQ2_XS, IQ2_XXS e IQ1_M por tensor; cabezal MTP en Q6_K; adaptador DFlash2 en Q8; torre de vision en BF16 con Q4/Q5/Q6/Q8 por grupo; controles GDN, normas, convolucion, `A_log` y `dt_bias` en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` v3 (un unico fichero de 15.017.456.896 bytes); derivado de GGUF, sin requantizacion (los bloques ggml se conservan byte a byte) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso de 64 capas con proyecciones de texto cuantizadas en bloque y capas GDN (gated delta network) que sustituyen parte de la atencion clasica. Los controles de las capas GDN (`A_log`, `dt_bias`, convolucion, normas) se restauran en BF16/FP32 siguiendo las convenciones del exportador de llama.cpp: cabeza de valores agrupada, parametrizacion `w` en lugar de `1 + w`, y `A_log` derivado de `-exp(A_log)`; la proyeccion de salida GDN conserva su orden de columnas almacenado y lee su entrada mediante una permutacion registrada.

Sobre ese esqueleto, el artefacto anade tres bloques funcionales: un cabezal MTP en Q6_K (prediccion del siguiente token, usado para decodificacion especulativa), un adaptador DFlash2 de z-lab cuantizado en Q8, y un cabezal de propuestas que reutiliza las filas Q4_K del cabezal de salida para los 131.072 tokens mas frecuentes del ranking de tokens de NInfer. La torre de vision es el proyector BF16 del lanzamiento oficial, con cuantizacion por grupos Q4/Q5/Q6/Q8. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni sobre fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto multimodal: pipeline `image-text-to-text` con torre de vision y proyector incluidos en el artefacto.
- Razonamiento y generacion de codigo propios del modelo base Qwen3.8-27B (no se detallan capacidades especificas en la documentacion del artefacto).
- Tool calling / function calling: soportado por plantilla de chat `qwen3_8.jinja` fijada por NInfer, que incluye formato de herramientas.
- Decodificacion especulativa mediante cabezal MTP y cabezal de propuestas sobre los 131.072 tokens mas frecuentes.
- Ventana de contexto de 262.144 tokens en una sola secuencia (`--max-context 262144`).
- Multilingue: no disponible en la informacion proporcionada.
- Capacidad de ahorro de memoria: 10,95 GiB de pesos de texto residentes sin contar vision ni drafters.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo procesa hasta 262.144 tokens en una sola secuencia, de modo que un manual tecnico completo con figuras, tablas escaneadas y texto puede entrar en un unico prompt sin trocear ni perder contexto global.
- Despliegue local en RTX 3090/4090/5090: con 10,95 GiB de pesos de texto residentes y ~3,5 bits por peso, el modelo cabe en GPU de consumo de 24 GB, lo que permite ejecutar un modelo de 27B multimodal sin infraestructura de datacenter.
- Generacion asistida con decodificacion especulativa: los cabezales MTP y de propuestas aceleran la generacion de secuencias largas (resumenes, traduccion de documentos), donde cada token verificado cuesta menos que en decodificacion autoregresiva pura.
- Extraccion estructurada sobre imagenes: gracias a tool calling y a la torre de vision, el modelo puede convertir capturas de pantalla o facturas en JSON con campos definidos, integrado en pipelines de ingestion de datos.
- Asistente de codigo sobre repositorios: la ventana de 262.144 tokens permite cargar varios ficheros de un proyecto pequeno en el contexto y responder preguntas de refactorizacion o depuracion con conocimiento transversal del codigo.
- Prototipado de agentes multi-paso: la combinacion de plantilla de chat con herramientas, contexto largo y motor NInfer con servidor HTTP (`ninfer serve`) permite levantar un endpoint local en `:8080` al que conectar un orquestador de agentes.
- Evaluacion comparativa de cuantizaciones: al conservar los bloques ggml byte a byte, el artefacto sirve para medir degradacion real de un Qwen3.8-27B a 3,5 bits frente al BF16 oficial en tareas de vision y texto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,95 GiB de pesos de texto residentes sin vision ni drafters; el fichero completo ocupa 13,99 GiB, por lo que una reserva de ~16-18 GiB de VRAM cubre pesos, adaptadores y margen de activaciones a contexto moderado. A 262.144 tokens de contexto el consumo de KV cache crece y no se especifica en la documentacion.
- GPU recomendadas: RTX 3090 y RTX 4090 (Ampere y Ada), RTX 5090 (Blackwell); el autor declara soporte desde Pascal hasta Blackwell, y para Pascal/Volta ofrece la imagen `cuda12.9`.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 5090 y cualquier tarjeta Ampere/Ada con 24 GB o mas; no hay datos para tarjetas de 16 GB.
- Driver y entorno: rama CUDA 13 del driver NVIDIA (580 o superior) y NVIDIA Container Toolkit si se usa Docker. Es posible desplegar con `docker run --gpus all` y la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4`, o con la imagen `cuda12.9` para Pascal y Volta.
- Opciones de despliegue: exclusivamente **NInfer-all** (rama `master` de iamwavecut/ninfer-all, commit `8706bfc0` o posterior). El NInfer upstream rechaza el fichero porque los formatos `gguf_*` solo existen en ese fork. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad de ejecucion |
|---|---|---|---|---|---|
| Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all | 27B (denso) | 262.144 | `.ninfer` v3 (3,5 bits/peso) | apache-2.0 | Solo NInfer-all (fork); imagen Docker `cuda13.4`/`cuda12.9` |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | 27B (denso) | no disponible | GGUF | no disponible | Motores GGUF compatibles (llama.cpp, etc.); es la fuente de pesos |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Adaptador de drafting usado por el artefacto |
| Qwen3.8-27B (modelo base) | 27B (denso) | no disponible | no disponible | no disponible | Requiere el runtime del proyecto Qwen |

## Limitaciones y advertencias

- Dependencia critica de motor: solo funciona en NInfer-all (rama `master`, desde el commit `8706bfc0`) y como `.ninfer` v3. Cualquier otro motor rechazara o no reconocera el fichero.
- Cuantizacion agresiva: 3,5 bits por peso con un tensor en IQ1_M y varios en IQ2_* suponen riesgo de degradacion en tareas sensibles a precision numerica; no hay benchmarks publicados que cuantifiquen esa perdida.
- Requiere driver de la rama CUDA 13 (580 o superior) salvo que se use la imagen `cuda12.9` para Pascal/Volta.
- No se documentan sesgos conocidos ni comportamientos de alucinacion del modelo base; asume las limitaciones estandar de un LLM multimodal de este tamano y de una cuantizacion por bloques.
- Idiomas soportados no detallados en el artefacto; la plantilla de chat fijada por NInfer (`qwen3_8.jinja`) condiciona el formato de las respuestas y herramientas.
- Consumo de VRAM a contexto largo sin especificar: la ventana de 262.144 tokens es funcional, pero la memoria de KV cache a esa longitud no esta publicada y puede superar los 24 GB de una GPU de consumo.
- El proyecto depende de financiacion del autor (sponsors), tal como el propio mantenedor indica en la model card, lo que supone un riesgo de continuidad del fork.
- No se detalla la composicion del modelo base ni si soporta tecnicas como thinking mode o audio.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Adaptador DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte de formatos GGUF: https://github.com/iamwavecut/ninfer-all/commit/8706bfc078bc35bd571494f9904217e9fbe11c41
- NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `ghcr.io/iamwavecut/ninfer-all:cuda12.9`
- Contacto del autor / patrocinio: https://selit.ski/#contact
- Articulos citados en las etiquetas (no verificados en la busqueda): arXiv:2604.18556 y arXiv:2605.00649

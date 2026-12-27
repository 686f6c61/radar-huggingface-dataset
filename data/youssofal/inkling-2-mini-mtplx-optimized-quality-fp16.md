# Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality-FP16

## Resumen

Inkling 2 Mini es un modelo de pesos abiertos de Thinking Machines Lab disenado para codigo, agentes y vision, publicado como Mixture-of-Experts de 26.400 millones de parametros totales con 3.400 millones activos por token. Esta ficha corresponde a un empaquetado de terceros (Youssofal) que redistribuye los pesos oficiales sin recuantizar, en un formato optimizado para ejecutarse con MTPLX sobre Apple Silicon de la generacion M1 y M2, con cuantizacion mixta y decodificacion especulativa mediante prediccion multi-token.

El paquete contiene 20,19 GB de pesos en safetensors y conserva la modalidad de vision (pipeline image-text-to-text), la ventana de contexto anunciada de hasta 1.048.576 tokens y el soporte de tool calling orientado a agentes. Su relevancia actual es que permite ejecutar un MoE de 26,4 B en Macs con 32 GB de memoria unificada (aunque muy justo) o de forma comoda desde 64 GB, sin depender de GPU NVIDIA ni de servidores en la nube.

Este es un optimizado de calidad: la atencion, la salida y la tabla de palabras se mantienen en 16 bits, mientras que los expertos conservan el formato original de Thinking Machines (20 capas en NVFP4 de 4 bits y las 4 ultimas en MXFP8 de 8 bits). Frente a los paquetes Bare Speed y Optimized Speed, ofrece la menor divergencia respecto a los pesos oficiales, con un KL medio de 0,0174 y un 95,7 % de coincidencia en el token top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con cabeza de borrador propia para prediccion multi-token (MTP) |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 mil millones |
| Longitud de contexto | Hasta 1.048.576 tokens (en MTPLX 2.13: 65.536 con 32 GB, 647.168 con 64 GB, 1.048.576 con 96 GB o mas) |
| Tipos de cuantizacion | Mixta: expertos en NVFP4 (4 bits) salvo las 4 ultimas capas en MXFP8 (8 bits); atencion, salida y tabla de palabras en 16 bits (FP16). Formatos de cuantizacion generales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; libreria mtplx; tamano del repositorio 20,2 GB |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE de 26,4 B de parametros con 3,4 B activos por token, acompanado de una cabeza de borrador independiente que permite decodificacion especulativa con prediccion multi-token (MTP). El modelo original esta publicado por Thinking Machines Lab y su proceso de entrenamiento completo (numero de tokens, composicion del dataset, uso de RLHF o DPO) no esta detallado en la informacion disponible.

Lo especifico de este paquete es la cuantizacion: no hay recuantizacion por parte del empaquetador, sino que se conservan los formatos originales con los que Thinking Machines libero los expertos (20 capas en NVFP4 y las 4 ultimas en MXFP8), y se mantienen en 16 bits la atencion, la salida y la tabla de palabras. El muestreo por defecto es el de Thinking Machines: temperatura 1.0, sin top-p ni top-k. La implementacion MTPLX aporta el soporte de decodificacion especulativa en macOS.

## Capacidades

- Generacion de texto conversacional con historial largo.
- Razonamiento y resolucion de problemas en varios pasos (multi-step reasoning).
- Generacion y depuracion de codigo, orientada a uso con asistentes como Claude Code, Codex, opencode, pi y hermes.
- Tool calling y function calling para flujos de agentes.
- Vision: el pipeline declarado es image-text-to-text, con lectura de capturas de pantalla (la model card indica que identifico el nombre y las cifras de un test fallido a partir de una captura).
- Modo de razonamiento con etiquetas think.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de decodificacion especulativa (MTP) en el runtime MTPLX.

## Casos de uso

- Asistente de programacion local en Mac: ejecutar el modelo con `mtplx start claude-code --model Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality-FP16` sobre una maquina Apple Silicon sin enviar el codigo a la nube, usando tool calling y contexto extendido.
- Flujos de agentes de codigo autonomos: con 3,4 B parametros activos y decodificacion especulativa MTP, es viable encadenar varias llamadas de herramientas (edicion de ficheros, ejecucion de tests) dentro de una misma sesion.
- Analisis de capturas y codigo: al aceptar imagen y texto, puede interpretar salidas de tests o interfaces de usuario fallidas y extraer datos concretos para proponer correcciones.
- Atencion al cliente con historial largo: en equipos de 64 GB o mas permite conversaciones de hasta 647.168 tokens, util para bases de conocimiento conversacionales donde no se puede tirar la historia.
- Refactorizacion de bases de codigo grandes: la ventana completa de 1.048.576 tokens en maquinas de 96 GB o mas permite cargar varios ficheros en una sola pasada sin trocear manualmente.
- Prototipado de agentes con API local: `mtplx serve` expone APIs compatibles con OpenAI y Anthropic en `127.0.0.1:8000`, lo que facilita sustituir un cliente en la nube por el modelo local durante desarrollo y pruebas.
- Investigacion y evaluacion offline: por su licencia Apache 2.0 y su comportamiento cercano a los pesos oficiales (95,7 % de coincidencia top-1), sirve para reproducir resultados en Mac sin acceso a GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye datos de fidelidad respecto a los pesos oficiales de Thinking Machines (prompt de 4.142 tokens, 256 posiciones, ruta de codigo de M1/M2):

| Paquete | Descarga | Expertos | Atencion, salida y tabla de palabras | KL medio | Top-1 coincidente |
|---|---:|---|---|---:|---:|
| Bare Speed FP16 | 16,02 GB | 4 bits (NVFP4) | 4 bits | 0,0292 | 94,1 % |
| Optimized Speed FP16 | 17,24 GB | 4 bits (NVFP4), una capa 8 bits (MXFP8) | 8 bits | 0,0155 | 96,1 % |
| Optimized Quality FP16 | 20,19 GB | Segun publicacion: 4 bits, las 4 ultimas capas 8 bits | 16 bits | 0,0174 | 95,7 % |

Medicion del 22 de noviembre de 2026, antes de un ajuste posterior de atencion y salida en Bare Speed y Optimized Speed. En esa fecha el paquete supero 6 de 6 pruebas pequenas de codigo. No hay datos de velocidad especificos para M1 o M2 con este paquete. No se han publicado puntuaciones de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: MTPLX indica 64 GB o mas para M1 y M2, y 32 GB como ajuste muy justo; los paquetes de menor tamano (Bare Speed u Optimized Speed FP16) son la opcion para 32 GB.
- Objetivo: Apple Silicon de generacion M1 y M2 (tags M1, M2, M1 Max, M1 Ultra, M2 Max, M2 Ultra, MacBook Pro, Mac Studio). Las versiones no FP16 del paquete estan orientadas a M3, M4 y M5.
- Requisitos de sistema: macOS 14 o superior y MTPLX 2.13 o posterior; en M1-M4 la model card recomienda 3.2 por un fallo de lectura de prompt en 3.0 y 3.1.
- Instalacion: `brew install youssofal/mtplx/mtplx`, `pip install mtplx` o la aplicacion de escritorio.
- Opciones de despliegue: `mtplx start <cliente>` y `mtplx serve --model Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality-FP16`, que expone APIs de OpenAI y Anthropic en `127.0.0.1:8000`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- VRAM, GPU NVIDIA, latencia y throughput: no disponibles. No se infiere el tamano del modelo a partir del recuento de parametros.
- Consumo de disco: 20,19 GB de descarga (repositorio de 20,2 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini MTPLX Optimized Quality FP16 (este paquete) | 26,4 B totales / 3,4 B activos | Hasta 1.048.576 tokens | 0,0174 KL medio, 95,7 % top-1 frente a oficiales | Apache 2.0 | Hugging Face, runtime MTPLX en macOS |
| Inkling 2 Mini MTPLX Optimized Speed FP16 | 26,4 B totales / 3,4 B activos | Hasta 1.048.576 tokens (segun memoria) | 0,0155 KL medio, 96,1 % top-1; 17,24 GB de descarga | Apache 2.0 | Hugging Face, runtime MTPLX |
| Inkling 2 Mini MTPLX Bare Speed FP16 | 26,4 B totales / 3,4 B activos | Hasta 1.048.576 tokens (segun memoria) | 0,0292 KL medio, 94,1 % top-1; 16,02 GB de descarga | Apache 2.0 | Hugging Face, runtime MTPLX |
| Qwen3.5 9B MTPLX Optimized Speed FP16 | 9 B (no disponible el detalle de activos) | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face, runtime MTPLX |
| Qwen4 35B-A3B MTPLX Bare Speed FP16 | 35 B (A3B indica 3 B activos) | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face, runtime MTPLX |

Los paquetes de la tabla son los que la propia model card propone como alternativas segun memoria disponible en la maquina.

## Limitaciones y advertencias

- Divergencia respecto a los pesos oficiales: aunque minima, no es nula (0,0174 de KL medio; 95,7 % de top-1 coincidente frente a los pesos oficiales en la prueba documentada).
- Sin mediciones de velocidad para M1 y M2: la model card indica explicitamente que aun no se ha medido este paquete en esas maquinas.
- Restricciones de memoria: con 32 GB el contexto util cae a 65.536 tokens frente a 1.048.576 en equipos de 96 GB o mas; en 32 GB el ajuste es calificado como muy justo.
- Requisito de software: MTPLX 2.13 o posterior (la model card recomienda 3.2 en M1-M4), macOS 14 o superior.
- Riesgo de alucinacion: no se han publicado tasas especificas en la informacion disponible; aplica el riesgo habitual en tareas de codigo y lectura de imagenes.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: licencia Apache 2.0 aplicable segun la model card; verificar el cumplimiento de atribucion y las condiciones del modelo base de Thinking Machines antes de uso comercial.
- Plataforma limitada: el paquete es una conversion para MLX y Apple Silicon, sin soporte documentado para vLLM, llama.cpp u Ollama.
- Idiomas: la informacion de la ficha no detalla los idiomas soportados, lo que dificulta evaluar su uso en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality-FP16
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- MTPLX: https://mtplx.com
- Pagina del modelo en MTPLX: https://mtplx.com/models/inkling-2-mini/
- Comparativa MTPLX: https://mtplx.com/compare/
- Paquete Bare Speed FP16: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16
- Paquete Optimized Speed FP16: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed-FP16
- Paquete Bare Speed: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed
- Paquete Optimized Speed: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed
- Qwen4 35B-A3B Bare Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Qwen3.5 9B Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16
- MiMo V2.6 Qwen 9B Optimized Speed: https://huggingface.co/Youssofal/MiMo-V2.6-Qwen-9B-MTPLX-Optimized-Speed
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

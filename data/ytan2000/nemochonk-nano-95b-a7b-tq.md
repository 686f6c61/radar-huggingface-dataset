# YTan2000/NemoChonk-Nano-95B-A7B-TQ

## Resumen

NemoChonk-Nano-95B-A7B-TQ es una version cuantizada del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario YTan2000 con el formato propietario TQ (TurboQuant) del runtime tqLLM. Se trata de un modelo de tipo Mixture of Experts (MoE) con 95.192.439.439 parametros totales y 7.000 millones activos por token, pensado para ejecutarse en una unica GPU NVIDIA de consumo mediante una compresion agresiva de pesos que reduce el repositorio a 77,2 GB y los ficheros de inferencia a unos 38 GB.

El problema que resuelve es el de servir un modelo MoE de casi 100.000 millones de parametros en hardware de gama alta para consumidores (RTX 3090, 24 GB de VRAM) sin depender de infraestructura de centro de datos, aplicando cuantizacion TurboQuant sobre los expertos y manteniendo el resto de pesos en Q6_K o NVFP4. Incluye un fichero opcional de decodificacion especulativa con la capa MTP (Multi-Token Prediction) del modelo original, que acelera la generacion entre un 16 % y un 32 % segun la carga.

Es relevante ahora porque demuestra una via practica de ejecucion de MoE de gran escala en una sola GPU de consumo con contexto de 32.768 tokens, aunque con una dependencia fuerte de un runtime concreto (tqLLM 3.6.0 o superior, solo Linux y NVIDIA) que rompe la compatibilidad con llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformador con capa MTP en el modelo base |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de ejecucion; el modelo base puede soportar mas, dato no disponible) |
| Tipos de cuantizacion | TurboQuant (tipo de tensor propietario de tqLLM) sobre expertos; Q6_K en `TQ_Compact`; NVFP4 en `TQ_Compact-NVFP4dense`; MXFP4 en el fichero de drafting MTP |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (cubierta por la licencia del modelo base de Mistral) |
| Formato de pesos | GGUF con tipos de tensor TurboQuant (no compatible con GGUF estandar) |

Ficheros del repositorio:

| Fichero | Tamano | Entrada | Drafting MTP |
|---|---|---|---|
| `NemoChonk-Nano-95B-A7B-TQ_Compact.gguf` | 38,0 GB (35,4 GiB) | Solo texto | No incluido |
| `NemoChonk-Nano-95B-A7B-TQ_Compact-NVFP4dense.gguf` | 37,3 GB (34,7 GiB) | Solo texto | No incluido |
| `NemoChonk-Nano-95B-A7B-TQ-MXFP4-MTP.gguf` | 1,87 GB (1,74 GiB) | - | Fichero de drafting opcional |

## Arquitectura y entrenamiento

El modelo es una adaptacion cuantizada del MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral, con 95.192 millones de parametros totales y 7.000 millones activos por token. La cuantizacion se aplica de forma selectiva: los expertos usan los tipos de tensor TurboQuant propios de tqLLM, mientras que el resto de pesos se mantiene en Q6_K en la variante `TQ_Compact` o en NVFP4 en la variante `TQ_Compact-NVFP4dense`. Ambas variantes contienen exactamente los mismos expertos.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada. La innovacion destacable es la combinacion de cuantizacion TurboQuant con la capa MTP del modelo original, que actua como modelo borrador para decodificacion especulativa: tqLLM usa el fichero de 1,87 GB para proponer tokens y los verifica con el modelo principal, reduciendo el coste por token generado. En pruebas con dos RTX 3090, el fichero de drafting elevo el rendimiento de 112 a 148 tok/s en codigo y de 112 a 130 tok/s en texto. La deriva medida frente a pesos no cuantizados en BF16 es de KL media 0,0047 en `TQ_Compact` y 0,0354 en la variante NVFP4.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo, con pruebas de velocidad especificas sobre Python.
- Decodificacion especulativa via capa MTP para acelerar la inferencia.
- API compatible con OpenAI Chat Completions en el servidor `tqserve` (`http://localhost:8080/v1`).
- Contexto de hasta 32.768 tokens en las configuraciones probadas.
- Procesamiento de documentos largos (probado con preguntas sobre textos de 9 a 18 mil tokens).
- Limite de concurrencia: el servidor responde una peticion cada vez con este modelo.
- Modo de presupuesto de VRAM (`--vram-budget`) para descargar capas a RAM del sistema.
- No incluye entrada multimodal: solo texto.

## Casos de uso

- **Asistente de codigo local**: el modelo puede integrarse en editores o flujos de desarrollo personal para autocompletar y responder preguntas sobre codigo Python en una estacion de trabajo con una RTX 3090, con 89-99 tok/s de escritura tras prompts de 2,8K y 20K tokens y deriva minimizada mediante la variante `TQ_Compact`.
- **Analisis de documentos extensos**: con contexto de 32.768 tokens y pruebas especificas sobre documentos de 9K-18K, es adecuado para responder preguntas sobre contratos, informes tecnicos o bases de codigo medianas sin trocear el contenido.
- **Servidor de chat con API OpenAI**: mediante `tqserve`, expone un endpoint compatible con el cliente de OpenAI, lo que permite conectarlo a aplicaciones existentes sin reescribir el cliente HTTP, siempre que se asuma la concurrencia de una peticion a la vez.
- **Inferencia con memoria limitada**: el flag `--vram-budget` (por ejemplo, 8192 MiB) permite ejecutar el modelo en GPUs con 8 o 10 GB de VRAM, descargando capas a RAM del sistema a cambio de latencia; util en portatiles gaming o equipos compartidos.
- **Prototipado de MoE a gran escala**: investigadores que quieran evaluar el comportamiento de un MoE de 95B-A7B sin alquilar A100/H100 pueden usar esta version como proxy cuantizado, con la cautela de que las respuestas pueden diferir del original.
- **Generacion acelerada en produccion interna**: combinando el fichero de drafting MTP con dos RTX 3090 (`--split layer`), se alcanzan 148 tok/s en codigo y 139 tok/s en preguntas sobre documentos largos, suficiente para asistentes internos con baja concurrencia.
- **Despliegue en contenedor**: la imagen `ytan2000/tqllm:latest` permite empaquetar el runtime y los pesos en un entorno reproducible para equipos con Linux y NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son mediciones internas del autor sobre deriva y velocidad en una RTX 3090:

| Fichero | Deriva (KL media, menor es mejor) | Mismo token top | Velocidad tras prompt de 2,8K / 20K |
|---|---:|---:|---:|
| `TQ_Compact` | 0,0047 | 98,0 % | 89,2 / 91,8 tok/s |
| `TQ_Compact-NVFP4dense` | 0,0354 | 93,5 % | 96,9 / 99,4 tok/s |

Impacto del fichero de drafting MTP (dos RTX 3090, tqLLM 3.7.0, `--split layer --context 32768 --np 1`, temperatura 0):

| Tarea | Sin MTP | Con MTP |
|---|---:|---:|
| Codigo, 4 prompts cortos | 112 tok/s | 148 tok/s |
| Texto, 4 prompts cortos | 112 tok/s | 130 tok/s |
| 5 preguntas sobre documentos de 9K a 18K tokens | 122 tok/s | 139 tok/s |

## Requisitos de hardware

- **VRAM estimada**: el fichero principal ocupa 38,0 GB (35,4 GiB) en disco; el ejemplo oficial usa `--vram-budget 8192` y `--vram-budget 10240`, lo que indica ejecucion viable en una RTX 3090 con 8-10 GB de VRAM dedicada descargando el resto a RAM del sistema. Para mantener todo en GPU se precisa una GPU con al menos 36-40 GB utiles o dos GPUs con `--split layer`.
- **GPU recomendadas**: RTX 3090 (probada oficialmente), configuraciones multi-GPU con dos RTX 3090, y por capacidad, A100/H100 si se quiere evitar el offloading a RAM.
- **Cabe en GPU de consumo**: si, en RTX 3090 con presupuesto de VRAM de 8-10 GB a 32K de contexto (con offloading a RAM del sistema).
- **Opciones de despliegue**: exclusivamente tqLLM 3.6.0 o superior para `TQ_Compact` y tqLLM 3.8.0 o superior para la variante NVFP4; servidor `tqserve` con API OpenAI; contenedor Docker `ytan2000/tqllm:latest`. No compatible con llama.cpp, Ollama ni LM Studio.
- **Latencia y throughput**: 89-99 tok/s en una RTX 3090 con prompts de 2,8K-20K; 112-148 tok/s con dos RTX 3090 y drafting MTP. Una peticion concurrente a la vez.
- **Sistema operativo**: Linux con GPU NVIDIA obligatoriamente.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la misma categoria (MoE de ~95B totales y ~7B activos en cuantizacion de consumo) en la informacion proporcionada. La referencia natural es el modelo base sin cuantizar `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del que esta version deriva:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YTan2000/NemoChonk-Nano-95B-A7B-TQ | 95,2B totales / 7B activos | 32.768 (configurado) | 89-148 tok/s segun configuracion | Mistral 5 Ecosystem Open-Weight | Hugging Face, runtime tqLLM |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 7B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face (mistralai) |

## Limitaciones y advertencias

- **Deriva por cuantizacion**: al ser una compresion, las respuestas pueden diferir del modelo original; la variante NVFP4 drifts mas (KL 0,0354 frente a 0,0047) y solo coincide en el 93,5 % de tokens top frente al 98,0 % de `TQ_Compact`. El propio autor recomienda usar el modelo original si cabe en el hardware.
- **Restriccion de runtime**: requiere tqLLM 3.6.0+ (3.8.0+ para NVFP4) sobre Linux y GPU NVIDIA. No funciona en llama.cpp, Ollama, LM Studio ni en GPUs AMD o Apple Silicon.
- **Concurrencia limitada**: el servidor atiende una peticion cada vez, lo que lo descarta para cargas de produccion con trafico simultaneo sin escalado horizontal.
- **Licencia**: la Mistral 5 Ecosystem Open-Weight License cubre esta version; hay que leerla antes de cualquier uso comercial. El modelo base es de Mistral y la cuantizacion no relaja las condiciones.
- **Idiomas**: no disponible; no hay confirmacion de cobertura multilingue en la informacion proporcionada.
- **Riesgo de alucinacion**: no hay evaluaciones publicadas de fidelidad factual; el contexto largo (9K-18K) en pruebas con MTP produjo cambios en la redaccion de todas las respuestas, senal de sensibilidad a la configuracion.
- **MTP no siempre acelera**: en pruebas del autor, un documento inventado de 19K tokens fue mas lento con MTP (104 tok/s sin, 79 tok/s con) y una de las cinco respuestas largas bajo de 149 a 140 tok/s.
- **Formato propietario**: los GGUF usan tipos de tensor TurboQuant, por lo que no son interoperables con el ecosistema GGUF estandar.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/NemoChonk-Nano-95B-A7B-TQ
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime tqLLM: https://github.com/turbo-tan/tqllm
- Instalacion de tqLLM: https://tqllm.com/install.sh
- Documentacion de licencia: `LICENSE.md` en el repositorio (licencia Mistral 5 Ecosystem Open-Weight)
- Contenedor: `ytan2000/tqllm:latest` (Docker Hub)

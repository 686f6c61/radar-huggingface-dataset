# nokkela-ai/Neutrino-2

## Resumen

Neutrino-2 es un modelo de razonamiento de 26.400 millones de parametros con arquitectura en bucle (looped), publicado por Fermion Research y redistribuido en este repositorio por nokkela-ai como copia independiente (fork) cuantizada. La innovacion principal es su compresion extrema: los pesos originales en 16 bits ocupan 52,14 GB y la release oficial 19,53 GB, pero esta version reduce el peso a 4,80 GB (10,87 veces menos que los pesos en 16 bits y 4,07 veces menos que la release oficial) manteniendo un 98,8% de la precision media en nueve benchmarks (86,97% frente a 88,01%).

El modelo esta construido sobre Inkling-2-Mini de Thinking Machines Lab y esta orientado a ejecucion local en hardware modesto, con enfasis declarado en Apple Silicon (MacBook Air de 16 GB sin ventilador) y GPUs NVIDIA. Incluye soporte de contexto de 131.072 tokens con su mecanismo Fermion-KV y una cabeza de decodificacion especulativa independiente de 131 MB. La licencia es la Fermion Community License 1.1, de tipo "other", no una licencia abierta estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura en bucle (looped); detalles internos de capas y atencion no disponibles |
| Parametros totales | 26.400 millones (26,4 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (con Fermion-KV; 6,3 GB de RAM en un MacBook Air de 16 GB) |
| Tipos de cuantizacion | Cuantizacion propietaria sub-2-bit con pesos empaquetados en formato propio; no se especifica el esquema numerico exacto |
| Idiomas soportados | en, zh, de, es, fr, ja, ru, sw, te, th, bn (11 idiomas) |
| Licencia | fermion-community-license-1.1 (tipo "other") |
| Formato de pesos | Formato propietario `.weights` (`neutrino-2-mac.weights` para Apple Silicon y `neutrino-2-server.weights` para NVIDIA); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

Neutrino-2 emplea una arquitectura en bucle (looped), en la que un bloque de capas se reutiliza iterativamente en lugar de apilar capas independientes, lo que permite un modelo de 26,4 B parametros con un coste de memoria muy reducido tras la cuantizacion. Sobre esa base, Fermion Research aplica un esquema de compresion propietario que lleva los pesos a 4,80 GB, un ratio de 10,87 veces respecto a los pesos FP16 y de 4,07 veces respecto a la release oficial de 19,53 GB. El modelo parte de Inkling-2-Mini de Thinking Machines Lab.

El sistema incluye dos componentes tecnicos adicionales: Fermion-KV, un mecanismo de gestion de cache KV que permite sostener 131.072 tokens de contexto en 6,3 GB de RAM, y una cabeza de decodificacion especulativa de 131 MB publicada por separado en `FermionResearch/Neutrino-2-Draft`, que eleva el rendimiento de decodificacion de 44,4 a 102,1 tok/s en un MacBook Air M5. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona etiquetas think para el modo de razonamiento, con un presupuesto de pensamiento de 30.000 tokens en las evaluaciones.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo de pensamiento (etiquetas think) y presupuesto de tokens configurable.
- Razonamiento matematico avanzado: 98,40% en MATH-500 y 96,36% en GSM8K.
- Generacion de codigo con ejecucion en sandbox durante la evaluacion: 93,29% en HumanEval+ y 76,19% en MBPP+.
- Soporte de tool calling / function calling: 78,06% en BFCL single-turn, por encima de la release oficial (76,13%).
- Capacidades multilingues evaluadas con MGSM en 11 idiomas (89,78%), con soporte declarado de ingles, chino, aleman, espanol, frances, japones, ruso, suajili, telugu, tailandes y bengali.
- Seguimiento de instrucciones con formato estricto (IFEval prompt-strict: 89,65%).
- Orientado a agentes locales: la model card menciona el agente open source Fermion Collider ejecutandose sobre el modelo.
- Contexto largo de hasta 131.072 tokens mediante Fermion-KV.
- Decodificacion especulativa mediante cabeza dedicada para acelerar la inferencia.

## Casos de uso

- Agentes locales en portatil: con 4,80 GB de pesos y 131.072 tokens de contexto en 6,3 GB de RAM, el modelo permite ejecutar agentes multi-paso con memoria de conversacion extensa en un MacBook Air de 16 GB sin ventilador, a mas de 100 tok/s con la cabeza especulativa.
- Asistente de programacion en el editor: su 93,29% en HumanEval+ y el soporte de tool calling (78,06% en BFCL) lo hacen adecuado para autocompletado, generacion de funciones y llamadas a herramientas desde un IDE local sin enviar codigo a la nube.
- Tutoria y resolucion de problemas matematicos: con 98,40% en MATH-500 y 96,36% en GSM8K, puede resolver ejercicios paso a paso con el modo de razonamiento activado y explicar el procedimiento en cualquiera de los 11 idiomas soportados.
- Atencion al cliente multilingue en el borde: el soporte de 11 idiomas y el contexto de 131K tokens permiten gestionar conversaciones multi-turno con historial largo e historial de pedidos en local, sin depender de APIs externas.
- Procesamiento de documentos largos: analisis de contratos, informes o expedientes de hasta 131.072 tokens con Fermion-KV, util en entornos con requisitos de privacidad donde los datos no pueden salir de la maquina.
- Despliegue en servidor con alta concurrencia: en una H100 alcanza 2.073 tok/s con batch 288, adecuado para servir a muchos usuarios simultaneos en un unico acelerador con un coste de memoria minimo.
- Evaluacion e investigacion en cuantizacion extrema: como referencia reproducible de compresion sub-2-bit con 98,8% de retencion, util para estudiar el compromiso entre tamano, precision y velocidad en modelos de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (11.689 prompts, presupuesto de pensamiento de 30.000 tokens, ejecucion en sandbox para HumanEval+ y MBPP+, IFEval prompt-strict):

| Benchmark | Neutrino-2 (4,80 GB) | Inkling-2-Mini (19,53 GB) | Retencion |
|---|---:|---:|---:|
| MATH-500 (500) | 98,40% | 98,40% | 100,0% |
| GSM8K (1.319) | 96,36% | 96,44% | 99,9% |
| HumanEval+ (164) | 93,29% | 92,68% | 100,7% |
| MGSM (11 idiomas, 2.750) | 89,78% | 89,38% | 100,4% |
| IFEval (prompt-strict, 541) | 89,65% | 92,98% | 96,4% |
| MMLU-Pro (2.000) | 82,20% | 84,05% | 97,8% |
| GPQA-Diamond (396) | 78,79% | 85,61% | 92,0% |
| BFCL (single-turn, 3.641) | 78,06% | 76,13% | 102,5% |
| MBPP+ (378) | 76,19% | 76,46% | 99,6% |
| Media | 86,97% | 88,01% | 98,8% |

Rendimiento en un MacBook Air M5 de 16 GB sin ventilador:

| Configuracion | Tamano | Decodificacion (tok/s) |
|---|---:|---:|
| Neutrino-2 con cabeza especulativa | 4,8 GB + 131 MB | 102,1 (80,5 en matematicas, picos de 150) |
| Neutrino-2 con Fermion-KV a 32K | 4,8 GB + 131 MB | 98,9 |
| Neutrino-2 sin cabeza | 4,8 GB | 44,4 |
| Neutrino-2 solo CPU | 4,8 GB | 17,3 |
| Bonsai 2.5 27B (PrismML Metal) | 6,0 GB | 16,2 |
| Gemma 4 12B (Metal) | 7,0 GB | 14,0 |

En NVIDIA H100: 2.073 tok/s con batch 288 en una sola GPU.

## Requisitos de hardware

- VRAM/RAM para inferencia: 4,80 GB de pesos; aproximadamente 6,3 GB de RAM con contexto de 131.072 tokens usando Fermion-KV.
- Apple Silicon: funciona en un MacBook Air de 16 GB (M5) sin ventilador a 102,1 tok/s con la cabeza especulativa; requiere macOS 26 o posterior.
- GPU NVIDIA: compatible con Linux (x86_64 o Arm64) y Windows 10/11 con GPU Turing o posterior; en H100 alcanza 2.073 tok/s con batch 288.
- CPU sola: 17,3 tok/s, viable para uso interactivo basico.
- Cabeza de decodificacion especulativa opcional: 131 MB adicionales, duplica con creces la velocidad de decodificacion (44,4 a 102,1 tok/s).
- Despliegue: el runtime oficial es `fermion-research` (`pip install -U fermion-research`, luego `fermion chat neutrino-2`), que descarga y verifica los SHA-256. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, ya que los pesos usan un formato propietario `.weights`.
- Latencia y throughput: los datos disponibles son de decodificacion (tok/s); no se publican cifras de latencia de primer token.

## Comparativa con modelos similares

Retencion frente a otras releases sub-2-bit:

| Modelo | Tamano | Retencion | Base de la medicion |
|---|---:|---:|---|
| Neutrino-2 | 4,8 GB | 98,8% | nueve benchmarks propios |
| Majorana-1 | 5,6 GB | 98,3% | nueve benchmarks propios |
| Bonsai 2.5 27B | 6,0 GB | 97,4% | reportado, suite de 16 benchmarks |
| Majorana-1S | 4,9 GB | 96,9% | reportado, 14 benchmarks |
| LookAtMyQuant v4 | 4,7 GB | 93,6% | nueve benchmarks propios |
| Loyal Pack-of-Pups | 16,1 GB | 92,0% | reportado, 7 benchmarks |
| Loyal-Puli 30B | 7,0 GB | 85,0% | reportado, 8 benchmarks |

Puntos de MMLU-Pro y GPQA-Diamond por GB:

| Modelo | Tamano | MMLU-Pro | GPQA-Diamond | Media | Puntos por GB |
|---|---:|---:|---:|---:|---:|
| Neutrino-2 | 4,8 GB | 82,2% | 78,8% | 80,5% | 16,8 |
| LookAtMyQuant v4 | 4,7 GB | 79,2% | 75,0% | 77,1% | 16,4 |
| Majorana-1 | 5,6 GB | 82,0% | 77,8% | 79,9% | 14,3 |
| Gemma 4 12B QAT | 7,0 GB | 77,2% | 78,8% | 78,0% | 11,2 |
| Qwen3.5-4B | 9,3 GB | 79,1% | 76,2% | 77,7% | 8,3 |
| Release oficial | 19,5 GB | 84,1% | 85,6% | 84,8% | 4,3 |
| Nemotron-3.5 30B NVFP4 | 21,6 GB | 81,9% | 75,4% | 78,7% | 3,6 |
| Mistral-Small-4 119B FP8 | 120,9 GB | 78,0% | 71,2% | 74,6% | 0,6 |

Las cifras de los modelos externos proceden de sus tarjetas o papers oficiales segun la model card. La licencia y la disponibilidad de esos modelos comparados no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision notable en razonamiento cientifico y de conocimiento: GPQA-Diamond cae un 8,0% respecto a la release oficial (78,79% frente a 85,61%) y MMLU-Pro un 2,2% (82,20% frente a 84,05%). Es el punto debil de la cuantizacion.
- IFEval baja a 89,65% frente a 92,98% de la release oficial: el seguimiento estricto de formato puede degradarse, relevante en pipelines que dependen de salidas estructuradas.
- Cuantizacion sub-2-bit propietaria: no hay safetensors ni GGUF, lo que limita la portabilidad a herramientas estandar (vLLM, llama.cpp, Ollama, TGI) y ata el despliegue al runtime `fermion-research`.
- Licencia `fermion-community-license-1.1` de tipo "other": no es una licencia open source estandar; las condiciones de uso comercial deben revisarse en `LICENSE.md` antes de llevarlo a produccion.
- Repositorio fork de nokkela-ai con 0 descargas y 0 likes en el momento de la consulta; el mantenimiento y las actualizaciones dependen del autor del fork y del repositorio original de Fermion Research.
- Riesgo de alucinacion inherente a los modelos de razonamiento con presupuesto de pensamiento de 30.000 tokens; la model card no documenta evaluaciones de calibracion ni de tasas de alucinacion.
- Sesgos conocidos: no se documentan en la informacion proporcionada. El rendimiento multilingue se ha evaluado solo en matematicas (MGSM); no hay datos de calidad en los 11 idiomas para otras tareas.
- Compatibilidad de plataforma restringida: Apple Silicon requiere macOS 26 o posterior; NVIDIA requiere GPU Turing o posterior.

## Enlaces

- Repositorio de este fork: https://huggingface.co/nokkela-ai/Neutrino-2
- Repositorio original: https://huggingface.co/FermionResearch/Neutrino-2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cabeza de decodificacion especulativa: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Post de lanzamiento: https://www.fermionresearch.com/research/neutrino-2/
- Banner del fork: https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
- Licencia: LICENSE.md (en el repositorio de Hugging Face)

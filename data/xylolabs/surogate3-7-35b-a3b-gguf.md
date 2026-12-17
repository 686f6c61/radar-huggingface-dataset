# Xylolabs/Surogate3.7-35B-A3B-GGUF

## Resumen

Surogate3.7-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Surogate3.7-35B-A3B, publicado por Xylolabs. El modelo base es un Mixture-of-Experts (MoE) de 35.505.251.456 parametros totales con aproximadamente 3B parametros activos por token, construido sobre Qwen3.5-35B-A3B-Base, orientado a tareas de agente, uso de herramientas y entrada imagen-texto a texto.

Este repositorio ofrece cuantizaciones listas para llama.cpp en CUDA, Metal o CPU, con calibracion mediante imatrix y sidecars para el proyector multimodal (mmproj). El modelo piensa por defecto (modo thinking activado) y puede desactivarse mediante `--chat-template-kwargs '{"enable_thinking":false}'`.

Es relevante porque permite ejecutar un MoE multimodal de ~35B en GPUs de consumo (24-32 GB) con cuantizaciones Q3_K_M o Q5_K_M a 64K de contexto, manteniendo una fidelidad respecto a BF16 documentada con metricas KL y top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, base Qwen3.5-35B-A3B-Base |
| Parametros totales | 35.505.251.456 (~35,5B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 32K en el ejemplo de llama-server; hasta 64K con 24-32 GB y 128K con 48 GB segun tabla del autor |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M (calibradas con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj F16/Q8_0 para vision |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal derivado de Qwen3.5-35B-A3B-Base, con 35,5B parametros totales y aproximadamente 3B activos por token. La variante GGUF mantiene la arquitectura del modelo original y anade un proyector multimodal (`mmproj`) para el pipeline image-text-to-text, gestionado por llama.cpp.

Xylolabs ha realizado la conversion a GGUF y la cuantizacion, usando un fichero imatrix (`Surogate3.7-35B-A3B.imatrix.gguf`, 384,36 MB) para calibrar las cuantizaciones de baja precision. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas concretas del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking por defecto (desactivable).
- Entrada multimodal imagen-texto a texto (pipeline image-text-to-text con mmproj).
- Soporte de agente y tool-use (etiquetas del repositorio: `agent`, `tool-use`).
- Conversacion multi-turno (`conversational`).
- Capacidades multilingues limitadas al ingles (`language: en`).
- Compatible con endpoints (`endpoints_compatible`).
- Ejecutable en llama.cpp con CUDA, Metal o CPU.

## Casos de uso

- Agentes autonomos con tool calling: el modelo esta etiquetado explicitamente para `agent` y `tool-use`, por lo que puede integrarse en bucles de razonamiento multi-paso que invocan funciones externas, con contexto de 32K-64K para mantener el historial de acciones.
- Asistentes con entrada de imagen: al soportar image-text-to-text con mmproj, puede usarse para describir capturas, extraer informacion de documentos escaneados o interpretar diagramas en flujos de atencion al usuario.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q3_K_M (17,15 GB) y Q5_K_M (25,35 GB) caben en GPUs de 24 GB y 32 GB respectivamente con 64K de contexto, habilitando asistentes locales sin dependencia de la nube.
- Generacion de codigo asistida en IDE local: con llama-server y 32K de contexto, puede servir como backend de autocompletado y explicacion de codigo en entornos con requisitos de privacidad.
- Procesamiento por lotes en CPU: al ofrecer builds GGUF para CPU, es viable ejecutar tareas de resumen o clasificacion en servidores sin GPU, aceptando la penalizacion de latencia.
- Chat conversacional multi-turno en ingles: el modelo esta marcado como `conversational` y soporta plantilla jinja con control de modo thinking, adecuado para asistentes tecnicos en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 frente a BF16 para cada cuantizacion, lo que permite elegir el punto de equilibrio precision/tamano en pipelines de investigacion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 (KL divergence y top-1 agreement) para cada cuantizacion:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 37,74 GB | 0,008751 | 96,27% | 0,004981 | 98,01% | 0,009760 | 96,43% |
| Xylolabs Q6_K | 29,21 GB | 0,012814 | 95,147% | 0,007485 | 97,519% | 0,014325 | 95,627% |
| Xylolabs Q5_K_M | 25,35 GB | 0,017372 | 94,181% | 0,010720 | 97,009% | 0,020506 | 94,775% |
| Xylolabs Q4_K_M | 21,71 GB | 0,036291 | 91,868% | 0,021849 | 95,066% | 0,044122 | 91,941% |
| Xylolabs IQ4_XS | 19,18 GB | 0,042241 | 91,049% | 0,025082 | 94,966% | 0,051119 | 91,667% |
| Xylolabs Q3_K_M | 17,15 GB | 0,061865 | 89,37% | 0,036577 | 93,92% | 0,078382 | 89,64% |
| Xylolabs IQ3_M | 15,81 GB | 0,101532 | 86,010% | 0,058655 | 92,038% | 0,123596 | 86,961% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la tabla del autor: 24 GB con Q3_K_M a 64K de contexto; 32 GB con Q5_K_M a 64K; 48 GB con Q8_0 a 128K.
- Tamanos de fichero por cuantizacion: IQ3_M 15,81 GB, Q3_K_M 17,15 GB, IQ4_XS 19,18 GB, Q4_K_M 21,71 GB, Q5_K_M 25,35 GB, Q6_K 29,21 GB, Q8_0 37,74 GB.
- Sidecars: `mmproj-Surogate3.7-35B-A3B-F16.gguf` y `mmproj-Surogate3.7-35B-A3B-Q8_0.gguf` (610,66 MB); imatrix 384,36 MB.
- GPU recomendadas: no especificadas por el autor. Por tamano de cuantizacion, Q3_K_M encaja en GPUs de 24 GB (p. ej. RTX 4090 o A5000) y Q5_K_M en GPUs de 32 GB; Q8_0 requiere ~48 GB (A6000, L40S, A100 80GB con holgura).
- Cabe en GPU de consumo: si, con cuantizaciones Q3_K_M o IQ4_XS en tarjetas de 24 GB, dejando margen para el contexto y el proyector multimodal.
- Opciones de despliegue: llama.cpp (llama-server) en CUDA, Metal o CPU; requiere commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. Existen tambien conversiones MLX (4-bit y 8-bit) y para Tenstorrent Tensix publicadas por Xylolabs.
- Ejemplo de arranque: `llama-server -m Surogate3.7-35B-A3B-Q4_K_M.gguf --mmproj mmproj-Surogate3.7-35B-A3B-F16.gguf --jinja -ngl 99 -c 32768 --temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Surogate3.7-35B-A3B (GGUF, Xylolabs) | 35,5B totales / ~3B activos | 32K-128K segun VRAM | Apache 2.0 | MoE multimodal, cuantizaciones con imatrix y metricas KL publicadas |
| Surogate3.7-35B-A3B (GGUF, prithivMLmods) | 35,5B totales / ~3B activos | no disponible | Apache 2.0 (heredada) | Conversion alternativa del mismo modelo base |
| Surogate3.7-35B-A3B (GGUF, mradermacher) | 35,5B totales / ~3B activos | no disponible | Apache 2.0 (heredada) | Conversion alternativa del mismo modelo base |
| Qwen3.5-35B-A3B-Base | 35B / ~3B activos | no disponible | no disponible | Modelo base sobre el que se construye Surogate3.7 |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: como todo LLM, puede generar contenido incorrecto; no se han publicado evaluaciones especificas de factualidad.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Modo thinking activado por defecto: si no se desactiva explicitamente, las respuestas incluyen razonamiento previo, lo que incrementa tokens y latencia.
- Perdida de precision en cuantizaciones bajas: IQ3_M y Q3_K_M reducen el top-1 a ~86-89% frente a BF16, con KL mas alta; para tareas sensibles conviene Q5_K_M o superior.
- Contexto efectivo dependiente de VRAM: 128K solo es viable con 48 GB o mas; en 24 GB el contexto recomendado es 64K.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-35B-A3B-Base, no detalladas en la informacion proporcionada.
- Requiere una version concreta de llama.cpp o posterior; versiones antiguas pueden no soportar el modelo o el proyector multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Repositorio de Xylolabs en GitHub (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Xylolabs en Hugging Face: https://huggingface.co/Xylolabs
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix
- Conversion alternativa (prithivMLmods): https://huggingface.co/prithivMLmods/Surogate3.7-35B-A3B-GGUF
- Conversion alternativa (mradermacher): https://huggingface.co/mradermacher/Surogate3.7-35B-A3B-GGUF

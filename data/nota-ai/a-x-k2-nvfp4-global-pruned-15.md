# nota-ai/A.X-K2-NVFP4-Global-Pruned-15

## Resumen

A.X-K2-NVFP4-Global-Pruned-15 es una variante podada del modelo A.X K2 de SK Telecom, publicada por Nota Inc. (nota-ai). Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 590.205.111.296 parametros totales, cuantizado en NVFP4 (8 bits con block scaling) y al que se le ha aplicado una poda no uniforme de expertos enrutados: se elimina el 15 % de los expertos, pasando de 15.360 a 13.056 expertos enrutados (entre 192 y 232 por capa, manteniendo los 256 en las dos primeras y dos ultimas capas MoE; la capa 0 es densa).

El modelo base es skt/A.X-K2-NVFP4, un modelo de SK Telecom desarrollado en el marco del proyecto AI for All del gobierno de Corea del Sur (NIPA). La poda reduce el checkpoint de 371 GiB a 318 GiB (14,3 % menos) manteniendo practicamente intacta la calidad en tareas de instrucciones y agentes, y mejorando el throughput de salida un 5,6 % a concurrencia 64 sobre 4 x B200 con TP4.

Es relevante porque demuestra que la poda de expertos en MoE de gran escala puede reducir coste de servicio (memoria y latencia P99) sin degradar de forma significativa las capacidades, y porque se distribuye con licencia Apache 2.0 y con un parche especifico para vLLM 0.29.0 que anade soporte para conteos de expertos por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion MLA, cuantizacion NVFP4 (compressed-tensors) |
| Parametros totales | 590.205.111.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base usa max generacion de 32.768 tokens en thinking mode) |
| Tipos de cuantizacion | NVFP4 (8-bit, compressed-tensors) |
| Idiomas soportados | en, ko, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con atencion MLA (Multi-head Latent Attention), segun se deduce de los backends soportados (FLASHINFER_MLA_SPARSE) y del parser de razonamiento deepseek_v3 empleado en el servicio. El modelo base fue entrenado por SK Telecom y posteriormente cuantizado a NVFP4; Nota Inc. aplica sobre esa version una poda no uniforme de expertos enrutados que elimina el 15 % de ellos (de 15.360 a 13.056), manteniendo intactas las dos primeras y las dos ultimas capas MoE con 256 expertos cada una y dejando la capa 0 densa. El router se recorta en consecuencia y el resto de pesos no se modifica.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF/DPO. Los datasets declarados en la model card son nvidia/Nemotron-CC-v2.1, nvidia/Nemotron-Pretraining-Code-v2 y HuggingFaceFW/fineweb-2, que corresponden al modelo base. La innovacion tecnica destacable es la poda selectiva por capas con criterio global y el soporte de conteos de expertos por capa en vLLM mediante un parche propio, ademas de un fichero de tacticas de autotuning para FlashInfer en B200 con CUDA 13.0.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, coreano, chino, japones y espanol.
- Razonamiento en modo thinking (parser deepseek_v3, hasta 32.768 tokens de generacion en la evaluacion).
- Tool calling y function calling (parser hermes, --enable-auto-tool-choice en vLLM).
- Comportamiento agentico multi-paso, evaluado con BFCL v4 y TelAgentBench Action.
- Seguimiento de instrucciones complejas, evaluado con IFBench y TelAgentBench IF.
- Capacidades multilingues centradas en coreano e ingles, con soporte adicional de chino, japones y espanol.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en coreano e ingles: el modelo mantiene conversaciones de tres turnos con seguimiento estricto de instrucciones (81,31 en TelAgentBench IF), adecuado para flujos de soporte telco o servicios publicos.
- Agentes de accion con tool calling: con BFCL v4 en 73,89 y soporte de function calling via parser hermes, puede orquestar llamadas a APIs en pipelines de automatizacion.
- Servicio de inferencia a gran escala: el checkpoint de 318 GiB cabe en 4 x B200 con TP4 y expert parallel, con 749 tok/s de salida a concurrencia 64, lo que permite atender cargas de produccion con menor coste que el modelo sin podar.
- Resumen de documentos largos: con entradas de 16K tokens y salidas de 1K en las pruebas de serving, es viable para resumen de documentacion tecnica o legal en varios idiomas.
- Razonamiento asistido con thinking mode: util para tareas de analisis que requieren cadenas de razonamiento largas (hasta 32.768 tokens), como depuracion de codigo o analisis de incidencias.
- Despliegue soberano en Corea del Sur: el modelo forma parte del proyecto AI for All y su licencia Apache 2.0 facilita su integracion en servicios publicos y empresariales sin restricciones de uso comercial.
- Evaluacion comparativa de tecnicas de poda: sirve como referencia para investigadores que quieran medir el impacto de la poda de expertos en MoE de gran escala.

## Benchmarks y rendimiento

Resultados publicados por Nota Inc. sobre 4 x B200 (TP4 + expert parallel), thinking mode, max generacion 32.768 tokens, temperatura 0,9 y top-p 0,95 (BFCL con temperatura 0,001):

| Benchmark | Antes de poda | Despues de poda | Delta |
|---|---|---|---|
| IFBench (ingles) | 72,50 | 74,83 | +2,33 |
| TelAgentBench IF (coreano) | 81,27 | 81,31 | +0,04 |
| TelAgentBench Action (coreano) | 63,54 | 63,41 | -0,13 |
| BFCL v4 (ingles) | 75,33 | 73,89 | -1,44 |

Rendimiento de serving (vllm bench serve, entrada 16K tokens, salida 1K, prefix caching off, B200 x 4):

| Concurrencia | Output tok/s | TTFT P50 (ms) | TTFT P99 (ms) | TPOT P50 (ms) | TPOT P99 (ms) |
|---|---|---|---|---|---|
| 32 | 669,5 → 676,3 (+1,0 %) | 6.464 → 5.665 (+12,4 %) | 25.872 → 25.866 (+0,0 %) | 41,43 → 41,69 (-0,6 %) | 46,76 → 46,27 (+1,0 %) |
| 64 | 709,8 → 749,4 (+5,6 %) | 18.625 → 15.433 (+17,1 %) | 78.535 → 75.128 (+4,3 %) | 59,52 → 59,46 (+0,1 %) | 76,96 → 60,97 (+20,8 %) |

A concurrencia 1-16 el throughput de salida es equivalente al modelo base (entre -0,2 % y +0,6 %).

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 318 GiB, por lo que la inferencia requiere al menos ese espacio agregado en GPU (no cabe en una sola GPU consumer).
- GPU recomendadas: 4 x NVIDIA B200 con tensor parallel 4 y expert parallel, configuracion probada por el autor. Tambien se ha validado con vLLM 0.29.0, torch 2.13.0, flashinfer-python 0.6.18, CUDA 13.0 y Python 3.12.
- GPU consumer: no cabe en ninguna GPU consumer actual por el tamano del checkpoint.
- Despliegue: vLLM 0.29.0 con el parche incluido en la carpeta patch/ (anade soporte A.X K2 y conteos de expertos por capa). Backend de atencion FLASHINFER_MLA_SPARSE, parser de razonamiento deepseek_v3, tool call parser hermes.
- Variables de entorno relevantes: AXK2_MOE_TACTICS_FILE, VLLM_FLASHINFER_AUTOTUNE_SKIP_OPS y VLLM_FLASHINFER_AUTOTUNE_CACHE_DIR; las tacticas solo aplican a B200 con CUDA 13.0 y flashinfer 0.6.18.
- --max-num-seqs debe ser multiplo de 8 para que se usen las CUDA graphs de decodificacion.
- Latencia y throughput: 749,4 tok/s de salida a concurrencia 64, TTFT P50 de 15.433 ms y TPOT P99 de 60,97 ms en la configuracion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| A.X-K2-NVFP4-Global-Pruned-15 | 590,2 B (MoE podado) | no disponible | Apache 2.0 | Hugging Face, vLLM con parche | 318 GiB, 13.056 expertos enrutados |
| skt/A.X-K2-NVFP4 (base) | no disponible | no disponible | Apache 2.0 | Hugging Face | 371 GiB, 15.360 expertos enrutados, referencia de calidad |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La poda elimina el 15 % de los expertos enrutados; aunque las metricas publicadas muestran una degradacion pequena, puede haber perdida de calidad en dominios no cubiertos por los benchmarks (por ejemplo, tareas de codigo o matematicas no evaluadas).
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan medidas especificas de mitigacion.
- El modelo solo declara soporte para en, ko, zh, ja y es; el rendimiento en idiomas no listados no esta garantizado.
- La longitud de contexto no se especifica en la informacion disponible; el modelo base usa 32.768 tokens de generacion en thinking mode, pero la ventana de entrada no se detalla.
- El parche de vLLM y el fichero de tacticas estan validados solo para B200 con CUDA 13.0, flashinfer 0.6.18 y nvidia-cudnn-frontend 1.31.0; en otros entornos hay que omitir las variables de tacticas.
- El autor indica que para uso comercial de los componentes comprimidos y optimizados por Nota conviene contactar con contact@nota.ai, aunque la licencia del modelo es Apache 2.0.
- El modelo no debe usarse de forma que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nota-ai/A.X-K2-NVFP4-Global-Pruned-15
- Modelo base: https://huggingface.co/skt/A.X-K2-NVFP4
- Repositorio tecnico de A.X K2: https://github.com/SKT-AI/A.X-K2
- Informe tecnico A.X K2: https://github.com/SKT-AI/A.X-K2/blob/main/A_X_K2_Tech_Report.pdf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto de Nota Inc.: contact@nota.ai

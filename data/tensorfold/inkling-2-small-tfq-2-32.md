# TensorFold/Inkling-2-Small-TFQ-2.32

## Resumen

Inkling-2-Small-TFQ-2.32 es un checkpoint cuantizado del modelo thinkingmachines/Inkling-2-Small, un transformer de tipo Mixture of Experts (MoE) de 587B parametros totales con 48 capas y 384 expertos enrutados por capa. Lo publica TensorFold, un proyecto que desarrolla el formato de cuantizacion TFQ (TensorFold Quantization), y aplica aqui su variante TFP6 con precision efectiva de 2.32 bits por peso (bpw). El resultado es un modelo que ocupa 175.32 GiB en disco, lo que permite ejecutarlo en configuraciones de 2 GPUs de 96 GB, una MI300X de 192 GB o un Mac Studio con 192 GB o mas de memoria unificada.

El problema que resuelve es claro: el checkpoint base en MXFP8 ocupa aproximadamente 366 GiB, lo que lo hace inaccesible para la mayoria de infraestructuras. Esta version reduce el espacio a 3.4 veces menos que la version BF16 y 2.1 veces menos que MXFP8, manteniendo una fidelidad alta respecto al modelo original: KL de 0.008909 sobre tokens de asistente y una tasa de acuerdo Top-1 del 97.49% frente al checkpoint MXFP8 de referencia.

Es relevante ahora porque demuestra que la cuantizacion agresiva por debajo de 3 bpw puede aplicarse a modelos MoE de gran escala preservando la calidad conversacional y de generacion de codigo, con soporte para ejecucion nativa en int8 sin tablas de consulta (LUT) y aceleracion en Apple Silicon, CUDA y ROCm. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 384 expertos enrutados por capa, H = 4608, I = 2304) |
| Parametros totales | 6.982.299.648 (segun safetensors del repo) / 587B declarados en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFP6 zero-LUT (2.3187 bpw promedio, rango 2.0-4.5 bpw); ejecucion A8 (int8) y A16 (BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + shards TFP6 (`.tffp6`), MTP en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas, 384 expertos enrutados por capa y dimensiones H = 4608 e I = 2304, con un vocabulario activo de 200.058 tokens y `final_logit_softcapping = 30.0`. Incluye una cabeza opcional de decodificacion especulativa MTP (Multi-Token Prediction) de 3.19 GiB. Esta version cuantizada no reentrena el modelo: parte del checkpoint nativo MXFP8 de thinkingmachines/Inkling-2-Small y cuantiza exclusivamente las 55.296 matrices MoE enrutadas (48 capas x 384 expertos x {gate, up, down}), dejando intactos los tensores no-MoE (13.01 GiB) y la cabeza MTP.

El metodo de cuantizacion combina una asignacion de tasas MCKP con Jacobiano SwiGLU temperado (power = 0.75, suelo estricto de 2.0 bpw, techo de 4.5 bpw, promedio 2.3187 bpw) y una cuantizacion secuencial en dos etapas con Hessian-LDLQ-H ponderado por w² por experto, calibrado con 786.432 tokens (384 secuencias de 2048). La distribucion de bits es: capa 0 a 3.5 bpw, capas 1-5 a 2.5 bpw, capas 6-39 a 2.25 bpw y capas 40-47 a 2.35 bpw. El formato TFP6 decodifica directamente a int8 firmado sin LUT y soporta ejecucion con activaciones int8 mediante Hadamard 128x128 (`tfp6_a8`) o con activaciones BF16 (`tfp6_a16`). Los 48 shards estan verificados con XXH64.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Generacion de codigo: el checkpoint se evaluo especificamente en dominios de chat, codigo, matematicas, prosa y llamadas a herramientas.
- Razonamiento matematico y resolucion de problemas (dominio de evaluacion explicito).
- Soporte de tool calling / function calling (dominio de evaluacion explicito).
- Procesamiento image-text-to-text segun el pipeline declarado en el repo.
- Decodificacion especulativa opcional mediante la cabeza MTP incluida.
- Ejecucion nativa int8 sin tablas de consulta (zero-LUT) con aceleracion en Apple Silicon, CUDA y ROCm.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en produccion: el modelo cubre generacion y completado de codigo con fidelidad medida frente al original (Top-1 97.49% en tokens de asistente), y su footprint de 172 GiB permite desplegarlo en un nodo de 2 GPUs de 96 GB sin degradar la calidad respecto al checkpoint MXFP8.
- Atencion al cliente automatizada: el modelo esta entrenado y evaluado en conversacion multi-turno, y el soporte de tool calling permite integrarlo con sistemas de ticketing, consulta de pedidos y escalado a agentes humanos.
- Agentes con razonamiento multi-paso: la cabeza MTP opcional acelera la decodificacion especulativa, lo que reduce la latencia en bucles de agente donde se encadenan varias llamadas al modelo con tool calling.
- Despliegue en estaciones de trabajo Apple Silicon: con 172.11 GiB de footprint cabe en un Mac Studio de 192 GB o 256 GB, permitiendo desarrollo y pruebas locales de un modelo de 587B sin infraestructura de centro de datos.
- Analisis de documentos con imagen y texto: el pipeline image-text-to-text permite procesar capturas, formularios escaneados o diagramas junto con instrucciones textuales en un mismo flujo.
- Evaluacion e investigacion de cuantizacion: el checkpoint incluye metricas detalladas de KL, acuerdo Top-1/Top-5 y estabilidad de parada, lo que lo convierte en una referencia para estudiar el impacto de cuantizaciones sub-3 bpw en modelos MoE de gran escala.
- Servicio de inferencia en una sola MI300X: con 192 GB de VRAM y 172.11 GiB de modelo, un unico acelerador AMD puede servir el modelo con margen para KV cache, simplificando el despliegue frente a configuraciones multi-GPU.

## Benchmarks y rendimiento

Evaluacion sobre 50 secuencias de 2048 tokens (102.350 predicciones next-token, incluyendo 46.262 tokens de asistente) en cinco dominios retenidos, comparando log-probabilidades FP64 sobre el vocabulario completo de 200.058 tokens contra el checkpoint MXFP8 de referencia:

| Ruta de ejecucion | Slice | KL | Rev-KL | Top-1 | Top-5 | PPL gold → cand (Δ%) |
|---|---|---:|---:|---:|---:|---:|
| tfp6_a8 (normativa) | Tokens de asistente (46.262) | 0.008909 | 0.009550 | 97.49% | 99.987% | 1.8512 → 1.8581 (+0.373%) |
| tfp6_a16 (act. BF16) | Tokens de asistente (46.262) | 0.009006 | 0.009837 | 97.50% | 99.983% | 1.8512 → 1.8582 (+0.380%) |
| tfp6_a8 (normativa) | Todos los tokens (102.350) | 0.031075 | 0.035630 | 95.67% | no disponible | no disponible |

Paradas prematuras: 0 sobre 46.262 tokens evaluados (0.000%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 172.11 GiB para el modelo base sin MTP; 175.32 GiB incluyendo la cabeza MTP.
- Configuraciones compatibles: 2 GPUs de 96 GB (RTX PRO 6000, H100 94GB, B200) con 16.7-19.9 GiB de margen para KV cache; 1 AMD MI300X de 192 GB; 4 GPUs de 48 GB; 8 GPUs de 24 GB.
- Apple Silicon: Mac Studio de 192 GB, 256 GB o 512 GB, con 16-336 GiB de margen para KV cache en memoria unificada.
- No cabe en GPUs consumer individuales (RTX 4090 de 24 GB, etc.); requiere al menos 8 GPUs de 24 GB en configuracion multi-GPU.
- Opciones de despliegue: el repo usa el runtime TFQ (`tfq3-inspect` para verificacion) y el formato TFP6 con ejecucion int8 nativa; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La cabeza MTP permite decodificacion especulativa que puede reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Small-TFQ-2.32 | 587B (MoE, 48 capas, 384 expertos) | no disponible | TFP6 2.32 bpw, 172.11 GiB | Apache-2.0 | safetensors + .tffp6 |
| thinkingmachines/Inkling-2-Small (MXFP8) | 587B (MoE) | no disponible | MXFP8, ~366 GiB | Apache-2.0 | safetensors |
| thinkingmachines/Inkling-2-Small (BF16) | 587B (MoE) | no disponible | BF16, ~587B en BF16 | Apache-2.0 | safetensors |

No se dispone de informacion sobre otros modelos de la misma categoria con los que comparar parametros de rendimiento estandar (MMLU, HumanEval, GSM8K).

## Limitaciones y advertencias

- El campo `inference: false` en la model card indica que el repo no esta pensado para inferencia directa con las herramientas estandar de Hugging Face; requiere el runtime TFQ.
- Existe una discrepancia entre los parametros declarados en la model card (587B) y los parametros totales en safetensors (6.982.299.648); conviene verificar el conteo real antes de dimensionar infraestructura.
- La cuantizacion a 2.32 bpw introduce una degradacion medible: KL de 0.008909 y perdida de acuerdo Top-1 del 2.51% en tokens de asistente respecto al checkpoint MXFP8. En todos los tokens el acuerdo Top-1 baja al 95.67%.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingue; el uso en produccion fuera del ingles deberia validarse empiricamente.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de factualidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Thinking Machines y conviene revisar las condiciones del modelo original.
- El requisito de 172 GiB de VRAM limita el despliegue a infraestructura de gama alta; no es viable en GPUs consumer individuales.
- La longitud de contexto no esta documentada, lo que impide planificar cargas con ventanas largas sin pruebas previas.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Licencia: https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32/blob/main/LICENSE

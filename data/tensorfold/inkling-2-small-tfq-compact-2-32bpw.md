# TensorFold/Inkling-2-Small-TFQ-Compact-2.32bpw

## Resumen

Inkling-2-Small-TFQ-Compact-2.32bpw es una cuantizacion de precision ultra-baja del modelo thinkingmachines/Inkling-2-Small, un transformer de mezcla de expertos (MoE) de 587.000 millones de parametros desarrollado por Thinking Machines. La version original emplea 48 capas, 384 expertos enrutados por capa y una cabeza de decodificacion especulativa MTP opcional. El checkpoint que nos ocupa, publicado por TensorFold, aplica su formato propietario TFQ (TFP6 con decodificacion nativa a int8 sin tablas de consulta) para comprimir el modelo hasta 2,32 bits por peso de media, reduciendo el peso en disco de los aproximadamente 366 GiB del checkpoint MXFP8 original a 175,32 GiB.

El interes de esta ficha radica en que demuestra que un modelo de casi 600.000 millones de parametros puede ejecutarse en hardware de gama alta pero no excesivamente especializado: dos GPUs de 96 GB, una AMD MI300X de 192 GB o un Mac Studio con memoria unificada de 192 GB o superior. La cuantizacion solo afecta a las matrices MoE (55.296 tensores), manteniendo intactos los tensores no-MoE (13,01 GiB) y la cabeza MTP (3,19 GiB).

La relevancia actual es doble: por un lado, valida tecnicas de cuantizacion post-entrenamiento basadas en Hessian y asignacion de tasas por programacion entera (MCKP) con resultados de fidelidad medidos en KL de cola completa; por otro, abre la puerta a desplegar modelos de escala frontera en entornos con VRAM limitada, algo historicamente reservado a clusters de 8 GPUs. La licencia Apache-2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 384 expertos enrutados por capa, H = 4608, I = 2304) |
| Parametros totales | 6.982.299.648.000 (6,98 B) segun safetensors; el autor declara 587B en la model card |
| Parametros activos | No disponible (MoE, numero de expertos activos por token no especificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TFQ TFP6 (2,32 bpw medio, rango 2,0-4,5 bpw; suelo estricto 2,0 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards MoE en `.tffp6` + shards no-MoE en safetensors + `mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas, 384 expertos enrutados por capa, dimension oculta H = 4608, dimension intermedia I = 2304 y un vocabulario activo de 200.058 tokens. Incorpora un softcapping de logits final de 30,0 y una cabeza opcional de decodificacion especulativa MTP (Multi-Token Prediction) de 3,19 GiB. La arquitectura exacta del enrutador y el numero de expertos activos por token no se detallan en la informacion disponible.

La cuantizacion aplicada por TensorFold es un proceso secuencial en dos etapas con calibracion. Se usan 384 x 2048 = 786.432 tokens de calibracion y se calculan matrices Hessian ponderadas por w²: una etapa 1 sobre H_up y una etapa 2 tras la cuantizacion sobre H_down, con dos pasadas de pulido de coordenadas (`--polish --polish-su --polish-sv --share-su-groups`). La asignacion de tasas de bits por experto se realiza mediante MCKP con jacobiano SwiGLU atemperado (power = 0,75, mediana del 10 %, suelo estricto de 2,0 bpw y techo de 4,5 bpw), resultando en una media de 2,3187 bpw. El reparto por capas es: L00 a 3,5 bpw, L01-L05 a 2,5 bpw, L06-L39 a 2,25 bpw y L40-L47 a 2,35 bpw. El formato TFP6 decodifica directamente a int8 sin tablas de consulta (zero-LUT) y soporta ejecucion con activaciones int8 mediante Hadamard 128x128 (`tfp6_a8`) o con activaciones BF16 (`tfp6_a16`).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion y razonamiento sobre codigo (tag `coding` en el modelo).
- Razonamiento matematico.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que implica capacidad multimodal de entrada.
- Soporte de tool calling y function calling (la evaluacion incluye un dominio especifico de tool calls).
- Razonamiento multi-paso y uso como agente (la evaluacion cubre dominios de chat, codigo, matematicas, prosa y tool calls).
- Decodificacion especulativa mediante cabeza MTP opcional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de largo recorrido: el modelo puede mantener dialogos multi-turno con contexto amplio y tool calling, adecuado para atencion al cliente automatizada donde se requiere consultar sistemas externos y mantener coherencia entre turnos.
- Generacion de codigo en produccion: con soporte de function calling y un dominio de evaluacion especifico de codigo, puede integrarse en pipelines de CI/CD para autocompletado, revision de parches o generacion de tests, siempre que el presupuesto de VRAM permita el despliegue en 2x96 GB.
- Agentes autonomos multi-paso: la combinacion de tool calling, razonamiento y contexto largo permite orquestar tareas que requieren varias llamadas a APIs y verificacion intermedia de resultados.
- Analisis de documentos con imagen y texto: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales para extraccion de datos estructurados.
- Razonamiento matematico asistido: util para tutoria, verificacion de calculos o generacion de explicaciones paso a paso en entornos educativos o de investigacion.
- Despliegue en estaciones de trabajo Apple Silicon: con 192 GB o mas de memoria unificada, un Mac Studio puede servir el modelo completamente residente para prototipado, demos internas o inferencia de baja concurrencia sin depender de GPUs dedicadas.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como referencia reproducible para estudiar el impacto de 2,32 bpw en la fidelidad de un MoE de gran escala, con metricas KL y de acuerdo top-1/top-5 publicadas.

## Benchmarks y rendimiento

La model card no reporta benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), sino metricas de fidelidad de la cuantizacion frente al checkpoint MXFP8 original, calculadas sobre 50 secuencias de 2048 tokens (102.350 predicciones next-token, incluyendo 46.262 tokens de asistente) en cinco dominios retenidos (chat, codigo, matematicas, prosa y tool calls).

| Ruta de ejecucion | Rebanada | KL (gold || cand) | Rev-KL | Top-1 | Top-5 | PPL gold -> cand (delta) |
|---|---|---:|---:|---:|---:|---:|
| tfp6_a8 (normativa) | Model text (46.262 tok) | 0,008909 | 0,009550 | 97,49 % | 99,987 % | 1,8512 -> 1,8581 (+0,373 %) |
| tfp6_a16 (act. BF16) | Model text (46.262 tok) | 0,009006 | 0,009837 | 97,50 % | 99,983 % | 1,8512 -> 1,8582 (+0,380 %) |
| tfp6_a8 (normativa) | Todos los tokens (102.350 tok) | 0,031075 | 0,035630 | 95,67 % | No disponible | No disponible |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 172,11 GiB para el nucleo del modelo (159,10 GiB de MoE en TFP6 + 13,01 GiB de tensores no-MoE sin tocar); 175,32 GiB si se incluye la cabeza MTP de 3,19 GiB.
- GPUs compatibles: 2x 96 GB (RTX PRO 6000, H100 94 GB, B200) con 16,7-19,9 GiB de margen para KV cache; 1x AMD MI300X de 192 GB; 4x 48 GB; 8x 24 GB.
- Apple Silicon: Mac Studio con 192 GB, 256 GB o 512 GB de memoria unificada, con el modelo 100 % residente y entre 16 y 336 GiB de margen para KV cache.
- No cabe en GPUs de consumo individuales (RTX 4090 de 24 GB, etc.) salvo en configuraciones multi-GPU de 8x 24 GB.
- Opciones de despliegue: el formato TFP6 requiere el runtime TFQ (repositorio github.com/ashhart/TFQ); la model card no menciona soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Integridad: los 48 shards fueron verificados 48/48 con XXH64 mediante `tfq3-inspect`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (parametros, contexto, rendimiento y licencia de alternativas de la misma categoria no estan disponibles). La comparacion natural seria contra el checkpoint base thinkingmachines/Inkling-2-Small en MXFP8 (~366 GiB) y frente a una hipotetica version BF16 (587B, ~1,17 TB), pero no se aportan metricas de tareas que permitan una comparativa de rendimiento cualitativa.

| Modelo | Parametros | Contexto | Licencia | Peso en disco | Formato |
|---|---|---|---|---|---|
| Inkling-2-Small-TFQ-2.32 | 587B (MoE) | No disponible | Apache-2.0 | 175,32 GiB | TFQ TFP6 |
| Inkling-2-Small (base) | 587B (MoE) | No disponible | No disponible | ~366 GiB | MXFP8 |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion a 2,32 bpw introduce una degradacion medible: KL de 0,008909 y 97,49 % de acuerdo top-1 en tokens de asistente, con mayor desviacion en el conjunto completo (KL 0,031075, top-1 95,67 %). Para tareas sensibles a la fidelidad exacta de distribucion, conviene validar contra el modelo base.
- El formato TFP6 es propietario de TensorFold y requiere su runtime especifico; no hay evidencia de soporte en los frameworks de inferencia habituales (vLLM, llama.cpp, TGI, Ollama).
- El requisito de 172 GiB de VRAM limita el despliegue a hardware de gama muy alta; no es apto para GPUs de consumo individuales.
- No se especifican sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible; estos datos son criticos para evaluar el ajuste a un caso de produccion concreto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo de gran escala, debe acompanarse de verificacion externa en dominios factuales.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Small) debe verificarse de forma independiente por si impone restricciones adicionales.
- El reducido numero de descargas (59) y likes (2) indica poca validacion comunitaria; conviene tratar el checkpoint como experimental.
- La etiqueta `inference: false` en la model card sugiere que el autor no garantiza inferencia directa a traves de la infraestructura de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-Compact-2.32bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Licencia Apache-2.0: https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-Compact-2.32bpw/blob/main/LICENSE
- Perfil del autor en Hugging Face: https://huggingface.co/thinkingmachines

# Synchopate/Inkling-2-Mini-Monza-RS-v3-GGUF

## Resumen

Inkling-2-Mini Monza-RS v3 es una cuantizacion GGUF post-entrenada del modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE y capas recurrentes ("looped transformer") de 26.070.385.152 parametros fisicos. El autor, Synchopate, publica el artefacto en formato GGUF estandar de 14,34 GiB (15,40 GB), lo que supone una reduccion de 3,39x frente a los 48,64 GiB del checkpoint BF16 original.

La propuesta del modelo no es solo la compresion: el ajuste conductual Monza-RS v3 reduce un 57,5% la longitud media de los bloques de razonamiento (de 1.111 a 472 tokens en tareas complejas) y entre un 41% y un 84% las truncaciones a 4.096 tokens, un problema frecuente del modelo base cuando entra en bucles internos de pensamiento. En completados sin limite de tokens, el autor reporta paridad con el BF16 de referencia (96,27% en Enterprise, 96,64% en HumanEval+).

Es relevante porque demuestra que un modelo MoE de 26B puede ejecutarse en hosts de CPU con 16-32 GB de RAM o en GPU de 16-24 GB de VRAM, con licencia Apache 2.0 y compatibilidad directa con llama.cpp, Ollama y LM Studio sin formatos de tensor propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (looped transformer): 48 capas logicas en 3 pasadas recurrentes |
| Parametros totales | 26.070.385.152 (26,07B fisicos en GGUF; 26,39B en safetensors upstream) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun el autor; contextos mayores incrementan la memoria KV) |
| Tipos de cuantizacion | GGUF con tensores F32, Q8_0, IQ4_NL y MXFP4 |
| Idiomas soportados | Ingles (en) e italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto Inkling-2-Mini-Monza-RS-v3-Ultimate.gguf, 15.398.405.888 bytes) |

## Arquitectura y entrenamiento

El modelo base es un MoE con arquitectura de transformer recurrente: ejecuta 48 capas logicas a lo largo de 3 pasadas recurrentes, lo que reduce el coste de memoria frente a un transformer denso de profundidad equivalente. El GGUF mantiene los tipos de tensor estandar (F32, Q8_0, IQ4_NL, MXFP4) y no introduce formatos propietarios, por lo que funciona en llama.cpp upstream (build b12604+ o commit 46eb1742d+), Ollama y LM Studio.

El post-entrenamiento Monza-RS v3 es conductual, no estructural: se centra en eliminar bucles de razonamiento excesivos y truncaciones bajo presupuestos de generacion acotados. El autor reporta una divergencia KL de 0,02490 frente al BF16 sobre 102k tokens, con calibracion anti-olvido. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles e italiano.
- Razonamiento con modo de pensamiento interno (etiquetas think), con longitud de razonamiento reducida respecto al base.
- Generacion de codigo, evaluada en HumanEval+.
- Seguimiento de instrucciones complejas, evaluado en IFEval.
- Tool calling y function calling, evaluado en BFCL-v3.
- Razonamiento multi-paso y uso en agentes, con truncaciones reducidas en BFCL-v3 a 2.048 tokens.
- Capacidad multilingue limitada a ingles e italiano (el autor incluye un control en chino de 200 muestras, pero el modelo no declara chino como idioma soportado).
- Ejecucion en CPU, CUDA, Metal y Vulkan mediante GGUF estandar.
- Aceleracion opcional con llama-modchip v4.2.0: prefill 2,45x mas rapido en CPU Zen 5, decodificacion contrastiva LoopCD, decodificacion especulativa RouteCrack 2.0 y aceleracion SF1Bit de la LM-head.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno en ingles o italiano con ventana de 32K tokens, ejecutables en servidores CPU sin GPU dedicada gracias al formato GGUF de 14,34 GiB.
- Generacion de codigo en produccion: el modelo soporta tool calling (BFCL-v3) y puede integrarse en pipelines de CI/CD o asistentes de IDE; la reduccion de truncaciones en HumanEval+ (de 15 a 5) mejora la fiabilidad bajo limites de tokens.
- Agentes autonomos con presupuesto de tokens acotado: la reduccion del 57,5% en tokens de pensamiento y del 63% en truncaciones de BFCL-v3 lo hace adecuado para bucles de agente donde el coste por paso esta limitado.
- Despliegue en estaciones de trabajo sin GPU: con 16-32 GB de RAM en CPU o un Mac de 24 GB, se puede servir el modelo con llama.cpp u Ollama para prototipado y evaluacion local.
- Evaluacion de modelos en sandbox: el autor lo publica como "verified-sandbox", orientado a entornos de prueba reproducibles con benchmarks deterministas.
- Procesamiento de documentos en italiano: unico modelo de la familia con soporte declarado de italiano, util para tareas de extraccion y resumen en ese idioma.
- Inferencia hibrida CPU+GPU: con llama-modchip v4.2.0 se puede combinar cache MoE en RAM con aceleracion GPU, util en servidores con VRAM limitada (16-24 GB).

## Benchmarks y rendimiento

Datos reportados por el autor, con scoring determinista (T = 0,0, seed = 42, max_tokens = 4096 en IFEval y HumanEval+, 2048 en BFCL-v3). Suite publica total: n = 1.945.

| Benchmark | BF16 original (48,64 GiB) | Solo compresion (14,34 GiB) | Monza-RS v3 (14,34 GiB) |
|---|---|---|---|
| Tamano del checkpoint | 48,64 GiB | 14,34 GiB | 14,34 GiB |
| KLD (102k tokens vs BF16) | 0,00000 | 0,01330 | 0,02490 |
| Truncaciones IFEval (4096 tok) | 93 | no disponible | 55 |
| Truncaciones HumanEval+ (4096 tok) | 15 | no disponible | 5 |
| Truncaciones Enterprise (4096 tok) | 37 | no disponible | 6 |
| Truncaciones BFCL-v3 (2048 tok) | 27 | no disponible | 10 |
| Tokens de pensamiento medios | 1.111 | no disponible | 472 |
| Enterprise (sin limite) | 96,27% | no disponible | 96,27% |
| HumanEval+ (sin limite) | 96,64% | no disponible | 96,64% |
| IFEval (sin limite) | referencia | no disponible | -0,92 pp (no significativo) |
| IT-1500 | referencia | no disponible | -0,13 pp |
| Control en chino (200) | referencia | no disponible | +0,50 pp |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 16-20 GiB a contexto de 32K; el autor indica hosts CPU de 16-32 GB, Mac de 24 GB o GPU de 16-24 GB de VRAM. Contextos mayores incrementan la memoria KV.
- GPU recomendadas: no se especifican modelos concretos; el rango de 16-24 GB de VRAM cubre tarjetas como RTX 4090 o A5000, aunque el autor no las nombra.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB de VRAM; el modelo esta disenado tambien para ejecucion pura en CPU.
- Opciones de despliegue: llama.cpp upstream (b12604+), Ollama, LM Studio, con soporte CUDA, Metal y Vulkan. Opcionalmente llama-modchip v4.2.0 para aceleracion CPU e hibrida.
- Latencia y throughput: el autor reporta 227,43 tok/s de prefill en CPU Zen 5 con llama-modchip v4.2.0 (2,45x respecto a llama.cpp estandar). No hay datos de throughput de decodificacion ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Monza-RS v3 (este) | 26,07B (GGUF) | 32K | Apache 2.0 | GGUF 14,34 GiB | Post-entrenado para reducir bucles de pensamiento |
| thinkingmachines/Inkling-2-Mini (BF16) | 26,39B | no disponible | Apache 2.0 | safetensors 48,64 GiB | Modelo base; truncaciones IFEval 93, HumanEval+ 15 |
| Inkling-2-Mini compresion sin post-entrenamiento | 26,07B | no disponible | Apache 2.0 | GGUF 14,34 GiB | KLD 0,01330; sin datos de truncaciones |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; el modelo base presenta truncaciones por bucles de pensamiento, mitigadas pero no eliminadas en esta version.
- Limitaciones de idioma: solo ingles e italiano declarados; el control en chino es una prueba interna, no un idioma soportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben mantener los avisos de licencia.
- Sensibilidad al muestreo: el autor advierte de sensibilidad al numero de bucles si se omiten las penalizaciones de muestreo por defecto.
- Memoria KV: el contexto de 32K es el punto de referencia; contextos mayores aumentan el consumo de RAM/VRAM por encima de los 16-20 GiB indicados.
- Benchmarks: todos los resultados son mediciones del autor, no verificaciones independientes; no hay datos de MMLU, GSM8K ni evaluaciones de seguridad.
- Compatibilidad: requiere llama.cpp b12604+ o commit 46eb1742d+; versiones anteriores pueden no reconocer la arquitectura inkling2.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/Inkling-2-Mini-Monza-RS-v3-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio llama-modchip: https://github.com/synchopate/llama-modchip
- Hub de benchmarks del autor: https://synchopate.github.io/

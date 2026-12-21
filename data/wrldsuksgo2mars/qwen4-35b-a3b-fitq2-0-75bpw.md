# wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-0.75bpw

## Resumen

Qwen4-35B-A3B-FITQ2-0.75bpw es una cuantizacion extrema del modelo Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts (MoE) desarrollado por Qwen. El autor de esta version, wrldsuksgo2mars, ha aplicado la codificacion FITQ 2.0 a los expertos enrutados del modelo, reduciendo su precision media a exactamente 0,750000 bits por peso (bpw), la mitad de las matrices en el codigo `fq0p5` y la otra mitad en `fq1`. El nucleo denso (capas lineales densas y `lm_head`) se mantiene en un unico nucleo FITQ 2.0 `fq6`.

El objetivo de esta cuantizacion es reducir drasticamente el espacio de almacenamiento y, potencialmente, la memoria necesaria para cargar el modelo, manteniendo el maximo numero posible de parametros del modelo original (23.048.371.425 pesos completos segun los metadatos del Hub). El repositorio ocupa 28,1 GB repartidos en 8 archivos safetensors. Es relevante ahora porque explora el limite practico de la cuantizacion sub-bit en modelos MoE de gran tamano, aunque su uso esta restringido a un runtime especifico.

La ficha debe advertir de que este modelo no es directamente utilizable: requiere el cargador FITQ 2.0 de CuteAFD, y el propio autor indica que el motor de CuteAFD todavia no puede servir los codigos FITQ 2.0 por debajo de 2 bits (`fq0p5` y `fq1`), por lo que no se emite ninguna afirmacion de calidad de motor. Los unicos numeros de calidad son los checks de retencion del codificador (NMSE en filas de calibracion retenidas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe) con torre de vision y capa MTP |
| Parametros totales | 23.048.371.425 (metadatos del Hub); el nombre indica 35B-A3B (35B totales, 3B activos) |
| Parametros activos | 3B (segun el nombre del modelo base; no disponible como dato explicito en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0: `fq0p5` y `fq1` (expertos enrutados, 0,75 bpw medio), `fq6` (nucleo denso y `lm_head`); torre de vision, embeddings, routers, normas y tablas PLE sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (la del modelo base Qwen4-35B-A3B) |
| Formato de pesos | safetensors (8 archivos, 27,97 GB), con manifiesto `fitq_manifest.json` y `cuteafd.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer Mixture-of-Experts con 40 capas de expertos enrutados (256 expertos por capa, matrices gate/up/down, 31.488 matrices en total) mas una capa MTP (multi-token prediction). Incluye torre de vision, embeddings, routers, normas y tablas de embedding n-gram por capa (PLE, 128 tablas). Esta version cuantizada no ha sido reentrenada: solo cambia la codificacion de los pesos.

La cuantizacion se realizo con la herramienta MCQ de cuteafd (`quantization/mcq`, commit `d04f8c68`) y el codificador FITQ 2.0 de tpurtell/GPTQModel (commit `bc982122`) sobre el modelo base en BF16. Se hizo una unica pasada de calibracion con el dataset `wrldsuksgo2mars/agentic-quant-panel-v3` (commit `e3ac6ee6`): 1.426 registros agenticos (1.135.459 tokens), 250 registros de paquete estandar (512.000 tokens) y 12 documentos largos completos (251.341 tokens), 1.898.800 tokens en total. Cada capa (las 40 capas y la MTP) queda exactamente a 0,75 bits por peso. La asignacion de codigo (`fq0p5` o `fq1`) por matriz de experto se elige mediante una busqueda exacta por capa que minimiza el error predicho por el hessiano, usando constantes de distorsion medidas con el codificador FITQ 2.0 a beam 1024 sobre tiles gaussianos: NMSE normalizado `fq0p5` 0,5370 y `fq1` 0,2800. Cada matriz cuantizada lleva signos de entrada (±1) y escalas de fila en FP32, con una rotacion de ancho 128. El contrato de covarianza es `fp32-products-k128-fp64-sum-fp32-storage-v1`.

## Capacidades

- Generacion de texto y capacidades de vision (pipeline `image-text-to-text`), heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento, codigo y matematicas: capacidades del modelo base, no verificadas en esta cuantizacion.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el dataset de calibracion es agentico, pero no se documenta una capacidad especifica verificada en esta version.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.
- Nota critica: el autor indica que el motor de CuteAFD no puede servir los codigos FITQ 2.0 por debajo de 2 bits (`fq0p5` y `fq1`), por lo que estas capacidades no estan verificadas en inferencia real.

## Casos de uso

- Investigacion en cuantizacion sub-bit: el modelo sirve como caso de estudio para evaluar la viabilidad de codificaciones FITQ 2.0 por debajo de 2 bits en modelos MoE de 35B, comparando las metricas de retencion del codificador (NMSE) con las de los hermanos de 1,5 bpw, K0.5 y K1.25.
- Almacenamiento y distribucion de pesos: el paquete de 28,1 GB permite archivar y transferir una version comprimida del modelo base, util para entornos con restricciones de ancho de banda o almacenamiento.
- Desarrollo de cargadores y motores de inferencia: los archivos `fitq_manifest.json` y `cuteafd.json`, junto con `per-module-errors.csv`, permiten a desarrolladores de runtimes implementar y depurar el cargador FITQ 2.0.
- Validacion de pipelines de calibracion: el dataset agentico de calibracion y los checks de retencion sirven para reproducir y auditar el proceso de cuantizacion en otros modelos MoE.
- Analisis de error por modulo: `per-module-errors.csv` permite identificar que capas o expertos concentran el error de cuantizacion y ajustar la asignacion de codigos en futuras codificaciones.
- Base para experimentos de decodificacion especulativa con MTP: la capa MTP se cuantiza de forma independiente (archivo `model-00003-of-00008.safetensors`), lo que facilita experimentos sobre su impacto en la decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos numeros de calidad son los checks de retencion del codificador, medidos como NMSE en filas de calibracion retenidas de 12 matrices de experto muestreadas (gate, up y down de un experto en las capas 0, 1 y 3, y la capa MTP), decodificadas desde los bytes del paquete:

| Codigo | Matrices muestreadas | NMSE medio | NMSE peor | Barra de control |
|---|---|---|---|---|
| `fq0p5` | 4 | 0,123 | 0,152 | 0,62 |
| `fq1` | 8 | 0,134 | 0,234 | 0,33 |
| `fq6` (nucleo) | no disponible | no disponible | 0,000129 (`lm_head`) | 0,001 |

Menor es mejor. El autor aclara que las barras de control detectan una codificacion rota y no son objetivos de calidad. La fidelidad del motor no esta medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete pesa 27,97 GB en disco (8 safetensors); la VRAM real depende del runtime, que no puede cargar estos codigos salvo con el cargador FITQ 2.0 de CuteAFD.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor no documenta pruebas en GPU concretas.
- Opciones de despliegue: exclusivamente CuteAFD con su cargador FITQ 2.0 (`https://github.com/tpurtell/cuteafd`). El autor indica explicitamente que Transformers, vLLM y otros runtimes no pueden cargar este repositorio.
- Latencia y throughput: no disponible; el motor de CuteAFD no puede servir los codigos por debajo de 2 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-0.75bpw (este) | 23.048.371.425 (metadatos Hub) | no disponible | FITQ 2.0, 0,75 bpw medio | apache-2.0 | requiere CuteAFD |
| Qwen4-35B-A3B-FITQ2-1.5bpw | no disponible | no disponible | FITQ 2.0, 1,5 bpw | apache-2.0 | requiere CuteAFD |
| Qwen4-35B-A3B-FITQ2-K0.5 | no disponible | no disponible | FITQ 2.0, K0.5 | apache-2.0 | requiere CuteAFD |
| Qwen4-35B-A3B-FITQ2-K1.25 | no disponible | no disponible | FITQ 2.0, K1.25 | apache-2.0 | requiere CuteAFD |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (segun nombre) | no disponible | BF16 | apache-2.0 | Transformers, vLLM y otros runtimes |

Los cuatro hermanos proceden de la misma codificacion. No se dispone de datos de benchmarks comparativos entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- No es cargable con Transformers, vLLM ni otros runtimes estandar: requiere el cargador FITQ 2.0 de CuteAFD.
- El motor de CuteAFD no puede servir los codigos FITQ 2.0 por debajo de 2 bits (`fq0p5` y `fq1`), por lo que no hay afirmacion de calidad de motor ni datos de inferencia real.
- Los unicos numeros de calidad son checks de retencion del codificador (NMSE en filas de calibracion retenidas), no evaluaciones de tarea.
- Riesgo de alucinacion y sesgos: no disponible; no se han medido en esta cuantizacion.
- La cuantizacion a 0,75 bpw puede degradar de forma significativa el rendimiento respecto al modelo base en tareas de razonamiento, codigo y vision; no hay datos que lo cuantifiquen.
- El modelo base tiene una capa MTP y torre de vision; el comportamiento de estas partes tras la cuantizacion no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B impone sus propios terminos; este repositorio solo cambia la codificacion de los pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-21; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-0.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Runtime CuteAFD: https://github.com/tpurtell/cuteafd
- Codificador FITQ 2.0 (fork de GPTQModel): https://github.com/tpurtell/GPTQModel
- Hermano 1,5 bpw: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-1.5bpw
- Hermano K0.5: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K0.5
- Hermano K1.25: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K1.25

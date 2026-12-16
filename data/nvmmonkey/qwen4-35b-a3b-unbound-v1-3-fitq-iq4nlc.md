# nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-IQ4NLC

## Resumen

Qwen4-35B-A3B-Unbound-v1.3-FITQ-IQ4NLC es una cuantizacion de terceros del modelo Qwen4-35B-A3B-Unbound (tag v1.3), publicada por el usuario nvmmonkey. El modelo base es un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos (la nomenclatura A3B indica 3B activos), derivado del Qwen/Qwen4-35B-A3B oficial de Alibaba. Esta variante aplica el formato de cuantizacion FITQ (desarrollado por Morrowmake, version 1.0.2) con una tabla PLE (n-gram table) almacenada en IQ4_NL con rotacion Hadamard aleatoria, lo que reduce el fichero `model.fitq` en 9,3 GB respecto a la variante int8row.

La relevancia practica de esta ficha radica en que es una cuantizacion de produccion orientada a una unica RTX 3090, con dos perfiles: 3.20 bpw (26,9 GB, KL 0,0366 frente a BF16) y 3.50 bpw (28,2 GB, KL 0,0270). El modelo esta pensado para inferencia con contexto muy largo (2 x 393.216 tokens) y vision. Su principal advertencia es que requiere un fork no publico de TensorFold (qwen4-lab, patch 0006), por lo que no es cargable con TensorFold estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), derivado de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | 393.216 tokens (perfil de produccion: 2 x 393.216) |
| Tipos de cuantizacion | FITQ 3.20 bpw y FITQ 3.50 bpw; tabla PLE en IQ4_NL con rotacion Hadamard (variante C) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | model.fitq (formato propietario FITQ / TensorFold) |

Datos adicionales de la model card: tamano total del repo 55,1 GB; ~15 GB de pesos de lenguaje y vision + ~11,5 GB de tabla PLE n-gram (en int8row serian ~21 GB); integridad verificada con `model.fitq.sha256` (2026-12-15).

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 35B parametros totales y 3B activos, lo que permite un coste computacional por token equivalente a un modelo denso de ~3B. La cuantizacion FITQ (Morrowmake/fitq 1.0.2) aplica un escaneo de sensibilidad propio del autor de la cuantizacion y comprime los pesos a 3,20 o 3,50 bits por peso (bpw). La particularidad de esta variante "IQ4_NL-C" es que la tabla PLE (n-gram table, usada por la arquitectura Qwen4) se almacena en formato IQ4_NL con una rotacion Hadamard aleatoria en lugar de int8row, reduciendo el tamano del fichero en 9,3 GB a costa de un aumento de perplejidad del +0,08 % y un KLD de 0,035 frente a int8row (top-1 del 94,4 %).

No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. El modelo base Unbound v1.3 es a su vez un derivado de Qwen/Qwen4-35B-A3B, no una release oficial de Alibaba ni de nokeepai.

## Capacidades

- Generacion de texto y razonamiento en contexto largo (hasta 393.216 tokens por instancia, con soporte de 2 instancias simultaneas en el perfil de produccion).
- Capacidades de vision integradas (~15 GB de pesos de lenguaje y vision).
- Soporte de arquitectura MoE con 3B parametros activos, orientado a inferencia eficiente en una sola GPU consumer (RTX 3090).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en RTX 3090: el perfil 3.20 bpw (26,9 GB) cabe en una GPU de 24 GB solo si se descarga parcialmente a RAM o se usa el perfil 3.50 bpw con offload; el autor lo declara "production since 2026-12-13" para 2 instancias de 393.216 tokens de contexto, lo que lo hace adecuado para despliegues de un solo usuario con contexto extremadamente largo.
- Analisis de documentos extensos: con 393.216 tokens de contexto por instancia, el modelo puede procesar libros completos, expedientes o bases de codigo enteras en una sola pasada sin chunking.
- Procesamiento de imagenes y documentos escaneados: los ~15 GB de pesos de vision permiten tareas de OCR, descripcion de imagenes y extraccion de informacion de capturas o PDFs.
- Rollback de perfiles de produccion: el perfil 3.50 bpw (28,2 GB, KL 0,0270) sirve como perfil de rollback (FITQ350NG13V) cuando la calidad del 3.20 bpw no es suficiente.
- Experimentacion con cuantizacion FITQ: util para investigadores que quieran evaluar el impacto de la tabla PLE en IQ4_NL frente a int8row en tareas de lenguaje y vision.
- Evaluacion de arquitecturas MoE de 35B/3B en contexto largo: permite medir latencia y calidad en escenarios de 393K tokens con un modelo de coste computacional de 3B activos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| fitq eval KL vs BF16 (3.20 bpw, tabla BF16 en ambos lados) | 0,0366 |
| fitq eval KL vs BF16 (3.50 bpw, tabla BF16 en ambos lados) | 0,0270 |
| Perplejidad de variante C vs int8row (v1.2, misma fuente de tabla) | +0,08 % |
| KLD de variante C vs int8row | 0,035 |
| Top-1 de variante C vs int8row | 94,4 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 26,9 GB para el perfil 3.20 bpw y 28,2 GB para el 3.50 bpw (fichero `model.fitq`). Con overhead de runtime, no cabe completo en una RTX 3090 de 24 GB sin offload parcial a RAM del sistema.
- GPU recomendadas: RTX 3090 (24 GB) segun el autor, con offload; GPUs de 32 GB o mas (A100 40 GB, H100, RTX 6000 Ada) permiten cargar el modelo completo.
- Cabe en consumer GPU: si, en RTX 3090 con offload parcial; en GPUs de 32 GB o mas, sin offload.
- Opciones de despliegue: exclusivamente el fork qwen4-lab de TensorFold (patch 0006 IQ4_NL PLE table), que no es publico. TensorFold estandar no puede cargar estos ficheros. Para TensorFold estandar deben usarse los repos int8row (`nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.20bpw` / `-3.50bpw`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v1.3-FITQ-IQ4NLC (esta ficha) | 35B totales / 3B activos | 393.216 | FITQ 3.20 / 3.50 bpw, PLE IQ4_NL-C | Apache-2.0 | Requiere fork no publico de TensorFold |
| nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.20bpw | 35B / 3B | 393.216 | FITQ 3.20 bpw, PLE int8row | Apache-2.0 | Cargable con TensorFold estandar; ~9,3 GB mas grande |
| nokeepai/Qwen4-35B-A3B-Unbound (v1.3) | 35B / 3B | no disponible | BF16 (modelo base) | Apache-2.0 | Publico en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | BF16 | Apache-2.0 | Release oficial de Alibaba |

## Limitaciones y advertencias

- Requiere un fork no publico de TensorFold (qwen4-lab, patch 0006); sin el, los ficheros no cargan. Para TensorFold estandar hay que usar los repos int8row, que son ~9,3 GB mas grandes.
- La cuantizacion introduce degradacion medible: KL de 0,0366 (3.20 bpw) y 0,0270 (3.50 bpw) frente a BF16, y un aumento de perplejidad del +0,08 % frente a int8row en la variante C.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; se recomienda evaluar en el dominio de uso antes de produccion.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base es un derivado no oficial de Qwen/Qwen4-35B-A3B y de nokeepai/Qwen4-35B-A3B-Unbound; se incluyen `LICENSE` y `NOTICE` del modelo base en cada carpeta.
- El modelo no es una release oficial de Alibaba ni de nokeepai; el soporte y la trazabilidad dependen de terceros.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El perfil 3.20 bpw no cabe completo en 24 GB de VRAM sin offload parcial.

## Enlaces

- Hugging Face: https://huggingface.co/nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-IQ4NLC
- Modelo base (Unbound v1.3): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repos int8row relacionados: https://huggingface.co/nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.20bpw y https://huggingface.co/nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.50bpw
- Herramienta FITQ: Morrowmake/fitq 1.0.2 (no se proporciona URL en la informacion disponible)

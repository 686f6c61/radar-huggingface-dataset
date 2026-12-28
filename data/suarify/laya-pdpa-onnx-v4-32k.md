# Suarify/laya-pdpa-onnx-v4-32k

## Resumen

`laya-pdpa-onnx-v4-32k` es la exportación a ONNX de `Suarify/laya-pdpa-my-v4`, un clasificador de textos especializado en la normativa malasia de protección de datos personales (PDPA) aplicada a transcripciones de llamadas. El modelo no es un clasificador secuencial convencional: recibe una pregunta y un conjunto de opciones enmascaradas y devuelve logits por opción, con diez preguntas tipadas por llamada: ocho binarias (sí/no), una de severidad ordenada y una de elección sobre quién realizó la divulgación.

Lo desarrolla el usuario Suarify y se distribuye bajo licencia Apache 2.0 en formatos ONNX con datos externos, pensados para ejecución en navegador mediante `onnxruntime-web`. Se publican tres variantes: fp32 (602 MB), q4f16 (192 MB) y fp16 (302 MB, que no carga en esta build por un error de tipos conocido y ya corregido en el exportador).

Su relevancia radica en dos decisiones técnicas concretas: un vocabulario podado de 256.000 a 32.000 tokens que reduce los parámetros de 322M a 150M, y una cuantización q4f16 que mantiene la precisión agregada (85,9 % frente a una línea base de mayoría del 72,8 %) pero que discrepa en 46 de 960 decisiones, concentradas en las dos cabezas multiclase (`pdpa_actor` y `pdpa_severity`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabezas de decisión por opciones enmascaradas (estilo mmBERT; tokens especiales bos/eos/mask/pad = 2/1/4/0) |
| Parametros totales | ~150M tras poda de vocabulario (322M en el checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (según el sufijo 32k del identificador; no se detalla en la model card) |
| Tipos de cuantizacion | fp32, fp16 (falla al cargar en esta build), q4f16 |
| Idiomas soportados | ms (malayo), en (inglés), zh (chino), ta (tamil) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, datos externos); tokenizer.json propio |

## Arquitectura y entrenamiento

El modelo parte de `Suarify/laya-pdpa-my-v4` y se exporta con `torch.onnx.export(dynamo=True)` en opset 17 con datos externos. La entrada no es una secuencia clasificatoria estándar: requiere `input_ids`, `attention_mask`, `marker_pos` (índices de cada ranura `[MASK]`), `marker_mask` y `qtype` (0=choice, 1=score, 2=noul), y produce `logits` de forma `[batch, options]`. La secuencia debe construirse como `[CLS] <type> question: <ins> [SEP] [MASK] opt0 [MASK] opt1 ... [SEP] state [SEP]`. La paridad del export fp32 frente al checkpoint original es de 1,07e-05 de diferencia máxima absoluta de logits en lotes de 1, 3, 8 y 16.

La poda del vocabulario reduce la tabla de embeddings de 256.000 a 32.000 filas (de 322M a 150M parámetros), con un conjunto de retención consciente del sistema de escritura: se conservan todos los tokens CJK y tamil de un solo carácter y el byte fallback, de modo que ningún texto queda sin codificar. El tokenizer de este repositorio no es intercambiable con el del modelo base. Las temperaturas de calibración son 1,0324 (choice), 1,0251 (score) y 1,1000 (noul), todas dentro del rango `[0.5, 5]` de `laya`. Los datos de entrenamiento son íntegramente sintéticos; no se ha etiquetado ninguna llamada real.

## Capacidades

- Clasificación de transcripciones de llamadas contra diez preguntas PDPA: ocho binarias (`pdpa_email`, `pdpa_mykad`, `pdpa_phone`, `pdpa_bank_card`, `pdpa_health`, `pdpa_credential_otp` y otras), una de severidad ordenada (`pdpa_severity`) y una de atribución de actor (`pdpa_actor`).
- Decisión por argmax sobre logits de opciones, tanto en preguntas binarias como en elecciones de 3 o 4 vías.
- Ejecución en navegador vía `onnxruntime-web`, sin dependencia de transformers.js (no puede cargar este grafo).
- Soporte multilingüe en malayo, inglés, chino y tamil con vocabulario podado que preserva caracteres CJK y tamil.
- Probabilidades calibradas por temperatura para las tres familias de pregunta.
- No dispone de tool calling, generación libre ni capacidades de agente: es un clasificador puro.

## Casos de uso

- Cumplimiento PDPA en centros de atención telefónica: clasificar transcripciones para identificar si se divulgó información sensible (tarjeta bancaria, datos de salud, MyKad) y con qué severidad, usando la variante fp32 para las decisiones de severidad.
- Enrutado de colas de revisión: usar `pdpa_actor` para atribuir quién realizó la divulgación y priorizar las llamadas que requieren revisión humana, con `onnx/model.onnx` (602 MB) por su mayor acuerdo con el checkpoint original.
- Clasificación en el navegador en modo de bajo consumo: la variante q4f16 (192 MB) es adecuada para las ocho clases binarias, donde queda a una decisión de fp32 salvo en `pdpa_bank_card`.
- Auditoría de registros históricos: procesar lotes de transcripciones con el formato ONNX externo y las temperaturas de calibración para obtener puntuaciones de confianza utilizables en informes.
- Filtrado previo en pipelines de transcripción: detectar llamadas con posible exposición de datos antes de aplicar anonimización o retención.
- Monitorización de calidad de agentes: agregar la distribución de severidades por operador usando la pregunta ordenada `pdpa_severity` leída por argmax (nunca truncando la expectativa continua).
- Investigación en clasificación de textos legales multilingües: servir como punto de partida para evaluar decisiones tipadas por opciones enmascaradas en malayo, chino y tamil.

## Benchmarks y rendimiento

| Variante | Tamaño | Precisión (960 decisiones) | Latencia, 1 pregunta, 4 vCPU |
|---|---|---|---|
| `onnx/model.onnx` (fp32) | 602 MB | 85,9 % | 1622 ms |
| `onnx/model_q4f16.onnx` | 192 MB | 85,9 % (46 decisiones distintas) | 1759 ms |
| `onnx/model_fp16.onnx` | 302 MB | no carga en esta build | no disponible |
| Línea base de clase mayoritaria | — | 72,8 % | — |

Discrepancias q4f16 frente a fp32 (46 de 960 decisiones, magnitud máxima de logit 10,15): `pdpa_actor` 25/96 (26 %), `pdpa_severity` 10/96 (10 %), `pdpa_health` 5/96, `pdpa_bank_card` 3/96, y 1/96 en `pdpa_mykad`, `pdpa_phone` y `pdpa_email`. No se han publicado resultados de otros benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~602 MB en fp32, ~302 MB en fp16 (cuando cargue), ~192 MB en q4f16, más el estado de activaciones y KV correspondiente a secuencias de hasta 32k tokens.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente (por ejemplo RTX 3060 o superior) puede alojar las variantes q4f16 y fp16; el despliegue principal está pensado para CPU de 4 vCPU con `onnxruntime-web` en navegador.
- Cabe en GPU consumer: sí, en cualquiera con más de ~2 GB de VRAM en las variantes cuantizadas.
- Opciones de despliegue: `onnxruntime-web` (objetivo principal); `onnxruntime` en servidor; no compatible con transformers.js por el formato de entrada no estándar.
- Latencia y throughput: 1622 ms (fp32) y 1759 ms (q4f16) por pregunta en 4 vCPU para una llamada; el throughput en lote no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Suarify/laya-pdpa-onnx-v4-32k` | ~150M | 32k (según id) | 85,9 % (960 decisiones) | Apache 2.0 | HF, ONNX |
| `Suarify/laya-pdpa-my-v4` (base) | ~322M | no disponible | no disponible | no disponible | HF |
| Clasificador de secuencia estándar (transformers.js) | variable | variable | no comparable: este modelo requiere preguntas/opciones enmascaradas | variable | variable |

No se dispone de datos de benchmarks de otros clasificadores PDPA o de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Todos los datos de entrenamiento son sintéticos; ninguna llamada real ha sido etiquetada, por lo que la prevalencia de divulgaciones en el corpus está muy por encima de producción y la precisión estimada es optimista en aproximadamente un orden de magnitud.
- La ganancia sobre un predictor de clase mayoritaria es de unos catorce puntos (85,9 % frente a 72,8 %), no de ochenta y seis; tres clases binarias (`pdpa_email`, `pdpa_mykad`, `pdpa_credential_otp`) tienen intervalos de confianza que no se detallan en la información disponible.
- q4f16 mantiene el total de aciertos pero discrepa en 46 decisiones, concentradas en `pdpa_actor` y `pdpa_severity`; para decisiones que se vayan a accionar, usar fp32.
- La variante fp16 no cargará con un error de tipos en esta build.
- El tokenizer es específico de este repositorio (ids distintos del modelo base); usar `tokenizer.json` propio o todas las respuestas se leerán de filas erróneas.
- El orden de las opciones debe coincidir con el orden de etiquetas; un error reetiqueta silenciosamente todas las respuestas.
- La pregunta ordenada de severidad debe leerse por argmax; truncar una expectativa continua (`int(2.84)`) produjo una métrica errónea de 22,9 % durante cuatro versiones cuando la real es 75,0 %.
- La secuencia debe construirse con `laya.common.build_sequence`; distinto formato produce resultados incorrectos sin error.
- Licencia Apache 2.0: uso comercial permitido con atribución y avisos habituales.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/laya-pdpa-onnx-v4-32k
- Modelo base: https://huggingface.co/Suarify/laya-pdpa-my-v4
- Repositorio fuente con port de navegador: no disponible como enlace directo en la información proporcionada
- Paper / blog: no disponible en la información proporcionada

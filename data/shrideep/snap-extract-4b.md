# Shrideep/snap-extract-4b

## Resumen

snap-extract-4b es un repositorio de Hugging Face publicado por el usuario Shrideep cuyo objetivo declarado es la extraccion estructurada de valores desde documentos hacia JSON. A pesar del nombre, el repositorio no contiene pesos ajustados: es un baseline que fija la puntuacion de partida que un futuro fine-tuning debera superar. El modelo evaluado es Qwen3.5-4B en cuantizacion MLX de 4 bits, ejecutado con el modo de razonamiento desactivado y temperatura 0.

El problema que aborda es concreto: dado un documento de hasta unos 3.000 tokens y un esquema JSON, extraer los valores correctos respetando el esquema. La evaluacion se realiza sobre 100 registros (semilla 42) del split de test de texto del dataset SOB, propiedad de Interfaze AI, que se usa exclusivamente para evaluacion y nunca para entrenamiento.

Su relevancia actual es metodologica mas que de rendimiento: publica un protocolo reproducible con intervalos de confianza, desglose de errores y comparacion contra las salidas publicadas de Schematron-8B y Qwen3.5-35B-A3B. Con solo 100 registros, el autor reconoce que su baseline y Schematron-8B no se pueden distinguir estadisticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo evaluado es Qwen3.5-4B; el repositorio no documenta la arquitectura) |
| Parametros totales | 4B (modelo base evaluado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; las entradas evaluadas son de hasta unos 3.000 tokens |
| Tipos de cuantizacion | MLX 4 bits (unica configuracion reportada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria mlx); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base ni contiene pesos entrenados. Lo que describe es un pipeline de evaluacion: Qwen3.5-4B cuantizado a 4 bits con MLX, modo de razonamiento desactivado (thinking off), temperatura 0, sobre 100 registros del split de test de texto de SOB. La ejecucion se realizo en un MacBook con chip M5 base y 16 GB de RAM, con un pico de memoria MLX de 3,92 GB.

No hay entrenamiento ni fine-tuning realizado: el autor enumera los pasos previstos, que incluyen LoRA sobre datos de extraccion separados, entrenamiento para no devolver null cuando el esquema lo prohibe y entrenamiento para producir JSON compacto en una sola linea (la latencia depende de la longitud de salida). El dataset SOB se reserva exclusivamente para evaluacion.

## Capacidades

- Extraccion de valores desde documentos de texto hacia JSON conforme a un esquema.
- Generacion de JSON estructurado con una tasa de conformidad de esquema de 0,960 en el baseline.
- Procesamiento de entradas de hasta aproximadamente 3.000 tokens.
- Ejecucion local en hardware Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues; el unico idioma declarado es el ingles.

## Casos de uso

- Extraccion de campos de contratos y facturas: dado un documento y un esquema JSON, el modelo devuelve los valores solicitados; el baseline alcanza 0,755 de precision de valor, adecuado como punto de partida pero no para produccion sin validacion posterior.
- Preprocesamiento en pipelines de datos: convertir texto no estructurado en registros JSON antes de cargarlos en una base de datos, con la tasa de conformidad de esquema de 0,960 como garantia de forma, no de contenido.
- Prototipado local en portatiles Apple Silicon: con 3,92 GB de pico de memoria, permite iterar sobre esquemas y prompts sin GPU dedicada.
- Evaluacion comparativa de modelos de extraccion: el protocolo reproducible (100 registros, semilla 42, temperatura 0) sirve para medir candidatos contra una linea base conocida.
- Generacion de borradores de datos etiquetados: las respuestas perfectas (0,360) pueden servir como semilla para revision humana, no como etiqueta final.
- Investigacion sobre fallos de extraccion: el desglose de errores del autor (span incorrecto, valor incorrecto, longitud u orden de arrays, nulls no permitidos) orienta el diseno de esquemas y de entrenamiento.

## Benchmarks y rendimiento

Resultados del baseline sobre 100 registros de SOB (semilla 42), Qwen3.5-4B MLX 4 bits, thinking off, temperatura 0:

| Metrica | Resultado |
|---|---:|
| Precision de valor | 0,755 (IC 95 %: 0,692 a 0,812) |
| Tasa de conformidad de esquema JSON | 0,960 |
| Fidelidad (faithfulness) | 0,831 |
| Respuestas perfectas | 0,360 |
| Latencia mediana de generacion (prefill + decode) | 3,49 s |
| Latencia p95 de generacion | 5,69 s |
| Pico de memoria MLX | 3,92 GB |

Comparacion en los mismos 100 registros con salidas publicadas de otros modelos:

| Modelo | Precision de valor |
|---|---:|
| Qwen3.5-4B (baseline de este repositorio) | 0,755 |
| Schematron-8B | 0,749 |
| Qwen3.5-35B-A3B | 0,829 |

El autor advierte que, con 100 registros, su baseline y Schematron-8B no se pueden distinguir estadisticamente.

## Requisitos de hardware

- VRAM/pico de memoria: 3,92 GB en MLX 4 bits (medido en el baseline).
- Hardware de referencia: MacBook con chip M5 base y 16 GB de RAM unificada.
- GPU dedicadas: no se reportan pruebas en A100, H100 ni RTX 4090; el formato es MLX, orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en el ecosistema Apple Silicon con 16 GB de memoria unificada; no hay datos para GPUs NVIDIA.
- Despliegue: libreria MLX; el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 3,49 s y p95 de 5,69 s por peticion individual en el portatil de referencia; el autor indica que no es comparable con tiempos de leaderboard.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de valor en SOB (100 registros) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snap-extract-4b (baseline Qwen3.5-4B) | 4B | no disponible (entradas de hasta ~3.000 tokens) | 0,755 | Apache 2.0 | MLX, repositorio de evaluacion |
| Schematron-8B | 8B | no disponible | 0,749 (salidas publicadas) | no disponible | no disponible |
| Qwen3.5-35B-A3B | 35B totales, 3B activos (MoE) | no disponible | 0,829 (salidas publicadas) | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ajustados: es un baseline, no un modelo listo para uso.
- Precision de valor de 0,755 y respuestas perfectas de 0,360: insuficiente para extraccion automatica sin revision humana.
- Principal modo de fallo: valor correcto en un span incorrecto (56 de 104 valores erroneos), por ejemplo una frase completa donde se esperaba "currently owned".
- Segundo modo de fallo: valor incorrecto por entidad, razonamiento o aritmetica erroneos (38 de 104).
- Los arrays con un elemento de mas o de menos invalidan el registro completo.
- Los 4 fallos de esquema provienen de devolver null donde el esquema no lo permite.
- Rendimiento de contexto largo no evaluado: las entradas probadas son de hasta unos 3.000 tokens.
- Solo ingles declarado; sin datos sobre otros idiomas.
- Las latencias son de una unica peticion en un portatil y no son comparables con mediciones de leaderboard.
- Con 100 registros, los intervalos de confianza son amplios y las diferencias frente a modelos cercanos pueden no ser significativas.
- Licencia Apache 2.0 permite uso comercial, pero el estado de baseline y la precision reportada desaconsejan produccion sin validacion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Shrideep/snap-extract-4b
- Dataset SOB en Hugging Face: https://huggingface.co/datasets/interfaze-ai/sob
- Repositorio de evaluacion SOB: https://github.com/InterfazeAI/sob

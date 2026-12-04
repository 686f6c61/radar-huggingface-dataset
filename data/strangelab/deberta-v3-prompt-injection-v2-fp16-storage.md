# strangelab/deberta-v3-prompt-injection-v2-fp16-storage

## Resumen

Este repositorio contiene una versión compacta del clasificador ProtectAI DeBERTa v3 base V2, empleado por LLM Guard para detectar prompt injection en entradas de usuario. El autor, strangelab, no entrena un modelo nuevo: redistribuye el mismo grafo ONNX con los pesos grandes almacenados en float16 y convertidos a float32 justo antes de los operadores originales, de modo que el cálculo sigue siendo en float32. El resultado es un grafo de 369,98 MB frente a los 738,56 MB del original, aproximadamente la mitad.

La relevancia es operativa: el modelo base es un estándar de facto en pipelines de seguridad para LLM, y reducir a la mitad el peso del artefacto descargado simplifica el despliegue en contenedores, entornos con almacenamiento limitado y arranques en frío. Se mantiene el tokenizador original y la licencia Apache 2.0 del upstream.

No es un modelo generativo ni un LLM: es un clasificador de texto (text-classification) que emite una probabilidad de etiqueta de inyección. La model card no publica métricas de latencia, memoria pico ni cobertura fuera de los paneles de validación descritos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa v3 base (transformer encoder), exportado a ONNX |
| Parametros totales | no disponible (el modelo base DeBERTa v3 base ronda los 184M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | almacenamiento de pesos en float16 con cast a float32 antes de los operadores; computo en float32 |
| Idiomas soportados | no disponible (la validacion menciona muestras benignas en ingles y aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo de 369,98 MB) |

## Arquitectura y entrenamiento

El artefacto es una exportacion ONNX del clasificador ProtectAI DeBERTa v3 base V2, en la revision concreta que consume LLM Guard (`89b085cd330414d3e7d9dd787870f315957e1e9f`). La unica modificacion respecto al grafo original es el almacenamiento de los pesos grandes en float16 y la insercion de operadores de cast a float32 antes de los operadores originales. El tokenizador se conserva y el calculo se mantiene en float32, por lo que no hay cuantizacion de activaciones ni cambio de precision efectiva en la inferencia.

No se aportan datos sobre el entrenamiento del modelo base (composicion del dataset, numero de tokens, uso de RLHF o ajuste supervisado); esa informacion corresponde a la model card de ProtectAI, no a este repositorio. La validacion realizada por el autor compara el grafo compacto con el original: coincidencia en las decisiones de umbral sobre 56 muestras benignas de documentacion en ingles y aleman, con una diferencia maxima de 0,00083 en la probabilidad cruda de la etiqueta de inyeccion, y decisiones identicas en las 116 filas del split de test de deepset. Ambos grafos coincidieron con 75 de 116 etiquetas del dataset en el umbral por defecto.

## Capacidades

- Clasificacion binaria de texto orientada a detectar prompt injection en entradas de usuario.
- Integracion directa con el escaner `PromptInjection` de LLM Guard 0.3.16 en modo ONNX.
- Compatibilidad con el tokenizador y la politica de umbral del modelo original.
- Inferencia en float32 con pesos almacenados en float16, sin perdida medible en los paneles evaluados.
- No genera texto, no razona, no ejecuta tool calling ni soporta agentes.
- No dispone de modo thinking, vision ni audio.
- Cobertura multilingue no documentada; la validacion solo cubre ingles y aleman en muestras benignas.

## Casos de uso

- Filtrado de entrada en asistentes conversacionales: se coloca como primer escaner del pipeline de LLM Guard para bloquear intentos de manipulacion antes de que lleguen al modelo generativo, con un artefacto de descarga reducida a la mitad.
- Despliegue en contenedores con cuota de almacenamiento ajustada: el grafo de 369,98 MB frente a 738,56 MB permite incluir el clasificador en imagenes Docker sin penalizar el tamano de la imagen.
- Arranque en frio en funciones serverless o edge: al reducirse el peso descargado, el tiempo de carga del artefacto disminuye en entornos donde el modelo se instancia bajo demanda.
- Moderacion de entradas en aplicaciones RAG: se aplica sobre la consulta del usuario antes de recuperar documentos, evitando que instrucciones maliciosas alteren el contexto recuperado.
- Cumplimiento y auditoria de seguridad: el clasificador registra una probabilidad de inyeccion por peticion, lo que permite construir paneles de riesgo y trazabilidad en produccion.
- Evaluacion comparativa de pipelines de seguridad: al mantener decisiones identicas al modelo original en el split de deepset, sirve como sustituto directo en pruebas A/B de umbrales y politicas sin reentrenar.
- Despliegue con Text Embeddings Inference: el repositorio incluye la etiqueta `text-embeddings-inference` y `endpoints_compatible`, lo que facilita servirlo mediante infraestructura compatible con TEI.

## Benchmarks y rendimiento

| Metrica | Grafo compacto | Grafo original |
|---|---|---|
| Tamano del grafo ONNX | 369,98 MB | 738,56 MB |
| Diferencia maxima en probabilidad de inyeccion (56 muestras benignas EN/DE) | 0,00083 | referencia |
| Decisiones identicas en split test deepset (116 filas) | si | si |
| Coincidencia con etiquetas deepset en umbral por defecto | 75/116 | 75/116 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni metricas de latencia, throughput o memoria pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un encoder de tamano base con computo en float32, el requisito es modesto y cabe en GPU de consumo, aunque no se aportan cifras.
- GPU recomendadas: no disponibles; por tamano del modelo, cualquier GPU consumer reciente es suficiente en la practica, sin dato confirmado.
- Cabe en GPU consumer: si, por el tamano del modelo base, aunque no se documenta VRAM concreta.
- Opciones de despliegue: ONNX Runtime mediante LLM Guard 0.3.16 (`llm-guard[onnxruntime]`), y potencialmente Text Embeddings Inference por las etiquetas del repositorio.
- Latencia y throughput: no medidos segun la model card ("latency, peak memory and coverage outside the stated panels remain unmeasured").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| strangelab/deberta-v3-prompt-injection-v2-fp16-storage | no disponible | no disponible | ONNX (369,98 MB) | Apache 2.0 | Pesos en fp16 con cast a fp32; decisiones identicas al original en el split deepset |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | no disponible | safetensors / ONNX (738,56 MB) | Apache 2.0 | Modelo upstream; referencia de calidad y umbral |
| Otros clasificadores de prompt injection | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El beneficio medido es unicamente el tamano de descarga; no hay evidencia de mejora en latencia, memoria pico ni precision.
- La validacion se limita a 56 muestras benignas en ingles y aleman y al split de test de deepset (116 filas); la cobertura fuera de esos paneles es desconocida.
- La coincidencia con las etiquetas de deepset es de 75/116 en el umbral por defecto, lo que refleja el comportamiento del modelo upstream, no una mejora de este repositorio.
- El solapamiento del panel deepset con los datos de entrenamiento upstream es desconocido, por lo que las cifras de acuerdo no deben interpretarse como rendimiento absoluto.
- No se documentan sesgos, comportamiento multilingue ni robustez frente a ataques adversariales.
- Riesgo de falsos positivos y falsos negativos inherente al clasificador upstream; se recomienda mantener la misma politica de umbral y validacion que con el modelo original.
- Licencia Apache 2.0, que permite uso comercial; el repositorio incluye la licencia upstream.
- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/deberta-v3-prompt-injection-v2-fp16-storage
- Modelo base: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- Revision upstream usada por LLM Guard: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2/tree/89b085cd330414d3e7d9dd787870f315957e1e9f
- Dataset de validacion deepset: https://huggingface.co/datasets/deepset/prompt-injections/tree/4f61ecb038e9c3fb77e21034b22511b523772cdd

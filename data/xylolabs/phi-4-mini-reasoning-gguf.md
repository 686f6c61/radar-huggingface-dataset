# Xylolabs/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es la coleccion de cuantizaciones en formato GGUF, calibradas con matrices de importancia (imatrix), del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs. El modelo base es un transformer denso de aproximadamente 3.836 millones de parametros (3,84 B) orientado a generacion de texto con razonamiento paso a paso, y esta version GGUF esta pensada para su ejecucion en llama.cpp y en entornos de inferencia local compatibles con GGUF.

El repositorio cubre el rango completo de cuantizaciones, desde Q2_K (1,73 GB) hasta Q8_0 (4,08 GB), lo que permite ajustar el equilibrio entre calidad y huella de memoria en funcion del hardware disponible. La model card publica metricas de divergencia KL y de coincidencia top-1 frente a la referencia BF16 en WikiText-2, lo que facilita elegir la cuantizacion adecuada sin sacrificar demasiada fidelidad.

Su relevancia actual radica en que permite desplegar un modelo de razonamiento de ~3,8 B de parametros en GPU de consumo (24 GB o menos) y en Mac con Apple Silicon, manteniendo hasta 32K de contexto con la variante Q8_0. La licencia MIT del modelo base y de la cuantizacion elimina fricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-mini-reasoning) |
| Parametros totales | 3.836.021.856 (~3,84 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card (con Q8_0) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de ~3,84 B de parametros, disenado por Microsoft para tareas de razonamiento con generacion de cadenas de pensamiento. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento en formato GGUF con calibracion mediante imatrix, lo que mejora la preservacion de la calidad en cuantizaciones de baja precision respecto a la cuantizacion uniforme.

La model card reporta metricas de fidelidad frente a la referencia BF16 (GGUF) evaluadas en WikiText-2 y en prosa reservada (held-out). Los datos concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La cuantizacion se realizo sobre el commit `0e3b1e2d` de microsoft/Phi-4-mini-reasoning.

## Capacidades

- Generacion de texto con razonamiento paso a paso (el modelo base es de tipo reasoning, con etiquetas think en su formato de chat).
- Resolucion de problemas matematicos y logicos mediante cadenas de pensamiento.
- Generacion y comprension de codigo.
- Conversacion multi-turno (tag `conversational`).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecucion local en llama.cpp con soporte de cuantizacion imatrix.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas paso a paso en un portatil con Apple Silicon usando Q4_K_M (2,49 GB), sin depender de la nube.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse via llama.cpp con Q8_0 (4,08 GB), se puede integrar en un IDE o pipeline interno sin enviar codigo a servicios externos.
- Prototipado de agentes de razonamiento: la ventana de hasta 32K tokens permite mantener cadenas de pensamiento largas y contexto de conversacion extendido en pruebas de concepto.
- Educacion y tutoria automatizada: el modelo puede explicar soluciones paso a paso en un asistente de estudio desplegado en hardware de consumo.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a investigadores medir el impacto de la cuantizacion en tareas de razonamiento dentro de sus propios pipelines.
- Despliegue en dispositivos edge: la variante Q2_K (1,73 GB) permite ejecutar el modelo en equipos con poca VRAM o RAM, aceptando una perdida notable de fidelidad (44,01% top-1 en WikiText-2).
- Generacion de texto en servidores modestos: con Q5_K_M (2,81 GB) o Q6_K (3,16 GB) se obtiene un equilibrio razonable entre calidad (75,09% y 79,91% top-1 respectivamente) y consumo de memoria.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (GGUF) en WikiText-2 y en prosa reservada:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,73 GB | 2,738845 | 44,01% | 2,275584 | 43,05% |
| Q3_K_M | 2,12 GB | 1,678286 | 55,69% | 1,173046 | 56,46% |
| IQ4_XS | 2,22 GB | 1,144482 | 63,07% | 0,820378 | 62,93% |
| Q4_K_S | 2,35 GB | 1,034189 | 64,60% | 0,714718 | 65,05% |
| Q4_K_M | 2,49 GB | 0,913769 | 65,80% | 0,679654 | 65,40% |
| Q5_K_M | 2,81 GB | 0,448501 | 75,09% | 0,394259 | 73,35% |
| Q6_K | 3,16 GB | 0,272090 | 79,91% | 0,246015 | 78,28% |
| Q8_0 | 4,08 GB | 0,042652 | 91,53% | 0,049414 | 89,51% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden fidelidad de cuantizacion, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,7 GB (Q2_K) hasta ~4,1 GB (Q8_0) solo para los pesos; anadir margen para el contexto KV (hasta 32K tokens con Q8_0).
- GPU recomendadas: la model card indica que cabe en GPU de 24 GB o mas y en Mac con Apple Silicon hasta 32K de contexto con Q8_0; por tamano, tambien es viable en GPU de consumo de 8-12 GB con cuantizaciones Q4/Q5.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_M o inferiores; con 6 GB, Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp (comando de ejemplo en la model card: `llama-cli -hf Xylolabs/Phi-4-mini-reasoning-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores basados en llama.cpp). vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-GGUF | ~3,84 B | hasta 32K (Q8_0) | GGUF | MIT | Cuantizaciones imatrix de Q2_K a Q8_0 |
| microsoft/Phi-4-mini-reasoning | ~3,84 B | no disponible | safetensors (modelo original) | MIT | Modelo base en BF16; requiere mayor VRAM |
| Otras cuantizaciones GGUF de Phi-4-mini-reasoning | ~3,84 B | no disponible | GGUF | MIT | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: en Q2_K la coincidencia top-1 cae al 44,01% en WikiText-2, lo que la hace inadecuada para tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los modelos de razonamiento de ~3,8 B; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue sin evaluacion previa.
- Soporte de tool calling no confirmado en la informacion proporcionada.
- La ventana de 32K se reporta para Q8_0; con cuantizaciones menores o hardware limitado puede ser necesario reducir el contexto.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base de Microsoft por si hubiera terminos adicionales no reflejados en la informacion disponible.
- El repositorio ocupa 36,9 GB porque incluye todas las variantes de cuantizacion; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de la herramienta de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq

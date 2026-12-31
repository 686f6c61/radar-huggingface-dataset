# WaterTechExplained/WaterTech-Qwen3-8B-v1-GGUF

## Resumen

WaterTech-Qwen3-8B-v1-GGUF es un modelo de lenguaje de 8.190 millones de parametros derivado de Qwen/Qwen3-8B mediante ajuste fino con LoRA en precision BF16, especializado en ingenieria de aguas residuales y tratamiento de agua. Lo publica el proyecto WaterTechExplained y esta orientado a ingenieros de proceso y consultores que trabajan con expedientes confidenciales de estaciones depuradoras (EDAR/EDAR), revisiones de DBO y diagnostico de conformidad con normativa QCVN y EPA. Uno de sus ejes es la reduccion de alucinaciones: el autor reporta una mejora en su propia prueba de rechazo de preguntas fuera de dominio, que pasa del 52,2 % en el Qwen3-8B base al 98,9 % en este modelo.

Se distribuye como un unico fichero GGUF cuantizado en Q4_K_M de 4,68 GiB (5.027.791.232 bytes), pensado para ejecucion local sin nube via Ollama o llama.cpp. El modelo soporta seis idiomas (ingles, vietnamita, espanol, japones, chino y arabe) y se licencia bajo Apache 2.0, lo que permite uso comercial. La relevancia actual radica en que combina un modelo base de 8B relativamente asequible en hardware de escritorio con un comportamiento calibrado para rechazar consultas fuera de su dominio tecnico, un requisito habitual en contextos regulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivativo de Qwen3-8B (no disponible el detalle interno en la informacion proporcionada) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF monolitico de 4,68 GiB) |
| Idiomas soportados | ingles (en), vietnamita (vi), espanol (es), japones (ja), chino (zh), arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero, sin particionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B como base y se ajusta mediante LoRA en precision nativa BF16, segun indica el autor en la model card, ejecutado en una instancia A100-80GB de Modal. La model card reporta un `eval_loss = 0.3998`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO.

El autor publica una prueba comparativa propia de 192 casos en seis idiomas (12 de humo, 90 de fidelidad numerica, 54 de negativas duras y 36 de rechazo por desajuste de dominio), que mide la capacidad de rechazar preguntas fuera de dominio y de mantener fidelidad numerica. No se detallan innovaciones de inferencia como decodificacion especulativa ni tecnicas de atencion lineal.

## Capacidades

- Generacion de texto conversacional en seis idiomas: ingles, vietnamita, espanol, japones, chino y arabe.
- Rechazo calibrado de consultas fuera de dominio (anti-alucinacion) en temas de ingenieria de aguas residuales, tratamiento de agua, DBO y normativa QCVN/EPA.
- El autor reporta un 100,0 % de fidelidad numerica y un 0,0 % de falsos rechazos en su prueba de seis idiomas.
- Integracion con RAG: las etiquetas del modelo incluyen `rag` y `anti-hallucination`.
- Despliegue local con Ollama (incluye Modelfile) y formato GGUF compatible con llama.cpp.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, capacidades de agente o modo de razonamiento extendido.

## Casos de uso

- Revision de expedientes de EDAR: consultas en local sobre documentacion tecnica confidencial de estaciones depuradoras sin enviar datos a la nube, gracias a la ejecucion offline en un fichero GGUF de 4,68 GiB.
- Control de calidad de valores de DBO y parametros de diseno: comprobacion de coherencia numerica en informes, caso de uso reforzado por el 100,0 % de fidelidad numerica declarado por el autor en su prueba.
- Diagnostico de conformidad normativa (QCVN/EPA): comparacion de resultados de proceso con limites regulatorios, con rechazo explicito cuando la pregunta queda fuera del dominio del modelo.
- Asistente de RAG sobre biblioteca tecnica: integrado en modo recuperacion, el modelo responde con contexto de guias y fichas de campo y evita inventar cifras cuando el contexto no contiene datos.
- Formacion de operadores de planta en varios idiomas: soporte a equipos multilingues (EN/VI/ES/JA/ZH/AR) en la misma estacion de trabajo.
- Demostraciones y laboratorios interactivos: el autor ofrece un Space y aplicaciones de simulacion; el modelo puede usarse como motor conversacional de esas herramientas para usuarios desktop.
- Evaluacion comparativa de base frente a ajustado: el modelo sirve como referencia para mediciones de calibracion de rechazo, dado que su benchmark compara directo contra Qwen3-8B.

## Benchmarks y rendimiento

El autor publica una prueba propia de 192 casos en seis idiomas (denominada "6-Language Gate"). Los datos se muestran tal como aparecen en la model card; no son benchmarks publicos estandar como MMLU o HumanEval.

| Modelo | Tamaño (Q4_K_M) | Smoke (12) | Fidelidad numerica (90) | Falsos rechazos | Rechazo negativas duras (54) | Rechazo por desajuste (36) | Rechazo global anti-alucinacion (90) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-8B (base) | ~4,68 GiB | 12/12 | 98,9 % | 1,1 % | 61,1 % | 38,9 % | 52,2 % |
| WaterTech-Qwen3-8B-v1 (este modelo) | 4,68 GiB | 12/12 | 100,0 % | 0,0 % | 98,2 % | 100,0 % | 98,9 % (+46,7 pts) |
| WaterTech-Qwen3-4B-v2 | 2,38 GiB | 12/12 | 100,0 % | 0,0 % | 100,0 % | 100,0 % | 100,0 % |
| WaterTech-Qwen3-1.7B-v3.3 | 1,06 GiB | 12/12 | 100,0 % | 1,1 % | 98,2 % | 97,2 % | 97,8 % |

El autor tambien reporta un 100,0 % en EN/ES/JA/ZH/AR en fidelidad, negativas duras, desajuste y falsos rechazos, y `eval_loss = 0.3998`.

No se han publicado resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 4,68 GiB (5.027.791.232 bytes). Con overhead de KV cache y runtime de llama.cpp/Ollama, se puede ejecutar con comodidad en GPUs de 8 GB de VRAM o mas.
- GPU recomendadas: para uso de escritorio, cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070 y superiores). Para servidores, A100-80GB es la configuracion usada por el autor durante el ajuste, pero no es necesaria para inferencia cuantizada.
- Compatible con consumer GPU: si, en la mayoria de GPUs modernas con 8 GB o mas de VRAM; el modelo base de 8B en Q4_K_M es un objetivo habitual para 8-12 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/WaterTechExplained/WaterTech-Qwen3-8B-v1-GGUF:Q4_K_M` o via Modelfile), llama.cpp y servidores compatibles con GGUF. El autor proporciona una pagina de pruebas en localhost en watertechexplained.tech.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GGUF Q4_K_M | Idioma | Licencia | Rechazo global anti-alucinacion (prueba del autor) |
|---|---|---|---|---|---|---|
| Qwen/Qwen3-8B (base) | ~8.190 M | no disponible | ~4,68 GiB | no especificado | Apache 2.0 | 52,2 % |
| WaterTech-Qwen3-8B-v1 | 8.190 M | no disponible | 4,68 GiB | en, vi, es, ja, zh, ar | Apache 2.0 | 98,9 % |
| WaterTech-Qwen3-4B-v2 | ~4 B | no disponible | 2,38 GiB | en, vi, es, ja, zh, ar (etiquetas del modelo) | Apache 2.0 | 100,0 % |
| WaterTech-Qwen3-1.7B-v3.3 | ~1,7 B | no disponible | 1,06 GiB | no detallado | Apache 2.0 | 97,8 % |

Los tres modelos de la comparativa pertenecen al mismo autor y familia, por lo que la diferencia de parametros y tamaño de fichero permite elegir segun el hardware disponible. No se dispone de datos de modelos de terceros especializados en tratamiento de agua en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: aunque el autor reporta un 98,9 % de rechazo en su prueba propia, el modelo comparte la base generativa de Qwen3-8B y no se documentan pruebas independientes. Su rendimiento fuera de temas de aguas residuales puede degradarse respecto al base.
- Contexto e idioma: no se especifica la longitud de contexto de Qwen3-8B en la ficha; los seis idiomas son los etiquetados por el autor y el soporte multilingue no se ha medido en pruebas estandarizadas.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero hereda las condiciones del modelo base Qwen3-8B, cuyo uso tambien es Apache 2.0 segun la model card.
- Uso en produccion: el benchmark es interno del autor (192 casos propios), no un benchmark externo validado; no se recomienda usar las metricas como garantia sin evaluacion propia.
- El nombre del modelo incluye "GGUF" y solo se publica la cuantizacion Q4_K_M; no se ofrecen variantes en BF16 o Q8 para todos los escenarios.
- No hay informacion sobre soporte de tool calling ni agentes; si el caso de uso lo requiere, no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-8B-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Space de demostracion: https://huggingface.co/spaces/WaterTechExplained/WaterTech-Lab-Demo
- Probador local en navegador: https://watertechexplained.tech/tools/offline-ai-desktop.html
- Sitio del proyecto: https://watertechexplained.tech/
- WaterTech-Qwen3-4B-v2-GGUF: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-4B-v2-GGUF
- WaterTech-Qwen3-1.7B-v3.3-GGUF: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-1.7B-v3.3-GGUF

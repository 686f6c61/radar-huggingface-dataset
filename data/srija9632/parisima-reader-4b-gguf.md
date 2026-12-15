# Srija9632/parisima-reader-4b-GGUF

## Resumen

PARISIMA reader 4B es un modelo especializado en extraccion estructurada de informacion legal india, desarrollado por Srija Malhar (usuario Srija9632) para el Adaptive Intelligence Challenge de Adaption. Se trata de un ajuste LoRA sobre Qwen3.5-4B, entrenado con 1.927 filas verificadas, que convierte el relato de un cliente sobre una disputa civil india (en ingles, hindi, marati, tamil, telugu, canares o bengali) en un fichero JSON de caso. La distribucion publicada en este repositorio es la version cuantizada en GGUF para ejecucion local sin GPU.

El modelo forma parte del sistema PARISIMA, donde el modelo actua como "lector" y la logica determinista (calculo de plazos con `reckoner.py` y verificacion con `guard.py`) se ejecuta fuera del modelo. Esta separacion es relevante porque evita que el modelo tenga que calcular fechas limite del Limitation Act indio, delegando esa parte en codigo verificable. El enfoque offline responde a un requisito de confidencialidad: el relato privilegiado del cliente no sale del ordenador del abogado.

El modelo tiene 4.205.751.296 parametros (aproximadamente 4,2 mil millones), se distribuye bajo licencia Apache-2.0 y esta disponible en dos cuantizaciones GGUF (Q4_K_M y Q8_0). Su relevancia actual radica en que ofrece una alternativa local, auditable y multilingue para tareas de extraccion legal en un contexto (India) con alta diversidad linguistica y requisitos estrictos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B con adaptador LoRA fusionado en 128 capas; 0 capas en la torre de vision) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (2,74 GB), Q8_0 (4,48 GB) |
| Idiomas soportados | Ingles (en), hindi (hi), marati (mr), tamil (ta), telugu (te), canares (kn), bengali (bn) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de Qwen3.5-4B, un transformer de 4,2 mil millones de parametros. El adaptador se fusiono en 128 capas del modelo base y no se aplico ninguna modificacion a la torre de vision, lo que indica que la tarea objetivo es exclusivamente textual. El proceso de conversion a GGUF se realizo con `convert_hf_to_gguf.py --no-mtp` y `llama-quantize` de llama.cpp (commit `21c8a8b9`).

El entrenamiento se baso en 1.927 filas verificadas de cuentas de disputas civiles indias, segun indica la model card. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni sobre el uso de RLHF o DPO. La innovacion tecnica principal del sistema no esta en el modelo en si, sino en su integracion con componentes deterministas: el modelo genera un fichero JSON de caso que posteriormente pasa por un guard de verificacion (`guard.py`) y un calculador de plazos (`reckoner.py`), de modo que el calculo de fechas limite del Limitation Act no depende del modelo. Existe una version anterior del lector entrenada con 1.390 filas, conservada en el tag `v1-reader-1390`.

## Capacidades

- Extraccion estructurada: convierte el relato libre de un cliente sobre una disputa civil india en un fichero JSON de caso con campos definidos.
- Multilingue: procesa cuentas en ingles, hindi, marati, tamil, telugu, canares y bengali.
- Dominio legal indio: orientado especificamente a disputas civiles y al Limitation Act.
- Ejecucion offline: disenado para correr en local sin GPU, con llama.cpp o Ollama.
- Integracion con pipeline determinista: el JSON generado se valida con `guard.py` y los plazos se calculan con `reckoner.py`.
- Conversacional: la etiqueta `conversational` aparece en los metadatos del Hub, aunque la funcion principal documentada es la extraccion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Extraccion de expedientes en despachos de abogados: el modelo recibe el relato del cliente y devuelve un JSON de caso estructurado que el abogado revisa. Es adecuado porque la tarea esta acotada y el resultado es verificable.
- Calculo asistido de plazos del Limitation Act: el modelo extrae los hechos y fechas relevantes del relato, y `reckoner.py` calcula el ultimo dia. La separacion evita errores de calculo del modelo.
- Atencion inicial multilingue en India: un cliente puede describir su disputa en hindi, tamil o bengali, y el modelo normaliza la informacion a un JSON comun para el despacho.
- Cumplimiento de confidencialidad: al ejecutarse en local con llama.cpp u Ollama, el relato privilegiado del cliente no se envia a ningun servicio externo.
- Evaluacion y auditoria de casos: el JSON generado y el resultado de `guard.py` permiten revisar por que el sistema llego a una conclusion, lo que facilita la supervision humana.
- Despliegue en entornos con recursos limitados: con Q4_K_M (2,74 GB) el modelo corre en CPU con 4 hilos a unos 17 segundos por cuenta, sin GPU.
- Prototipado de sistemas legales en idiomas indios: sirve como componente de extraccion en pipelines mayores que despues aplican logica juridica determinista.

## Benchmarks y rendimiento

La model card publica resultados sobre 23 cuentas redactadas a partir de sentencias reales del Tribunal Supremo y de tribunales de Delhi. La evaluacion se realizo en CPU de 4 hilos sin GPU.

| Test | Q4_K_M en CPU | Modelo a precision completa |
|---|---|---|
| 23 cuentas: el veredicto coincide con el tribunal | 10 de 23 | 8 de 23 |
| Mismas 23: ultimo dia exacto | 8 de 23 | 4 de 23 |
| Segundos por cuenta | aproximadamente 17 sin otra carga | no disponible |

El autor advierte que la diferencia entre Q4_K_M y precision completa (10 frente a 8, y 8 frente a 4) esta dentro del ruido de una muestra de solo 23 cuentas y no debe interpretarse como que 4 bits sean mejores. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita, pero el modelo esta pensado para ejecucion en CPU. Q4_K_M ocupa 2,74 GB y Q8_0 ocupa 4,48 GB en disco.
- GPU recomendadas: no se especifican. El autor documenta ejecucion en CPU de 4 hilos sin GPU.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion. Q4_K_M (2,74 GB) cabe en GPUs con 4 GB o mas de VRAM; Q8_0 (4,48 GB) requiere al menos 6 GB. No se detallan modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (mediante `Modelfile`) y el script `parisima_offline.py`, que solo requiere la biblioteca estandar de Python.
- Latencia y throughput: aproximadamente 17 segundos por cuenta con Q4_K_M en CPU de 4 hilos sin otra carga. No se proporcionan cifras de throughput en tokens por segundo ni latencias en GPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El modelo esta especializado en extraccion legal india, una tarea de nicho para la que no se documentan alternativas comparables en la model card ni en los metadatos del Hub.

## Limitaciones y advertencias

- Riesgo de alucinacion en la extraccion de hechos y fechas: el propio autor indica que la salida es "un calculo para que un abogado lo revise, no asesoramiento legal".
- Precision limitada: en la evaluacion con 23 cuentas reales, solo 10 de 23 veredictos coinciden con el tribunal y 8 de 23 aciertan el ultimo dia exacto con Q4_K_M. La muestra es pequena y los resultados deben interpretarse con cautela.
- Contexto: no se especifica la longitud de contexto del modelo; el ejemplo de ejecucion usa `-c 4096`, lo que sugiere que cuentas muy largas pueden truncarse.
- Idiomas: aunque se listan siete idiomas, no se documenta el rendimiento por idioma; el entrenamiento se realizo con 1.927 filas, lo que puede implicar cobertura desigual entre lenguas.
- Licencia: Apache-2.0 permite uso comercial, pero la salida del modelo no constituye asesoramiento legal y su uso en produccion requiere supervision humana.
- Dependencia de componentes externos: el sistema completo necesita `guard.py` y `reckoner.py`; el modelo por si solo no calcula plazos ni valida el JSON.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a entradas adversarias.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Srija9632/parisima-reader-4b-GGUF
- Modelo base (adaptador LoRA): https://huggingface.co/Srija9632/adaption_indian_civil_dispute_extract
- Dataset de evaluacion PARISIMA-Bench: https://huggingface.co/datasets/Srija9632/parisima-bench
- Repositorio GitHub del proyecto: https://github.com/SrijaMalhar/PARISIMA
- Demo en vivo: https://srijamalhar.github.io/PARISIMA/
- Resultados de evaluacion con sentencias reales: https://github.com/SrijaMalhar/PARISIMA/blob/main/results/real_judgments.md
- Script de evaluacion GGUF: https://github.com/SrijaMalhar/PARISIMA/blob/main/eval/gguf_eval.py
- Version anterior del lector (1.390 filas): https://huggingface.co/Srija9632/parisima-reader-4b-GGUF/tree/v1-reader-1390

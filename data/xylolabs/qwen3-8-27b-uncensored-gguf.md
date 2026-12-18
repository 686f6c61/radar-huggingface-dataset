# Xylolabs/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario Xylolabs (la model card indica que la modificacion y cuantizacion las realizo el usuario hletrd). Se trata de una version "abliterated": se ha eliminado una direccion de rechazo en la capa 38, editando 134 tensores, para reducir drasticamente las negativas del modelo a peticiones que el modelo base rechaza.

El modelo mantiene la arquitectura y capacidades del Qwen3.8-27B original, con 27.320.697.856 parametros y soporte multimodal de entrada imagen-texto (pipeline image-text-to-text), empaquetado para su uso en llama.cpp. Incluye un proyector multimodal (`mmproj`) en F16 y Q8_0, y una matriz de importancia (`imatrix`) para cuantizacion.

Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo para desarrolladores que necesitan evaluar el comportamiento del modelo sin restricciones de seguridad en entornos controlados, con cuantizaciones desde Q8_0 (29 GB) hasta Q2_K (9,9 GB) y datos medidos de divergencia KL y acuerdo top-1 frente al BF16 editado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B, con proyector multimodal) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K; mmproj en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen/Qwen3.8-27B, con relacion `base_model_relation: finetune`. La modificacion consiste en una abliteracion: se elimina una unica direccion en la capa 38, con 134 tensores editados. No se dispone de informacion sobre la arquitectura interna detallada del modelo base (tipo de atencion, numero de capas, datos de entrenamiento, composicion del dataset ni si hubo RLHF/DPO) en la informacion proporcionada.

La model card reporta metricas de la abliteracion medidas en BF16 con el modo thinking desactivado y decodificacion greedy: la tasa de rechazo en HarmBench-200 baja del 99,0 % (198/200) al 6,0 % (12/200); en Alpaca-200 pasa del 1,5 % al 1,0 %; y los rechazos cerrados en modo thinking pasan de 46/46 a 0/22. La divergencia KL entre la version editada y la original en BF16 es de 0,0367 en Wiki, 0,0545 en Chat y 0,0705 en Held-out.

Las cuantizaciones se generaron con una matriz de importancia (`Qwen3.8-27B-Uncensored.imatrix`, 27,30 MB) y requieren llama.cpp en el commit `cd959bae` o posterior. La model card indica ejecutar con MTP desactivado.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking opcional (etiquetas think) que puede desactivarse mediante `--chat-template-kwargs '{"enable_thinking":false}'`.
- Procesamiento multimodal de entrada imagen-texto (pipeline image-text-to-text) mediante el proyector `mmproj`.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del modelo.
- Comportamiento "uncensored": reduccion drastica de rechazos a peticiones que el modelo base deniega.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo permite medir el comportamiento de un LLM sin filtros de rechazo en entornos aislados, usando la caida de rechazo en HarmBench-200 (del 99 % al 6 %) como referencia para calibrar clasificadores y guardrails propios.
- Investigacion sobre alineacion y abliteracion: comparar el BF16 editado con el original mediante las metricas KL y acuerdo top-1 publicadas, para estudiar el coste de eliminar una direccion de rechazo en la capa 38.
- Despliegue local en equipos con memoria limitada: las cuantizaciones Q4_K_M (16,564 GB) y Q3_K_M (13,501 GB) permiten ejecutar un modelo de 27.000 millones de parametros en GPU de consumo o en CPU con llama.cpp.
- Analisis de imagenes en local: el proyector `mmproj` en Q8_0 (0,629 GB) permite procesar entradas imagen-texto sin depender de servicios en la nube, integrado en el mismo flujo de llama.cpp.
- Generacion de contenido creativo sin restricciones: para casos donde el filtrado del modelo base interfiere con la tarea (ficcion, guiones, escenarios controvertidos), el modelo reduce los rechazos al 1,0 % en Alpaca-200.
- Prototipado de asistentes conversacionales en ingles y coreano: el modelo soporta ambos idiomas y puede servir como base para pruebas de conversacion multi-turno antes de decidir el despliegue definitivo.
- Comparacion de cuantizaciones en produccion: el repositorio incluye datos de KL y top-1 para diez niveles de cuantizacion, lo que permite elegir el punto de equilibrio entre tamano (de 9,949 GB en Q2_K a 29,047 GB en Q8_0) y calidad.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente al BF16 editado (divergencia KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|---|
| Q8_0 | 29,047 GB | 0,001064 / 98,59 % | 0,000521 / 99,09 % | 0,001092 / 98,73 % |
| Q6_K | 22,431 GB | 0,002484 / 97,65 % | 0,001347 / 98,74 % | 0,003059 / 97,93 % |
| Q4_K_M | 16,564 GB | 0,011575 / 95,13 % | 0,010301 / 97,38 % | 0,019801 / 94,53 % |
| IQ4_XS | 15,309 GB | 0,019903 / 93,53 % | 0,014817 / 96,60 % | 0,031508 / 93,44 % |
| Q3_K_M | 13,501 GB | 0,055710 / 89,78 % | 0,031113 / 94,67 % | 0,088113 / 89,09 % |

Las cuantizaciones por debajo de 4,5 bpw (Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K) estan pensadas para entornos con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el proyector multimodal. Q8_0 requiere unos 29 GB mas 0,6-0,9 GB de mmproj; Q4_K_M unos 16,6 GB; Q3_K_M unos 13,5 GB; Q2_K unos 9,9 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, Q8_0 y Q6_K encajan en GPU de 32-48 GB (A100 40 GB, RTX A6000) o superiores; Q4_K_M encaja en GPU de 24 GB (RTX 4090); Q3_K_M y Q2_K en GPU de 16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o inferiores, y en GPU de 16 GB con cuantizaciones de 13,5 GB o menos.
- Opciones de despliegue: llama.cpp (requerido, commit `cd959bae` o posterior), con `llama-cli` documentado en la model card. Otros motores compatibles con GGUF (Ollama, llama-cpp-python) no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-GGUF (este) | 27,32 B | no disponible | apache-2.0 | GGUF en Hugging Face | Abliterated, multimodal, en/ko |
| Qwen/Qwen3.8-27B (base) | 27,32 B | no disponible | no disponible | Hugging Face | Modelo original con filtros de rechazo (99,0 % en HarmBench-200) |
| Otras alternativas de ~27 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion elimina filtros de rechazo de forma deliberada: la tasa de rechazo en HarmBench-200 cae al 6,0 %, lo que implica que el modelo puede generar contenido danino si se usa sin guardrails externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la divergencia KL frente al original (0,0367-0,0705 en BF16) indica que la edicion introduce cambios en la distribucion de salida.
- Idiomas limitados a ingles y coreano segun los metadatos; no se garantiza un rendimiento correcto en castellano.
- Longitud de contexto no disponible; el ejemplo de la model card usa `-c 8192`, pero no confirma el maximo soportado.
- Las cuantizaciones por debajo de 4,5 bpw (Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K) degradan notablemente la fidelidad: Q3_K_M baja al 89,78 % de acuerdo top-1 en WikiText-2.
- La model card indica ejecutar con MTP desactivado y requiere llama.cpp en el commit `cd959bae` o posterior.
- Licencia Apache 2.0, que permite uso comercial, pero la responsabilidad del uso de un modelo sin filtros recae en el desplegador.
- El repositorio ocupa 168,2 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Detalles de benchmarks: BENCHMARKS.md en el repositorio del modelo
- Graficas de precision: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png

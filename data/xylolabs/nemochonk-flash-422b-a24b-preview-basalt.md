# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Basalt es un empaquetado cuantizado del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por Xylolabs el 27 de diciembre de 2026. Se distribuye en formato Basalt, una librería de inferencia orientada a ejecutar modelos MoE de gran tamano sobre hardware de un solo nodo —concretamente una NVIDIA DGX Spark— reduciendo el coste en memoria mediante cuantizacion selectiva y lectura de expertos desde SSD.

El pack ocupa 244,4 GB y conserva los expertos enrutados en su formato MXFP4 original, mientras que las proyecciones densas se almacenan en MXFP8. El modelo base es un Mixture-of-Experts de 422B parametros totales con 24B activos por token, lo que lo sitúa en la categoria de modelos frontera servibles en entornos de escritorio o estaciones compactas. La relevancia inmediata reside en que demuestra inferencia funcional de un modelo de este tamano sobre una unica DGX Spark con 128 GB de memoria unificada, a costa de recurrir al almacenamiento SSD para parte de los expertos.

La licencia es la Mistral 5 Ecosystem Open-Weight License, con restricciones comerciales relevantes para proveedores de servicios de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) heredada del modelo base; cuantizacion Basalt con expertos MXFP4 y proyecciones densas MXFP8 |
| Parametros totales | 422B (segun denominacion del modelo base) |
| Parametros activos | 24B (segun denominacion del modelo base) |
| Longitud de contexto | 4.096 tokens por defecto en el lanzador; configurable (ejemplo documentado: 16.384 tokens) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones densas); empaquetado propietario Basalt |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (requiere licencia comercial adicional en los supuestos descritos en la seccion de limitaciones) |
| Formato de pesos | Basalt pack (244,4 GB); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 422B parametros totales y 24B activos. Esta publicacion no entrena el modelo: es una cuantizacion del checkpoint mistralai/NemoChonk-Flash-422B-A24B-Preview con relacion `base_model_relation: quantized`. Xylolabs aplica su formato Basalt, que mantiene los expertos enrutados en MXFP4 y almacena las proyecciones densas en MXFP8, reduciendo el peso total a 244,4 GB. Parte de los expertos se leen bajo demanda desde SSD en lugar de residir en memoria unificada.

El pack incluye el drafter MTP (multi-token prediction) del modelo base, aunque el lanzador `serve.sh` lo deja desactivado por defecto porque no aporta ganancia medible (5,63 tok/s con el activo frente a 5,64 tok/s sin el). La evaluacion de precision se realizo en una H200 aplicando el redondeo MXFP8 del pack a los pesos densos y comparando con el modelo original: la divergencia KL media fue de 0,0062.

## Capacidades

- Generacion de texto autoregresiva en modo chat y completado, segun el pipeline `text-generation`.
- Razonamiento y generacion de codigo heredados del modelo base (no se documentan evaluaciones especificas en esta model card).
- Capacidad de contexto largo configurable: el lanzador permite fijar la ventana por argumento; se documenta un caso de recuperacion de una etiqueta en un texto de 9.037 tokens.
- Multilingue: no disponible (la model card no declara idiomas soportados).
- Tool calling, agentes y modo pensamiento: no documentados en la informacion disponible para esta cuantizacion.
- Inferencia multi-usuario concurrente: soportada tecnicamente, pero limitada por el ancho de banda del SSD (8 peticiones concurrentes suman 3,12 tok/s).

## Casos de uso

- **Asistentes de codigo en estacion local**: un desarrollador puede ejecutar un MoE de 422B/24B activos en una DGX Spark sin salida a la nube, usando el endpoint compatible con la API OpenAI en `http://127.0.0.1:8080/v1`, lo que permite integrarlo con clientes tipo Continue, Cline o Aider que esperan esa interfaz.
- **Procesamiento de documentos extensos con recuperacion**: con la ventana ampliada a 16.384 tokens, el modelo puede localizar informacion concreta dentro de documentos de varios miles de palabras, como demuestra el caso documentado de 9.037 tokens, adecuado para extraccion de datos de contratos o informes.
- **Prototipado y evaluacion de cuantizacion**: investigadores que quieran medir el impacto de MXFP8/MXFP4 sobre el modelo base disponen de la tabla de divergencia KL (0,0067 en WikiText-2, 0,0039 en chat, 0,0080 en held-out) y del codigo de evaluacion para replicar el analisis en sus propios datos.
- **Servicio de generacion de baja concurrencia en entornos de laboratorio**: para un equipo pequeno que necesita generacion de texto en lote interno sin GPU de datacenter, un unico despliegue con 98,4 GiB de memoria unificada en uso cubre el requisito, aceptando un rendimiento de 5,64 tok/s en generacion.
- **Investigacion sobre inferencia con expertos en almacenamiento**: el caso de uso tecnico es validar arquitecturas de offloading a SSD para MoE; el pack documenta una mejora de 708 s a tiempos de prefill de 39,80 tok/s para 512 tokens tras aplicar el parche, lo que lo convierte en una referencia para estudiar el cuello de botella de memoria.
- **Punto de control para destilacion o evaluacion comparativa**: al conservar la semantica del modelo base con una divergencia KL de 0,0062, sirve como referencia de pesos reducidos frente a los originales en bfloat16 cuando no se dispone de memoria para el checkpoint completo.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en una DGX Spark (mediana y rango sobre tres entradas):

| Metrica | Valor |
|---|---|
| Prefill pp512 | 39,80 tok/s (rango 39,36–39,91) |
| Generacion tg128 | 5,64 tok/s (rango 5,64–6,00) |
| Generacion con MTP drafter activo | 5,63 tok/s |
| Prefill antes del parche de lectura desde SSD | 512 tokens en 708 s |
| Tiempo de primera carga | 14,5 s; 98,4 GiB de memoria unificada en uso |
| 8 peticiones concurrentes | 3,12 tok/s en total |

Precision frente al modelo original (redondeo MXFP8 de pesos densos, medido en H200):

| Conjunto de texto | Divergencia KL | Concordancia top-1 |
|---|---|---|
| WikiText-2 | 0,0067 ± 0,0006 | 96,8 % |
| Chat | 0,0039 ± 0,0004 | 97,5 % |
| Held-out | 0,0080 ± 0,0020 | 97,0 % |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **Memoria**: 98,4 GiB de memoria unificada en uso tras la carga inicial; el espacio total del pack es de 244,4 GB, de los que una parte se lee desde SSD. Se recomienda un SSD local con al menos 260 GB libres.
- **Hardware validado**: NVIDIA DGX Spark (Arm64, CUDA 13 en `/usr/local/cuda`). El rendimiento documentado corresponde exclusivamente a esta plataforma.
- **GPU alternativas**: no disponibles. La model card no reporta resultados en A100, H100 ni RTX 4090; una H200 se uso solo para evaluar la precision, no para medir throughput.
- **Cabe en GPU de consumo**: no disponible. 98,4 GiB de memoria unificada excede la VRAM de cualquier GPU de consumo actual (RTX 4090: 24 GB), por lo que no cabe en consumer GPU sin esquemas de offloading adicionales no documentados.
- **Despliegue**: lanzador oficial `serve.sh` sobre el repositorio jesdga95/basalt, que compila Basalt parcheado y expone un endpoint `/v1` compatible con la API OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 39,80 tok/s en prefill de 512 tokens y 5,64 tok/s en generacion de 128 tokens en una DGX Spark; con ocho peticiones simultaneas la suma cae a 3,12 tok/s por saturacion del SSD.
- **Requisitos de build**: Linux Arm64 con CUDA 13, Git, curl, CMake, Ninja, compilador de C++ y Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Basalt | 422B totales / 24B activos | 4.096 por defecto, ampliable | 39,80 tok/s pp512 y 5,64 tok/s tg128 en DGX Spark | Mistral 5 Ecosystem Open-Weight | Hugging Face (Basalt) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Otros MoE de ~400B (p. ej. clase DeepSeek/Llama de 400B+) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos en la informacion disponible para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- **Licencia restrictiva**: la Mistral 5 Ecosystem Open-Weight License exige una licencia comercial separada si el usuario o un afiliado opera un negocio de Model as a Service, o si los ingresos combinados superan los 1.000 millones de USD en cualquier periodo de 12 meses consecutivos. Existen excepciones para evaluaciones internas temporales y para el acceso a traves de productos oficiales de Mistral. Debe revisarse `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- **Cuello de botella de almacenamiento**: con ocho peticiones simultaneas el rendimiento agregado cae a 3,12 tok/s porque el SSD es el limitante. El pack no escala horizontalmente en concurrencia en una unica DGX Spark.
- **Perdida de precision por cuantizacion**: la divergencia KL media frente al modelo original es de 0,0062, con una concordancia top-1 entre el 96,8 % y el 97,5 %. La proximidad a la calidad original no es exacta y debe validarse por tarea.
- **Riesgo de alucinacion**: no se publican evaluaciones de fidelidad factual ni tasas de alucinacion; al tratarse de un MaaS local con ventana por defecto de 4.096 tokens, el riesgo de respuestas no fundamentadas en contextos largos debe validarse.
- **Idiomas**: no documentados. No se puede asumir cobertura multilingue sin evaluacion previa.
- **Portabilidad**: el despliegue documentado esta ligado a Linux Arm64 con CUDA 13 y a DGX Spark; no se ofrecen pesos en safetensors, GGUF ni adaptaciones a otros backends.
- **Contexto por defecto reducido**: el lanzador arranca con 4.096 tokens; el usuario debe pasar explicitamente el argumento de contexto para explotar ventanas mayores, con el correspondiente aumento de memoria.
- **Drafter MTP sin beneficio**: el pack incluye el drafter MTP del modelo base, pero su activacion no mejora el throughput (5,63 frente a 5,64 tok/s) en la medicion documentada.
- **Datos de rendimiento limitados**: todas las cifras de rendimiento proceden de una unica plataforma (DGX Spark) y de tres entradas; no hay datos en A100, H100 u otras GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-basalt/
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Lanzador: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt/resolve/main/serve.sh
- Benchmarks: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt/blob/main/BENCHMARKS.md
- Precisión (CSV): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Basalt/blob/main/NOTICE

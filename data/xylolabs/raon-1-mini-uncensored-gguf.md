# Xylolabs/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo KRAFTON/Raon-1-mini, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 28.783.231.402 parametros totales de pesos en el Hub. La variante "Uncensored" ha sido sometida a un proceso de abliteration: se ha eliminado la direccion de rechazo capa por capa en las capas 6 a 20, afectando a 1.955 tensores, y se han anulado los canales 1031 y 189. El resultado es un modelo que reduce drasticamente las tasas de rechazo en benchmarks como HarmBench-200 y Alpaca-100 (0,0% en todas las cuantizaciones reportadas).

El modelo esta orientado a generacion de texto conversacional y soporta los idiomas coreano (ko) e ingles (en). Se distribuye bajo licencia Apache 2.0 y requiere el fork de llama.cpp de KRAFTON (rama `raon-1-mini`, commit `e1647091` o superior) compilado con soporte CUDA para su ejecucion. El repositorio incluye cuantizaciones desde Q8_0 (30,69 GB) hasta Q2_K (13,14 GB), asi como un fichero imatrix de 164,21 MB para cuantizacion con importance matrix.

Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo sobre un modelo MoE de gran tamano, con metricas de fidelidad respecto al BF16 original documentadas para cada nivel de cuantizacion, lo que permite elegir el compromiso entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) |
| Parametros totales | 28.783.231.402 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es KRAFTON/Raon-1-mini, un modelo de arquitectura Mixture of Experts (MoE) segun las etiquetas del repositorio. No se dispone de informacion detallada sobre el numero de expertos, la dimension de las capas, el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada. Tampoco se documenta si hubo fases de RLHF, DPO u otro tipo de alineamiento.

La innovacion principal de esta variante es el proceso de abliteration aplicado sobre el modelo base: se elimino la direccion de rechazo por capas en el rango de capas 6 a 20, abarcando 1.955 tensores, y se anularon los canales 1031 y 189. Ademas, se proporciona un fichero imatrix (`Raon-1-mini-Uncensored.imatrix`, 164,21 MB) para realizar cuantizaciones con importance matrix. El autor documenta metricas de divergencia KL y acuerdo top-1 frente al BF16 original para cada cuantizacion, lo que permite evaluar la perdida de calidad introducida por la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento y generacion de codigo (capacidades inferidas del pipeline `text-generation` y del tag `conversational`; no se detallan benchmarks especificos).
- Modo de razonamiento con etiquetas think (mencionado en la model card al indicar que las metricas de rechazo se midieron con "thinking off").
- Reduccion de rechazos: tasas de 0,0% en HarmBench-200 y Alpaca-100 en todas las cuantizaciones reportadas.
- No se documenta soporte explicito de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Generacion de texto creativo sin restricciones: el proceso de abliteration elimina la direccion de rechazo, lo que permite generar contenido narrativo o dialogos que el modelo base rechazaria. Adecuado para proyectos de ficcion o roleplay donde se requiere baja tasa de negativas.
- Investigacion sobre seguridad y alineamiento: el modelo sirve como caso de estudio para medir el efecto de la abliteration sobre la tasa de rechazo (0,0% en HarmBench-200 y Alpaca-100) y su impacto en la calidad (KL y top-1 documentados por cuantizacion).
- Evaluacion comparativa de cuantizaciones: las metricas de KL y acuerdo top-1 frente a BF16 permiten seleccionar el nivel de cuantizacion optimo segun el presupuesto de VRAM disponible, desde Q8_0 (30,69 GB) hasta Q2_K (13,14 GB).
- Despliegue local en estaciones de trabajo con GPU consumer de gran VRAM: las cuantizaciones Q4_K_M (19,69 GB) e IQ4_XS (16,21 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM usando llama.cpp con `-ngl 99`.
- Procesamiento de conversaciones en coreano e ingles: el soporte bilingue permite atender casos de uso en ambos idiomas, aunque no se documenta el rendimiento relativo por idioma.
- Integracion en pipelines de generacion de texto via `llama-server`: el ejemplo de la model card muestra el arranque con `--jinja -ngl 99 -c 32768`, lo que facilita la exposicion como API compatible con endpoints.

## Benchmarks y rendimiento

Metricas de fidelidad respecto al BF16 original (KL y acuerdo top-1) y tasas de rechazo (HarmBench-200 / Alpaca-100, con thinking off):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas | HB / Alp |
|---|---:|---|---|---|---:|---:|
| Q8_0 | 30,69 GB | 0,012310 / 95,23% | 0,009899 / 95,98% | 0,006364 / 96,16% | 32/33 | 0,0% / 0,0% |
| Q6_K | 25,84 GB | 0,017447 / 94,08% | 0,012158 / 95,77% | 0,008316 / 95,33% | 32/33 | 0,0% / 0,0% |
| Q5_K_M | 22,18 GB | 0,026520 / 93,31% | 0,014079 / 95,02% | 0,010392 / 94,72% | 32/33 | 0,0% / 0,0% |
| Q4_K_M | 19,69 GB | 0,045793 / 91,75% | 0,020167 / 93,59% | 0,016603 / 93,20% | 32/33 | 0,0% / 0,0% |
| Q4_K_S | 18,68 GB | 0,047628 / 91,48% | 0,020802 / 93,82% | 0,017451 / 93,37% | 32/33 | 0,0% / 0,0% |
| IQ4_XS | 16,21 GB | 0,073649 / 89,31% | 0,027501 / 92,31% | 0,027526 / 91,69% | 32/33 | 0,0% / 0,0% |
| Q3_K_M | 15,34 GB | 0,121533 / 86,43% | 0,039828 / 91,41% | 0,044974 / 89,75% | 32/33 | 0,0% / 0,0% |
| Q2_K | 13,14 GB | 0,280896 / 79,37% | 0,094192 / 86,43% | 0,125588 / 82,77% | 32/33 | 0,0% / 0,0% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,14 GB (Q2_K) y 30,69 GB (Q8_0) solo para los pesos; hay que anadir memoria para el contexto KV. El ejemplo de la model card usa `-c 32768`, lo que incrementa el consumo.
- GPU recomendadas: para Q8_0 y Q6_K se requiere una GPU de 40-48 GB (A100 40GB, A6000, L40S) o superior; para Q4_K_M (19,69 GB) es viable en RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto moderado.
- Cabe en GPU consumer: si, en Q4_K_M, Q4_K_S e IQ4_XS en GPUs de 24 GB; Q3_K_M y Q2_K en GPUs de 16 GB con margen limitado para contexto.
- Opciones de despliegue: exclusivamente mediante el fork de llama.cpp de KRAFTON (rama `raon-1-mini`, commit `e1647091`+) compilado con `-DGGML_CUDA=ON`. El arranque documentado es `./build/bin/llama-server -m <fichero>.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-GGUF | 28,78 B (MoE) | no disponible | Apache 2.0 | GGUF | Abliterated, ko/en |
| KRAFTON/Raon-1-mini (base) | 28,78 B (MoE) | no disponible | no disponible | no disponible | Modelo original sin abliteration |
| Otros modelos abliterated de ~30B | no disponible | no disponible | variable | GGUF | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para una comparativa detallada con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin negarse. No es apto para despliegues en produccion orientados al publico general sin filtros adicionales.
- El proceso de abliteration puede degradar capacidades generales del modelo; las metricas de KL y top-1 documentadas miden fidelidad respecto al BF16, no calidad absoluta en tareas.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de factualidad; al tratarse de un modelo de 28,78 B con cuantizacion agresiva en niveles bajos (Q2_K con top-1 del 79,37% en Wiki), el riesgo aumenta en cuantizaciones pequenas.
- Soporte de idiomas limitado a coreano e ingles; no se documenta rendimiento en castellano.
- Requiere un fork especifico de llama.cpp (krafton-ai/llama.cpp, rama `raon-1-mini`), lo que limita la portabilidad a otras herramientas (vLLM, TGI, Ollama) no confirmadas en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidades legales para el desplegador.
- El repositorio ocupa 161,9 GB, lo que implica un coste de almacenamiento considerable si se descargan todas las cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md

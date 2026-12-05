# webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF

## Resumen

WebBrain-LingLoop-8B-A1.3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por webbrain-one, orientado a la generación de texto y, de forma destacada, al uso de herramientas (tool calling) en entornos de agente. Cuenta con 7.906.024.864 parámetros totales y aproximadamente 1.300 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos eficientes en cómputo de inferencia pese a su tamaño nominal de 8B.

La innovación principal es su arquitectura de transformer con bucles (looped transformer): las capas centrales se ejecutan dos veces e intercambian estado a través de un adaptador de 12,63 millones de parámetros, entrenado con los pesos base de Ling-3.0-tiny congelados. Esta combinación de MoE y ejecución iterativa de capas busca mejorar la calidad del razonamiento y del uso de herramientas sin incrementar proporcionalmente el coste de inferencia.

Esta ficha corresponde a la versión GGUF del modelo, publicada para su uso nativo con llama.cpp. El autor ha publicado además una evaluación propia de cuantizaciones, en la que la variante Q4_K_M con salida BF16 alcanza el mejor promedio de ocho suites (57,51 %) con un tamaño de 5,13 GB, y la variante mixta IQ3_M de 4,34 GB obtiene 76/80 en BFCL de un solo turno. El modelo está pensado como motor local para agentes de navegador y tareas de automatización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer de bucles (bailingmoe3_loop); capas centrales ejecutadas dos veces con adaptador de 12,63 M de parámetros |
| Parametros totales | 7.906.024.864 (aprox. 7,9 B) |
| Parametros activos | Aprox. 1,3 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q6_K, Q4_K_M, Q4_K_M con salida BF16, IQ4_XS mixta con salida BF16, IQ3_M mixta con salida BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos denominada bailingmoe3_loop, derivada de la familia Ling-3.0. La particularidad estructural es el bucle: las capas centrales del transformer se ejecutan dos veces, intercambiando información entre pasadas mediante un adaptador de 12,63 millones de parámetros. Durante el entrenamiento de ese adaptador, los pesos base de Ling-3.0-tiny permanecen congelados, de modo que el ajuste se concentra en el mecanismo de iteración y no en el cuerpo principal del modelo. El resultado es un modelo de 7,9 B de parámetros totales con unos 1,3 B activos por token.

En las builds GGUF, todos los tensores del lector y las compuertas del bucle (loop reader/gate) se conservan en FP32, y solo se cuantizan los pesos base congelados. Esta decisión de ingeniería preserva la precisión del mecanismo de bucle, que es la parte más sensible del modelo, mientras se reduce el tamaño del resto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El autor tampoco detalla innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato de chat, según la etiqueta conversational del repositorio.
- Uso de herramientas y function calling, evaluado con BFCL en modalidad de un solo turno y multiturno.
- Razonamiento de múltiples pasos orientado a agentes, con mejora notable en la finalización de tareas multiturno respecto al modelo base (de 2/20 a 6/20).
- Automatización de navegador: el modelo está asociado al agente de navegador WebBrain y evaluado con observaciones de DOM en texto sobre MiniWoB++.
- Cumplimiento de instrucciones, medido con IFEval en modo estricto (77/120 en la variante Q4_K_M).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no disponible; las suites de evaluación no visuales se ponderan por separado de las visuales, pero no se documenta soporte de imagen.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Agente de navegador local: el modelo puede interpretar observaciones de DOM en texto y decidir la siguiente acción sobre la página, tal como se evalúa en MiniWoB++. Su tamaño reducido en cuantización Q4_K_M (5,13 GB) permite ejecutarlo en la misma máquina que el navegador sin depender de la nube.
- Automatización de tareas web repetitivas: rellenar formularios, extraer datos de páginas y encadenar pasos multiturno. La mejora en BFCL multiturno (6/20 frente a 2/20 del base) lo hace adecuado para flujos con varios pasos dependientes.
- Asistente de atención al cliente con herramientas: integrado mediante function calling para consultar pedidos, cambiar direcciones o abrir incidencias, con la ventaja de que los datos no salen del entorno local.
- Chat sobre documentos y PDF: el modelo forma parte del ecosistema WebBrain, que permite conversar con páginas y PDF; su ventana de contexto no está documentada, por lo que conviene validar el tamaño de documento antes de desplegarlo.
- Ejecución en portátiles y equipos de gama alta sin GPU dedicada de datacenter: con la variante IQ3_M de 4,34 GB cabe en GPUs de consumo con 6-8 GB de VRAM, lo que habilita asistentes de automatización en estaciones de trabajo personales.
- Evaluación y prototipado de agentes: al estar disponible en GGUF y con métricas publicadas por suite, sirve como referencia reproducible para comparar pipelines de tool calling en llama.cpp antes de pasar a modelos mayores.
- Sustituto ligero de modelos de 27B en tareas de herramientas: según las cifras del autor, se queda a 6,25 puntos de Qwen3.8-27B en BFCL con una huella de memoria mucho menor, lo que permite desplegarlo en entornos con restricciones de VRAM.

## Benchmarks y rendimiento

El autor publica evaluaciones propias sobre 700 casos ejecutados en una RTX 5090 con la misma build de llama.cpp. No se han publicado resultados de benchmarks estándar independientes (MMLU, HumanEval, GSM8K) en la información disponible.

| Build GGUF | Tamano | Media ocho suites | Media BFCL |
|---|---:|---:|---:|
| Q4_K_M con salida BF16 | 5,13 GB | 57,51 % | 59,38 % |
| Q4_K_M publicada | 5,62 GB | 57,00 % | 59,38 % |
| IQ3_M mixta con salida BF16 | 4,34 GB | 55,66 % | 57,50 % |
| BF16 | 15,85 GB | 54,31 % | 52,50 % |
| IQ4_XS mixta con salida BF16 | 4,95 GB | 53,65 % | 58,12 % |

Comparativa de tool calling (BFCL, media de dos suites):

| Modelo | Media BFCL |
|---|---:|
| Qwen3.8-27B | 67,50 % |
| WebBrain-LingLoop-8B-A1.3B | 61,25 % |
| Qwen3.6-35B-A3B | 53,13 % |
| Ling-3.0-tiny | 50,63 % |
| Inkling-2-Mini | 40,63 % |
| SenseNova-Loop-9B | 11,88 % |

Comparativa directa con Ternary Bonsai 2.5 27B PTQ1_0 (5,99 GB):

| Prueba | LingLoop Q4_K_M | Bonsai PTQ1_0 |
|---|---:|---:|
| BFCL un solo turno | 75/80 (93,75 %) | 72/80 (90,00 %) |
| BFCL multiturno | 5/20 (25,00 %) | 5/20 (25,00 %) |
| IFEval estricto | 77/120 (64,17 %) | 73/120 (60,83 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 4,3 GB con IQ3_M mixta, 5,1 GB con Q4_K_M de salida BF16, 5,6 GB con Q4_K_M estándar, 7,3 GB con Q6_K y 15,9 GB con BF16, sin contar el espacio para el contexto KV.
- GPU recomendadas: RTX 5090 (usada por el autor para las evaluaciones), RTX 4090, RTX 4080, RTX 3090 y GPUs de datacenter como A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, desde modelos con 6-8 GB de VRAM en cuantizaciones IQ3_M o Q4_K_M; con 12-16 GB se puede usar Q6_K o Q4_K_M con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; los endpoints son compatibles según las etiquetas del repositorio. Para vLLM o TGI sería necesario el checkpoint en safetensors del modelo base.
- Latencia y throughput: no disponibles de forma explícita; al tener unos 1,3 B de parámetros activos, el coste por token es sustancialmente menor que el de un modelo denso de 8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebBrain-LingLoop-8B-A1.3B | 7,9 B totales / 1,3 B activos | no disponible | 61,25 % | no disponible | GGUF y safetensors en Hugging Face |
| Qwen3.8-27B | 27 B | no disponible | 67,50 % | no disponible | no disponible en la información |
| Qwen3.6-35B-A3B | 35 B totales / 3 B activos | no disponible | 53,13 % | no disponible | no disponible en la información |
| Ling-3.0-tiny | no disponible | no disponible | 50,63 % | no disponible | no disponible en la información |
| Ternary Bonsai 2.5 27B PTQ1_0 | 27 B | no disponible | 57,50 % (Q4_K_M) | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al no especificarse la composición del dataset de entrenamiento, no es posible evaluar sesgos de dominio o idioma.
- Riesgo de alucinación: inherente a los modelos generativos; en tareas de agente sobre navegador conviene validar las acciones antes de ejecutarlas sobre sistemas reales.
- Rendimiento multiturno limitado: el propio autor reporta 6/20 en BFCL multiturno, muy por debajo del 75/80 en un solo turno; los flujos de agente con muchos pasos dependientes siguen siendo un punto débil.
- Idiomas y contexto no documentados: no hay información sobre cobertura lingüística ni longitud de ventana, lo que impide garantizar su comportamiento en castellano o en documentos largos sin pruebas previas.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible contactar con el autor o revisar el repositorio del modelo base antes de desplegarlo en producción.
- Precisión del bucle: los tensores del lector y las compuertas se mantienen en FP32 en las builds GGUF; conversiones manuales que los cuantifiquen pueden degradar el rendimiento de forma no documentada.
- Benchmarks autoinformados: todas las cifras provienen del autor, con 700 casos y prompts propios; no hay validación independiente.
- Fecha de creación futura en los metadatos (2026-11-30), lo que sugiere que parte de la información del repositorio puede estar sujeta a revisión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF
- Modelo base en safetensors: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- Web oficial del proyecto: https://webbrain.one/
- Repositorio GitHub: https://github.com/webbrain-one/webbrain
- Modelo comparable Ternary Bonsai 2.5 27B PTQ1_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Puntuaciones y recuento de casos (CSV): https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF/resolve/main/assets/lingloop-quantization-scores.csv

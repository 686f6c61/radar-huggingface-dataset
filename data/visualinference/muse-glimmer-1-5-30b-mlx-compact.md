# VisualInference/Muse-Glimmer-1.5-30B-MLX-Compact

## Resumen

Muse-Glimmer-1.5-30B-MLX-Compact es una conversion cuantizada en MLX del checkpoint BF16 de Meta `meta-models/Muse-Glimmer-1.5-30B`, publicada por VisualInference. Se trata de un modelo multimodal de tipo image-text-to-text (torre de texto mas torre de vision) orientado a conversacion, razonamiento con etiquetas think y tool calling, distribuido en precision mixta afina de 4 bits para ejecucion en Apple Silicon.

El objetivo de esta release es reducir el peso y priorizar la velocidad de decodificacion, protegiendo las proyecciones mas sensibles de valor y salida. El payload completo de tensores ocupa 20,06 GB, con 16,22 GB de pesos de texto a 4,66 bits por peso incluyendo overhead. No incluye los pesos INT4 destilados por separado de Meta ni un drafter de decodificacion especulativa.

Es relevante porque permite ejecutar un modelo de 30B con capacidad de vision y agentes en un Mac con memoria unificada de 32 GiB o mas, con 23,7 tok/s de decodificacion y 35/36 turnos estrictos de agente superados en las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de texto + torre de vision), no disponible el detalle interno |
| Parametros totales | 30B (segun nombre del modelo base); recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens en la configuracion upstream (no verificado como capacidad real); KV de texto escalado hasta 2.048 tokens en la formula publicada |
| Tipos de cuantizacion | MLX affine mixed precision, 4 bits (4,66 bits/peso con overhead); vision en pesos originales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base: solo indica que es un modelo multimodal con torre de texto y torre de vision, con pipeline `image-text-to-text`, y que la conversion mantiene las activaciones en BF16 y los pesos de vision originales. La cuantizacion es de tipo MLX affine en precision mixta, con proteccion explicita de las proyecciones de valor y salida mas sensibles; el mapa de precision por capa esta publicado en `study/results/compact-map.json`.

No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La conversion es un post-entrenamiento independiente realizado por VisualInference sobre el checkpoint BF16 de Meta en el commit `4bc2b405`. El template de chat upstream usa por defecto un esfuerzo de razonamiento `xhigh`; el benchmark publicado emplea `low` con decodificacion greedy para reproducibilidad. El modelo emite etiquetas think y un formato nativo de recipientes (`to=user<|message|>`) para separar mensajes intermedios de la respuesta final.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con etiquetas think y esfuerzo de razonamiento configurable (`reasoning_effort`).
- Tool calling y function calling: el modelo elige llamadas, genera argumentos y los devuelve al template como diccionarios.
- Comportamiento de agente multi-paso: en las sesiones de prueba encadena busquedas, escritura y ejecucion de parches, gestion de distractores y generacion de resumenes propios.
- Capacidad multimodal image-text-to-text: preprocesado de imagen, proyeccion y decodificacion verificados con dos pruebas de humo de color solido (2/2).
- Soporte multilingue: no disponible.
- Video: no verificado.

## Casos de uso

- Agentes de codigo en local: el modelo soporta tool calling con marcado ATEM y puede integrarse en bucles de agente que editan y prueban parches, como demuestra la sesion de migracion de Python del autor.
- Asistente de desarrollo en Apple Silicon: con 23,7 tok/s de decodificacion y 15,6-15,8 GiB de pico MLX, es viable como copiloto local en un Mac con 32 GiB o mas de memoria unificada.
- Analisis de imagenes con preguntas en lenguaje natural: el pipeline image-text-to-text permite describir o interrogar imagenes, aunque la calidad visual general no esta verificada.
- Atencion al cliente automatizada: el modelo mantiene conversaciones con prompts renderizados de hasta 16.549 tokens en las pruebas de agente, lo que permite historiales largos con compactacion.
- Automatizacion de tareas con busqueda y resumen: en las sesiones de prueba usa un indice local de paginas sinteticas y resumenes congelados de la documentacion de Python para decidir llamadas y sintetizar resultados.
- Razonamiento aritmetico y matematicas basicas: el ejemplo oficial resuelve operaciones como 19 x 23 con esfuerzo de razonamiento bajo y presupuesto de 256 tokens.
- Prototipado de pipelines multimodales en MLX: util para desarrolladores que quieran validar integracion con `mlx-lm` y `mlx-vlm` antes de pasar a despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son de fidelidad frente al profesor BF16 y de velocidad nativa:

| Medicion | Compact | Comparador |
|---|---:|---:|
| Acuerdo top-1 en Metal, 820 posiciones | 89,51% | Transformers BF16 (profesor) |
| Cota inferior KL en Metal, top 128 + cola | 0,0652 | Transformers BF16 (profesor) |
| Perplejidad WikiText, 8.192 predicciones | 6,925 | 7,120 BF16 |
| Acuerdo top-1 WikiText | 87,99% | Transformers BF16 (profesor) |
| KL completo corto, MLX CUDA empaquetado | 0,0747 | 0,1145 4-bit uniforme, grupo 64 |
| KL completo largo, MLX dequantizado | 0,0972 | 0,1013 4-bit uniforme, grupo 64 |

| Prompt tokens | Prefill tok/s | Decode tok/s | Primer token | Pico MLX |
|---:|---:|---:|---:|---:|
| 512 | 805 | 23,76 | 0,64 s | 15,61 GiB |
| 4.096 | 813 | 23,74 | 5,04 s | 15,75 GiB |

| Comprobacion estricta de agente | Compact | BF16 |
|---|---:|---:|
| Antes de compactacion | 20/20 | 20/20 |
| Compactacion | 4/4 | 4/4 |
| Despues de compactacion | 11/12 | 12/12 |
| Llamadas a herramienta correctas | 24/24 | 23/23 |
| Mensajes o llamadas malformadas | 0 | 0 |
| Respuestas truncadas | 0 | 0 |
| Prompt renderizado maximo | 16.549 | 16.549 |

Las mediciones de velocidad se tomaron en macOS 26.7.2, batch uno, sin modelo drafter y con cache KV en BF16, sobre un Apple M5 Max de 36 GiB. Las pantallas KL corta y larga usan profesores y runtimes distintos, por lo que no son directamente comparables entre si.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GiB o mas para margen practico con otras aplicaciones; solo se probo con 36 GiB.
- Pico de memoria MLX en inferencia de texto: 15,61 GiB (prompt de 512 tokens) y 15,75 GiB (prompt de 4.096 tokens).
- Ruta de imagen: carga 3,844 GB adicionales de pesos de vision.
- KV de texto a longitud L: aproximadamente `1024 x (39 x min(L, 2048) + 13 x L)` bytes antes de redondeo de asignacion y buffers temporales.
- GPU: el formato es MLX, orientado a Apple Silicon (probado en M5 Max). No hay datos de despliegue en GPU NVIDIA o AMD.
- Despliegue: `mlx-lm==0.32.2` para texto y `mlx-vlm==0.8.5` para imagenes, con `mlx==0.33.0`, `transformers==5.27.1` y Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 805-813 tok/s de prefill y 23,74-23,76 tok/s de decodificacion en M5 Max, batch uno.
- Tokens especiales relevantes: parada en 200008 o 200001; 200007 separa mensajes intermedios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-Compact | 30B (recuento sin verificar) | 1.048.576 en config upstream (no verificado) | MLX safetensors, 4 bits mixto | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Muse-Glimmer-1.5-30B (BF16 base) | 30B | 1.048.576 en config upstream | safetensors BF16 | no disponible en la informacion | Hugging Face, repo `meta-models` |
| Muse-Glimmer-1.5-30B INT4 (destilado de Meta) | 30B | no disponible | INT4 | no disponible en la informacion | no incluido en esta release |

No hay datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- La calidad visual general y el soporte de video no estan verificados: solo se superaron dos pruebas de humo de imagen de color solido.
- El limite de contexto de 1.048.576 tokens es la configuracion upstream, no una capacidad probada en esta release; el prompt mas largo medido fue de 16.549 tokens.
- La perplejidad WikiText se midio sobre un unico extracto contiguo; mejoras pequenas no implican mejora general.
- En la sesion de agente mas larga, el modelo compacto repitio una prueba exitosa antes de enviar el parche correcto (35/36 turnos estrictos frente a 36/36 del BF16).
- Las pruebas de agente son una simulacion offline estilo Hermes con indice local; no se probo una instalacion real de Hermes ni efectos externos.
- Un endpoint de chat sin procesar puede exponer canales intermedios; es necesario probar el adaptador de cliente antes de conectar herramientas reales.
- El template upstream usa por defecto esfuerzo de razonamiento `xhigh`, lo que requiere presupuestos de salida mayores en tareas complejas.
- El ejemplo oficial lanza error si no hay respuesta final dentro del presupuesto de tokens.
- Requiere Python 3.12 y versiones concretas de `mlx`, `mlx-lm`, `mlx-vlm` y `transformers`; no se documentan otras rutas de despliegue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de Meta y no se detallan condiciones adicionales del upstream en la informacion disponible.
- Sesgos conocidos y comportamiento multilingue: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-Compact
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Commit del checkpoint BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Comparativa completa: `study/COMPARISON.md`
- Metodos: `study/METHODS.md`
- Mapa de precision: `study/results/compact-map.json`
- Ejemplo de procesador de vision: `study/vision_test.py`
- Tiempos nativos: `study/results/metal-compact.json`
- Puntuaciones nativas: `study/results/native-compact.json`
- WikiText por bloques de 2.048 tokens: `study/results/wiki-compact.json`
- Sesiones de agente: `study/results/session-compact-0.json`, `study/results/session-compact-1.json`, `study/results/session-compact-2.json` y el archivo de migracion (nombre truncado en la model card)

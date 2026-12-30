# wangchong123321/HARP-Math-Qwen3-8B-SFT

## Resumen

HARP-Math-Qwen3-8B-SFT es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3-8B-Base, publicado por el usuario wangchong123321 dentro del proyecto HARP-Math. Su propósito es especializado y acotado: la generación de problemas de matemáticas de bachillerato chino bajo cuatro restricciones simultáneas (punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH), así como la resolución de esos problemas. No es un modelo de razonamiento matemático generalista, sino una pieza de una cadena de entrenamiento orientada a la síntesis controlada de enunciados.

El modelo se distribuye con pesos completos en bf16 ya fusionados (LoRA r16/alpha 32 sobre las proyecciones q, k, v y o, entrenada con cuantización NF4 de 4 bits), lo que permite cargarlo directamente con transformers sin necesidad de aplicar adaptadores. Cuenta con 8.190.735.360 parámetros totales, un tamaño de repositorio de 16,4 GB y una ventana de entrenamiento con corte en 4096 tokens. Su formato de salida está normalizado en tres bloques (enunciado, desarrollo y respuesta) cerrados con la marca `【命题结束】`.

La relevancia de este modelo radica en su enfoque: separa explícitamente la generación de problemas de la resolución, y documenta el proceso de selección por preferencias mediante un juez externo (GPT-6.1 Sol con siete dimensiones de evaluación) sobre cinco candidatos por condición. Es un caso de estudio útil para quienes construyen pipelines de datos sintéticos para matemáticas o entrenan variantes con DPO a partir de un backbone SFT limpio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; corte de entrenamiento de 4096 tokens |
| Tipos de cuantizacion | Pesos publicados en bf16; entrenamiento con NF4 (4 bits). No se publican GGUF ni otras variantes |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B-Base, un transformer decoder-only de aproximadamente 8,19 mil millones de parámetros, y añade un ajuste fino supervisado sobre 25.021 ejemplos de conversación en formato ShareGPT (`messages`): 12.510 orientados a la generación de problemas y 12.511 orientados a la resolución, con un conjunto de validación de 2.110 ejemplos y corte máximo de 4096 tokens. El ajuste se realizó con LoRA de rango 16 y alpha 32 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, con cuantización NF4 de 4 bits, tasa de aprendizaje de 1e-5 con decaimiento coseno y warmup del 5 %, una sola época, batch por dispositivo de 1 con acumulación de gradientes de 16 en bf16. Los adaptadores se fusionaron posteriormente para publicar pesos completos en bf16.

La peculiaridad metodológica está en la curación de datos: los candidatos generados bajo una misma condición se puntúan con un juez externo (GPT-6.1 Sol) en siete dimensiones, y el material de evaluación de cinco candidatos por condición se publica en el dataset asociado. Esto introduce una dependencia explícita de un modelo propietario para la selección de preferencias, cuyo ruido de juicio el autor reconoce abiertamente. Se indica además que existe una versión posterior entrenada con DPO (`HARP-Math-Qwen3-8B-DPO`) que no forma parte de este repositorio.

## Capacidades

- Generación de problemas de matemáticas de bachillerato chino sujetos a cuatro restricciones (punto de conocimiento, nivel de dificultad, competencia matemática y categoría de tarea MATH).
- Resolución de problemas matemáticos dentro del mismo dominio restringido.
- Salida estructurada de tres bloques (enunciado / desarrollo / respuesta) con terminador explícito `【命题结束】`.
- Conversación multi-turno en formato de plantilla Qwen, con soporte de `text-generation-inference` y compatibilidad con endpoints.
- Generación controlada mediante parámetros de muestreo recomendados por el autor: temperature 0.8 y max_new_tokens 4096.
- No se documenta soporte de tool calling, function calling, capacidades de agente, visión ni audio.

## Casos de uso

- Generación automática de bancos de ejercicios por temario: el modelo produce enunciados parametrizados por punto de conocimiento y nivel de dificultad, lo que permite poblar repositorios educativos con cobertura controlada de cada bloque curricular de matemáticas de bachillerato.
- Construcción de pares problema-solución para entrenamiento posterior: al alternar las dos modalidades del SFT (12.510 generaciones y 12.511 resoluciones), se pueden sintetizar pares coherentes destinados a otros modelos o a un futuro ajuste por refuerzo.
- Evaluación del propio modelo como generador bajo restricciones: los ejemplos de validación (2.110 registros) permiten medir adherencia a cada condición mediante comparación automática del etiquetado estructural.
- Preparación de datos para DPO: combinado con el dataset de 1.500 pares de preferencias del mismo autor, el modelo sirve como política base o como generador de candidatos para rutas de alineamiento posteriores.
- Prototipado de plataformas de práctica guiada en chino: la salida en tres bloques facilita renderizar enunciado, desarrollo y respuesta en una interfaz, y la marca final permite segmentar automáticamente la respuesta.
- Investigación sobre ruido de jueces propietarios: el material de revisión publicado con las puntuaciones de siete dimensiones permite analizar la concordancia entre el juez externo y evaluaciones humanas o automáticas alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 16-17 GB de pesos más la sobrecarga de activaciones y KV cache, por lo que se recomienda un mínimo de 24 GB de memoria de GPU.
- GPU de datacenter recomendadas: A100 (40/80 GB) o H100 para puntos de control en bf16 sin cuantizar y para lotes mayores.
- GPU de consumo: una RTX 4090 (24 GB) admite la carga en bf16 con margen ajustado y ventanas de 4096 tokens; en tarjetas de 16 GB sería necesario cuantizar a 8 bits o 4 bits, algo que no se distribuye en el repositorio y requeriría conversión propia.
- Opciones de despliegue: la model card incluye ejemplo con `AutoModelForCausalLM` y `device_map="auto"`; los metadatos declaran compatibilidad con `text-generation-inference` y endpoints, por lo que vLLM o TGI son opciones naturales. Para llama.cpp u Ollama habría que generar primero un GGUF, conversión no provista.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-SFT | 8,19 B | corte de entrenamiento 4096 | Generación y resolución de problemas de matemáticas de bachillerato en chino | Apache 2.0 | Hugging Face |
| HARP-Math-Qwen3-8B-DPO | no disponible | no disponible | Variante con alineamiento por preferencias sobre la misma línea | Apache 2.0 | Hugging Face (referenciado) |
| Qwen3-8B-Base | 8 B aprox. | no disponible | Modelo base generalista de texto | Apache 2.0 | Hugging Face |

La comparativa con modelos externos de matemáticas de tamaño similar no está disponible a partir de la información proporcionada.

## Limitaciones y advertencias

- El dominio es estrictamente la generación de problemas y su resolución para matemáticas de bachillerato chino; el autor advierte explícitamente de que no es un modelo de resolución matemática generalista.
- La idioma de trabajo es únicamente el chino (zh); el rendimiento en castellano u otros idiomas no está documentado y no cabe esperarlo.
- La selección de preferencias depende de un juez propietario (GPT-6.1 Sol) con siete dimensiones, y el autor reconoce ruido de evaluación; los sesgos de ese juez pueden trasladarse al modelo.
- Riesgo de alucinación en desarrollos y respuestas: el modelo no ha sido verificado con benchmarks públicos y no se documentan métricas de exactitud.
- El corte de entrenamiento es de 4096 tokens; el comportamiento más allá de esa longitud no está caracterizado.
- Las cuantizaciones a 4 y 8 bits para despliegue no se publican; solo hay pesos bf16 completos (16,4 GB), lo que limita el despliegue en tarjetas de consumo de menos de 24 GB sin trabajo adicional.
- Aunque la licencia es Apache 2.0, la dependencia metodológica de un modelo juez propietario puede afectar a la reproducibilidad del pipeline de datos si se pretende reentrenar desde cero.
- Es un punto de control SFT intermedio; el propio autor remite a la versión DPO para casos de uso alineados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-SFT
- Dataset asociado (1.500 pares de preferencias y puntuaciones de siete dimensiones): https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base

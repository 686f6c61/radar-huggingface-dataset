# OSMIA/OSM-IA-Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO

## Resumen

OSM-IA-Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO es una cuantización en formato Strata (no GGUF, pese a incluir la etiqueta en el repositorio) de un modelo Qwen4 de 35B de parámetros totales con arquitectura MoE (Mixture of Experts) de 3B de parámetros activos, en su variante "Uncensored" y con la variante de cuantización GSQ-RCO. El repositorio pertenece al usuario OSMIA y es un re-upload del modelo de AtomicChat, que actúa como autor original de la cuantización y del pipeline de conversión.

El modelo base es AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF, sobre el que se ha aplicado una conversión a formato Strata con la LoRA de reparación ("Repair") ya fusionada en cada archivo principal. El repositorio ocupa 877,1 GB e incluye 24 builds S8_K con distintos niveles de cuantización (IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K_XL, entre otros), una tabla PLE compartida y el directorio del tokenizador.

La relevancia de esta ficha radica en que documenta un caso de cuantización extrema (hasta IQ1_S, con archivos de 36,02 GB) orientada a ejecución local en hardware de gama alta, con métricas de fidelidad frente al modelo original (acuerdo top-1 y divergencia KL) y resultados de evaluación en MMLU-Pro, MATH-500 y BBH sobre una única H100 SXM de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), según etiquetas del repositorio y nomenclatura del modelo base |
| Parametros totales | 35B (según nomenclatura del modelo; el recuento de parámetros del repositorio está sin verificar) |
| Parametros activos | 3B (según nomenclatura del modelo) |
| Longitud de contexto | No disponible en la información proporcionada; la evaluación se realizó con 8.192 tokens de contexto |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K_XL (variantes GSQ y RCO); la model card menciona además IQ3_XXS, IQ3_S, IQ4_XS y Q4_K_M, y un benchmark con Q5_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (archivos .strata), con tabla PLE compartida en GGUF (Q4) y directorio de tokenizador |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta "mixture-of-experts" y la nomenclatura 35B-A3B, que indica 35.000 millones de parámetros totales y 3.000 millones activos por token. El modelo base es un Qwen4 en variante "Uncensored", lo que implica un ajuste orientado a eliminar o reducir las restricciones de contenido del modelo original; no se especifican en la model card los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable de este repositorio es el pipeline de cuantización a formato Strata con LoRA de reparación fusionada ("Repair LoRA"), de modo que cada archivo S8_K es autocontenido y solo requiere la tabla PLE compartida y el tokenizador. La model card reporta métricas de fidelidad de la conversión GGUF a Strata sobre 42.987 tokens retenidos: acuerdo top-1 entre el 86,06 % (IQ1_S-RCO) y el 93,00 % (IQ2_XS-GSQ), con divergencia KL media entre 0,11501 y 0,03774, respectivamente. También se menciona soporte de MTP (multi-token prediction), desactivado en las evaluaciones.

## Capacidades

- Generación de texto en formato de chat ("atomic-chat" según las etiquetas del repositorio).
- Razonamiento de alto esfuerzo ("high reasoning effort" en la configuración de evaluación), con resultados medidos en MMLU-Pro, MATH-500 y BBH.
- Razonamiento matemático: 95-96 aciertos sobre 100 en MATH-500 en las variantes Q5_K_M evaluadas.
- Razonamiento de sentido común y multietapa: 58 aciertos sobre 60 en BBH.
- Conocimiento general: 114-115 aciertos sobre 140 en MMLU-Pro.
- Capacidad multilingüe: no disponible; el repositorio no declara idiomas soportados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque BBH mide tareas de razonamiento multietapa.
- Modo "thinking" o etiquetas de razonamiento: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de 80 GB: las variantes IQ1_S e IQ2_XS ocupan 36,02 GB cada una, por lo que caben en una única GPU de 80 GB (H100 SXM o PCIe) con margen para el contexto de 8.192 tokens empleado en las evaluaciones.
- Evaluación de fidelidad de cuantizaciones: el repositorio publica acuerdo top-1 y divergencia KL frente al modelo Strata original, lo que permite a un equipo de infraestructura decidir qué nivel de cuantización usar según el compromiso entre tamaño y fidelidad (por ejemplo, IQ2_XS-GSQ con 93,00 % de acuerdo frente a IQ1_S-GSQ con 86,07 %).
- Razonamiento matemático en pipelines offline: con 95-96 aciertos sobre 100 en MATH-500 en Q5_K_M, el modelo es adecuado para tareas de resolución de problemas matemáticos por lotes donde no se requiere baja latencia.
- Investigación sobre modelos sin censura: la variante "Uncensored" está orientada a estudios de alineación, evaluación de sesgos y análisis de comportamiento de modelos sin restricciones de contenido, siempre bajo licencia Apache 2.0 y con las advertencias de uso responsable correspondientes.
- Despliegue con Strata 0.2.29: la model card documenta la ejecución con el motor Strata (Control 0.1.78, CUDA engine 0.1.79) sobre H100, lo que permite integrar el modelo en un stack de inferencia con control de versión del motor.
- Comparación de variantes GSQ frente a RCO: el repositorio incluye ambas variantes para cada nivel de cuantización, lo que permite a un equipo benchmarkear el impacto de cada esquema de cuantización en tareas concretas (las diferencias medidas son de 2 aciertos sobre 300 entre Q5_K_M-RCO y Q5_K_M-GSQ).
- Uso en llama.cpp mediante los GGUF del modelo base: la model card indica que para llama.cpp deben usarse los GGUF GSQ-RCO con una LoRA de reparación separada, lo que permite desplegar el modelo en entornos con llama.cpp en lugar de Strata.

## Benchmarks y rendimiento

Resultados de la model card sobre 300 preguntas (MMLU-Pro, MATH-500 y BBH), ejecutados en una NVIDIA H100 SXM 80 GB con Strata 0.2.29, contexto de 8.192 tokens, una petición a la vez, MTP desactivado, razonamiento de alto esfuerzo, temperatura 0,7, top-k 20, top-p 0,9 y semilla 42:

| Variante v6 con Repair | MMLU-Pro | MATH-500 | BBH | Total | Límite de 2.048 tokens alcanzado |
|---|---:|---:|---:|---:|---:|
| Q5_K_M-RCO | 115/140 | 96/100 | 58/60 | 269/300 (89,7 %) | 3 |
| Q5_K_M-GSQ | 114/140 | 95/100 | 58/60 | 267/300 (89,0 %) | 4 |

Métricas de fidelidad de la conversión GGUF a Strata (42.987 tokens retenidos, acuerdo top-1 y KL media):

| Cuantización origen | Top-1 agreement | Mean KL |
|---|---:|---:|
| IQ1_S-GSQ | 86,07 % | 0,11498 |
| IQ1_S-RCO | 86,06 % | 0,11501 |
| IQ2_XXS-GSQ | 92,03 % | 0,04470 |
| IQ2_XXS-RCO | 92,02 % | 0,04470 |
| IQ2_XS-GSQ | 93,00 % | 0,03774 |
| IQ2_XS-RCO | 92,94 % | 0,03774 |
| IQ2_S-GSQ | 92,19 % | 0,04444 |
| IQ2_S-RCO | 92,23 % | 0,04439 |
| Q2_K_XL-GSQ | 92,69 % | 0,04057 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los archivos IQ1_S e IQ2_XS ocupan 36,02 GB cada uno; con la tabla PLE Q4 compartida y el contexto, el requisito se sitúa por encima de 40 GB, aunque la model card no publica una cifra exacta de VRAM.
- GPU recomendadas: NVIDIA H100 SXM 80 GB (usada en las evaluaciones) y H100 PCIe (usada para validar las variantes IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS y Q4_K_M).
- ¿Cabe en GPU de consumo? No disponible; los tamaños de archivo publicados (36,02 GB como mínimo) superan la VRAM de GPU de consumo típicas, pero no se confirma en la model card.
- Opciones de despliegue: Strata 0.2.29 (Control 0.1.78, CUDA engine 0.1.79) es el motor documentado; para llama.cpp se indica usar los GGUF GSQ-RCO del modelo base con una LoRA de reparación separada; para Blackwell se mencionan los builds Basalt. Atomic Chat Desktop 2.6.11 en Linux rechazó este layout de archivos durante un intento de carga de IQ3_S-GSQ.
- Latencia y throughput: no disponibles. La evaluación se realizó con una petición a la vez y MTP desactivado, sin publicar tokens por segundo.
- Nota: el tamaño del repositorio (877,1 GB) corresponde al conjunto de las 24 builds y archivos auxiliares, no a un único archivo de modelo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación se limita a las variantes internas del propio repositorio:

| Variante | Cuantización | Tamaño | Top-1 agreement | Mean KL | Licencia |
|---|---|---:|---:|---:|---|
| IQ1_S-GSQ | IQ1_S | 36,02 GB | 86,07 % | 0,11498 | Apache 2.0 |
| IQ2_XS-GSQ | IQ2_XS | 36,02 GB | 93,00 % | 0,03774 | Apache 2.0 |
| Q2_K_XL-GSQ | Q2_K_XL | 36,02 GB | 92,69 % | 0,04057 | Apache 2.0 |
| Q5_K_M-GSQ | Q5_K_M | No disponible | No disponible | No disponible | Apache 2.0 |
| Q5_K_M-RCO | Q5_K_M | No disponible | No disponible | No disponible | Apache 2.0 |

## Limitaciones y advertencias

- El recuento de parámetros del repositorio está sin verificar; los valores de 35B totales y 3B activos proceden de la nomenclatura del modelo, no de una medición confirmada.
- El repositorio incluye la etiqueta "gguf" pero el formato real de los pesos es Strata; usar los GGUF del modelo base si se necesita llama.cpp.
- La variante "Uncensored" reduce las restricciones de contenido del modelo original, lo que implica riesgos de generar contenido inapropiado o no alineado; debe evaluarse antes de cualquier uso en producción.
- Las métricas de fidelidad muestran una degradación notable en cuantizaciones extremas: IQ1_S cae al 86,07 % de acuerdo top-1 con KL de 0,115, frente al 93,00 % y 0,03774 de IQ2_XS.
- Los benchmarks publicados se limitan a una única ejecución sobre 300 preguntas con una configuración fija; la propia model card advierte de que no permiten establecer un cambio de calidad derivado de la conversión a GGUF.
- La model card indica que Atomic Chat Desktop 2.6.11 en Linux rechazó el layout de archivos durante la carga de IQ3_S-GSQ, por lo que hay problemas conocidos de compatibilidad con ese cliente.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- No hay datos de sesgos conocidos ni de tasa de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la condición "Uncensored" puede entrar en conflicto con políticas de uso aceptable de plataformas de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo original Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/hKrYsatX9X
- Builds Basalt para Blackwell: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Tabla PLE compartida: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO/resolve/main/Qwen4-35B-A3B-PLE-Q4.gguf
- Directorio del tokenizador: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO/tree/main/tokenizer

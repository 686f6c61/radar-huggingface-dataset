# wangchong123321/HARP-Math-Qwen3-8B-SFT-ChosenOnly

## Resumen

HARP-Math-Qwen3-8B-SFT-ChosenOnly es un ajuste fino supervisado (SFT) del modelo base Qwen3-8B-Base, desarrollado por el usuario wangchong123321 en el marco del proyecto HARP-Math. Su propósito no es resolver problemas matemáticos de forma general, sino generar enunciados de problemas de matemáticas de bachillerato chino a partir de cuatro restricciones: punto de conocimiento, nivel de dificultad, competencia matemática y categoría de tarea MATH. Se trata, por tanto, de un modelo especializado en generación de preguntas, no en resolución.

El modelo forma parte de un estudio comparativo que busca aislar el efecto de entrenar únicamente con ejemplos positivos (chosen) frente a usar pares de preferencia completos. Sobre el checkpoint ya ajustado con 25.021 ejemplos de SFT, se aplica un segundo SFT con 1.500 ejemplos chosen, sin optimización de preferencias (DPO). Los pesos se distribuyen fusionados en bf16, listos para cargar con transformers.

Es relevante ahora porque documenta una línea de investigación poco habitual: la generación condicionada de problemas matemáticos con control fino de atributos, y porque publica tanto el modelo como el conjunto de datos con las puntuaciones de selección. Su alcance es limitado y muy específico (chino, matemáticas de secundaria, generación de enunciados), lo que conviene tener en cuenta antes de evaluarlo para cualquier otro uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B-Base) |
| Parametros totales | 8 mil millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bf16; entrenamiento con LoRA r16 y cuantizacion 4-bit NF4 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fusionados en bf16, via transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B-Base, sin modificaciones estructurales. El entrenamiento se realizo en dos fases encadenadas: primero un SFT sobre 25.021 ejemplos del proyecto HARP-Math, y despues un segundo SFT sobre 1.500 ejemplos chosen, extraidos como casos positivos de un conjunto de 1.500 pares de preferencia. La configuracion de esta segunda fase mantiene los hiperparametros del SFT principal: LoRA con rango 16, cuantizacion 4-bit NF4, tasa de aprendizaje 1e-5 y una epoca.

La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: se entrena exclusivamente con ejemplos positivos para medir la ganancia atribuible al uso de pares de preferencia frente al uso solo de casos elegidos. La seleccion de los ejemplos chosen se apoya en un juicio de siete dimensiones realizado con qwen-plus, lo que introduce ruido de anotacion reconocido por el propio autor. No se empleo RLHF ni DPO en este checkpoint.

## Capacidades

- Generacion de enunciados de problemas de matematicas de bachillerato chino condicionados por cuatro atributos: punto de conocimiento, dificultad, competencia matematica y categoria de tarea MATH.
- Produccion de salida estructurada en tres bloques (enunciado, analisis y respuesta) terminada con el marcador `【命题结束】`.
- Generacion de texto en chino; no se declara soporte de otros idiomas.
- No es un modelo de resolucion de problemas matematicos: su tarea es la generacion de preguntas, no el razonamiento ni el calculo.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Generacion de bancos de ejercicios para docentes: el modelo crea enunciados de matematicas de bachillerato a partir de un punto de conocimiento y un nivel de dificultad concretos, lo que permite producir lotes de problemas ajustados al temario de forma semiautomatica.
- Construccion de conjuntos de evaluacion: al poder fijar la categoria MATH y la competencia matematica, se pueden generar problemas etiquetados de forma consistente para pruebas internas de otros modelos.
- Aumento de datos para entrenamiento: los enunciados generados con restricciones sirven como material adicional para ajustar modelos de resolucion, siempre que se valide la correccion de la respuesta incluida.
- Investigacion sobre generacion condicionada: el modelo y su dataset asociado permiten reproducir el experimento chosen-only frente a pares de preferencia y medir el efecto en la calidad de los enunciados.
- Prototipado de asistentes de creacion de material didactico: integrado en una herramienta interna, el modelo redacta el borrador del problema y el docente revisa y edita el analisis y la respuesta.
- Estudio de sesgos de seleccion: al haberse entrenado solo con ejemplos positivos, sirve como referencia para analizar como afecta la ausencia de ejemplos negativos a la diversidad y calidad de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16 GB solo para los pesos, mas memoria para el contexto y las activaciones; en la practica conviene disponer de 24 GB o mas.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de pesos; a 4 bits, en torno a 4-5 GB, aunque no se publican pesos GGUF ni cuantizaciones listas.
- GPU recomendadas: A100 o H100 para despliegue en produccion; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en bf16; en tarjetas de 12-16 GB requeriria cuantizacion, que habria que generar a partir de los pesos bf16.
- Opciones de despliegue: transformers (metodo documentado por el autor); vLLM, TGI o llama.cpp no estan documentados para este checkpoint, aunque al ser un transformer estandar de Qwen3 deberian ser compatibles previa conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-SFT-ChosenOnly | ~8B | no disponible | Generacion de problemas de matematicas (chino) | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3-8B-Base (modelo base) | ~8B | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Modelos de generacion de problemas matematicos especializados | no disponible | no disponible | Generacion de enunciados | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparacion se limita a parametros, licencia y proposito declarado.

## Limitaciones y advertencias

- Ambito restringido: esta disenado exclusivamente para generar problemas de matematicas de bachillerato chino bajo cuatro restricciones; no es un modelo de resolucion ni un asistente general.
- Idioma: solo se declara chino; su uso en castellano u otros idiomas no esta validado.
- Ruido de anotacion: la seleccion de los ejemplos chosen depende de un juicio de siete dimensiones con qwen-plus, que el propio autor reconoce como ruidoso; la calidad de las salidas puede reflejar ese sesgo.
- Riesgo de alucinacion: al generar enunciados y respuestas, puede producir problemas mal planteados o soluciones incorrectas; toda salida requiere revision humana antes de su uso docente.
- Sin optimizacion de preferencias: al ser un baseline chosen-only, no incorpora DPO ni RLHF, por lo que puede presentar menor alineacion que checkpoints entrenados con pares de preferencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B-Base y del dataset asociado antes de desplegarlo en produccion.
- Madurez: el repositorio registra cero descargas y cero likes en el momento de la consulta, y no hay documentacion de benchmarks ni de despliegue en servidores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-SFT-ChosenOnly
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset asociado (1.500 pares de preferencia y puntuaciones de cinco candidatos en siete dimensiones): https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio en ModelScope: `tjnu_edu_community/harp-math-baseline-chosen-8B` (referenciado en la model card, sin URL directa disponible)

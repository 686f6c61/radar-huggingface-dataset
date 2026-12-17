# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT es un modelo de lenguaje denso de 1,7B parametros publicado por el usuario reaperdoesntknow (bajo la etiqueta Convergent Intelligence LLC) y derivado de la familia Qwen3. Se construye en dos etapas: primero una destilacion de conocimiento desde el modelo MoE Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de chain-of-thought de ambito STEM, y despues un ajuste supervisado (SFT) sobre datos de instrucciones legales.

La propuesta metodologica del autor es que el orden importa: ensenar primero *como razonar* (destilacion con perdida ponderada en la derivacion) y despues *sobre que razonar* (SFT de dominio). El resultado es un modelo de 2.031.739.904 parametros de pesos completos, con licencia Apache 2.0, orientado a despliegue en edge y a tareas de razonamiento estructurado en ingles.

Su relevancia actual radica en que demuestra una via de bajo coste para transferir capacidades de razonamiento de un MoE de 30B a un modelo denso de 1,7B sin sobrecarga de enrutamiento, con un esquema de perdida que penaliza explicitamente los errores en los pasos intermedios de la derivacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1,7B parametros basado en Qwen3-1.7B. La etapa 1 consistio en destilacion de conocimiento desde Qwen3-30B-A3B-Instruct-2507 (MoE de 30B totales y aproximadamente 3B activos por token) sobre 6.122 muestras de chain-of-thought STEM agregadas de 12 datasets de dominio (fisica 2.254, algebra lineal 667, ecuaciones diferenciales 636, electromagnetismo 580, matematicas 576, ingenieria 574, mecanica clasica 343, mecanica teorica 307, calculo avanzado 268, fisica moderna 177, fisiologia 114 y biologia molecular 71). El split fue 95/5 (5.815 de entrenamiento, 307 de evaluacion), con semilla 42.

La perdida combina dos terminos: cross-entropy ponderada por prueba (55%), con peso amplificado de 2,5x a 1,5x con decaimiento lineal sobre los tokens de la region de derivacion, y divergencia KL de destilacion (45%) entre las distribuciones softmax de estudiante y profesor a temperatura T=2,0 escalada por T al cuadrado. El objetivo es penalizar mas los errores en los pasos intermedios que en la respuesta final. Hiperparametros de la etapa 1: 1 epoch, batch efectivo 8 (1 x 8 de acumulacion de gradiente), AdamW con weight decay 0,01, learning rate 1,5e-5 a 1e-6 con coseno y 30 pasos de warmup, clipping de gradiente 1,0 y precision bf16.

La etapa 2 aplico SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct (pares instruccion/respuesta de conceptos legales, analisis de casos e interpretacion estatutaria), con 1 epoch y batch efectivo 8 (2 x 4 de acumulacion de gradiente). El formato de entrenamiento usa las etiquetas "### Instruction:" y "### Response:". El resto de hiperparametros de la etapa 2 no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con estilo de derivacion estructurada (formato problema, prueba y respuesta final).
- Razonamiento matematico y cientifico de tipo chain-of-thought en fisica, algebra lineal, ecuaciones diferenciales, electromagnetismo, mecanica, ingenieria, calculo y biologia.
- Razonamiento logico, con datos de entrenamiento procedentes de KK04/LogicInference_OA.
- Seguimiento de instrucciones y respuesta a formatos de prompt de tipo instruccion/respuesta.
- Analisis legal basico: conceptos juridicos, analisis de casos e interpretacion estatutaria (heredado del SFT de la etapa 2).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria academica de asignaturas STEM: el modelo genera derivaciones paso a paso en formato problema/prueba/respuesta final, lo que permite usarlo como asistente de resolucion de ejercicios de fisica, algebra o ecuaciones diferenciales en plataformas educativas con presupuesto de computo reducido.
- Generacion de explicaciones verificables en entornos de investigacion: la perdida ponderada en la derivacion favorece cadenas de razonamiento con pasos intermedios explicitos, utiles para que un revisor humano audite el proceso y no solo el resultado.
- Asistencia legal de primer nivel: gracias al SFT sobre Lawyer-Instruct, puede redactar resumenes de conceptos juridicos, esquemas de analisis de casos y borradores de interpretacion estatutaria que despues revisa un profesional.
- Despliegue en edge y dispositivos con recursos limitados: con 1,7B parametros densos y pesos safetensors, cabe en GPU de consumo y en portatiles, lo que lo hace adecuado para asistentes locales sin conexion.
- Prototipado rapido de pipelines de razonamiento: al no tener enrutamiento MoE, la latencia es predecible y facilita la integracion en servicios de inferencia con requisitos de tiempo acotados.
- Generacion de datos sinteticos de razonamiento: puede producir pares de problema y derivacion para aumentar datasets de entrenamiento en dominios cientificos, con revision posterior.
- Filtrado y clasificacion de preguntas tecnicas: su capacidad de seguir el formato instruccion/respuesta permite usarlo como clasificador o reformulador de consultas STEM en un sistema de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (2.031.739.904 parametros), en bf16 serian aproximadamente 4 GB de pesos, y en cuantizacion de 8 bits o 4 bits se reduciria de forma proporcional; estos valores son estimaciones por tamano y no datos publicados del modelo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, por tamano de pesos (1,7B) es compatible con GPU de consumo de gama media y alta; modelos concretos no disponibles en la informacion proporcionada.
- Opciones de despliegue: no disponible en la informacion proporcionada. El formato de pesos es safetensors, por lo que los servidores de inferencia habituales compatibles con Qwen3 deberian poder cargarlo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT | 2.031.739.904 (denso) | no disponible | no disponible | apache-2.0 | Hugging Face (759 descargas) |
| Qwen3-1.7B (base) | 1,7B (denso) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales, ~3B activos (MoE) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled (etapa 1) | 1,7B (denso) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada. Al estar entrenado solo en ingles y sobre datasets academicos y legales, es previsible un sesgo hacia el registro formal y hacia el dominio estadounidense en la parte legal.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en tareas legales y cientificas el modelo puede producir derivaciones plausibles pero incorrectas, por lo que requiere revision humana.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible y el unico idioma declarado es el ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el modelo base y los datasets de origen pueden tener condiciones adicionales que deben verificarse antes de produccion.
- Caveat de produccion: el modelo tiene 0 likes y 759 descargas, con un autor individual y sin benchmarks publicados; conviene validarlo en el caso de uso concreto antes de desplegarlo.
- La model card describe la etapa 2 como SFT sobre datos legales, pero los datasets listados en los metadatos del Hub son mayoritariamente STEM, lo que puede indicar que el ajuste legal no quedo completamente reflejado en los metadatos.
- El entrenamiento se realizo con 1 epoch y un conjunto de 5.815 muestras en la etapa 1, un volumen reducido que limita la generalizacion fuera de los dominios cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Salida de la etapa 1: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Perfil de datasets STEM: https://huggingface.co/0xZee
- Documentacion de TRL SFTTrainer: https://huggingface.co/docs/trl/en/sft_trainer

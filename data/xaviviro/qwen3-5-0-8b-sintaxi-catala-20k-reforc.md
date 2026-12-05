# xaviviro/Qwen3.5-0.8B-sintaxi-catala-20k-reforc

## Resumen

Qwen3.5-0.8B-sintaxi-catala-20k-reforc es un modelo de lenguaje especializado en el análisis sintáctico escolar de oraciones simples en catalán. Lo desarrolla Xavier Vinaixa Roselló (xaviviro) en el marco del proyecto Sorensen AI (Barcelona) y se obtiene mediante destilación de conocimiento desde un profesor mayor, Qwen3.8-27B, sobre el modelo base Qwen3.5-0.8B. El modelo recibe únicamente una oración en catalán y devuelve un JSON estructurado con el sujeto, el núcleo verbal, el tipo de predicado, la voz y el conjunto de complementos con su función y su texto.

La relevancia del modelo reside en su especialización extrema y su eficiencia: con 752 millones de parámetros (menos de 0,8B) alcanza un 80,8 % de análisis exacto en un conjunto de evaluación independiente de 250 oraciones anotadas a mano (eval250), frente al 0,4 % del modelo base sin destilar y al 91,2 % del profesor de 27B. Esta edición concreta es la versión «20k + reforç», reentrenada desde el modelo base con el mismo dataset de destilación más 1.033 ejemplos de refuerzo dirigidos a sus puntos débiles: complemento de régimen verbal (CRV), impersonales, pronombres débiles y complemento de predicado (CPRED).

El modelo está pensado para inferencia local y de bajo coste: procesa una oración en aproximadamente 3,9 ms, cabe en hardware de consumo y se distribuye con licencia Apache 2.0. Existen variantes cuantizadas a 4 bits para Mac (MLX) y en formato GGUF, lo que facilita su despliegue en entornos educativos y herramientas de análisis lingüístico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos originales); 4 bits MLX y GGUF en repositorios derivados |
| Idiomas soportados | catalán (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,5 GB); GGUF y MLX-4bit en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 con capacidad de modo de razonamiento (etiquetas think), y se somete a un ajuste supervisado completo (SFT) con TRL: 3 épocas, learning rate 2e-5 con decaimiento coseno, batch de 16, precisión bf16 y pérdida calculada únicamente sobre la respuesta. El prompt de entrenamiento es corto: solo la oración, sin razonamiento intermedio, de modo que el modelo aprende a producir directamente el JSON de análisis.

El dataset de destilación contiene aproximadamente 20.500 oraciones generadas por el profesor Qwen3.8-27B, a las que se añaden 1.033 ejemplos de refuerzo filtrados con el mismo criterio y dirigidos específicamente a CRV, impersonales, pronombres débiles y CPRED. La innovación técnica principal es la destilación de una tarea lingüística estructurada muy concreta hacia un modelo minúsculo, con una mejora medida del análisis exacto de 73,2 a 80,8 en eval250 y del CRV de 6,7 a 80,0. La evaluación se realizó con decodificación greedy y `enable_thinking: false`.

## Capacidades

- Análisis sintáctico de oraciones simples en catalán con salida JSON estructurada: sujeto, núcleo verbal, tipo de predicado, voz y complementos (función + texto).
- Clasificación de tipos de oración: CD, CD+CI, pronombres débiles, predicado nominal, voz pasiva, impersonales, CPRED, CRV, CC, verbos incoativos y sujeto elíptico.
- Generación de texto conversacional en catalán (pipeline `text-generation`, tag `conversational`).
- Salida JSON válida en el 100 % de los casos en eval250.
- Inferencia rápida: aproximadamente 3,9 ms por oración.
- No se ha documentado soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidad multilingüe limitada al catalán según la model card.

## Casos de uso

- Herramienta educativa de análisis sintáctico: el modelo recibe una oración escrita por un alumno y devuelve el desglose en JSON, lo que permite corregir automáticamente ejercicios de sintaxis escolar en catalán con una latencia de milisegundos.
- Etiquetado lingüístico a gran escala: procesar corpus de oraciones catalanas para generar anotaciones sintácticas estructuradas que alimenten bases de datos lingüísticas o entrenar otros modelos.
- Integración en correctores gramaticales: detectar errores de función sintáctica (por ejemplo, confusión entre CD y CRV) comparando el análisis del modelo con la regla esperada.
- Asistente de estudio para estudiantes catalanohablantes: aplicación local que explica la estructura de una oración a partir del JSON generado, sin depender de servicios en la nube.
- Despliegue en el aula con hardware de consumo: al caber en GPU de gama media y en Mac con la variante MLX-4bit, permite instalar la herramienta en ordenadores escolares sin conexión.
- Pipeline de validación en edición digital: comprobar la estructura sintáctica de textos catalanes antes de publicarlos o de aplicar reglas de estilo automatizadas.
- Investigación en destilación: servir como caso de estudio reproducible de cómo un modelo de 0,8B puede aproximarse a un profesor de 27B en una tarea estructurada concreta.

## Benchmarks y rendimiento

Resultados medidos en el conjunto eval250 (250 oraciones anotadas a mano, independientes del proceso de destilación), en porcentaje de análisis exacto y métricas asociadas:

| Modelo | Análisis exacto | F1 complementos | F1 funciones | Sujeto | Núcleo verbal | Tipo y voz | JSON válido | ms/oración |
|---|---|---|---|---|---|---|---|---|
| mini base (sin destilar) | 0,4 | 12,7 | 20,6 | 62,0 | 67,2 | 81,2 | 100,0 | 8,8 |
| mini 4k | 62,0 | 74,9 | 80,2 | 90,8 | 88,8 | 99,2 | 100,0 | 3,9 |
| mini 10k | 69,2 | 80,5 | 84,1 | 94,4 | 93,6 | 98,4 | 100,0 | 4,0 |
| mini 20k | 73,2 | 83,8 | 86,2 | 93,6 | 93,6 | 98,4 | 99,6 | 4,0 |
| mini 20k + refuerzo (este modelo) | 80,8 | 87,4 | 90,1 | 97,2 | 97,2 | 99,2 | 100,0 | 3,9 |
| profesor Qwen3.8-27B | 91,2 | 95,2 | 95,5 | 98,8 | 98,0 | 99,6 | 99,6 | 881,1 |

Resultados por tipo de oración (análisis exacto, %):

| Tipo de oración (n) | mini base | mini 4k | mini 10k | mini 20k | mini 20k + refuerzo | profesor 27B |
|---|---|---|---|---|---|---|
| CD (30) | 0 | 93 | 90 | 90 | 100 | 100 |
| CD+CI (20) | 0 | 85 | 100 | 85 | 85 | 100 |
| pronombres débiles (15) | 0 | 33 | 40 | 60 | 60 | 93 |
| predicado nominal (25) | 0 | 84 | 80 | 96 | 88 | 88 |
| voz pasiva (20) | 0 | 100 | 95 | 85 | 95 | 95 |
| impersonal (15) | 0 | 0 | 47 | 47 | 60 | 80 |
| CPRED (15) | 0 | 47 | 47 | 53 | 60 | 67 |
| CRV (15) | 0 | 0 | 7 | 7 | 80 | 73 |
| CC (50) | 0 | 46 | 68 | 74 | 78 | 94 |
| verbos incoativos (25) | 4 | 80 | 68 | 72 | 80 | 96 |
| sujeto elíptico (20) | 0 | 70 | 75 | 90 | 80 | 95 |

Además, en la referencia manual de 30 oraciones el modelo pasa de 73,3 a 83,3, y en el test de 300 oraciones de 92,3 a 93,0. La model card advierte que el refuerzo se dirigió a los grupos donde fallaba eval250, por lo que en esos grupos la mejora no es una medida completamente independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2 GB en bf16 para los pesos (752M de parámetros); menos de 1 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo y en Mac con la variante MLX-4bit (LM Studio o mlx-lm).
- Opciones de despliegue: transformers (con `AutoModelForImageTextToText`), vLLM (`vllm serve`), llama.cpp mediante el repositorio GGUF y mlx-lm para Apple Silicon.
- Latencia medida: aproximadamente 3,9 ms por oración en el entorno de evaluación del autor; el modelo docente de 27B tarda 881,1 ms por oración en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Análisis exacto (eval250) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-sintaxi-catala-20k-reforc | 752M | no disponible | 80,8 | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX-4bit) |
| Qwen3.5-0.8B-sintaxi-catala-20k | 752M | no disponible | 73,2 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base sin destilar) | 752M | no disponible | 0,4 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (profesor) | 27B | no disponible | 91,2 | no disponible | no disponible |

La comparativa se limita a las variantes del mismo proyecto y al modelo docente, que son los únicos datos publicados en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (análisis sintáctico escolar de oraciones simples en catalán); su uso como generador de texto general no está validado.
- Los grupos con peor rendimiento son impersonales (60 %), pronombres débiles (60 %) y CPRED (60 %), por lo que estos casos requieren revisión humana en producción.
- El refuerzo se dirigió a los grupos donde fallaba eval250, de modo que las mejoras en CRV, impersonales, pronombres débiles y CPRED no constituyen una medida totalmente independiente.
- Algunos grupos empeoran ligeramente respecto a la versión 20k: predicado nominal (96 a 88) y sujeto elíptico (90 a 80), aunque sobre muestras de 20-25 oraciones.
- Riesgo de alucinación en oraciones fuera del dominio escolar o con estructuras sintácticas complejas no representadas en el dataset.
- Idioma limitado al catalán; no se ha documentado comportamiento en otras lenguas.
- La longitud de contexto no está especificada en la información disponible, lo que impide garantizar el procesamiento de oraciones muy largas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud lingüística en dominios distintos del escolar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xaviviro/Qwen3.5-0.8B-sintaxi-catala-20k-reforc
- Versión 20k sin refuerzo: https://huggingface.co/xaviviro/Qwen3.5-0.8B-sintaxi-catala-20k
- Versión MLX-4bit para Mac: https://huggingface.co/xaviviro/Qwen3.5-0.8B-sintaxi-catala-20k-reforc-MLX-4bit
- Versión GGUF: https://huggingface.co/xaviviro/Qwen3.5-0.8B-sintaxi-catala-20k-reforc-GGUF
- Dataset de destilación: https://huggingface.co/datasets/xaviviro/sintaxi-catala-destillada-20k-reforc
- Dataset de evaluación eval250: https://huggingface.co/datasets/xaviviro/sintaxi-catala-eval250
- Repositorio del proyecto: https://github.com/xaviviro/destillacio-sintaxi-catala
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B

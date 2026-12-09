# wangchong123321/HARP-Math-Qwen3-8B-DPO-SimPO

## Resumen

HARP-Math-Qwen3-8B-DPO-SimPO es un ajuste fino del modelo base Qwen3-8B-Base desarrollado en el marco del proyecto HARP-Math, orientado especificamente a la generacion de problemas de matematicas de bachillerato chino bajo restricciones. No es un modelo de resolucion de problemas, sino un generador de enunciados: recibe cuatro condiciones (punto de conocimiento, dificultad, competencia matematica y categoria de tarea MATH) y produce un problema completo con enunciado, desarrollo y respuesta.

El modelo se obtiene mediante una cadena de entrenamiento en dos fases: primero un ajuste supervisado (SFT) sobre 25.021 ejemplos y despues una optimizacion de preferencias con SimPO sobre 1.500 pares de preferencia. Este repositorio concreto es una variante de ablacion que sustituye DPO por SimPO manteniendo el resto de la configuracion, con el objetivo de comparar el efecto de la funcion objetivo en el rendimiento final.

Se distribuye con licencia Apache 2.0, pesos fusionados en bf16 listos para cargar con transformers y un unico idioma declarado: chino. Su relevancia es acotada: sirve como referencia para investigacion sobre generacion condicionada de problemas matematicos y como linea base SimPO dentro del proyecto HARP-Math, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B-Base) |
| Parametros totales | 8 mil millones (aproximado, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado, cargable con transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B-Base, un transformer decoder-only denso de aproximadamente 8.000 millones de parametros. El repositorio no documenta modificaciones estructurales sobre el modelo base; el trabajo se concentra en el ajuste fino. La cadena de entrenamiento parte del base, aplica un SFT sobre 25.021 ejemplos del corpus HARP-Math y despues una alineacion con SimPO sobre 1.500 pares de preferencia, los mismos que emplea la variante principal con DPO. La unica diferencia respecto a esa variante es la funcion objetivo: SimPO en lugar de DPO, manteniendo el resto de hiperparametros.

La seleccion de preferencias se apoya en un juez externo (qwen-plus) que puntua cada candidato en siete dimensiones; el autor reconoce ruido en esa evaluacion. Los pesos se publican fusionados en bf16, de modo que no se requiere aplicar adaptadores LoRA en tiempo de carga. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de problemas de matematicas de bachillerato chino condicionada por cuatro restricciones: punto de conocimiento, nivel de dificultad, competencia matematica y categoria de tarea MATH.
- Produccion de salida estructurada en tres secciones (enunciado, desarrollo y respuesta) cerrada con la marca `【命题结束】`.
- Generacion de texto en chino con la plantilla de chat de Qwen.
- Ajuste fino orientado a preferencias, lo que favorece formatos y estilos consistentes con el corpus HARP-Math.
- No se documentan capacidades de tool calling, function calling, razonamiento agente multi-paso, vision, audio ni modo thinking explicito.
- Capacidad multilingue limitada al chino segun los metadatos del repositorio.

## Casos de uso

- Generacion de bancos de ejercicios para docentes: el modelo produce problemas de matematicas de bachillerato a partir de una especificacion de conocimiento y dificultad, lo que permite crear baterias de practica alineadas con el curriculo chino sin redaccion manual.
- Construccion de datasets sinteticos para entrenamiento: al generar enunciados con desarrollo y respuesta, se pueden poblar corpus de problemas matematicos etiquetados por dificultad y competencia, utiles para entrenar o evaluar otros modelos.
- Evaluacion de modelos de resolucion matematica: los problemas generados sirven como entradas controladas para medir el rendimiento de solvers en funcion de la dificultad y la categoria MATH.
- Investigacion sobre optimizacion de preferencias: como linea base SimPO frente a la variante DPO, permite estudiar el efecto de la funcion objetivo en tareas de generacion condicionada.
- Calibracion de dificultad en plataformas educativas: integrado en un sistema que solicite problemas segun el nivel del alumno, el modelo puede alimentar ejercicios adaptativos dentro de un rango acotado de dificultad.
- Generacion de material de refuerzo por competencia: permite pedir problemas centrados en una competencia matematica concreta, lo que facilita la practica focalizada en areas de mejora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16-18 GB solo para los pesos, mas memoria para el contexto y el estado de la cache KV; se recomienda al menos 24 GB para uso comodo.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9-10 GB de pesos; en 4 bits, alrededor de 5-6 GB. No se publican checkpoints cuantizados oficiales, por lo que habria que generarlos.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en produccion; RTX 4090 (24 GB) para bf16 en una sola tarjeta con contexto moderado; RTX 3090 (24 GB) como alternativa.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en bf16; en tarjetas de 12-16 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (metodo documentado por el autor), y de forma no documentada vLLM, TGI, llama.cpp u Ollama si se generan los formatos correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-DPO-SimPO | ~8B | no disponible | Generacion condicionada de problemas matematicos (SimPO) | Apache 2.0 | Hugging Face |
| HARP-Math-Qwen3-8B-DPO (variante principal del proyecto) | ~8B | no disponible | Generacion condicionada de problemas matematicos (DPO) | Apache 2.0 | no disponible en la informacion |
| Qwen3-8B-Base | ~8B | no disponible | Modelo base de proposito general | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para generar problemas de matematicas de bachillerato chino bajo restricciones; no es un solucionador general de matematicas ni un modelo conversacional de proposito general.
- El idioma declarado es unicamente chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- La seleccion de preferencias depende de un juez externo (qwen-plus) con ruido reconocido por el autor, lo que puede introducir sesgos en el estilo y la calidad de los problemas generados.
- Riesgo de alucinacion en el desarrollo y la respuesta de los problemas: el modelo puede producir pasos incorrectos o resultados erroneos, por lo que la salida requiere revision antes de su uso educativo.
- El formato de salida esta fuertemente condicionado por el entrenamiento (secciones enunciado/desarrollo/respuesta y marca de cierre); desviarse del formato esperado puede degradar la calidad.
- No se documentan evaluaciones de sesgo, seguridad ni robustez.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad del modelo en produccion.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-DPO-SimPO
- Dataset HARP-Math (1.500 pares de preferencia y puntuaciones en siete dimensiones): https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio ModelScope asociado: `tjnu_edu_community/harp-math-baseline-simpo-8B` (no se proporciona URL directa en la informacion disponible)
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base

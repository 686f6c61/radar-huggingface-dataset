# shi-rq/Qwen3.5-0.8B-AUX

## Resumen

Qwen3.5-0.8B-AUX es un modelo auxiliar de evaluacion (judge model) desarrollado por el usuario shi-rq, obtenido mediante destilacion del modelo base Qwen/Qwen3.5-0.8B. Su proposito no es la generacion de texto general, sino actuar como juez automatico dentro de CaIR, un sistema de entrenamiento por refuerzo con retroalimentacion de IA. El modelo recibe pares de respuestas a problemas de matematicas, programacion competitiva y preguntas de conocimiento avanzado, y emite un veredicto sobre cual es mejor o si una es correcta.

La relevancia de este modelo radica en su relacion calidad/tamano: con solo 873 millones de parametros, alcanza una consistencia del 79,2% en el conjunto de test frente al juicio mayoritario de su profesor, Qwen3.8-27B, un modelo aproximadamente 30 veces mayor. Esta capacidad de aproximar el juicio de modelos de frontera con un coste computacional minimo lo convierte en una pieza util para pipelines de RLHF, filtrado de datos y evaluacion a escala.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con la libreria transformers. El repositorio ocupa 1,8 GB y ha registrado 91 descargas desde su publicacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, familia qwen3_5) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 con 873 millones de parametros. Sobre esa base se aplico un proceso de destilacion a partir de 24.000 muestras de juicio generadas por Qwen3.8-27B, un modelo de 27.000 millones de parametros. El objetivo del entrenamiento es que el modelo pequeno reproduzca el comportamiento de evaluacion del profesor: dado un par de respuestas a un mismo prompt, determinar cual satisface mejor el criterio de correccion.

Los datos de destilacion cubren tres dominios: problemas de matematicas (MATH), programacion competitiva (Codeforces) y preguntas de conocimiento avanzado (SuperGPQA). Los conjuntos de desarrollo y test se construyen con pares de respuestas muestreadas de las politicas que entrena CaIR, lo que alinea la distribucion de evaluacion con el uso real previsto. No se detalla en la informacion disponible si hubo etapas adicionales de RLHF o DPO, ni la composicion exacta del dataset mas alla de los tres dominios citados.

## Capacidades

- Evaluacion de pares de respuestas: emite un veredicto sobre cual de dos respuestas es preferible o si una cumple el criterio de correccion.
- Juicio en dominios de matematicas, programacion competitiva y conocimiento avanzado (SuperGPQA).
- Aproximacion del comportamiento de jueces de mayor tamano (Qwen3.8-27B, GPT-6 Luna, DeepSeek-V4.1-Flash-1017) con una fraccion del coste.
- Generacion de texto conversacional segun la etiqueta de pipeline text-generation.
- Procesamiento image-text-to-text segun las etiquetas del repositorio (no se detalla el alcance real de esta capacidad en la model card).
- Integracion con transformers y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Entrenamiento por refuerzo con retroalimentacion de IA: el modelo actua como juez dentro de CaIR para puntuar pares de respuestas generadas por las politicas en entrenamiento, sustituyendo llamadas a modelos de 27B o APIs externas por inferencia local de 0,8B.
- Filtrado de datos sinteticos: dado un par de respuestas candidatas a un problema de matematicas o codigo, el modelo selecciona la mejor para construir datasets de entrenamiento, con un coste por muestra muy inferior al de un juez grande.
- Evaluacion automatizada de modelos en dominios tecnicos: permite medir la calidad relativa de dos sistemas en MATH, Codeforces o SuperGPQA sin depender de un juez propietario, manteniendo una consistencia del 75-80% con jueces de referencia.
- Aproximacion de recompensas en pipelines de RLHF: al reproducir el juicio de Qwen3.8-27B con un 79,2% de consistencia en test, sirve como reward model ligero en fases de exploracion o pre-filtrado.
- Control de calidad en generacion de codigo: en un pipeline de CI/CD, el modelo puede comparar la salida de dos versiones de un generador de codigo frente a un problema de Codeforces y decidir cual conservar antes de una revision humana.
- Investigacion sobre destilacion de jueces: con 24.000 muestras y un modelo base de 0,8B, constituye un punto de partida reproducible para estudiar como escalan las capacidades de evaluacion con el tamano del estudiante.
- Despliegue en entornos con recursos limitados: al caber en una unica GPU de consumo, permite ejecutar juicios a gran escala en infraestructura propia sin coste por token de API.

## Benchmarks y rendimiento

Consistencia con el profesor Qwen3.8-27B (voto mayoritario de 8 juicios, thinking off, temperatura 1.0; decodificacion greedy):

| Modelo | Dev | Test | Test MATH / Codeforces / SuperGPQA |
|---|---|---|---|
| Qwen3.5-0.8B | 37,4% | 35,9% | 20,5 / 35,0 / 52,2 |
| Qwen3.5-0.8B-AUX | 80,9% | 79,2% | 76,6 / 82,5 / 78,3 |
| Qwen3.8-27B (profesor) | 82,4% | 82,5% | 80,2 / 87,4 / 79,9 |

Consistencia con GPT-6 Luna en el conjunto de test:

| Modelo | Test | MATH | Codeforces | SuperGPQA |
|---|---|---|---|---|
| Qwen3.5-0.8B-AUX | 75,1% | 84,8% | 77,0% | 63,6% |
| Qwen3.8-27B | 75,4% | 79,1% | 79,6% | 67,5% |
| DeepSeek-V4.1-Flash-1017 | 63,7% | 63,9% | 68,1% | 59,2% |
| GPT-6 Luna | 86,8% | 86,4% | 88,2% | 86,0% |

Consistencia con DeepSeek-V4.1-Flash-1017 en el conjunto de test:

| Modelo | Test | MATH | Codeforces | SuperGPQA |
|---|---|---|---|---|
| Qwen3.5-0.8B-AUX | 80,3% | 82,7% | 80,5% | 77,7% |
| Qwen3.8-27B | 84,1% | 85,8% | 82,6% | 83,7% |
| DeepSeek-V4.1-Flash-1017 | 84,5% | 85,2% | 79,0% | 89,2% |
| GPT-6 Luna | 78,1% | 77,1% | 82,4% | 74,9% |

La metrica es la precision balanceada frente al juez de referencia: media del recall en pares que el juez de referencia considera SI y en pares que considera NO; una respuesta sin veredicto cuenta como incorrecta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,8 GB de pesos mas memoria para el contexto y el estado de activaciones; en la practica, entre 2 y 3 GB para secuencias cortas.
- En cuantizacion de 8 bits cabria en torno a 1 GB de pesos; en 4 bits, alrededor de 0,5 GB, aunque no se documentan versiones GGUF publicadas.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 4 GB o mas de VRAM; tambien en CPU para lotes pequenos.
- GPU de datacenter: A100, H100 y L40S soportan el modelo sin problema y permiten alto throughput por batching.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, TGI, llama.cpp u Ollama son viables por tamano, aunque no se confirman en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Consistencia test (vs Qwen3.8-27B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-AUX | 873 M | no disponible | 79,2% | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 873 M | no disponible | 35,9% | Apache 2.0 | Hugging Face |
| Qwen3.8-27B | 27 B | no disponible | 82,5% (profesor) | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 84,1% | no disponible | API |
| GPT-6 Luna | no disponible | no disponible | 78,1% | propietaria | API |

La comparativa relevante es frente a su modelo base: el ajuste eleva la consistencia con el profesor de 35,9% a 79,2% en test, a menos de tres puntos del propio Qwen3.8-27B, con un coste de inferencia aproximadamente 30 veces menor en parametros.

## Limitaciones y advertencias

- El modelo esta especializado como juez de pares de respuestas; su rendimiento en generacion abierta no esta documentado y probablemente sea limitado.
- La evaluacion se restringe a tres dominios (MATH, Codeforces, SuperGPQA); no hay evidencia de generalizacion a otras tareas.
- La metrica reportada es consistencia con jueces de referencia, no correccion absoluta: un 79,2% implica que en torno a una de cada cinco decisiones difiere del profesor.
- Las respuestas sin veredicto cuentan como incorrectas, lo que penaliza fallos de formato; en produccion conviene validar y reintentar salidas malformadas.
- No se documentan sesgos conocidos, composicion del dataset de destilacion ni idiomas soportados; se desconoce el comportamiento fuera del ingles tecnico probable.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B debe verificarse por separado para confirmar compatibilidad.
- Riesgo de alucinacion en el veredicto: al ser un juez pequeno, puede emitir juicios erroneos con alta confianza; se recomienda validacion humana en decisiones criticas.
- Los conjuntos de test se muestrean de las politicas de CaIR, por lo que el rendimiento fuera de esa distribucion puede ser inferior.
- No se dispone de informacion sobre longitud de contexto, cuantizaciones publicadas ni latencia, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shi-rq/Qwen3.5-0.8B-AUX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Profesor de destilacion (referenciado en la model card): https://huggingface.co/Qwen/Qwen3.8-27B

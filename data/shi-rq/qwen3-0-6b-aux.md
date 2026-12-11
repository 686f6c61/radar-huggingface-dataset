# shi-rq/Qwen3-0.6B-AUX

## Resumen

Qwen3-0.6B-AUX es un modelo auxiliar de evaluacion (judge model) desarrollado por el usuario shi-rq para su uso dentro de CaIR, un pipeline de entrenamiento por preferencias o refuerzo. Se trata de un ajuste fino del modelo base Qwen/Qwen3-0.6B-Base, un transformer decoder-only de aproximadamente 596 millones de parametros, destilado a partir de 20.555 muestras de juicio generadas por Qwen3-32B. Su proposito no es la generacion de texto general, sino emitir veredictos binarios (si/no) sobre pares de respuestas a prompts de matematicas, programacion competitiva y conocimiento general.

La relevancia del modelo reside en su relacion calidad/tamano: con menos de 600 millones de parametros alcanza una consistencia del 75,0% en test con el juicio agregado de su profesor Qwen3-32B, frente al 38,4% del modelo base sin ajustar. Esto lo convierte en una alternativa ligera para tareas de evaluacion automatica dentro de bucles de RLHF/RLVR, donde el coste de invocar un juez grande (o una API externa) en cada paso resulta prohibitivo.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors y compatible con la libreria transformers y con text-generation-inference. No se documentan idiomas soportados ni una longitud de contexto especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cabe esperar compatibilidad con cuantizaciones estandar de la familia Qwen3, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer decoder-only denso de la familia Qwen3. Sobre esa base se realizo un ajuste fino supervisado (destilacion) usando 20.555 muestras de juicio generadas por Qwen3-32B. El objetivo de entrenamiento es la evaluacion de pares de respuestas: el modelo recibe un prompt junto con dos respuestas candidatas y debe emitir un veredicto sobre cual es preferible (o si una satisface el criterio), replicando el comportamiento de un juez de mayor capacidad.

No se detalla en la informacion disponible la composicion exacta del dataset de destilacion, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO adicionales. La model card indica que el modelo profesor se ejecuto con las etiquetas think desactivadas y temperatura 1.0 para generar las etiquetas, y que el modelo destilado se evalua con decodificacion greedy. Los dominios cubiertos por las muestras son MATH, Codeforces y SuperGPQA.

## Capacidades

- Evaluacion de pares de respuestas (judge binario) en dominios de matematicas, programacion competitiva y conocimiento general.
- Generacion de texto condicionada al formato de juicio empleado en el entrenamiento.
- Razonamiento de verificacion: comparacion de la correccion de soluciones a problemas de MATH y Codeforces.
- Capacidad multilingue: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; su uso previsto es como componente de evaluacion dentro de un pipeline mayor.
- Modo thinking: no disponible (el profesor se uso con las etiquetas think desactivadas).

## Casos de uso

- Evaluacion automatica en bucles de RLHF/RLVR: actuar como juez ligero que puntua pares de respuestas generadas por la politica en entrenamiento, sustituyendo llamadas a APIs externas o a modelos de 32B y reduciendo el coste por paso.
- Filtrado de datos sinteticos: descartar respuestas de baja calidad en la generacion de datasets de matematicas o codigo, usando el veredicto del modelo como criterio de admision.
- Verificacion de soluciones en pipelines de evaluacion de modelos: comparar dos candidatos generados por un modelo mayor y seleccionar el mejor (best-of-n) sin invocar al juez grande en cada comparacion.
- Control de calidad en generacion de codigo: evaluar pares de soluciones a problemas tipo Codeforces, donde el modelo muestra su mejor rendimiento relativo (81,7% de consistencia con el profesor en test).
- Componente de un sistema de recompensas en entrenamiento: integrarse como reward model binario dentro de frameworks de RL para tareas de razonamiento, dado su bajo coste de inferencia.
- Despliegue en hardware limitado para investigacion: servir el modelo en una unica GPU de consumo para experimentar con pipelines de evaluacion sin depender de infraestructura de gran escala.

## Benchmarks y rendimiento

Los resultados publicados miden la consistencia (balanced accuracy) frente al juicio agregado de distintos jueces de referencia sobre pares de respuestas a prompts de MATH, Codeforces y SuperGPQA.

Consistencia con el profesor Qwen3-32B (voto mayoritario de 8 juicios, thinking off, temperatura 1.0):

| Modelo | Dev | Test | Test MATH / Codeforces / SuperGPQA |
|---|---|---|---|
| Qwen3-0.6B-Base | 36,9% | 38,4% | 27,4 / 43,9 / 43,7 |
| Qwen3-0.6B-AUX | 79,1% | 75,0% | 70,5 / 81,7 / 72,8 |
| Qwen3-32B (profesor) | 84,9% | 84,7% | 78,8 / 88,6 / 86,8 |

Consistencia con GPT-6 Luna (test):

| Modelo | Test | MATH | Codeforces | SuperGPQA |
|---|---|---|---|---|
| Qwen3-0.6B-AUX | 68,2% | 56,5% | 78,2% | 70,0% |
| Qwen3-32B | 73,4% | 62,6% | 81,1% | 76,4% |
| DeepSeek-V4.1-Flash-1017 | 63,7% | 63,9% | 68,1% | 59,2% |
| GPT-6 Luna | 86,8% | 86,4% | 88,2% | 86,0% |

Consistencia con DeepSeek-V4.1-Flash-1017 (test):

| Modelo | Test | MATH | Codeforces | SuperGPQA |
|---|---|---|---|---|
| Qwen3-0.6B-AUX | 68,5% | 60,7% | 76,6% | 68,4% |
| Qwen3-32B | 72,2% | 67,3% | 77,5% | 71,7% |
| DeepSeek-V4.1-Flash-1017 | 84,5% | 85,2% | 79,0% | 89,2% |
| GPT-6 Luna | 78,1% | 77,1% | 82,4% | 74,9% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en precision completa (fp16/bf16), en torno a 0,6-0,7 GB en cuantizacion de 8 bits y unos 0,3-0,4 GB en 4 bits, calculado a partir del numero de parametros (las cifras exactas de cuantizacion no estan confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; A100, H100, L40S o RTX 4090 son sobredimensionadas para este modelo y adecuadas solo si se busca alto throughput por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); llama.cpp, Ollama o vLLM son plausibles por compatibilidad con la arquitectura Qwen3, aunque no estan confirmados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Consistencia test con profesor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-AUX | 596 M | no disponible | 75,0% | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Base | 596 M | no disponible | 38,4% | Apache 2.0 | Hugging Face |
| Qwen3-32B (profesor) | 32 B | no disponible | 84,7% | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos en la model card; no se dispone de datos de otros jueces ligeros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera de la tarea de juicio (generacion abierta, instrucciones generales) no esta documentado y probablemente sea deficiente tras el ajuste fino.
- Sesgos de destilacion: replica los sesgos y errores sistematicos de Qwen3-32B como juez, incluidos los de sus etiquetas generadas con temperatura 1.0.
- Riesgo de alucinacion: como juez binario puede emitir veredictos sin fundamento; la metrica del autor penaliza respuestas sin veredicto, lo que sugiere que este fallo ocurre.
- Cobertura de dominios limitada: entrenado sobre MATH, Codeforces y SuperGPQA; su comportamiento en otros dominios (redaccion, dialogo, derecho, medicina) es desconocido.
- Idiomas: no se documenta soporte multilingue; no debe asumirse.
- Longitud de contexto: no disponible; no se recomienda su uso con prompts largos sin verificacion previa.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- Madurez: modelo con muy pocas descargas (89) y sin likes; no hay evidencia de uso extendido ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shi-rq/Qwen3-0.6B-AUX
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-32B

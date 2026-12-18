# Willlzh/mofh6

## Resumen

MOFh6 es un conjunto de tres adaptadores LoRA (shot50, shot99 y shot198) publicados por el usuario Willlzh sobre el modelo base Qwen/Qwen3.5-9B. Su tarea es concreta y especializada: extraer de articulos cientificos los parrafos que describen procedimientos de sintesis de estructuras metal-organicas (MOF, metal–organic frameworks). El repositorio no contiene pesos completos, sino adaptadores PEFT de bajo rango que se aplican sobre el modelo base de 9B de Qwen.

El interes practico del proyecto reside en su enfoque de datos: los tres adaptadores se diferencian unicamente en el numero de ejemplos de entrenamiento (39, 79 y 158), lo que permite evaluar como escala el rendimiento de un ajuste fino con LoRA en una tarea de extraccion de informacion cientifica con muy pocos datos. El repo ocupa 0,5 GB y se distribuye en formato safetensors compatible con la libreria peft.

No hay informacion publicada sobre licencia, idiomas declarados ni resultados de benchmarks, y el modelo registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de investigacion reciente y poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la tarea es en ingles, segun los articulos de origen) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA compatibles con peft) |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo desde cero: publica tres adaptadores LoRA de bajo rango que se cargan sobre Qwen/Qwen3.5-9B mediante la libreria peft. Cada adaptador corresponde a un regimen distinto de datos: shot50 con 39 ejemplos de entrenamiento (5 de validacion, 5 de test), shot99 con 79 (10 y 10) y shot198 con 158 (20 y 20). Todos los adaptadores se entrenaron con el modo de razonamiento desactivado; la model card recomienda usar `enable_thinking=False` al aplicar la plantilla de chat, lo que implica que el modelo base dispone de etiquetas think que deben desactivarse en inferencia.

No se especifican hiperparametros del ajuste (rango LoRA, alpha, tasa de aprendizaje, epochs), composicion exacta del dataset ni si se aplico algun tipo de regularizacion o destilacion. La unica innovacion tecnica documentada es el propio diseno experimental: comparar tres tamanos de conjunto de entrenamiento para medir el efecto del numero de ejemplos en una tarea de extraccion de parrafos de sintesis de MOF.

## Capacidades

- Extraccion de informacion cientifica: identifica y devuelve los parrafos que describen procedimientos de sintesis de MOF dentro de articulos de investigacion.
- Ajuste ligero sobre un LLM generalista de 9B: hereda las capacidades de generacion de texto y comprension lectora del modelo base Qwen3.5-9B.
- Modo de razonamiento desactivado por defecto en el entrenamiento; la model card indica desactivar las etiquetas think en inferencia.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el dominio de entrenamiento son articulos cientificos en ingles.
- Seleccion entre tres adaptadores segun el presupuesto de datos o el regimen de evaluacion deseado (shot50, shot99, shot198).

## Casos de uso

- Construccion de bases de datos de sintesis de MOF: procesar lotes de articulos cientificos y extraer automaticamente los parrafos de procedimiento para alimentar un corpus estructurado de condiciones de sintesis (temperatura, disolventes, precursores).
- Revision sistematica asistida: un investigador carga el adaptador shot198 y filtra la literatura de un tema concreto para localizar rapidamente las secciones experimentales relevantes, reduciendo el tiempo de lectura manual.
- Extraccion de informacion para pipelines de quimica computacional: los parrafos extraidos pueden pasar a un segundo modulo de parsing para generar fichas estructuradas de cada MOF sintetizado.
- Estudio de escalado con pocos datos: comparar los tres adaptadores (39, 79 y 158 ejemplos) para decidir cuantos datos anotados merece la pena etiquetar en una tarea nueva de extraccion cientifica.
- Prototipado de asistentes de lectura de papers: integrar el adaptador en una interfaz que resalte los parrafos de sintesis al abrir un PDF, con el modelo base Qwen3.5-9B gestionando el resto de la conversacion.
- Evaluacion de tecnicas PEFT en dominio cientifico: usar el repositorio como referencia reproducible para comparar LoRA de bajo rango en tareas de extraccion con conjuntos de entrenamiento muy reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo base de 9B, los requisitos son los del modelo base Qwen3.5-9B (tipicamente en torno a 18-20 GB en fp16/bf16 y bastante menos con cuantizacion de 4 bits, aunque estos valores no estan confirmados en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, cabria esperar GPUs de gama alta (A100, H100) o consumer de gama alta con cuantizacion, sin datos confirmados.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: carga mediante la libreria peft sobre el modelo base Qwen/Qwen3.5-9B; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial de los adaptadores esta permitido; habria que consultar la licencia del modelo base Qwen3.5-9B y contactar con el autor.
- Conjuntos de evaluacion muy pequenos (5, 10 y 20 ejemplos de test), por lo que cualquier metrica que se obtenga tendra alta varianza y poca significacion estadistica.
- Entrenado con el modo de razonamiento desactivado; usar las etiquetas think en inferencia puede degradar el comportamiento esperado.
- Dominio muy restringido: solo extraccion de parrafos de sintesis de MOF en articulos cientificos; no es un modelo generalista.
- Riesgo de alucinacion heredado del modelo base, especialmente al generar texto fuera del dominio de entrenamiento.
- Sin informacion sobre sesgos, idiomas soportados ni composicion del dataset de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Willlzh/mofh6
- Adaptador shot50: https://huggingface.co/Willlzh/mofh6/tree/main/shot50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B

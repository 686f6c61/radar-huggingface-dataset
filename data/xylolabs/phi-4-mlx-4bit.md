# Xylolabs/phi-4-MLX-4bit

## Resumen

phi-4-MLX-4bit es una cuantizacion de 4 bits del modelo microsoft/phi-4, adaptada especificamente para ejecutarse sobre Apple Silicon mediante el framework MLX. El autor de la conversion es Xylolabs, que publica esta variante junto a una version de 8 bits del mismo modelo base. El objetivo es hacer viable la inferencia local de un modelo de 14.659.507.200 parametros en equipos Mac con memoria unificada desde 16 GB, algo imposible con los pesos en BF16 originales.

El modelo hereda la arquitectura y las capacidades de phi-4, un transformer denso de aproximadamente 14,7 mil millones de parametros desarrollado por Microsoft Research, orientado a razonamiento, matematicas y generacion de codigo. La cuantizacion utiliza una mezcla de precisiones (4, 6 y 8 bits con cuantizacion afin de grupo g=64, y normas, escalas y sesgos en BF16) calibrada con el metodo Hessian OBS, lo que segun la model card mantiene una divergencia KL media de 0,022 frente a la referencia BF16 en WikiText-2.

Es relevante para desarrolladores que quieren desplegar un modelo de razonamiento de gama media en portatiles y equipos de sobremesa Mac sin GPU dedicada, con una ventana de contexto util de hasta 32K tokens en configuraciones de 24 GB o mas. La licencia MIT del modelo base se mantiene en esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia phi-3/phi-4) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K tokens (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 4 bits mixta (4/6/8 bits, afin de grupo g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: es una conversion cuantizada de microsoft/phi-4 (commit 2db69c1c). El modelo base es un transformer denso de unos 14,7 mil millones de parametros, sucesor de la familia phi-3, entrenado por Microsoft Research con un enfasis declarado en calidad de datos sinteticos y curriculos de razonamiento, matematicas y codigo. Los detalles exactos de composicion del dataset y del proceso de alineacion (RLHF/DPO) corresponden a la model card de microsoft/phi-4 y no se recogen en la informacion disponible de esta conversion.

La innovacion tecnica de esta version esta en la cuantizacion: se aplica un esquema mixto que asigna 4, 6 u 8 bits por capa segun su sensibilidad, calibrado con el metodo Hessian OBS (Optimal Brain Surgeon) para minimizar la perdida de calidad. Las normas, escalas y sesgos se conservan en BF16. El resultado ocupa 8,57 GB en disco, frente a los 15,58 GB de la variante de 8 bits del mismo autor. La evaluacion de fidelidad se hace midiendo divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno en el pipeline text-generation.
- Razonamiento de varios pasos y resolucion de problemas matematicos, herencia directa de phi-4.
- Generacion y explicacion de codigo, con soporte para lenguajes habituales.
- Comprension lectora y resumen sobre contextos largos de hasta 32K tokens.
- Capacidades multilingues: no detalladas en la informacion disponible; el modelo base phi-4 esta orientado principalmente al ingles.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta conversion.
- Modo de razonamiento explicito (etiquetas think): no confirmado en la informacion disponible.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo directamente en el portatil, sin enviar el codigo a servicios en la nube, aprovechando que cabe en 16 GB de memoria unificada.
- Analisis de documentos largos: con 32K tokens de contexto en equipos de 24 GB o mas, permite resumir informes, contratos o articulos completos en una sola pasada.
- Prototipado de agentes y pipelines: al ejecutarse con mlx_lm, se integra en scripts de Python para tareas de extraccion estructurada, clasificacion y generacion por lotes en local.
- Educacion y tutoria: resuelve problemas matematicos paso a paso y explica razonamientos, adecuado para herramientas de estudio offline.
- Procesamiento por lotes en escritorio: clasificacion y reescritura de grandes volumenes de texto en un Mac Studio, sin coste por token ni dependencia de API.
- Desarrollo y evaluacion de tecnicas de cuantizacion: sirve como referencia practica para comparar fidelidad 4 bits frente a 8 bits y BF16 usando las metricas KL y top-1 publicadas.
- Privacidad y cumplimiento: escenarios donde los datos no pueden salir del dispositivo, como borradores legales o notas clinicas internas, se benefician de la inferencia totalmente local.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a la referencia BF16), no benchmarks de tareas como MMLU o HumanEval.

| Metrica | MLX 4-bit (esta version) | MLX 8-bit |
|---|---|---|
| Tamano | 8,57 GB | 15,58 GB |
| WikiText-2 KL | 0,022090 | 0,000678 |
| WikiText-2 top-1 | 92,37% | 97,91% |
| Prosa reservada KL | 0,011095 | 0,000487 |
| Prosa reservada top-1 | 95,12% | 98,37% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta conversion.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para contexto de 8K; 24 GB o mas para contexto de 32K.
- Equipos compatibles segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra.
- GPU dedicadas tipo A100, H100 o RTX 4090: no aplican, el formato MLX esta pensado para Apple Silicon; para CUDA habria que buscar otras conversiones del modelo base.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`), y en general el ecosistema MLX para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-MLX-4bit | 14,66B | 32K | MLX safetensors 4 bits | MIT | Hugging Face |
| Xylolabs/phi-4-MLX-8bit | 14,66B | 32K | MLX safetensors 8 bits | MIT | Hugging Face |
| microsoft/phi-4 (BF16) | 14,66B | 16K (segun model card original) | safetensors BF16 | MIT | Hugging Face |

La comparacion con modelos de otros tamanos o familias (por ejemplo, Llama 3.1 8B o Qwen 2.5 14B) no esta disponible en la informacion proporcionada, ya que no se aportan datos de rendimiento en tareas para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce degradacion medible: 92,37% de acuerdo top-1 en WikiText-2 frente al 97,91% de la version de 8 bits; puede afectar a tareas de razonamiento largo o generacion de codigo sensible.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en preguntas factuales y contextos ambiguos.
- Idiomas: no se detalla el soporte; el modelo base phi-4 esta optimizado para ingles, por lo que el rendimiento en castellano puede ser inferior.
- Restricciones de licencia: el repositorio declara MIT, pero conviene verificar los terminos del modelo base microsoft/phi-4 antes de uso comercial.
- Dependencia de Apple Silicon: el formato MLX no es portable a CUDA ni a CPU generica sin reconversion.
- El contexto de 32K solo es alcanzable con 24 GB o mas de memoria unificada; con 16 GB queda limitado a 8K.
- No se confirma soporte de tool calling ni de modo de razonamiento explicito en esta conversion; verificar antes de disenar agentes que dependan de ello.
- Repositorio con muy pocas descargas (72) y sin likes: menor validacion comunitaria que las conversiones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-MLX-4bit
- Version de 8 bits del mismo autor: https://huggingface.co/Xylolabs/phi-4-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo

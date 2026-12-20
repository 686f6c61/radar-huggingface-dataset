# Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit

## Resumen

Llama-3.2-3B-Instruct-MLX-8bit es una cuantizacion en 8 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y empaquetada en el formato MLX de Apple para ejecucion en Apple Silicon. El modelo original es un transformer decoder-only de 3.000 millones de parametros ajustado con instrucciones, disenado para generacion de texto y conversacion, con una ventana de contexto de 32.000 tokens segun la tabla de hardware de la model card.

La relevancia de esta variante es practica: permite ejecutar el modelo en Macs con memoria unificada de 16 GB o superior mediante la libreria mlx-lm, sin necesidad de GPU dedicada. El repositorio ocupa 3,4 GB y la cuantizacion 8-bit conserva una fidelidad alta frente a la referencia BF16, con una divergencia KL media de 0,001313 en WikiText-2 y un 98,14 % de coincidencia top-1, segun las metricas publicadas por el autor.

Se trata de un artefacto derivado, no de un entrenamiento nuevo: los pesos, la arquitectura y el comportamiento de base son los de Llama 3.2 3B Instruct, y el trabajo del autor se limita a la conversion a MLX y a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3B (modelo base; recuento no verificado en este repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); el autor publica tambien variantes 6-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, entrenado por Meta con datos multilingues y ajustado con instrucciones y preferencias humanas. La model card de esta variante no documenta el numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO, por lo que esos datos deben consultarse en la ficha del modelo base.

El aporte especifico de este repositorio es la cuantizacion a 8 bits en el formato MLX de Apple, acompanada de una evaluacion de fidelidad frente a la referencia BF16. El autor mide divergencia KL media y acuerdo top-1 en tres conjuntos: WikiText-2, conversacion (chat) y prosa reservada (held-out). Para el 8-bit los valores son 0,001313 / 98,14 % en WikiText-2, 0,001379 / 98,69 % en chat y 0,001863 / 97,75 % en held-out. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct.
- Razonamiento basico y respuesta a preguntas, heredados del modelo base.
- Generacion de codigo y matematicas de complejidad moderada, propio de un modelo de 3B.
- Soporte de tool calling / function calling segun las capacidades del modelo base Llama 3.2 Instruct.
- Capacidades multilingues: no disponibles en esta ficha; consultar la ficha del modelo base.
- Ejecucion local en Apple Silicon mediante mlx-lm, con API de generacion por linea de comandos.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto ejecutandose integramente en un MacBook Air o Mac mini de 16 GB de memoria unificada, sin conexion a servicios externos.
- Prototipado de aplicaciones de IA en Apple Silicon: util para desarrolladores que quieren validar prompts, plantillas de chat y flujos de tool calling en local antes de desplegar en infraestructura mayor.
- Generacion de codigo asistida en el editor: con 3B parametros y cuantizacion 8-bit, es adecuado para autocompletado y explicaciones de fragmentos cortos en un entorno de desarrollo local con baja latencia.
- Clasificacion y extraccion de informacion de documentos: su ventana de 32K permite procesar articulos o informes medianos y devolver resumenes estructurados o campos extraidos.
- Chatbots de soporte con conocimiento acotado: combinado con RAG sobre una base documental, el modelo responde consultas frecuentes con contexto inyectado en el prompt.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye variantes 6-bit, 4-bit y 3-bit con metricas KL, lo que permite medir el compromiso entre memoria y fidelidad antes de elegir una configuracion para produccion.
- Educacion e investigacion: entorno reproducible para estudiar el efecto de la cuantizacion en modelos instruct de 3B sin requerir hardware de datacenter.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K).

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 3,414 | 0,001313 | 98,14 % | 0,001379 | 98,69 % | 0,001863 | 97,75 % | - |
| Xylolabs MLX 6-bit | 2,766 | 0,001929 | 97,65 % | 0,002904 | 97,80 % | 0,002717 | 96,71 % | 7/7 |
| Xylolabs MLX 4-bit | 1,850 | 0,037574 | 90,15 % | 0,041731 | 91,31 % | 0,050510 | 87,10 % | - |
| Xylolabs MLX 3-bit | 1,680 | 0,097052 | 85,86 % | 0,104113 | 86,78 % | 0,112110 | 81,71 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en MacBook Air o Mac mini, con contexto completo de 32K segun la tabla del autor.
- Configuraciones validadas por el autor: 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada en MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra.
- Tamano en disco del repositorio: 3,4 GB.
- No aplica a GPU NVIDIA o AMD: el formato MLX esta pensado para Apple Silicon; para CUDA habria que usar otras cuantizaciones (GGUF, AWQ, etc.) del modelo base.
- Despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit --prompt "Hello"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3B | 32K | 8-bit MLX | Llama 3.2 Community | Hugging Face (170 descargas) |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3B | 32K | 4-bit MLX (1,85 GB) | Llama 3.2 Community | Hugging Face |
| Xylolabs Llama-3.2-3B-Instruct-MLX-6bit | 3B | 32K | 6-bit MLX (2,77 GB) | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 32K | BF16 (referencia) | Llama 3.2 Community | Hugging Face |

Frente a la variante 4-bit, el 8-bit ocupa casi el doble de disco (3,414 GB frente a 1,850 GB) pero reduce la divergencia KL en WikiText-2 de 0,037574 a 0,001313 y eleva el acuerdo top-1 de 90,15 % a 98,14 %. Frente a la 6-bit, el 8-bit mejora la KL de 0,001929 a 0,001313 a cambio de 0,65 GB adicionales. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de un modelo de terceros: cualquier sesgo, riesgo de alucinacion o limitacion del Llama 3.2 3B Instruct original se mantiene, con el ruido adicional de la cuantizacion.
- La cuantizacion 8-bit introduce una divergencia pequena pero no nula frente a BF16 (KL de 0,001313 en WikiText-2); en tareas sensibles a precision conviene validar con la referencia.
- El modelo esta limitado a Apple Silicon por el formato MLX; no es directamente desplegable en GPU NVIDIA ni en entornos Linux con CUDA sin reconvertir.
- El contexto de 32K es el del modelo base, pero el rendimiento en contextos muy largos con un modelo de 3B puede degradarse; no hay evaluaciones especificas publicadas.
- Idiomas soportados no documentados en esta ficha; verificar en la ficha del modelo base antes de usar en produccion multilingue.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama") y de politica de uso aceptable; revisar LICENSE.txt y USE_POLICY.md del repositorio antes de desplegar.
- El repositorio tiene un volumen bajo de descargas (170) y cero likes, por lo que la validacion comunitaria es escasa.
- El recuento de parametros no esta verificado en este repositorio; el tamano de 3B procede del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq

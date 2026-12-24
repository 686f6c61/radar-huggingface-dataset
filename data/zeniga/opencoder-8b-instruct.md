# zeniga/OpenCoder-8B-Instruct

## Resumen

OpenCoder-8B-Instruct es un modelo de lenguaje especializado en generacion de codigo, desarrollado por el grupo OpenCoder (con pesos alojados en el Hub bajo la organizacion `infly` y republicado en este repositorio por `zeniga`). Forma parte de la familia OpenCoder, que incluye variantes base e instruct de 1.5B y 8B parametros, y esta disenada como una base completamente abierta y reproducible para investigacion en IA aplicada a codigo.

El modelo parte de `infly/OpenCoder-8B-Base`, preentrenado desde cero sobre 2.5 billones de tokens (90 % codigo crudo y 10 % datos web relacionados con codigo), y se afina con mas de 4.5 millones de ejemplos SFT de alta calidad, lo que lo situa entre los modelos abiertos de codigo con mejor rendimiento de su categoria.

Es relevante ahora porque, ademas de los pesos, el proyecto publica los datasets de preentrenamiento y SFT, el pipeline de limpieza de datos y los resultados de ablacion, una combinacion poco comun que permite reproducir el entrenamiento y auditar la composicion de los datos. Soporta ingles y chino, y su ventana de contexto es de 8K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 7.771.262.976 (aproximadamente 7,77B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8K tokens |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; las cuantizaciones GGUF/AWQ no se listan en la informacion disponible) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Otras (`other`), nombre de licencia "inf"; enlace a la licencia en el repositorio de `infly/OpenCoder-8B-Instruct` |
| Formato de pesos | safetensors (repo de 15,5 GB) |

## Arquitectura y entrenamiento

OpenCoder-8B-Instruct es un transformer decoder-only denso de aproximadamente 7,77B parametros con arquitectura de la familia Llama, compatible con `transformers` (`AutoModelForCausalLM`) y con text-generation-inference. El modelo base se preentreno desde cero sobre 2,5 billones de tokens compuestos por un 90 % de codigo crudo y un 10 % de datos web relacionados con codigo, con corpus publicados como `fineweb-code-corpus` (148 GB) y `fineweb-math-corpus` (10 GB).

El ajuste posterior se realizo en dos etapas supervisadas: `opencoder-sft-stage1` (4,21 millones de ejemplos) y `opencoder-sft-stage2` (375K ejemplos), sumando mas de 4,5 millones de instancias SFT. El proyecto destaca por publicar tambien el codigo de limpieza de datos, los checkpoints intermedios y estudios de ablacion sobre estrategias de deduplicacion a nivel de fichero y de repositorio. No se indica en la informacion disponible si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, con evaluacion publicada en MultiPL-E.
- Generacion de texto conversacional y respuesta a instrucciones en formato chat.
- Razonamiento sobre codigo y resolucion de problemas de programacion (HumanEval, MBPP, BigCodeBench, LiveCodeBench).
- Capacidades matematicas derivadas del corpus `fineweb-math-corpus` y del entrenamiento en codigo.
- Soporte multilingue limitado a ingles y chino.
- Integracion con `transformers`, text-generation-inference y endpoints compatibles.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo de razonamiento extendido, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar y explicar codigo dentro de un flujo conversacional con hasta 8K tokens de contexto, suficiente para ficheros y bloques de codigo de tamano medio.
- Generacion de tests unitarios: dado un fragmento de codigo, produce casos de prueba en el mismo lenguaje; util en pipelines de integracion continua para aumentar cobertura automaticamente.
- Traduccion entre lenguajes de programacion: su evaluacion en MultiPL-E (71,0 de media en la variante instruct) lo hace adecuado para migrar fragmentos entre lenguajes en tareas de refactorizacion.
- Explicacion y documentacion de codigo heredado: genera docstrings y resumenes de funciones a partir de ficheros completos dentro de la ventana de 8K.
- Chat tecnico de soporte para desarrolladores: conversaciones multi-turno sobre APIs, errores de compilacion y depuracion, con respuesta en ingles o chino.
- Generacion de consultas SQL y scripts de automatizacion: a partir de instrucciones en lenguaje natural, produce scripts y consultas para tareas de datos.
- Correccion de codigo en revisiones: como revisor automatico en pull requests, senalando errores sintacticos o logicos y proponiendo parches.

## Benchmarks y rendimiento

Los resultados de la model card aparecen comentados en el README (bloques HTML comentados); se recogen aqui tal como figuran en la informacion proporcionada. La nota del autor remite al paper para la evaluacion detallada.

| Modelo | HumanEval(+) | MBPP(+) | BigCodeBench | BigCodeBench-Hard | LiveCodeBench | MultiPL-E (AVG) |
|---|---|---|---|---|---|---|
| OpenCoder-8B-Instruct | 83,5 (78,7) | 79,1 (69,0) | 40,3 | 16,9 | 23,2 | 71,0 |
| OpenCoder-1.5B-Instruct | 72,5 (67,7) | 72,7 (61,9) | 33,3 | 11,5 | 12,8 | 57,5 |
| OpenCoder-8B-Base | 66,5 (63,4) | 79,9 (70,4) | 40,5 | 9,5 | no disponible | no disponible |
| OpenCoder-1.5B-Base | 54,3 (49,4) | 70,6 (58,7) | 24,5 | 5,4 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16 GB solo para pesos, mas margen para cache KV y activaciones (en torno a 18-20 GB en total, dependiendo de la longitud de contexto).
- En cuantizacion de 8 bits: alrededor de 9-10 GB de VRAM; en 4 bits: alrededor de 5-6 GB (estimaciones teoricas a partir del numero de parametros; no se publican cifras oficiales).
- GPU recomendadas para precision completa: NVIDIA A100 40 GB, H100 80 GB o L40S; en consumer, RTX 4090 (24 GB) permite BF16 con contexto moderado y cuantizacion 8 bits con holgura.
- Cabe en GPUs de consumo con 8-12 GB si se cuantiza a 4-8 bits (por ejemplo RTX 3060 12 GB, RTX 4070).
- Opciones de despliegue: `transformers`, text-generation-inference (etiqueta TGI en el Hub) y endpoints compatibles; no se confirma en la informacion disponible compatibilidad con vLLM, llama.cpp u Ollama, aunque el formato safetensors y la arquitectura Llama permiten conversiones habituales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | HumanEval | Disponibilidad |
|---|---|---|---|---|---|
| OpenCoder-8B-Instruct | 7,77B | 8K | "inf" (other) | 83,5 | Hugging Face (infly y replica zeniga) |
| OpenCoder-1.5B-Instruct | 1,5B | 4K | "inf" (other) | 72,5 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32K | Apache 2.0 | no disponible en esta ficha | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (2,4B activos) | 128K | licencia propia | no disponible en esta ficha | Hugging Face |

Las filas de Qwen2.5-Coder y DeepSeek-Coder se incluyen como referencia de categoria; sus cifras de rendimiento no se han verificado con la informacion de esta busqueda y deben consultarse en sus respectivas model cards.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Ventana de contexto de solo 8K tokens, insuficiente para analisis de repositorios completos o conversaciones muy largas.
- Riesgo de alucinacion en APIs, librerias y funciones poco frecuentes; conviene verificar el codigo generado en entornos de produccion.
- Sesgos heredados de los corpus de codigo y datos web de preentrenamiento (ingles y chino dominantes).
- Licencia "inf" (other): no es una licencia estandar como Apache 2.0 o MIT; es necesario revisar el enlace a la licencia antes de uso comercial.
- Este repositorio concreto (`zeniga/OpenCoder-8B-Instruct`) es una replica con 0 descargas y 0 likes; para produccion se recomienda usar el repositorio oficial `infly/OpenCoder-8B-Instruct`.
- No se documenta soporte de tool calling ni de modo de agente; no asumir estas capacidades sin evaluacion previa.
- Los resultados de benchmarks en el README estan comentados en el HTML; conviene contrastarlos con el paper antes de citarlos.

## Enlaces

- Repositorio Hugging Face (esta replica): https://huggingface.co/zeniga/OpenCoder-8B-Instruct
- Modelo base: https://huggingface.co/infly/OpenCoder-8B-Base
- Modelo oficial instruct: https://huggingface.co/infly/OpenCoder-8B-Instruct
- Licencia: https://huggingface.co/infly/OpenCoder-8B-Instruct/blob/main/LICENSE
- Pagina del proyecto: https://opencoder-llm.github.io/
- Paper: https://arxiv.org/abs/2411.04905
- Demo: https://huggingface.co/spaces/OpenCoder-LLM/OpenCoder-8B-Instruct
- Coleccion de modelos: https://huggingface.co/collections/infly/opencoder-672cec44bbb86c39910fb55e
- Coleccion de datasets: https://huggingface.co/collections/OpenCoder-LLM/opencoder-datasets-672e6db6a0fed24bd69ef1c2
- Dataset SFT etapa 1: https://huggingface.co/datasets/OpenCoder-LLM/opencoder-sft-stage1
- Dataset SFT etapa 2: https://huggingface.co/datasets/OpenCoder-LLM/opencoder-sft-stage2
- Corpus de codigo: https://huggingface.co/datasets/OpenCoder-LLM/fineweb-code-corpus
- Corpus de matematicas: https://huggingface.co/datasets/OpenCoder-LLM/fineweb-math-corpus

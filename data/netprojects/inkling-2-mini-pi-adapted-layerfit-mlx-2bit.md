# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit

## Resumen

Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit es una cuantizacion de 2 bits en formato MLX del modelo Inkling 2 Mini (desarrollado por Thinking Machines) con el adaptador LoRA de Harness Hub para el agente de programacion pi ya fusionado en los pesos. El paquete incluye el codificador de vision del modelo original y un borrador de decodificacion especulativa DSpark (`mtp.safetensors`), de modo que se puede ejecutar en un Mac con Apple Silicon sin cargar adaptadores por separado.

La relevancia de esta build radica en que comprime el modelo a 9,5 GB (mas 0,64 GB de borrador) manteniendo, segun el autor, un 97,0% de coincidencia en el siguiente token y una divergencia KL de 0,0298 frente a la build de referencia de 4/8 bits del mismo adaptador. Esta pensada para Macs con 24 GB de memoria unificada o mas, lo que permite ejecutar localmente un agente de programacion con soporte de tool calling y modo de razonamiento.

El modelo base es un MoE con arquitectura `inkling2_loop`, adaptado mediante aprendizaje por refuerzo (AsyncGRPO de TRL) para reducir el numero de tokens de salida y de llamadas a herramientas en tareas de agentica de codigo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`inkling2_loop`), transformer con vision encoder |
| Parametros totales | no disponible (el recuento del repo no esta verificado y el autor advierte de no inferir tamano de pesos a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (LayerFit, precision mixta); existen builds de 2,5, 3, 4 y 4/8 bits del mismo adaptador |
| Idiomas soportados | no disponibles (la evaluacion de fidelidad de cuantizacion uso textos en ingles, griego y aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `mtp.safetensors` para el borrador especulativo |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura MoE denominada `inkling2_loop` e incluye un codificador de vision, lo que lo habilita para la tarea `image-text-to-text`. Sobre ese base, Harness Hub entreno un adaptador LoRA mediante aprendizaje por refuerzo con AsyncGRPO (TRL) para operar el agente de programacion pi con esfuerzo de razonamiento `high`. El adaptador reduce aproximadamente un 40% los tokens de salida y un tercio las llamadas a herramientas en las tareas evaluadas.

Esta build concreta fusiona el adaptador en los pesos bf16 y los convierte a MLX. La cuantizacion LayerFit mide cada parte de cada capa por separado y busca la receta de precision mixta que minimiza la divergencia respecto al original a un tamano fijo. Todos los tensores son identicos byte a byte a los de la build `Inkling-2-Mini-LayerFit-MLX-2bit`, salvo las 96 proyecciones de atencion que modifica el adaptador, recuantizadas desde los pesos bf16 fusionados con los mismos bits que LayerFit eligio para ellas. Se incluye el borrador de decodificacion especulativa DSpark (`mtp.safetensors`).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think devueltas por separado en el servidor).
- Generacion y edicion de codigo en contextos de agente (coding-agent).
- Soporte de tool calling / function calling en formato OpenAI `tool_calls`.
- Razonamiento multi-paso y uso de agentes (integracion con pi mediante la API `openai-completions`).
- Capacidades de vision: pipeline `image-text-to-text` con codificador de vision incluido.
- Decodificacion especulativa mediante el borrador DSpark incluido en el repo.
- Capacidades multilingues: no disponibles de forma explicita; la evaluacion de cuantizacion incluyo ingles, griego y aleman.

## Casos de uso

- Agente de programacion local en Mac: ejecutar pi contra un servidor MLX-VLM local (`mlx_vlm.server`) con la API `openai-completions` y esfuerzo de razonamiento `high`, aprovechando que el adaptador fue entrenado para reducir tokens de salida y llamadas a herramientas.
- Automatizacion de tareas de terminal: el adaptador mejora Terminal-Bench 2.1 de 44,2% a 56,9% (avg@3), por lo que es adecuado para agentes que ejecutan comandos de shell en sesiones de hasta una hora.
- Resolucion de issues y tareas de SWE-bench Pro: con 70,6% en un intento y 2 horas, encaja en flujos de trabajo que requieren editar repositorios y ejecutar pruebas.
- Asistente de codigo con vision: al incluir codificador de vision, puede analizar capturas de pantalla, diagramas o imagenes de interfaz junto con texto para tareas de desarrollo.
- Prototipado de agentes con tool calling en local: el servidor MLX-VLM expone `tool_calls` compatibles con OpenAI, lo que permite conectar frameworks de agentes sin nube.
- Evaluacion de cuantizacion en investigacion: las builds LayerFit de 2 a 4/8 bits permiten comparar fidelidad (97,0% de coincidencia y KL 0,0298 en 2 bits) frente a la referencia, util para estudiar el impacto de la precision mixta en modelos MoE.
- Despliegue en LM Studio: el repo esta etiquetado para LM Studio y Apple Silicon, lo que facilita pruebas interactivas en escritorio.

## Benchmarks y rendimiento

Resultados publicados por Harness Hub con el modelo bf16 y el adaptador servido por vLLM (pi 1.7.0, razonamiento `high`, comparacion emparejada adaptador frente a base):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38% |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40% |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33% |

Fidelidad de esta build cuantizada frente a la build pi-adapted de 4/8 bits (12 textos de codigo, sesiones de shell, llamadas a herramientas y prosa en ingles, griego y aleman; 256 tokens cada uno, teacher-forced, KL sobre los 64 tokens mas probables de la referencia):

| Metrica | Valor |
|---|---|
| Mismo siguiente token | 97,0% |
| KL | 0,0298 |

El autor advierte de que los intervalos de confianza de los benchmarks son amplios dado el numero de tareas y que las ganancias de eficiencia son la parte mas consistente.

## Requisitos de hardware

- Memoria: 9,5 GB de pesos mas 0,64 GB de borrador; el autor recomienda un Mac con 24 GB de memoria unificada o mas para esta build de 2 bits.
- GPU: Apple Silicon (MLX). No se indica soporte para GPU NVIDIA en esta build.
- Cabe en consumidor: si, en Macs con 24 GB o mas; las builds de 2,5 y 3 bits suben el requisito a 24-32 GB, la de 4 bits a 32 GB y la de 4/8 bits a 64 GB.
- Despliegue: MLX-VLM 0.8.1 o superior (`pip install -U mlx-vlm torch torchvision`), servidor OpenAI-compatible con `mlx_vlm.server`; opcionalmente `inkling2-mlx` v0.2.9 (MLX-VLM con kernels de velocidad para Inkling) o LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Build | Tamano | Mac recomendado | Mismo siguiente token vs 4/8 bits | KL vs 4/8 bits |
|---|---|---|---|---|
| pi-adapted-MLX-4-8bit | 19,5 GB + 0,64 GB borrador | 64 GB o mas | referencia (fusion exacta) | – |
| pi-adapted-LayerFit-MLX-4bit | 16,5 GB + 0,64 GB borrador | 32 GB o mas | 99,2% | 0,0013 |
| pi-adapted-LayerFit-MLX-3bit | 14,1 GB + 0,64 GB borrador | 32 GB | 98,5% | 0,0055 |
| pi-adapted-LayerFit-MLX-2.5bit | 10,8 GB + 0,64 GB borrador | 24 GB | 97,4% | 0,0200 |
| pi-adapted-LayerFit-MLX-2bit (esta) | 9,5 GB + 0,64 GB borrador | 24 GB | 97,0% | 0,0298 |

Frente a la build sin adaptador (`Inkling-2-Mini-LayerFit-MLX-2bit`), esta version mantiene la misma fidelidad (96,7% y KL 0,0289 en la sin adaptador frente a 97,0% y 0,0298 en esta). No se dispone de comparativa con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con esfuerzo de razonamiento `high` y con la API `openai-completions`; no fue entrenado para esfuerzo `none` ni para la Responses API.
- Los benchmarks de Harness Hub tienen intervalos de confianza amplios (por ejemplo, ±14,5 en SWE-bench Pro), por lo que las mejoras de precision deben interpretarse con cautela; las ganancias de eficiencia son mas consistentes.
- La cuantizacion de 2 bits introduce una divergencia medible (KL 0,0298, 97,0% de coincidencia en el siguiente token), mayor que la de las builds de 3 y 4 bits; para tareas sensibles a la precision puede ser preferible subir de bits.
- El recuento de parametros del repo no esta verificado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto; no hay datos publicados de alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion.
- Dependencia de Apple Silicon y MLX: no es un formato portable a CUDA sin conversion previa.
- El modelo base es un MoE con arquitectura `inkling2_loop`; el soporte en herramientas de terceros puede depender de la version de MLX-VLM.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build sin adaptador: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Build 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Build 2,5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Repositorio inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

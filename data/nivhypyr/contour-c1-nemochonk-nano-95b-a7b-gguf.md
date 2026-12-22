# nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C1-95B-A7B es una requantizacion GGUF no oficial en precision mixta del modelo Mistral `NemoChonk-Nano-95B-A7B-Preview` (revision `9cd610c3`), desarrollada por Nived Rajendran (@nivhypyr) como research preview v0.1. El modelo base fue publicado por Mistral AI y preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. Contour aplica una cuantizacion guiada por sensibilidad: comprime agresivamente los pesos de los expertos enrutados (routed experts) a unos 2,7 bits por peso, mientras mantiene en Q8_0/F32 todo lo demas (atencion, atencion lineal, expertos compartidos, routers, embeddings y cabeza de salida).

El resultado ocupa 37,5 GB en disco con 98,49B parametros almacenados y 6,76B parametros activos (arquitectura MoE), lo que permite ejecutarlo completamente residente en un Mac Apple Silicon de 64 GB sin streaming desde SSD ni crecimiento de swap. Incluye la capa de multi-token prediction (MTP) dentro del mismo archivo GGUF. Se distribuyen dos variantes con los mismos pesos cuantizados: una para llama.cpp (recomendada) y otra para el motor ds4 (DwarfStar).

Es relevante porque demuestra que un MoE de ~95B puede comprimirse a 3,05 bits/peso efectivos manteniendo el comportamiento del modelo (divergencia KL de 0,0075 en wiki y 0,0026 en codigo entre las dos variantes) y alcanzando 66,3 tokens/s de generacion en un Apple M5 Max, con soporte de decodificacion especulativa via MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Mistral NemoChonk-Nano-95B-A7B-Preview), con atencion lineal, expertos compartidos y capa MTP |
| Parametros totales | 98.492.739.295 (98,49B almacenados) |
| Parametros activos | 6,76B |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en los comandos de lanzamiento; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | Q2_K (expertos enrutados up/down, 28 capas MoE y capa MTP), MXFP4 (down-projections de expertos en capas 10, 12, 13, 14 en numeracion llama.cpp), Q8_0/F32 (resto). Media: 3,05 bits/peso (expertos enrutados: 2,74 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | GGUF (dos variantes: llama.cpp y ds4) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de Mistral con 98,49B parametros almacenados y 6,76B activos por token, que incorpora atencion lineal y expertos compartidos junto a los expertos enrutados. Contour no reentrena el modelo: es una requantizacion posterior (post-training) que usa informacion de activaciones del propio modelo para decidir cuanta precision asignar a cada componente. Los expertos enrutados se comprimen a Q2_K, salvo cuatro capas concretas de down-projection que conservan su formato nativo MXFP4 sin cambios respecto al origen. Todo lo que queda fuera de los expertos enrutados mantiene la precision de la cuantizacion fuente (Q8_0/F32).

La capa MTP (multi-token prediction) esta incluida en el mismo archivo GGUF, lo que habilita decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp`. El proceso de construccion y el texto de calibracion exacto no se han publicado, por lo que los archivos no son reproducibles bit a bit; si se documenta el layout de tensores en el paper tecnico asociado. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni metodos de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto con modo razonamiento: es un modelo de razonamiento que piensa antes de responder; el esfuerzo se controla con `reasoning_effort` de la plantilla (`"high"` por defecto). Usa etiquetas think internamente.
- Razonamiento multi-paso para problemas complejos, con respuestas tipicas de 0,8k a 3,5k tokens y recomendacion de reservar 8k o mas tokens nuevos en problemas dificiles.
- Generacion de codigo (se evalua con conjuntos de codigo y divergencia KL en codigo).
- Capacidades multilingues: no disponible (el campo de idiomas no esta publicado).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible de forma explicita, aunque el modo razonamiento y MTP facilitan flujos multi-paso.
- Decodificacion especulativa via capa MTP integrada.
- Plantilla de chat oficial embebida en el GGUF (llama-server la aplica por defecto).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia local en Mac Apple Silicon: con 37,5 GB cabe residente en un Mac de 64 GB y alcanza 66,3 tokens/s en un M5 Max, ideal para desarrolladores que quieren un MoE de ~95B sin GPU dedicada ni streaming desde SSD.
- Asistente de razonamiento en estacion de trabajo: el modo razonamiento con `reasoning_effort` configurable permite resolver problemas matematicos o de logica complejos con presupuestos de tokens de 8k o mas, ajustando el esfuerzo segun la dificultad.
- Generacion de codigo en local: el modelo mantiene buena fidelidad en codigo (divergencia KL de 0,0026 entre variantes) y puede usarse con llama-server como backend compatible con endpoints OpenAI para autocompletado y refactorizacion.
- Servidor de inferencia self-hosted: `llama-server -c 32768 -ngl 999` expone una API HTTP local; util para equipos que necesitan un endpoint de generacion sin depender de la nube.
- Evaluacion e investigacion en compresion de modelos: el paper y el layout de tensores abiertos permiten estudiar cuantizacion guiada por sensibilidad en MoE y comparar variantes llama.cpp frente a ds4.
- Prototipado con decodificacion especulativa: la capa MTP integrada permite medir ganancias de latencia con `--spec-type draft-mtp` sin descargar archivos adicionales.
- Despliegue en entornos con memoria limitada: al comprimir los expertos a ~2,7 bits/peso, se reduce el requisito de memoria frente al modelo base sin cambiar el resto de componentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son:

| Metrica | Valor |
|---|---|
| Velocidad de generacion (Apple M5 Max) | 66,3 tokens/s |
| Divergencia KL next-token llama.cpp vs ds4 (wiki) | 0,0075 |
| Divergencia KL next-token llama.cpp vs ds4 (codigo) | 0,0026 |
| Coincidencia top-1 llama.cpp vs ds4 (wiki) | 98,7% |
| Coincidencia top-1 llama.cpp vs ds4 (codigo) | 99,7% |
| Tamano en disco | 37,5 GB (37.516.114.496 bytes llama.cpp; 37.502.508.224 bytes ds4) |
| Bits por peso | 3,05 (expertos enrutados: 2,74) |

El autor advierte que los resultados son preliminares: provienen de una sola maquina y de conjuntos de evaluacion pequenos o ejecuciones unicas de benchmarks completos.

## Requisitos de hardware

- VRAM/RAM estimada: 37,5 GB de pesos; con contexto de 32k se recomienda al menos 64 GB de memoria unificada en Apple Silicon para ejecucion completamente residente sin swap.
- GPU recomendadas: Apple M5 Max (medido a 66,3 tokens/s); en GPU dedicadas se necesitarian al menos 48 GB de VRAM para cargar los pesos completos, aunque no hay datos publicados de rendimiento en A100, H100 o RTX 4090.
- Cabe en GPU consumer: no en tarjetas de 24 GB (RTX 4090) sin offload parcial; si cabe en Mac de 64 GB.
- Opciones de despliegue: llama.cpp (build con soporte NemoChonk, PR #35028 o posterior; probado en commit `3ea58b1`) y ds4/DwarfStar (probado en commit `0454c45`). No se menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: 66,3 tokens/s de generacion en Apple M5 Max; no hay datos de latencia de primera token ni de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Contour C1-95B-A7B (esta ficha) | 98,49B totales / 6,76B activos | 32.768 (ejemplo de lanzamiento) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face (llama.cpp y ds4) |
| Mistral NemoChonk-Nano-95B-A7B-Preview | 98,49B totales / 6,76B activos | no disponible | licencia del modelo base | modelo base en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Research preview v0.1: resultados preliminares de una sola maquina y evaluaciones pequenas; no apto para decisiones de produccion sin validacion propia.
- Requantizacion no oficial: no esta afiliada ni respaldada por Mistral AI ni NVIDIA; el comportamiento puede diferir del modelo base.
- Proceso de construccion no reproducible: el codigo de build y el texto de calibracion no se han publicado, por lo que los archivos no se pueden reconstruir bit a bit.
- Riesgo de alucinacion: inherente a modelos de razonamiento generativos; no hay evaluaciones de fidelidad publicadas.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` puede imponer condiciones al uso comercial; revisar `LICENSE.md` antes de desplegar.
- Compresion agresiva de expertos (2,7 bits/peso): puede degradar tareas sensibles a precision en los expertos enrutados; el autor no publica comparativa frente al modelo base.
- Contexto: los comandos de ejemplo usan 32.768 tokens, pero no se confirma el contexto nativo maximo del modelo base.
- Requiere versiones concretas de motor: llama.cpp con PR #35028 o posterior y ds4 en commit `0454c45` o posterior; versiones antiguas no cargaran el modelo.
- Presupuesto de tokens: el modo razonamiento consume entre 0,8k y 3,5k tokens por respuesta en pruebas del autor, lo que incrementa coste y latencia.

## Enlaces

- Hugging Face: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paper tecnico: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.pdf
- Fuente LaTeX del paper: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.tex
- Repositorio ds4 (DwarfStar): https://github.com/devteapot/ds4
- Perfil del autor: https://huggingface.co/nivhypyr

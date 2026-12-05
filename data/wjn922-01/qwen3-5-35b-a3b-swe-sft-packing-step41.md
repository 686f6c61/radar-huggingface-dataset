# wjn922-01/Qwen3.5-35B-A3B-SWE-SFT-Packing-step41

## Resumen

Qwen3.5-35B-A3B-SWE-SFT-Packing-step41 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-35B-A3B-Base, desarrollado por el usuario wjn922-01. Se trata de un checkpoint de produccion obtenido tras entrenar durante 3 epocas (41 pasos de optimizador) sobre un conjunto de 1.000 conversaciones orientadas a ingenieria de software (SWE), con empaquetado de muestras en linea (online sample packing) y una longitud maxima de secuencia de 128K tokens. El resultado es un modelo especializado en tareas de codigo y resolucion de problemas de software.

El modelo conserva la arquitectura MoE (Mixture of Experts) del Qwen3.5 base, con 34.660.610.688 parametros totales y la designacion A3B, que indica aproximadamente 3.000 millones de parametros activos por token. Esta exportacion es exclusivamente de lenguaje: no incluye los pesos de la torre de vision, por lo que requiere un cargador que soporte inferencia solo-texto de Qwen3.5 MoE, como el modo language-only de vLLM.

Su relevancia radica en que ofrece un checkpoint abierto (licencia Apache 2.0) afinado especificamente para trayectorias de ingenieria de software, con contexto muy largo (128K) y pesos en FP32, lo que facilita su uso en pipelines de generacion de codigo y agentes autonomos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), solo lenguaje |
| Parametros totales | 34.660.610.688 |
| Parametros activos | ~3B (designacion A3B) |
| Longitud de contexto | 128K tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-35B-A3B-Base, un transformer con mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 34.660 millones. La exportacion mantiene la configuracion de generacion condicional MoE de Qwen3.5, pero elimina la torre de vision, quedando como modelo solo-texto. Los pesos se conservan en FP32 y el estado del optimizador se excluye del repositorio.

El ajuste fino se realizo sobre el dataset wjn922-01/swe-sft-trajectories-1000, compuesto por 1.000 conversaciones de ingenieria de software, durante 3 epocas y 41 pasos de optimizador. Se empleo empaquetado de muestras en linea con una longitud maxima de secuencia de 128K tokens, tecnica que agrupa multiples ejemplos en una sola secuencia para mejorar la eficiencia del entrenamiento en contextos largos. El proceso de exportacion valido el marcador de finalizacion del checkpoint, las claves y formas de los tensores, la ausencia de valores no finitos, los buffers de observacion del router a cero y las cabeceras de los shards safetensors; la procedencia del export se documenta en export_manifest.json. No se especifica en la informacion disponible si hubo RLHF o DPO adicional.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Generacion y comprension de codigo, con enfasis en tareas de ingenieria de software (SWE).
- Razonamiento orientado a la resolucion de problemas de desarrollo y trayectorias de agente.
- Procesamiento de contextos largos de hasta 128K tokens, adecuado para repositorios y conversaciones extensas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible; esta exportacion es solo lenguaje y no incluye vision.

## Casos de uso

- Resolucion de issues de software: el modelo puede recibir el contexto de un repositorio y una descripcion de bug para proponer parches, aprovechando su ventana de 128K tokens para incluir multiples ficheros relevantes.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD para sugerir cambios o correcciones sobre diffs, dado su ajuste sobre trayectorias SWE reales.
- Asistente de desarrollo en IDE: conversaciones multi-turno con contexto largo para explicar codigo, refactorizar o depurar funciones.
- Agentes autonomos de ingenieria: seguimiento de trayectorias multi-paso de edicion y verificacion, gracias al entrenamiento sobre conversaciones SWE empaquetadas.
- Revision de codigo automatizada: analisis de pull requests completos dentro de la ventana de contexto para detectar problemas y proponer mejoras.
- Documentacion tecnica: generacion de explicaciones y documentacion a partir de codigo fuente extenso.
- Soporte tecnico especializado: atencion a desarrolladores con preguntas sobre APIs y errores, manteniendo contexto de conversaciones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP32 ocupan aproximadamente 138,7 GB, por lo que la inferencia sin cuantizar requiere del orden de 140 GB o mas de memoria, dependiendo del runtime y del overhead.
- GPU recomendadas: para FP32 se necesitan multiples GPU de datacenter (por ejemplo, varias A100 de 80 GB o H100 de 80 GB). Con cuantizacion (no documentada) podria reducirse el requisito.
- GPU de consumo: no cabe en una unica GPU consumer en FP32; se requeriria cuantizacion no publicada para intentarlo en RTX 4090 (24 GB) u otras.
- Opciones de despliegue: vLLM en modo language-only (recomendado por el autor), transformers con soporte de qwen3_5_moe; llama.cpp u Ollama no estan documentados para esta exportacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-35B-A3B-SWE-SFT-Packing-step41 | 34,66B (MoE, ~3B activos) | 128K | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-35B-A3B-Base | 34,66B (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es una exportacion solo de lenguaje: no incluye la torre de vision, por lo que no puede procesar imagenes pese a que el modelo base sea image-text-to-text.
- Requiere un cargador compatible con inferencia solo-texto de Qwen3.5 MoE; cargadores genericos pueden fallar.
- Los pesos estan en FP32, lo que eleva considerablemente los requisitos de memoria (repo de 138,7 GB).
- El ajuste fino se realizo sobre solo 1.000 conversaciones y 41 pasos de optimizador, lo que puede limitar la generalizacion y aumentar el riesgo de sobreajuste al dominio SWE.
- Riesgo de alucinacion en generacion de codigo y explicaciones tecnicas; requiere verificacion en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el comportamiento multilingue no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5.
- No se documentan datos de benchmarks ni evaluaciones de calidad, por lo que su rendimiento real en produccion no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wjn922-01/Qwen3.5-35B-A3B-SWE-SFT-Packing-step41
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/wjn922-01/swe-sft-trajectories-1000

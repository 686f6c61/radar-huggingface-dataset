# Xylolabs/Qwen2.5-14B-MLX-8bit

## Resumen

Qwen2.5-14B-MLX-8bit es una cuantizacion de 8 bits del modelo Qwen2.5-14B de Alibaba Qwen, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. La desarrolla Xylolabs, un laboratorio centrado en tecnicas de cuantizacion post-entrenamiento, y se publica bajo licencia Apache 2.0. El modelo base Qwen2.5-14B es un transformer decoder-only denso de 14.770 millones de parametros, orientado a generacion de texto, conversacion, codigo y razonamiento.

El problema que resuelve esta version es el despliegue eficiente del modelo completo en hardware de consumo de Apple: pasa de un peso BF16 de aproximadamente 29,5 GB a 15,69 GB, lo que permite ejecutarlo en equipos con 24 GB de memoria unificada (con contexto reducido a 8K) y con 32K de contexto a partir de 36 GB. La cuantizacion es de tipo afino de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16, y se evalua frente a la referencia BF16 mediante divergencia KL y acuerdo top-1.

La relevancia actual es doble: por un lado, ofrece una ruta de inferencia local en Mac sin GPU dedicada; por otro, la model card publica metricas de fidelidad frente al modelo original, algo poco habitual en cuantizaciones comunitarias. Xylolabs publica en paralelo una variante de 4 bits calibrada con OBS (Optimal Brain Surgeon) que sirve de comparacion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (8K en configuraciones de 24 GB de memoria unificada) |
| Tipos de cuantizacion | 8 bits afin, grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B: un transformer decoder-only denso con atencion por grupos de consultas (GQA), activaciones SwiGLU y normalizacion RMSNorm, entrenado por Alibaba Qwen. Esta publicacion no reentrena el modelo; aplica cuantizacion post-entrenamiento sobre los pesos BF16 del checkpoint base (revision `97e1e763`). El esquema es cuantizacion afin de 8 bits con tamano de grupo 64, dejando en BF16 las normas, las escalas y los sesgos para preservar estabilidad numerica.

El detalle tecnico diferencial esta en la evaluacion: la model card reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y sobre prosa reservada (held-out). La variante de 4 bits publicada en paralelo emplea calibracion Hessiana OBS, mientras que la de 8 bits se presenta como cuantizacion afin directa. No se documentan en la informacion disponible los detalles del dataset de entrenamiento original de Qwen2.5-14B (numero de tokens, composicion, fases de RLHF/DPO), por lo que deben consultarse en la model card del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5-14B.
- Razonamiento, matematicas y generacion de codigo (capacidades del base; no se aportan evaluaciones propias en esta publicacion).
- Soporte de tool calling y function calling segun las capacidades del modelo base Qwen2.5.
- Generacion condicionada por instrucciones y plantillas de chat de Qwen2.5 (no se documenta el chat template en esta model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada para esta cuantizacion.
- No se declaran capacidades de vision, audio ni modo thinking en esta publicacion.

## Casos de uso

- Inferencia local en MacBook Pro o Mac mini con 24 GB de memoria unificada: el modelo cabe con contexto de 8K, lo que permite asistentes de codigo y chat sin conexion a servicios en la nube.
- Prototipado de agentes en Apple Silicon: con 36 GB o mas se dispone de 32K de contexto, suficiente para mantener historiales largos de herramientas y resultados intermedios en bucles multi-paso.
- Generacion de codigo en estaciones de trabajo Mac: el modelo base rinde en tareas de programacion y esta cuantizacion preserva un 97,65% de acuerdo top-1 en WikiText-2, lo que reduce el riesgo de degradacion en tareas sensibles a tokens exactos.
- Analisis de documentos largos en local: con 32K de contexto se pueden procesar informes, contratos o transcripciones sin salir del equipo, util en entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de 8 bits frente a la variante de 4 bits de Xylolabs para medir el impacto de la compresion en tareas concretas antes de decidir el despliegue.
- Educacion e investigacion: permite reproducir experimentos con un modelo de 14B en hardware de consumo Apple, sin depender de clusters GPU.
- Chatbot de soporte interno en pequenas organizaciones: al ejecutarse en un solo equipo Mac Studio, simplifica el despliegue y el control de datos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin g=64, BF16 normas/escalas/sesgos) | 15,69 GB | 0,001686 | 97,65% | 0,000745 | 98,23% |
| Xylolabs MLX 4-bit (OBS) | 8,54 GB | 0,068835 | 90,77% | 0,015175 | 94,10% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada necesaria (segun la model card): 24 GB para contexto de 8K; 36 GB, 48 GB, 64 GB, 128 GB o 256 GB para contexto de 32K.
- Equipos validados por el autor: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta pensado para Apple Silicon; para CUDA habria que recurrir a otras cuantizaciones del modelo base (GGUF, AWQ, GPTQ).
- Cabe en GPU de consumo Apple con 24 GB de memoria unificada en configuracion de 8K de contexto; no se documenta soporte para GPUs de consumo NVIDIA en esta publicacion.
- Despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Qwen2.5-14B-MLX-8bit`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / runtime |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen2.5-14B-MLX-8bit | 14,77B | 32K (8K con 24 GB) | 8 bits afin g=64 | Apache 2.0 | MLX / mlx_lm |
| Xylolabs/Qwen2.5-14B-MLX-4bit | 14,77B | no disponible | 4 bits OBS | Apache 2.0 | MLX / mlx_lm |
| Qwen/Qwen2.5-14B (base BF16) | 14,77B | 32K | BF16 | Apache 2.0 | safetensors / transformers |

La comparacion de fidelidad entre la variante de 8 bits y la de 4 bits de Xylolabs se detalla en la tabla de benchmarks. No se dispone de comparaciones con otras cuantizaciones de terceros (GGUF Q8_0, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a BF16: aunque el acuerdo top-1 es alto (97,65% en WikiText-2), no es identico al modelo original y puede afectar tareas sensibles a tokens exactos.
- El contexto queda limitado a 8K en equipos con 24 GB de memoria unificada, por debajo de los 32K del modelo base.
- Solo funciona en Apple Silicon mediante MLX; no es portable a CUDA ni a CPU generica sin conversion.
- No se documentan en esta publicacion los sesgos del modelo base ni las limitaciones idiomaticas; deben consultarse en la model card de Qwen2.5-14B.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion no lo corrige y puede agravarlo marginalmente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-14B y las dependencias de `mlx_lm`.
- No se aportan evaluaciones de seguridad, alineacion ni robustez especificas de esta cuantizacion.
- El numero de descargas (59) y la ausencia de likes indican una adopcion muy temprana; la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio del modelo: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit/blob/main/BENCHMARKS.md

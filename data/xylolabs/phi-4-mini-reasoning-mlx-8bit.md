# Xylolabs/Phi-4-mini-reasoning-MLX-8bit

## Resumen

Phi-4-mini-reasoning-MLX-8bit es una cuantizacion en 8 bits para Apple MLX del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs. El modelo base es un modelo de razonamiento de la familia Phi-4 de Microsoft, disenado para tareas de razonamiento paso a paso, matematicas y codigo, con una ventana de contexto de 32K tokens segun la documentacion de hardware del propio repositorio. Esta version convierte los pesos a un formato MLX de 8 bits con cuantizacion afin (grupo de 64) y normas, escalas y sesgos en BF16, lo que permite ejecutar el modelo en Apple Silicon con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que ofrece una alternativa lista para usar en Macs (MacBook Air, Mac mini, MacBook Pro, Mac Studio) sin necesidad de GPU dedicada, manteniendo una fidelidad alta respecto al modelo BF16 de referencia: la model card reporta una divergencia KL media de 0,0519 y un 90,54 % de acuerdo top-1 en WikiText-2. El repositorio ocupa 4,1 GB y se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integracion en aplicaciones locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-4-mini-reasoning; tag `phi3` en Hugging Face) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo g=64, normas/escalas/sesgos en BF16; existe variante 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-mini-reasoning, pertenece a la familia Phi-4 de Microsoft y esta orientado a razonamiento. La model card de esta cuantizacion no detalla la arquitectura interna ni los datos de entrenamiento del modelo base; unicamente indica que se trata de una cuantizacion del checkpoint `0e3b1e2d` de microsoft/Phi-4-mini-reasoning. El tag `phi3` en Hugging Face sugiere que la implementacion MLX reutiliza la arquitectura Phi-3 compatible con mlx-lm.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: cuantizacion afin de 8 bits con tamano de grupo 64 y parametros de normalizacion, escalas y sesgos mantenidos en BF16. El autor reporta metricas de fidelidad frente a la referencia BF16 (divergencia KL media y acuerdo top-1) en WikiText-2 y en prosa reservada, lo que permite evaluar la perdida de calidad introducida por la cuantizacion. No se dispone de informacion sobre RLHF, DPO ni composicion del dataset de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento paso a paso (el modelo base es de tipo reasoning).
- Resolucion de problemas matematicos y tareas de codigo, segun la orientacion del modelo base Phi-4-mini-reasoning.
- Ejecucion local en Apple Silicon mediante la libreria MLX y mlx-lm.
- Compatibilidad con el pipeline `text-generation` de Hugging Face.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el modelo base esta orientado a razonamiento, pero la model card no detalla capacidades de agente).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la model card no menciona etiquetas think ni modalidades adicionales.

## Casos de uso

- Asistente de razonamiento local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air de 16 GB para resolver problemas matematicos o explicaciones paso a paso sin conexion a la nube, aprovechando que la cuantizacion de 8 bits ocupa 4,08 GB y deja margen para el contexto de 32K.
- Prototipado de aplicaciones de IA en Apple Silicon: integrar el modelo en scripts Python con mlx-lm para validar prompts de razonamiento antes de desplegar en produccion, con una fidelidad del 90,54 % top-1 respecto al BF16.
- Educacion y tutoria automatizada: generar explicaciones detalladas de problemas de matematicas o logica en entornos sin GPU dedicada, usando la ventana de 32K para incluir enunciados largos y contexto de conversacion.
- Evaluacion comparativa de cuantizaciones: utilizar las metricas KL y top-1 publicadas para decidir entre la variante 8-bit (4,08 GB) y la 4-bit del mismo autor en funcion de la memoria disponible y la calidad requerida.
- Generacion de codigo asistida en local: emplear el modelo en editores o terminales de macOS para completar fragmentos y explicar codigo, con la ventaja de la licencia MIT para uso comercial.
- Analisis de documentos extensos: aprovechar el contexto de 32K tokens para resumir o razonar sobre informes y articulos largos en un Mac Studio o MacBook Pro con 24 GB o mas de memoria unificada.
- Despliegue en flujos de CI/CD para macOS: ejecutar pruebas de generacion de texto en runners de Apple Silicon usando mlx-lm, sin depender de servicios externos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Metrica | Valor |
|---|---|
| Tamano del modelo | 4,08 GB |
| WikiText-2 KL media | 0,051924 |
| WikiText-2 top-1 | 90,54 % |
| Held-out KL media | 0,052383 |
| Held-out top-1 | 89,23 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,08 GB de pesos en 8 bits; la model card indica que cabe desde 16 GB de memoria unificada con contexto de 32K.
- GPU recomendadas: Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio, Mac Studio Ultra) con memoria unificada de 16 GB, 24 GB, 36 GB, 48 GB, 64 GB, 128 GB o 256 GB, segun la tabla del autor.
- Cabe en GPU consumer: si, en equipos Apple Silicon; no se indica soporte para GPU NVIDIA en esta publicacion (formato MLX).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Phi-4-mini-reasoning-MLX-8bit --prompt "Hello"`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-MLX-8bit | no disponible | 32K | 8-bit affine g=64 | MIT | Hugging Face (207 descargas) |
| Xylolabs/Phi-4-mini-reasoning-MLX-4bit | no disponible | no disponible | 4-bit | MIT (segun el autor) | Hugging Face |
| microsoft/Phi-4-mini-reasoning | no disponible | no disponible | BF16 | MIT (modelo base) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, salvo la referencia BF16 usada para calcular la fidelidad de la cuantizacion.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base es de razonamiento y puede generar cadenas de razonamiento erroneas.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/Phi-4-mini-reasoning.
- La cuantizacion introduce una perdida de calidad medible: 90,54 % de acuerdo top-1 en WikiText-2 y 89,23 % en prosa reservada, con KL media en torno a 0,052.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es directamente compatible con ecosistemas CUDA como vLLM o TGI.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.
- La model card no detalla soporte de tool calling, agentes ni capacidades multilingues, por lo que no deben asumirse en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante 4-bit: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-mlx-8bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (en el repositorio de Hugging Face)

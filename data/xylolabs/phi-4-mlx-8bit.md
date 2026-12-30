# Xylolabs/phi-4-MLX-8bit

## Resumen

`Xylolabs/phi-4-MLX-8bit` es una cuantizacion en 8 bits realizada por Xylolabs del modelo `microsoft/phi-4`, empaquetada en el formato MLX para su ejecucion en hardware Apple Silicon. El modelo original es un transformer denso de la familia Phi-3/Phi-4 de Microsoft orientado a generacion de texto, conversacion y razonamiento, publicado bajo licencia MIT. Esta version mantiene la arquitectura y la ventana de contexto del modelo base y anade pesos cuantizados con cuantizacion afin de 8 bits y grupos de 64, con normas, escalas y sesgos en BF16.

La relevancia de esta ficha es practica: permite ejecutar un modelo de la familia Phi-4 en Macs con memoria unificada de 24 GB o superior mediante `mlx-lm`, con una perdida de fidelidad medida muy baja respecto a la referencia BF16 (KL media de 0,00068 en WikiText-2 y 97,91 % de acuerdo top-1). El repositorio ocupa 15,6 GB en disco y esta pensado para flujos de inferencia local en Apple Silicon, no para despliegues en GPU CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens segun la guia de hardware para equipos con 36 GB o mas; 8K en equipos de 24 GB |
| Tipos de cuantizacion | 8 bits con cuantizacion afin, grupos de 64 (`8-bit affine g=64`), normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento

Esta publicacion no es un modelo entrenado desde cero, sino una cuantizacion del checkpoint `microsoft/phi-4` (revision `2db69c1c`). La arquitectura corresponde a la familia Phi-4, un transformer denso de tipo decoder-only orientado a generacion de texto y conversacion, con la etiqueta `phi3` en el repositorio. Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo 64 y mantiene en BF16 las capas de normalizacion, los factores de escala y los sesgos, lo que reduce la degradacion numerica frente a cuantizaciones mas agresivas.

No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens, la mezcla del dataset ni si el modelo base empleo RLHF o DPO. La unica informacion cuantitativa de fidelidad disponible es la comparacion frente a la referencia BF16: en WikiText-2, KL media de 0,00068 y acuerdo top-1 del 97,91 %; en prosa reservada (held-out), KL media de 0,00049 y acuerdo top-1 del 98,37 %. El autor publica ademas la variante de 4 bits con OBS (`Xylolabs/phi-4-MLX-4bit`) como pareja comparativa, con KL de 0,02209 y acuerdo top-1 del 92,37 % en WikiText-2.

## Capacidades

- Generacion de texto y conversacion multiturno, con pipeline de `text-generation`.
- Razonamiento y resolucion de tareas de lenguaje (comportamiento heredado del modelo base Phi-4).
- Ejecucion local en Apple Silicon mediante la libreria MLX y el paquete `mlx-lm`.
- Uso compatible con flujos de agentes de programacion, segun el propio README, que propone un prompt de arranque rapido para integrar el modelo en `mlx-lm`.
- Soporte de ventana de contexto extendida: hasta 32K tokens en equipos con 36 GB o mas de memoria unificada; 8K en equipos de 24 GB.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local privada en macOS: ejecutar el modelo con `mlx_lm.generate` o dentro de una aplicacion que use `mlx-lm`, sin enviar datos a la nube, aprovechando que los pesos caben en un MacBook Pro o Mac mini de 24 GB con contexto de 8K.
- Prototipado de asistentes conversacionales en Apple Silicon: el modelo permite iterar sobre prompts y flujos conversacionales en local con una fidelidad numerica alta frente a BF16 (97,91 % de acuerdo top-1 en WikiText-2), lo que facilita validar comportamiento antes de pasar a produccion.
- Evaluacion de calidad de cuantizacion: util para investigadores que comparan el impacto de 8 bits frente a la variante de 4 bits con OBS publicada por el mismo autor, usando las metricas KL y acuerdo top-1 que acompanan al repositorio.
- Generacion de texto en lotes sobre corpus locales con `mlx-lm`: el formato MLX esta optimizado para el framework de Apple y permite procesar documentos en equipos con 48 GB o mas de memoria unificada y contexto de 32K.
- Asistente de programacion integrado en flujos de agentes: el README documenta un prompt para que un agente de programacion arranque el modelo en `mlx-lm`, lo que encaja en tareas de asistencia de codigo en una estacion de trabajo Mac.
- Despliegue de referencia en investigacion comparativa: al ser una cuantizacion trazable de un modelo MIT con metricas de fidelidad publicadas, sirve como linea base reproducible en estudios sobre cuantizacion de transformers en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64, BF16 norms/scales/biases) | 15,58 GB | 0,00068 | 97,91 % | 0,00049 | 98,37 % |
| Xylolabs MLX 4-bit (OBS) | 8,57 GB | 0,02209 | 92,37 % | 0,01109 | 95,12 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 15,6 GB en disco y el checkpoint cuantizado se reporta con 15,58 GB, por lo que se necesita al menos ese espacio efectivo en memoria unificada, con margen para el contexto y el runtime.
- Hardware Apple Silicon soportado segun el README: MacBook Pro o Mac mini con 24 GB (contexto 8K); MacBook Pro con 36 GB (32K); MacBook Pro o Mac mini con 48 GB (32K); MacBook Pro o Mac Studio con 64 GB (32K); Mac Studio con 128 GB (32K); Mac Studio Ultra con 256 GB (32K).
- GPU NVIDIA o AMD: no soportadas por este formato; el repositorio esta etiquetado como `mlx`, orientado specifiamente a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (instalacion via `pip install -U mlx-lm` y ejecucion con `mlx_lm.generate --model Xylolabs/phi-4-MLX-8bit --prompt "Hello"`). vLLM, llama.cpp, Ollama y TGI no estan indicados para este formato en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento/Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-MLX-8bit | No disponible (base Phi-4) | 32K (8K con 24 GB) | KL 0,00068 y top-1 97,91 % (WikiText-2) frente a BF16 | MIT | Hugging Face, formato MLX |
| Xylolabs/phi-4-MLX-4bit (OBS) | No disponible (base Phi-4) | No disponible | KL 0,02209 y top-1 92,37 % (WikiText-2) | MIT | Hugging Face, formato MLX |
| microsoft/phi-4 (BF16) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Referencia BF16 de las metricas anteriores | MIT | Hugging Face |

## Limitaciones y advertencias

- Es una cuantizacion: introduce una desviacion numerica respecto a BF16 (KL media 0,00068 en WikiText-2), aceptable pero no nula, y puede acumular deriva en generaciones largas o tareas sensibles a la precision.
- El formato MLX restringe el despliegue a Apple Silicon y a la libreria `mlx-lm`; no es directamente utilizable en infraestructura CUDA ni con los motores de inferencia habituales de servidor.
- Con 24 GB de memoria unificada la ventana de contexto queda limitada a 8K tokens, frente a los 32K que se indican para equipos de 36 GB o mas.
- El repositorio tiene un alcance reducido en la comunidad (358 descargas y 0 likes en el momento de la consulta), por lo que hay poca validacion externa del comportamiento en produccion.
- El recuento de parametros no esta verificado en la informacion proporcionada y no debe inferirse de Xylolabs/phi-4-MLX-8bit el tamano del modelo base ni el consumo de VRAM mas alla de los datos de hardware del README.
- La lista de idiomas soportados no esta disponible; no se debe asumir cobertura multilingue mas alla de la del modelo base.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos para esta cuantizacion en la informacion disponible.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base `microsoft/phi-4` antes de distribuirlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/phi-4-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Variante de 4 bits: https://huggingface.co/Xylolabs/phi-4-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (recursos graficos): https://github.com/XylolabsInc/tensix-bfp-gptq

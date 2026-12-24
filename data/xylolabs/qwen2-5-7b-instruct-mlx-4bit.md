# Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit es una cuantizacion de 4 bits, en formato MLX y con metodos de cuantizacion mixtos, del modelo Qwen/Qwen2.5-7B-Instruct publicada por Xylolabs. Su proposito es ofrecer el modelo original de 7 mil millones de parametros en un formato optimizado para ejecutarse en Apple Silicon, reduciendo la huella de memoria a 4,39 GB para que quepa en equipos con 16 GB de memoria unificada.

Al estar basado en Qwen2.5-7B-Instruct, hereda sus capacidades de generacion de texto, razonamiento, codigo, matematicas y conversacion multilingue. Su relevancia actual estriba en que permite inferir un modelo de calidad media-alta localmente en portatiles Mac sin GPU dedicada, con una degradacion de calidad medida y documentada mediante divergencia KL y acuerdo top-1 frente a la referencia BF16.

La ficha se centra en los datos verificables aportados por el autor en la model card, ya que no se han publicado resultados de benchmarks clasicos tipo MMLU o HumanEval en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-7B-Instruct); cuantizacion mixta 4/6/8 bits con afinidad a grupos de 64, normas, escalas y sesgos en BF16 |
| Parametros totales | No disponible (alcance del recuento de parametros sin verificar; no se infiere a partir del tamano del repo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit OBS (4/6/8-bit mixtos, afinidad a grupos de 64); existe una variante 8-bit del mismo autor |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (repo de 4,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Transformer de Qwen2.5-7B-Instruct y aplica una cuantizacion post-entrenamiento optimizada con el metodo OBS (Optimal Brain Surgeon), con precision mixta de 4, 6 y 8 bits y granularidad de grupo de 64, manteniendo normas, escalas y sesgos en BF16. Segun la propia model card, el resultado son 4,39 GB de pesos. No se documentan datos nuevos de entrenamiento: es una conversion de un modelo ya entrenado, y no se especifican tokens de entrenamiento, composicion del dataset, ni si el modelo base uso RLHF o DPO.

La innovacion principal, segun el autor, es la preservacion de calidad a 4 bits medida contra la referencia BF16: divergencia KL media de 0,036836 y acuerdo top-1 del 91,01% en WikiText-2, y 0,023599 de KL con 92,93% top-1 en prosa reservada. Para comparar, la variante 8-bit del mismo autor reporta KL de 0,00139 y 97,76% top-1 en WikiText-2, y 0,00110 con 98,23% top-1 en prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno (modelo Instruct).
- Razonamiento y resolucion de problemas matematicos, heredados de Qwen2.5-7B-Instruct.
- Generacion y analisis de codigo (el modelo base Qwen2.5 esta disenado para tareas de programacion).
- Soporte multilingue segun el modelo base, aunque la model card no especifica la lista de idiomas.
- Capacidad de tool calling y function calling heredada del modelo base, no verificada en esta cuantizacion.
- Capacidad de agentes y razonamiento multi-paso propia de la familia Qwen2.5-Instruct (no garantizada tras la cuantizacion a 4 bits; el autor no aporta evaluaciones especificas).
- Ejecucion local en Apple Silicon via MLX (mlx-lm), pensada para despliegue en Mac.

## Casos de uso

- Chatbot local en un MacBook: aprovechando los 32K de contexto y su ajuste en 16 GB de memoria unificada, se puede ejecutar un asistente conversacional multi-turno sin cloud.
- Generacion de codigo en el portatil de desarrollo: el modelo base esta optimizado para programacion, por lo que puede autocompletar o explicar codigo en el dispositivo, integrable en editores via mlx-lm.
- Asistencia a investigacion y estudio: explicacion de conceptos, resumen de documentos hasta 32K de tokens y generacion de apuntes, todo offline.
- Prototipado rapido antes de decidir hardware: permite evaluar el comportamiento de Qwen2.5-7B-Instruct en local antes de invertir en una GPU NVIDIA o en una cuantizacion GGUF.
- Automatizacion de tareas sobre texto: extraccion estructurada, clasificacion de documentos y generacion de resumenes en pipelines locales en Mac.
- Despliegue en dispositivos Apple de sobremesa (Mac Studio/Mac mini) para servicios internos de empresa o equipos de investigacion que no quieren enviar datos a terceros.
- Herramientas de accesibilidad o privacidad: procesamiento de datos sensibles exclusivamente local, sin salida a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente a BF16:

| Metrica | Valor |
|---|---:|
| Tamano de pesos | 4,39 GB |
| WikiText-2 KL media | 0,036836 |
| WikiText-2 acuerdo top-1 | 91,01% |
| Held-out prose KL media | 0,023599 |
| Held-out prose acuerdo top-1 | 92,93% |

En la model card se incluye una comparacion con la variante 8-bit (8,09 GB, KL 0,00139, top-1 97,76% en WikiText-2) y un BENCHMARKS.md con rivales adicionales, cuyos valores no se detallan en la informacion proporcionada.

## Requisitos de hardware

- Almacenamiento: 4,4 GB de pesos (4,39 GB segun la model card).
- Mínimo recomendado segun el autor: 16 GB de memoria unificada (MacBook Air / Mac mini), con 32K de contexto.
- Compatibilidad declarada por el autor: MacBook Pro y Mac mini con 24, 36, 48 o 64 GB; Mac Studio con 128 GB; Mac Studio Ultra con 256 GB.
- No esta pensado para GPUs NVIDIA/CUDA: la cuantizacion es especifica de MLX y Apple Silicon.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), segun la model card; no se citan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles (no se aportan cifras).

## Comparativa con modelos similares

| Modelo | Tamano pesos | Contexto | Calidad vs BF16 | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs MLX 4-bit (este) | 4,39 GB | 32K | KL WikiText-2 0,0368; top-1 91,01% | Apache-2.0 | HF (275 descargas) |
| Xylolabs MLX 8-bit | 8,09 GB | 32K | KL WikiText-2 0,00139; top-1 97,76% | Apache-2.0 | HF |
| Qwen/Qwen2.5-7B-Instruct (BF16) | No disponible en la informacion | 32K (segun model card) | Referencia | Apache-2.0 | HF |
| Otros rivales en BENCHMARKS.md | No disponible | No disponible | No disponible | No disponible | Referenciados en la model card |

No se dispone en la informacion proporcionada de otras cuantizaciones comparables (por ejemplo, GGUF Q4) para contrastar con cifras.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion medible: el acuerdo top-1 cae al 91,01% en WikiText-2 y al 92,93% en prosa reservada, con un KL de 0,0368 en WikiText-2; para tareas sensibles a errores puede ser preferible la variante 8-bit.
- No hay evaluaciones reportadas de tool calling, agentes o tareas multilingues tras la cuantizacion; las capacidades heredadas pueden degradarse.
- Riesgo de alucinacion propio de un modelo de 7B, no cuantificado en esta ficha.
- La model card no enumera los idiomas soportados; no se puede garantizar el rendimiento en castellano sin evaluacion.
- Licencia Apache-2.0, permisiva para uso comercial, aunque el modelo base debe respetar sus propios terminos (no verificados aqui).
- Los avisos de que las cifras del recuento de parametros no estan verificadas implican que no se debe inferir el total de parametros ni la VRAM a partir del tamano del repo.
- Restriccion de plataforma: solo MLX/Apple Silicon; no es portable directamente a CUDA sin reconversion.
- Advertencia de la model card: el contenido citado se extrae como datos; no se da por verificado por el fabricante del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit/blob/main/BENCHMARKS.md

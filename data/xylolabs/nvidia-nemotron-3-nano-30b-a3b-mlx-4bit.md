# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer de tipo MoE (mixture of experts) con 30.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura "30B-A3B" del identificador; la arquitectura declarada en los tags es "nemotron_h".

La cuantizacion emplea calibracion Hessian OBS con precision mixta (4, 6 y 8 bits en grupos afines de tamano 64, con normas, escalas y sesgos en BF16), lo que reduce el peso a 18,87 GB frente a los 33,56 GB de la variante de 8 bits del mismo autor. Segun la model card, la fidelidad frente a la referencia BF16 alcanza una divergencia KL media de 0,029 y un acuerdo top-1 del 93,01 % en WikiText-2, y de 0,031 y 92,62 % respectivamente en prosa reservada.

Su relevancia practica es que permite ejecutar un modelo de 30.000 millones de parametros con ventana de 32.000 tokens en equipos Apple con 36 GB o mas de memoria unificada, algo imposible en BF16 en esa gama de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `nemotron_h`) |
| Parametros totales | 30B (segun identificador; recuento no verificado) |
| Parametros activos | 3B (segun identificador "A3B"; no verificado) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX con precision mixta 4/6/8 bits, grupos afines g=64, calibracion Hessian OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos, identificado en los tags como `nemotron_h`, con 30.000 millones de parametros totales y 3.000 millones activos por token. No se dispone de informacion sobre el numero de expertos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni sobre el uso de RLHF o DPO, ya que la model card de esta cuantizacion no incluye esos detalles.

La innovacion tecnica destacable de esta publicacion concreta es el procedimiento de cuantizacion: calibracion Hessian OBS (Optimal Brain Surgeon) con asignacion de precision mixta (4, 6 y 8 bits) en grupos de 64 pesos, manteniendo normas, escalas y sesgos en BF16. El autor reporta evaluaciones de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y un conjunto de prosa reservada, lo que permite medir la perdida de fidelidad de la cuantizacion de forma cuantitativa.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, aunque no se detallan en la model card de la cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas aparece vacio.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante MLX (`mlx_lm`).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en un MacBook Pro de 36 GB de memoria unificada, sin depender de la nube.
- Prototipado de aplicaciones de IA en Apple Silicon: permite desarrollar y probar prompts, cadenas de razonamiento y flujos de generacion en local con `mlx_lm.generate`, reduciendo costes de API durante el desarrollo.
- Generacion de codigo en entornos de desarrollo para macOS: un modelo MoE de 3B activos ofrece una latencia por token contenida en hardware Apple, adecuada para autocompletado o generacion de fragmentos de codigo en editores locales.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos que quepan en ese contexto.
- Evaluacion de cuantizaciones y reproducibilidad: el autor publica KL y acuerdo top-1 frente a BF16, por lo que el modelo sirve como referencia para comparar tecnicas de cuantizacion en Apple Silicon.
- Despliegue offline en entornos con requisitos de privacidad: al ejecutarse completamente en local, es adecuado para datos sensibles que no pueden salir del dispositivo.
- Investigacion sobre modelos MoE de gran tamano en hardware de consumo: permite estudiar el comportamiento de un MoE de 30B con 3B activos en una unica maquina Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 18,87 GB | 0,029054 | 93,01 % | 0,030982 | 92,62 % |
| Xylolabs MLX 8-bit | 33,56 GB | 0,016924 | 95,45 % | 0,008020 | 96,11 % |

## Requisitos de hardware

- Memoria unificada estimada: 18,87 GB de pesos; la model card indica que cabe con contexto de 32K en equipos Apple de 36 GB o mas.
- Equipos recomendados segun la model card: MacBook Pro (36 GB, 48 GB, 64 GB), Mac mini (48 GB), Mac Studio (64 GB, 128 GB) y Mac Studio Ultra (256 GB).
- GPU NVIDIA: no aplica; el formato MLX esta pensado para Apple Silicon. No se proporcionan requisitos para CUDA.
- Cabe en GPU de consumo: no consta; el empaquetado es MLX y no se mencionan versiones GGUF ni CUDA.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit --prompt "Hello"`); vLLM, llama.cpp, Ollama o TGI no estan soportados por el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-30B-A3B MLX 4-bit | 30B totales / 3B activos | 32K | MLX safetensors | other | 18,87 GB |
| Xylolabs Nemotron-3-Nano-30B-A3B MLX 8-bit | 30B totales / 3B activos | 32K | MLX safetensors | other | 33,56 GB |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | safetensors BF16 | other | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida medible de fidelidad: acuerdo top-1 del 93,01 % en WikiText-2 frente al 95,45 % de la variante de 8 bits, y KL de 0,029 frente a 0,017.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion para esta cuantizacion.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Licencia "other": las condiciones exactas provienen del modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 y deben consultarse antes de cualquier uso comercial.
- El recuento de parametros (30B totales, 3B activos) procede del identificador y no ha sido verificado por el autor de la ficha.
- El formato MLX limita el despliegue a Apple Silicon; no hay versiones GGUF ni CUDA publicadas por este autor.
- El contexto maximo documentado en la model card es de 32K; no se confirma si el modelo base soporta ventanas mayores.
- La model card no detalla el dataset de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit/blob/main/BENCHMARKS.md

# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit

## Resumen

Dory 2.0 4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado por NVIDIA Labs, disenado como un modelo "looped" (con bucle recurrente). En lugar de apilar decenas de capas independientes, ejecuta un bloque compartido de 24 capas entre una y cuatro veces por token, permitiendo negociar precision frente a velocidad sin cargar un segundo modelo.

La version aqui reseñada es una cuantizacion para Apple Silicon publicada por NetProjects (Paris Michalas), distribuida en formato MLX y cuantizada a 3 bits mediante la tecnica LayerFit TCQ (trellis-coded quantization). El objetivo es reducir el checkpoint a 1,75 GB manteniendo la fidelidad respecto al modelo BF16 original, de modo que pueda ejecutarse en Macs con chip Apple Silicon a traves de mlx-lm u oMLX.

Es relevante ahora por su combinacion de dos elementos: la arquitectura recurrente con soporte de contextos validados de hasta 256K tokens reportados por NVIDIA, y la cuantizacion TCQ con precision mixta que logra un KL de 0,114 frente al BF16 frente al 0,334 de una cuantizacion plana de 3 bits del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bucle recurrente; mezcla de capas recurrentes Gated DeltaProduct y seis capas de atencion en un bloque compartido de 24 capas ejecutado de 1 a 4 veces por token |
| Parametros totales | Modelo base de 4B (etiqueta del modelo); el recuento exacto no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (validado por NVIDIA) |
| Tipos de cuantizacion | 3 bits (TCQ con precision mixta): matrices principales a 3 bits, dos proyecciones gate de cada capa recurrente a 8 bits, embeddings y capa de salida a 3 bits; maquinaria del bucle a 8 bits. Fichero disponible en variantes de 2, 2,5, 3, 4, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (https://openmdw.ai/license/1-1/) |
| Formato de pesos | Safetensors (repo de 1,7 GB) con codificador personalizado `dory2_tcq.py` desacoplado sobre GPU; libreria MLX |

## Arquitectura y entrenamiento

El modelo sigue un esquema de transformer hibrido con bucle recurrente: un bloque compartido de 24 capas se ejecuta de una a cuatro veces por token. Dentro del bloque, NVIDIA combina capas recurrentes Gated DeltaProduct con seis capas de atencion clasica. La decision de cuantas vueltas dar al bloque se hace en tiempo de inferencia (via `n_recurrent_loops`, `DORY2_LOOPS` o `model.set_loops`), sin cambiar los pesos.

Sobre la cuantizacion, en esta build concreta la matriz principal se codifica en una estructura de trellis a 3 bits por peso, ponderando cuanto importa cada entrada sobre texto de muestra. Las capas del bloque compartido se redondean teniendo en cuenta el uso que hacen en los bucles 2 y 4, de modo que el checkpoint queda optimizado para esas configuraciones. La maquinaria del bucle (condicionamiento, entrada y salida del bucle, actualizacion de estado y adaptadores por capa) permanece a 8 bits, y dos proyecciones gate pequenas de cada capa recurrente son tambien 8-bit porque su forma no encaja en el formato trellis. El repositorio incluye la receta de cuantizacion en `layerfit-recipe.json`. No se detalla composicion exacta del dataset de entrenamiento ni si hubo RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con "thinking mode" por defecto: el modelo piensa antes de responder.
- Razonamiento matematico intensivo: NVIDIA reporta 94,6 en AIME25 a cuatro bucles.
- Resolucion de tareas de software sobre repositorios: 65,5 en SWE-bench Verified a cuatro bucles.
- Tool calling / function calling: funciona en esta build (los autores confirman que responde y realiza tool calls correctas).
- Agentes multi-paso y cadenas de razonamiento con herramientas.
- Contextos largos validados hasta 256K tokens.
- Razonamiento ajustable en coste: mas bucles mejora precision y suele reducir tokens generados.
- Multilingue: no disponible informacion concreta.

## Casos de uso

- Asistente de programacion local en Mac: el modelo entra en un MacBook con Apple Silicon sin GPU dedicada y puede resolver tareas de SWE-bench con tool calls; su tamano y el modo "pensar antes de responder" encajan con un IDE o CLI personal.
- Atencion al cliente conversacional con contexto largo: 256K tokens permiten mantener historicos extensos de cliente y conversaciones multi-sesion en una sola ventana sin truncar.
- Agentes autonomos con bucle corto de decision: soporte de tool calling y multi-step reasoning; se puede elegir 1 bucle para baja latencia o 4 para mayor exactitud segun la fase del flujo.
- Razonamiento matematico interactivo offline: para investigacion o formacion, un 4B con AIME25 de 94,6 en 4 bucles es viable en portatil con chip M, sin depender de la nube.
- Demos y prototipos en prototipado local con MLX: ejecutar en portatil del desarrollador permite iterar rapido sobre prompts y bucles con coste cero de inferencia.
- Extraccion y estructuracion de documentos largos: generar json/XML a partir de textos tecnicos de hasta 256K con bucles reducidos si la latencia es critica.
- Evaluacion comparada de cuantizaciones: util para investigadores que quieran medir el impacto de TCQ frente a cuantizacion plana en un modelo looped con KL y coincidencia de siguiente token.

## Benchmarks y rendimiento

Metricas del autor de la cuantizacion, medidas en MacBook Pro M5 Max (128 GB) el 23 de diciembre de 2026 frente a la version BF16, sobre 8.192 posiciones de tokens en documentos y codigo no usados en la cuantizacion:

| Build | Tamano | Mismo siguiente token (2 loops) | Mismo siguiente token (4 loops) | KL (2 loops) | KL (4 loops) | Velocidad (2 loops) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3% | 98,1% | 0,002 | 0,001 | 77 tok/s | 5,1 GB |
| 6-bit (recomendado) | 3,41 GB | 96,3% | 96,2% | 0,006 | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1% | 90,5% | 0,051 | 0,050 | 116 tok/s | 3,1 GB |
| 4-bit plano (mismo tamano) | 2,42 GB | 86,9% | 87,3% | 0,081 | 0,079 | 115 tok/s | 3,1 GB |
| 3-bit LayerFit TCQ (esta build) | 1,75 GB | 85,2% | 84,9% | 0,114 | 0,112 | 103 tok/s | 2,4 GB |
| 3-bit LayerFit sin TCQ | 1,91 GB | 79,7% | 79,6% | 0,258 | 0,266 | 129 tok/s | 2,6 GB |
| 3-bit plano | 1,92 GB | 74,4% | 76,0% | 0,334 | 0,324 | no disponible | no disponible |
| 2,5-bit LayerFit TCQ | 1,55 GB | 80,7% | 81,2% | 0,192 | 0,189 | 103 tok/s | 2,2 GB |
| 2-bit LayerFit TCQ | 1,36 GB | 75,2% | 75,7% | 0,350 | 0,344 | 107 tok/s | 2,0 GB |
| 2-bit plano | 1,43 GB | 37,4% | 38,6% | 2,417 | 2,351 | no disponible | no disponible |

Datos del modelo base reportados por NVIDIA:

| Tarea | Resultado | Configuracion |
|---|---|---|
| AIME25 | 94,6 | 4 loops |
| SWE-bench Verified | 65,5 | 4 loops |

## Requisitos de hardware

- VRAM estimada: 2,4 GB de pico en el build de 3 bits TCQ (medido por el autor). El bf16 y el 8-bit requieren ascendentemente hasta 5,1 GB.
- Plataforma: solo Apple Silicon (Mac con M1 o superior). No funciona en GPUs NVIDIA ni AMD, ni en LM Studio, Ollama o llama.cpp para este repositorio MLX.
- Para llama.cpp se ofrece un paquete GGUF del mismo modelo en netprojects/Nemotron-Labs-Dory2.0-4B-GGUF.
- Despliegue: mlx-lm con `--trust-remote-code` y oMLX con la opcion "Trust Remote Code" activada. El decodificador `dory2_tcq.py` debe cargarse con el modelo.
- Cabe en cualquier Mac moderno con Memoria Unificada de 8 GB o superior; el pico es de 2,4 GB.
- Throughput medido: 103 tok/s a 2 loops (un request escribiendo 128 tokens en M5 Max).
- Latencia: no se publican cifras de latencia; el rendimiento es sensible al numero de bucles (a mas bucles, mas computo, aunque NVIDIA indica menos tokens generados en terminos generales).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Rendimiento reportado | Licencia | Notas |
|---|---|---|---|---|---|---|
| Nemotron-Labs Dory2.0 4B BF16 (base) | 4B | 256K | safetensors | AIME25 94,6 y SWE-bench Verified 65,5 a 4 loops | OpenMDW-1.1 | Referencia de maxima fidelidad; no cabe en Mac de gama baja |
| Esta build (3-bit LayerFit TCQ, MLX) | 4B (cuantizado) | 256K | MLX safetensors | KL 0,114 (2 loops) frente a BF16 | OpenMDW-1.1 | Solo Apple Silicon, requiere decoder personalizado |
| 4-bit LayerFit de NetProjects | 4B (cuantizado) | 256K | MLX safetensors | KL 0,051 y 90,1% mismo token | OpenMDW-1.1 | Mas calidad, +0,65 GB |
| 3-bit LayerFit sin TCQ | 4B (cuantizado) | 256K | MLX safetensors | KL 0,258 y 79,7% mismo token | OpenMDW-1.1 | Mas rapido (129 tok/s) y no requiere trellis decoder |
| Paquete GGUF de NetProjects | 4B (cuantizado) | 256K | GGUF | No disponible | OpenMDW-1.1 | Pensado para llama.cpp |

## Limitaciones y advertencias

- Solo funcional en Apple Silicon; no es utilizable en GPU NVIDIA/AMD para esta build MLX. Para entornos CUDA hay que ir al GGUF o al modelo BF16 original.
- Requiere ejecutar codigo personalizado (`dory2_tcq.py`), con la advertencia asociada a `--trust-remote-code`: supone confiar en codigo del autor del repositorio.
- La cuantizacion a 3 bits introduce deriva fisica: KL de 0,114 y 85,2% de coincidencia con el BF16. Aceptable para uso conversacional y experimentacion, pero no equivalente a precision completa.
- Ids de idiomas no documentados en la ficha: la cobertura multilingue real no puede evaluarse con la informacion disponible.
- El modelo tiene thinking mode activado por defecto: consumira tokens "de razonamiento" antes de responder, con mayor latencia.
- NetProjects no esta afiliada a NVIDIA; el soporte y las garantias recaen sobre el autor del repo.
- El recuento de parametros no esta verificado; el tamano exacto del modelo base podria diferir de los 4B indicados en la etiqueta.
- Licencia OpenMDW-1.1: conviene revisar sus condiciones concretas antes de uso comercial, aunque no es una licencia permisiva clasica tipo MIT o Apache.
- El numero de bucles afecta notablemente al rendimiento y al consumo: configurar 4 loops sin revisar latencia puede degradar experiencia en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Version GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Version 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Version 6-bit (recomendada): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Version 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Version 3-bit LayerFit sin TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Version 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Version 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Explicacion de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Web de NetProjects: https://netprojects.com

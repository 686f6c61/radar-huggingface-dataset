# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA Labs. El modelo original es un Mixture-of-Experts (MoE) de 30.000 millones de parametros totales con 3.000 millones activos por token, disenado especificamente para tareas de programacion agentica (agentic coding) y publicado bajo la licencia OpenMDW 1.1.

La relevancia de esta ficha concreta radica en que ofrece una version optimizada para Apple Silicon mediante la libreria MLX, con un peso de repositorio de 26,2 GB y una fidelidad reportada frente a la referencia BF16 en PyTorch de un 93,90 % de acuerdo top-1 y una divergencia KL media de 0,0196. Esto permite ejecutar un MoE de 30B en equipos con memoria unificada de gama alta (Mac Studio, MacBook Pro con 32-64 GB) sin depender de GPUs NVIDIA.

El modelo base se post-entrena a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y ha sido entrenado con Cascade RL y destilacion on-policy multidominio (MOPD), con casi un millon de entornos y tareas que cubren ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo `nemotron_h` |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien variantes de 3, 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (MLX), `group_size=64` |

Datos adicionales del repositorio: tamano del repo 26,2 GB, libreria `mlx`, pipeline `text-generation`, revision base `69f8b672dd15` de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`.

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 30B de parametros totales y 3B activos, identificado en los tags como `nemotron_h`. No se dispone de informacion detallada en la documentacion proporcionada sobre el numero de capas, dimensiones de atencion, mecanismo de enrutamiento ni innovaciones concretas de atencion (como atencion lineal o decodificacion especulativa).

El entrenamiento del modelo base parte de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y emplea dos tecnicas principales: Cascade RL y destilacion on-policy multidominio (MOPD). El entrenamiento se escalo con cerca de un millon de entornos y tareas en cinco dominios: ingenieria de software (SWE), uso de terminal, programacion front-end, ciberseguridad y creacion 3D. Esta version concreta es una cuantizacion post-entrenamiento en 6 bits realizada por Xylolabs con MLX, evaluada frente a la referencia BF16 en PyTorch sobre los splits Wiki, Chat y Held-out.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`).
- Programacion agentica: el modelo esta optimizado para tareas de ingenieria de software, uso de terminal y desarrollo front-end, segun los dominios de entrenamiento declarados.
- Razonamiento y resolucion de problemas: se reportan resultados en GPQA-Diamond en la comparativa oficial.
- Capacidades multilingues en programacion: se reporta un benchmark SWE Multilingual, lo que indica soporte para repositorios y contextos de codigo en varios idiomas.
- Ciberseguridad y creacion 3D como dominios especificos de entrenamiento.
- No se menciona soporte explicito de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de programacion local en Apple Silicon: con 26,2 GB de pesos en 6 bits, el modelo cabe en Mac con 32 GB o mas de memoria unificada y permite autocompletado, generacion de funciones y refactorizacion sin conexion a la nube.
- Agente de resolucion de incidencias en repositorios: los resultados en SWE Verified (75,7) y SWE Multilingual (73,1) lo hacen adecuado para pipelines que reciben un issue, localizan el fallo y proponen un parche.
- Automatizacion de tareas de terminal: el entrenamiento en uso de terminal permite integrarlo en flujos que ejecutan comandos, interpretan salida y corrigen errores de forma iterativa.
- Generacion de codigo front-end: el dominio de front-end coding del entrenamiento lo hace util para producir componentes, hojas de estilo y logica de interfaz a partir de descripciones.
- Analisis de seguridad de codigo: el dominio de ciberseguridad permite usarlo para revision de vulnerabilidades y generacion de parches defensivos en entornos controlados.
- Prototipado de escenas y activos 3D: el dominio de creacion 3D permite generar scripts y descripciones para herramientas de modelado.
- Evaluacion comparativa de cuantizaciones: al publicarse variantes de 3, 4, 6 y 8 bits con metricas KL y top-1, sirve como caso de estudio para medir el impacto de la cuantizacion en un MoE de 30B.

## Benchmarks y rendimiento

Resultados del modelo base Nemotron-Labs-Cascade-3-30B-A3B frente a modelos comparables (segun la tabla oficial del autor):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | — | — | — | — | — |

La tabla proporcionada esta truncada: solo se dispone de las tres primeras filas de benchmarks. El resto de resultados (incluido GPQA-Diamond, mencionado en la figura de la model card) no esta disponible en la informacion suministrada.

Metricas de fidelidad de la cuantizacion MLX 6 bits frente a la referencia BF16 en PyTorch (Wiki, Chat, Held-out):

| Variante | Tamano (GB) | KL media | Top-1 | ans7 |
|---|---:|---:|---:|---:|
| MLX 3bit | 15,20 | 0,1063 | 85,76 % | 7/7 |
| MLX 4bit | 17,76 | 0,0531 | 89,83 % | 7/7 |
| MLX 6bit (esta) | 26,18 | 0,0196 | 93,90 % | 7/7 |
| MLX 8bit | 33,38 | 0,0119 | 95,23 % | 7/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 26,2 GB en disco; la inferencia requiere al menos esa cantidad mas el espacio para la cache KV. Con 32 GB de memoria unificada es ajustado; 48-64 GB es el rango recomendado.
- GPU recomendadas: no aplica en el sentido tradicional, ya que el formato MLX esta pensado para Apple Silicon (series M). No se indica compatibilidad con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 32 GB o superior (Mac Studio, MacBook Pro M-series). No se indica soporte para RTX 4090 ni otras GPU NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (MLX 6bit) | 30B totales / 3B activos | no disponible | SWE Verified 75,7; SWE Multilingual 73,1 | OpenMDW 1.1 | Hugging Face (Xylolabs) |
| Qwen3.6 35B-A3B | 35B / 3B activos | no disponible | SWE Verified 73,4; SWE Multilingual 67,2 | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | SWE Verified 76,0; SWE Multilingual 66,9 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B / 5B activos | no disponible | SWE Verified 79,2; SWE Multilingual 73,7 | no disponible | no disponible |

La comparativa se limita a los datos de la tabla oficial del autor; no se dispone de informacion sobre contexto, licencia ni disponibilidad de los modelos rivales.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una divergencia frente al BF16 original (KL media 0,0196, top-1 93,90 %), por lo que tareas sensibles a la precision pueden degradarse respecto al modelo completo.
- El recuento de parametros (30B totales / 3B activos) procede del nombre del modelo y esta marcado como no verificado en la ficha de Hugging Face.
- No se dispone de informacion sobre longitud de contexto, idiomas soportados ni sesgos conocidos.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPUs NVIDIA sin reconversion.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; no se detallan en la informacion disponible las restricciones concretas.
- El modelo esta orientado a programacion agentica y dominios tecnicos; su comportamiento en conversacion general no esta evaluado en los datos disponibles.
- Riesgo de alucinacion en generacion de codigo y parches: no se reportan tasas de fallo ni mecanismos de verificacion integrados.
- La tabla de benchmarks proporcionada esta incompleta, por lo que no se puede evaluar el rendimiento en razonamiento general (GPQA-Diamond) ni en otras tareas.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base de partida del entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Variante MLX 3bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Variante MLX 4bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Variante MLX 8bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

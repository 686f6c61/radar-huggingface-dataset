# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit

## Resumen

Aion-1.0-Instruct-2.3B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo de chat Microsoft Aion-1.0-Instruct-2.3B, con 2.300 millones de parametros, publicada por Xylolabs. El modelo esta orientado a generacion de texto conversacional y ofrece soporte para ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones) junto con una ventana de contexto de 32.000 tokens, segun las tablas publicadas en la model card.

La aportacion principal de Xylolabs no es el entrenamiento, sino la cuantizacion: reduce los pesos a 4 bits en MLX para llevar el artefacto a 1,64 GB, lo que permite ejecutar el modelo en memoria unificada de equipos Apple Silicon. Segun la evaluacion del publicador frente a los pesos BF16 de referencia en float32, esta version 4 bits obtiene una divergencia KL media de 0,01738 y un acuerdo top-1 del 94,17%.

Es relevante ahora porque facilita la inferencia local en macOS de un modelo instructivo de 2,3B con contexto largo: cabe en una cantidad modesta de memoria unificada y se integra en `mlx-lm`, alternativa a llama.cpp, vLLM u Ollama cuando el objetivo es desplegar en portatiles Mac sin depender de servidores remotos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `microsoft/Aion-1.0-Instruct-2.3B`; el artefacto incluye un port en MLX `aion_instruct.py`) |
| Parametros totales | 2.3B (según el nombre del modelo; alcance del recuento de parámetros sin verificar) |
| Parametros activos | no aplica (no hay evidencia de arquitectura MoE) |
| Longitud de contexto | 32.000 tokens (32K, según la tabla de memoria de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); el publicador ofrece tambien una variante 8-bit en otro repositorio |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

Datos adicionales del repositorio: tamano de 1,7 GB, biblioteca `mlx`, pipeline `text-generation`, 562 descargas y 1 like en el momento de la consulta. Creado el 2026-11-20 y actualizado el 2026-12-30.

## Arquitectura y entrenamiento

El artefacto es una cuantizacion de pesos, no un modelo entrenado desde cero. El modelo base es `microsoft/Aion-1.0-Instruct-2.3B` y la relacion declarada es `base_model_relation: quantized`. Xylolabs indica que cuantizo los pesos a MLX 4-bit y anadio `aion_instruct.py`, su port en MLX del codigo del modelo. La model card no detalla la arquitectura interna del modelo base (transformer denso, atencion, cabezales, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; todos esos datos se han de consultar en la ficha de `microsoft/Aion-1.0-Instruct-2.3B`.

Si se documenta la evaluacion de la cuantizacion: se compara la salida de la version 4-bit contra los pesos BF16 evaluados en float32 sobre chat y WikiText-2 reservados, midiendo divergencia KL media y acuerdo top-1. La tabla publicada recoge dos variantes de Xylolabs:

| Cuantizacion | Tamano | KL en texto mixto | Top-1 |
|---|---:|---:|---:|
| MLX 4-bit | 1,64 GB | 0,01738 | 94,17% |
| MLX 8-bit | 2,43 GB | 0,00047 | 98,96% |

La carga del codigo personalizado exige `--trust-remote-code` en `mlx-lm`, ya que sin esa bandera la libreria no importa `aion_instruct.py`.

## Capacidades

- Generacion de texto conversacional y chat multi-turno, segun los tags `chat`, `conversational` y `text-generation`.
- Instrucciones en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Ventana de contexto de 32.000 tokens, adecuada para documentos largos y conversaciones extensas.
- Formato instruccional (`aion_instruct`), con el comportamiento especifico de plantilla y rol que defina el modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Comportamiento de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo razonamiento, vision, audio, decodificacion especulativa): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de chat locales en macOS: con 1,64 GB de pesos y 32K de contexto, el modelo se ejecuta en la memoria unificada de un MacBook o Mac Studio sin GPU dedicada externa, ideal para prototipos y demos sin enviar datos a la nube.
- Atencion al cliente automatizada en varios idiomas: gestiona conversaciones multi-turno en espanol, portugues, italiano, frances, aleman, chino, japones e ingles, cubriendo mercados europeos y asiaticos con un unico modelo.
- Resumen y extraccion de informacion sobre documentos: los 32K tokens permiten procesar articulos, informes o hilos de correo completos en una sola pasada.
- Generacion de codigo asistida en local: el modelo puede integrarse en editores o terminales a traves de `mlx-lm` para autocompletado y explicacion de fragmentos, util en entornos con requisitos de privacidad.
- Clasificacion y etiquetado de corpus multilingues: su tamano pequeno permite procesar lotes en CPU/GPU integrada de Apple con coste marginal bajo.
- Educacion y tutoria: generacion de explicaciones y ejercicios en la lengua materna del usuario, con coste de infraestructura reducido en aulas u organizaciones que ya usan equipos Apple.
- Punto de partida para investigacion sobre cuantizacion: la tabla de KL y top-1 frente a BF16 sirve para estudiar el efecto de 4 bits en Windows/Apple Silicon como referencia reproducible.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion respecto al modelo original; no hay resultados de MMLU, HumanEval, GSM8K ni de evaluaciones estandar de chat.

| Metrica | MLX 4-bit | MLX 8-bit | Referencia BF16 |
|---|---:|---:|---:|
| Divergencia KL media (chat + WikiText-2) | 0,01738 | 0,00047 | 0 (base) |
| Acuerdo top-1 | 94,17% | 98,96% | 100% |
| Tamano en disco | 1,64 GB | 2,43 GB | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Exactamente 1,64 GB de pesos en 4 bits; la memoria total depende de la ventana de contexto en uso y del backend de MLX.
- La model card recomienda Mac Studio M5 Max y Mac Studio M5 Ultra, ademas de MacBook Pro 14 pulgadas con M5 Max, clasificados por memoria unificada de 36, 48, 64, 96, 128, 256 y 512 GB, todos ejecutando el archivo de 4 bits con contexto de 32K.
- Cabe en cualquier equipo Apple Silicon con memoria unificada suficiente para el modelo y el KV cache; no se indica una GPU CUDA compatible porque el formato es MLX y depende de Apple Silicon.
- Opciones de despliegue: `mlx-lm==0.32.2` con `mlx_lm.generate`; es imprescindible `--trust-remote-code`. Otros backends como llama.cpp, Ollama o vLLM no son compatibles con este artefacto MLX.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---:|---:|---:|---|---|
| Aion-1.0-Instruct-2.3B-MLX-4bit | 2.3B | 32K | 1,64 GB | MIT | 4 bits, backend MLX, fidelidad 94,17% top-1 |
| Aion-1.0-Instruct-2.3B-MLX-8bit | 2.3B | 32K | 2,43 GB | MIT | 8 bits, backend MLX, fidelidad 98,96% top-1 |
| Aion-1.0-Instruct-2.3B (BF16) | 2.3B | 32K | no disponible | MIT (base) | Modelo base de Microsoft; referencia de calidad |
| Modelos 2-3B en GGUF (p. ej., Llama, Qwen) | ~2-3B | variable | variable | MIT o similar | Comparativa no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la fidelidad: 94,17% de acuerdo top-1 y KL de 0,01738 frente al BF16, por lo que puede introducir desviaciones en tareas sensibles frente al modelo base.
- Todas las capacidades (razonamiento, codigo, matematicas, seguridad) heredan las del modelo base `microsoft/Aion-1.0-Instruct-2.3B`; no hay evaluaciones propias publicadas en este repositorio.
- Riesgo de alucinacion y sesgos propios del modelo base: no disponible en la informacion proporcionada.
- Requiere `--trust-remote-code` para cargar `aion_instruct.py`; conviene revisar el codigo personalizado antes de desplegarlo en produccion.
- Solo funciona en backend MLX (Apple Silicon); no se puede ejecutar en GPUs NVIDIA/AMD con vLLM o llama.cpp.
- El contexto maximo documentado en la tabla de memoria es 32K; no se confirma si el modelo soporta ventanas mayores.
- Licencia MIT: permite uso comercial, pero no se incluyen avisos adicionales sobre los datos de entrenamiento del modelo base.
- El alcance del recuento de parametros figura como no verificado; no se deben inferir tamanos de pesos ni VRAM a partir de la etiqueta `2.3B` sin comprobacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Modelo base: `microsoft/Aion-1.0-Instruct-2.3B`
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de referencia de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/blob/main/BENCHMARKS.md

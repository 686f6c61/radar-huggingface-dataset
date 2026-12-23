# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit

## Resumen

Nemotron-Labs Dory 2.0 4B LayerFit TCQ MLX 3bit es una cuantizacion a 3 bits del modelo NVIDIA Nemotron-Labs Dory 2.0 4B, empaquetada en formato MLX para Macs con Apple Silicon. El modelo base es un transformer con arquitectura de bucle compartido (looped model): un bloque de 24 capas se ejecuta entre una y cuatro veces por token, de modo que un unico checkpoint permite intercambiar velocidad por precision sin necesidad de cargar otro modelo. Las capas combinan Gated DeltaProduct recurrentes con seis capas de atencion, y NVIDIA ha validado contextos de hasta 256K tokens.

Esta build concreta la ha creado Paris Michalas (NetProjects), sin afiliacion con NVIDIA, aplicando su receta LayerFit con cuantizacion trellis-coded (TCQ). El resultado pesa 1,75 GB y se acerca mucho mas al modelo original que una cuantizacion 3-bit convencional: KL 0,114 frente a 0,334, y un 85,2 % de coincidencia en el siguiente token frente a un 74,4 %. El modelo piensa antes de responder por defecto y soporta tool calling, lo que lo hace util para agentes y razonamiento en local sobre hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque compartido en bucle (looped model): 24 capas, mezcla de Gated DeltaProduct recurrentes y 6 capas de atencion |
| Parametros totales | 4B (modelo base); recuento de parametros de esta build sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (validado por NVIDIA) |
| Tipos de cuantizacion | 3-bit TCQ (trellis-coded quantization) con capas mixtas: matrices principales 3-bit, dos proyecciones gate pequenas por capa recurrente y maquinaria de bucle a 8-bit, embeddings y capa de salida 3-bit |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiqueta en HF: other) |
| Formato de pesos | safetensors (MLX), con decodificador trellis propio en `dory2_tcq.py` |

## Arquitectura y entrenamiento

El modelo base es un looped transformer de NVIDIA: un unico bloque de 24 capas se recorre de 1 a 4 veces por token. Dentro del bloque se alternan capas recurrentes Gated DeltaProduct con seis capas de atencion completa, lo que reduce el coste de memoria frente a un transformer denso equivalente. La maquinaria del bucle (loop conditioning, entrada y salida de bucle, actualizacion de estado y adaptadores por capa) se mantiene a 8 bits en esta cuantizacion para preservar su comportamiento numerico.

La cuantizacion LayerFit TCQ codifica las matrices de pesos principales a lo largo de un trellis a 3 bits por peso, ponderando cuanto importa cada entrada segun texto de muestra. El decodificador, incluido en el repositorio como `dory2_tcq.py`, desempaqueta los pesos en la GPU dentro de la propia multiplicacion. Como el bloque compartido aprende en cada pasada del bucle, cada peso se redondea teniendo en cuenta como se usa realmente a 2 y a 4 loops. La receta completa esta en `layerfit-recipe.json`. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto con modo de razonamiento activado por defecto (el modelo piensa antes de responder).
- Razonamiento matematico y resolucion de problemas complejos; segun NVIDIA, con 4 loops alcanza 94,6 en AIME25.
- Ingenieria de software: 65,5 en SWE-bench Verified con 4 loops, segun NVIDIA.
- Soporte de tool calling y function calling, verificado en esta build.
- Capacidad de agentes y razonamiento multi-paso, apoyada en el modo de razonamiento y el soporte de herramientas.
- Ajuste dinamico de esfuerzo: el numero de loops (1 a 4) se elige al arrancar o entre peticiones con `model.set_loops(n)`; mas loops implican mejor razonamiento y, segun NVIDIA, menos tokens para terminar.
- Contexto largo de hasta 256K tokens validado por NVIDIA.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: con tool calling y 65,5 en SWE-bench Verified a 4 loops, puede integrarse en flujos de edicion de codigo y ejecucion de comandos desde un portatil Apple Silicon sin conexion a la nube.
- Agentes autonomos con razonamiento multi-paso: el modo de pensamiento por defecto y el soporte de herramientas permiten encadenar llamadas a funciones en tareas de planificacion o investigacion, ajustando los loops segun la dificultad de cada peticion.
- Resolucion de problemas matematicos y analisis tecnico: con 4 loops y 94,6 en AIME25, es adecuado para asistencia en calculo simbolico, verificacion de derivaciones o generacion de explicaciones paso a paso.
- Procesamiento de documentos extensos: la ventana de hasta 256K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Atencion al cliente automatizada en local: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, ejecutandose integramente en el dispositivo por privacidad.
- Prototipado y evaluacion de modelos en Apple Silicon: al ocupar 2,4 GB de pico de memoria y ofrecer 103 tok/s a 2 loops en un M5 Max, sirve para experimentar con arquitecturas looped y comparar cuantizaciones sin GPU dedicada.
- Despliegue en entornos con poca memoria: la build de 1,75 GB cabe en Macs con 8 GB de RAM unificada, habilitando inferencia de un modelo de 4B con razonamiento en equipos de gama de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos del modelo cuantizado en la informacion disponible. La model card incluye metricas de fidelidad frente al modelo bf16 original, medidas en un MacBook Pro M5 Max (128 GB) el 23 de diciembre de 2026 sobre 8.192 posiciones de tokens de documentos y codigo no usados en la cuantizacion:

| Build | Tamano | Mismo siguiente token, 2 loops | Mismo siguiente token, 4 loops | KL, 2 loops | KL, 4 loops | Velocidad a 2 loops | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3 % | 98,1 % | 0,002 | 0,001 | 77 tok/s | 5,1 GB |
| 6-bit (recomendada) | 3,41 GB | 96,3 % | 96,2 % | 0,006 | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1 % | 90,5 % | 0,051 | 0,050 | 116 tok/s | 3,1 GB |
| 4-bit plano | 2,42 GB | 86,9 % | 87,3 % | 0,081 | 0,079 | 115 tok/s | 3,1 GB |
| 3-bit LayerFit TCQ (esta build) | 1,75 GB | 85,2 % | 84,9 % | 0,114 | 0,112 | 103 tok/s | 2,4 GB |
| 3-bit LayerFit | 1,91 GB | 79,7 % | 79,6 % | 0,258 | 0,266 | 129 tok/s | 2,6 GB |
| 3-bit plano | 1,92 GB | 74,4 % | 76,0 % | 0,334 | 0,324 | no disponible | no disponible |
| 2,5-bit LayerFit TCQ | 1,55 GB | 80,7 % | 81,2 % | 0,192 | 0,189 | 103 tok/s | 2,2 GB |
| 2-bit LayerFit TCQ | 1,36 GB | 75,2 % | 75,7 % | 0,350 | 0,344 | 107 tok/s | 2,0 GB |
| 2-bit plano | 1,43 GB | 37,4 % | 38,6 % | 2,417 | 2,351 | no disponible | no disponible |

La velocidad corresponde a una peticion generando 128 tokens. Todas las builds de NetProjects respondieron correctamente a una pregunta de matematicas y realizaron una llamada a herramienta valida.

## Requisitos de hardware

- Diseno exclusivo para Apple Silicon: requiere la libreria MLX (`mlx-lm==0.32.2`) y no funciona en GPUs NVIDIA ni en CPU x86.
- Memoria unificada: pico de 2,4 GB a 2 loops; cabe en Macs con 8 GB de RAM unificada.
- Rendimiento medido en un MacBook Pro M5 Max (128 GB): 103 tok/s a 2 loops generando 128 tokens.
- Despliegue con `mlx_lm.generate` en linea de comandos o mediante servidor compatible con la API de OpenAI de mlx-lm.
- Requiere `--trust-remote-code` para cargar `dory2_tcq.py`, que contiene la implementacion MLX de la arquitectura y el decodificador trellis.
- Seleccion de loops con la variable `DORY2_LOOPS` (1 a 4; por defecto 2) o con `model_config={"n_recurrent_loops": n}` en Python; entre peticiones, `model.set_loops(n)` seguido de reiniciar la cache de prompt.
- Latencia y throughput en otras maquinas Apple (M1, M2, M3, M4): no disponibles.

## Comparativa con modelos similares

| Build | Tamano | Mismo siguiente token (2 loops) | KL (2 loops) | Velocidad | Memoria pico |
|---|---|---|---|---|---|
| 6-bit MLX (recomendada por el autor) | 3,41 GB | 96,3 % | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit MLX | 2,40 GB | 90,1 % | 0,051 | 116 tok/s | 3,1 GB |
| 3-bit LayerFit TCQ MLX (esta build) | 1,75 GB | 85,2 % | 0,114 | 103 tok/s | 2,4 GB |
| 3-bit LayerFit MLX (sin TCQ) | 1,91 GB | 79,7 % | 0,258 | 129 tok/s | 2,6 GB |

Frente a la build 3-bit LayerFit sin TCQ, esta version es 0,16 GB mas pequena y mucho mas fiel (KL 0,114 frente a 0,258 a 2 loops), a cambio de un decodificador trellis y aproximadamente un 20 % menos de velocidad. Frente a la 4-bit LayerFit, sacrifica fidelidad (85,2 % frente a 90,1 %) para ahorrar 0,65 GB de descarga y 0,7 GB de memoria pico. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad respecto al modelo bf16: un 85,2 % de coincidencia en el siguiente token implica diferencias notables en tareas sensibles.
- Requiere ejecutar codigo remoto (`--trust-remote-code`): `dory2_tcq.py` contiene logica de decodificacion personalizada que se ejecuta en tu entorno.
- Exclusivo de Apple Silicon con MLX; no es portable a vLLM, llama.cpp, TGI ni Ollama.
- El modelo piensa antes de responder por defecto, lo que incrementa el numero de tokens generados y la latencia frente a modelos sin modo de razonamiento.
- El numero de loops afecta al rendimiento y a la calidad; cambiar de loops entre peticiones obliga a reiniciar la cache de prompt.
- Idiomas soportados no disponibles; no se puede asumir un buen rendimiento multilingue fuera del ingles.
- Licencia openmdw-1.1: deben revisarse sus terminos antes de uso comercial; el modelo base es de NVIDIA y esta build no esta afiliada a NVIDIA.
- No se han publicado evaluaciones independientes de esta cuantizacion en benchmarks estandar (MMLU, HumanEval, GSM8K); las cifras de AIME25 y SWE-bench Verified corresponden al modelo base de NVIDIA con 4 loops, no a esta build.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en contextos muy largos y con cuantizacion agresiva.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build 6-bit (recomendada, con enlaces a bf16 y GGUF): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com

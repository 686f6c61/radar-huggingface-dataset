# platon2001/basil-mlx

## Resumen

Basil-1B MLX es un port independiente para Apple Silicon del modelo Basil-1B desarrollado por Rhine AI Lab. Lo publica el usuario platon2001 en Hugging Face y utiliza MLX junto con Metal para ejecutar inferencia en GPU sobre Macs con chips de la serie M de Apple. El modelo base es un transformer de difusion de aproximadamente 1B de parametros que predice 32 posiciones de tokens de forma simultanea, una aproximacion distinta a la decodificacion autorregresiva clasica.

El port incluye multiples motores de ejecucion (fast, baseline, hybrid, fused8, lookup), decodificacion especulativa con verificacion de borradores, kernels fusionados en BF16 e INT8 y un muestreador experimental en Swift. En un M3 Ultra de 80 nucleos alcanza hasta 201,55 tokens/s en preguntas cortas y 193,09 tokens/s en matematicas y codigo con BF16, y hasta 225,62 tokens/s con INT8 fusionado a un umbral de entropia de 1,25, aunque con menor tasa de acierto.

Es relevante porque demuestra que modelos de difusion para texto de tamano 1B pueden ejecutarse de forma local y rapida en hardware de consumo de Apple, sin depender de GPUs NVIDIA ni de servicios en la nube, y con un checkpoint base de aproximadamente 2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (prediccion paralela de 32 posiciones), decodificador Gated-OF |
| Parametros totales | Aproximadamente 1B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, INT8 fusionado (packed weights con activaciones y cache en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint MLX/PyTorch (aproximadamente 2 GB); no se indica GGUF ni safetensors de forma explicita |

## Arquitectura y entrenamiento

Basil-1B es un modelo de difusion para texto: en lugar de generar token a token de forma autorregresiva, predice 32 posiciones simultaneamente y las verifica mediante un esquema de decodificacion especulativa con umbral de entropia configurable. El port emplea un decodificador Gated-OF y ofrece kernels fusionados de AdaLN, residual y GELU, ademas de un muestreador en Swift que gestiona la seleccion y verificacion de tokens mientras el modelo se ejecuta en GPU via MLX.

El port incluye dos checkpoints: el base Rhine-AI/basil-1b y una variante TSD (Rhine-AI/basil-1b-tsd) que se activa con `--checkpoint tsd --mode prefix_eb`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si el entrenamiento original uso cuantizacion o destilacion.

## Capacidades

- Generacion de texto con prediccion paralela de 32 posiciones por paso.
- Razonamiento con modo extendido mediante la opcion `--think` y hasta 768 tokens nuevos.
- Resolucion de problemas matematicos basicos y de nivel GSM8K/MATH-500 (el ejemplo de la model card devuelve `\boxed{4}` para 2+2).
- Generacion de codigo evaluada en HumanEval y MBPP.
- Decodificacion especulativa con borradores y verificacion, con umbral de entropia ajustable.
- Procesamiento por lotes de prompts independientes mediante `--stdin`, con salida en JSON por linea.
- Prefill paralelo para prompts largos en el motor hybrid.
- Ajuste adaptativo del ancho de borrador (`--adaptive-draft`) y verificacion en GPU (`--device-sampler`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni multilingueismo.

## Casos de uso

- Asistente local en Mac para preguntas cortas: con `--engine fast` y 128 tokens de salida, el modelo responde en decenas de milisegundos en un M3 Ultra, adecuado para consultas interactivas sin conexion.
- Resolucion de problemas matematicos paso a paso: el modo `--think` con 768 tokens permite cadenas de razonamiento mas largas, util para ejercicios de aritmetica y algebra de nivel escolar.
- Generacion de codigo en entornos de desarrollo locales: el modelo se evaluo en HumanEval y MBPP y puede integrarse en scripts de autocompletado o generacion de funciones en un flujo de trabajo de Mac.
- Procesamiento por lotes de prompts: el modo `--stdin` carga el modelo una sola vez y procesa una linea por prompt, con salida JSON que incluye `text`, `tokens`, `finish_reason` y tiempos, util para evaluaciones automatizadas.
- Investigacion sobre modelos de difusion para texto: el port expone multiples motores (baseline, fast, hybrid, fused8, lookup) y umbrales de entropia, lo que permite comparar velocidad y calidad en hardware Apple.
- Prototipado de decodificacion especulativa: las opciones `--draft-cap`, `--adaptive-draft` y `--device-sampler` permiten experimentar con estrategias de verificacion y anchos de borrador.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse completamente en local sobre Apple Silicon, no requiere enviar datos a servicios externos.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones del port en un Apple M3 Ultra con GPU de 80 nucleos, Python 3.12.13, MLX 0.32.5 y PyTorch 2.10.0. Cada suite consta de 48 peticiones con limite de 128 tokens; las preguntas cortas usan 24 prompts con dos semillas, y matematicas y codigo usan 12 preguntas de desarrollo de GSM8K, MATH-500, HumanEval y MBPP. Las respuestas truncadas cuentan como fallo.

| Motor y umbral de entropia | Preguntas cortas (tokens/s) | Aciertos / 48 | Matematicas y codigo (tokens/s) | Aciertos / 48 |
|---|---:|---:|---:|---:|
| BF16 fused AdaLN, 0.75 | 170,50 | 20 | 160,75 | 11 |
| BF16 fused AdaLN, 1.25 | 197,90 | 18 | 187,50 | 11 |
| BF16 Swift + GELU lookup, 1.25 | 201,55 | 18 | 193,09 | 11 |
| Fused INT8, 0.75 | 197,78 | 22 | 189,24 | 12 |
| Fused INT8, 1.25 | 225,62 | 16 | 217,27 | 9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval completo, GSM8K completo) en la informacion disponible; las cifras anteriores corresponden a subconjuntos de desarrollo del port.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 2 GB para el checkpoint base en BF16; el checkpoint TSD requiere una descarga adicional.
- GPU recomendadas: Apple Silicon con GPU Metal; las mediciones se hicieron en un M3 Ultra de 80 nucleos. No se documentan requisitos para GPUs NVIDIA.
- Compatibilidad con GPU de consumo: disenado para Macs con chips de la serie M; el runner PyTorch tambien soporta MPS y CPU como respaldo.
- Opciones de despliegue: script `basil_mlx.py` con motores fast, baseline, hybrid, fused8 y lookup; runner PyTorch `basil_mac.py` con MPS/CPU; muestreador Swift opcional que requiere Xcode Command Line Tools.
- Latencia y throughput: hasta 201,55 tokens/s en preguntas cortas y 193,09 tokens/s en matematicas y codigo con BF16 y muestreador Swift; hasta 225,62 tokens/s con INT8 fusionado a umbral 1,25, con menor precision.
- Requisitos de software: Git, Python 3.12 nativo ARM64, MLX 0.32.5 y PyTorch 2.10.0 en las pruebas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base Rhine-AI/basil-1b y su variante TSD son las unicas referencias directas, y no se incluyen datos de otros modelos de difusion para texto de tamano similar.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible, por lo que no puede confirmarse el uso comercial.
- Los idiomas soportados no estan documentados; las evaluaciones se centran en ingles y tareas de matematicas y codigo.
- La longitud de contexto no esta especificada.
- El modo de difusion con umbrales de entropia altos (1,25) reduce la tasa de acierto (16/48 frente a 22/48 en INT8 a 0,75), por lo que las configuraciones rapidas pueden consolidar errores.
- Las respuestas que alcanzan el limite de tokens se consideran fallos en las evaluaciones; conviene usar `--max-new-tokens` suficiente.
- El muestreador Swift es experimental y requiere compilacion local con `swiftc`.
- El modelo es un port independiente y no oficial; el autor del port no es Rhine AI Lab.
- No se documentan mecanismos de tool calling ni de agentes, lo que limita su uso en pipelines que requieran interaccion con herramientas.
- El riesgo de alucinacion no esta cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/platon2001/basil-mlx
- GitHub del port: https://github.com/sebahrens/basil-mlx
- Benchmarks del port: https://github.com/sebahrens/basil-mlx/blob/main/NATIVE_SPEED.md
- Ajuste de rendimiento en Mac: https://github.com/sebahrens/basil-mlx/blob/main/MAC_TUNING.md
- Modelo base: https://huggingface.co/Rhine-AI/basil-1b
- Checkpoint TSD: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Repositorio de Rhine AI Lab: https://github.com/Rhine-AI-Lab/basil

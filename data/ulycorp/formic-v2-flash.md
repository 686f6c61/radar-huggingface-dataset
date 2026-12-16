# Ulycorp/Formic-V2-Flash

## Resumen

Formic V2 Flash es una cuantización del modelo Qwen/Qwen4-35B-A3B (revisión BF16 `849378c8db0d4537b7c6731738147378729d8920`) desarrollada por Ulycorp mediante el método LUMEN: cuantización sobre el retículo E8 con compensación de error LDLQ, sin entrenamiento adicional. El paquete (denominado F14) ocupa 14,00 GB de núcleo, incluyendo el bloque MTP que Qwen republicó el 7 de diciembre de 2026.

El modelo conserva la arquitectura MoE del original (35B parámetros totales, 3B activos) y está pensado para ejecutarse en tarjetas NVIDIA de 24 GB o más, donde cabe completo en memoria de GPU. Su relevancia radica en que ofrece una fidelidad al modelo BF16 superior a cuantizaciones GGUF de tamaño comparable, con una divergencia KL global de 0,199 frente a 0,256 de Unsloth UD-IQ2_S (14,02 GB).

La principal advertencia es que los pesos emplean un formato propietario (`.fe8`, un archivo comprimido por matriz) y requieren el motor Formic Nest, de código abierto (Apache-2.0), instalado desde GitHub. No es compatible con Transformers, llama.cpp, vLLM ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (heredados del modelo base) |
| Parametros activos | 3B (heredados del modelo base) |
| Longitud de contexto | Hasta 378.000 tokens en RTX 5090 (32 GB); 155.000 en RTX 3090 (24 GB); 131.000 en RTX 3060 (12 GB); 66.000 en RTX 3060 Ti (8 GB) |
| Tipos de cuantizacion | Cuantizacion en retículo E8 con compensacion de error LDLQ (metodo LUMEN), sin entrenamiento |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.fe8` (un archivo comprimido por matriz); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

Formic V2 Flash no es un modelo entrenado desde cero, sino una cuantización del Qwen/Qwen4-35B-A3B en BF16. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. La cuantización se realiza con el método LUMEN, que proyecta los pesos sobre el retículo E8 y aplica compensación de error LDLQ, sin ningún tipo de entrenamiento posterior (no hay fine-tuning ni destilación).

El paquete incluye el bloque MTP (multi-token prediction) republicado por Qwen el 7 de diciembre de 2026, con actualización del 10 de diciembre. El bloque MTP cuantizado alcanza una tasa de aceptación del 85,3 % medido con Transformers en modo greedy, lo que equivale a 1,85 tokens por pasada en decodificación especulativa. El núcleo del modelo ocupa 14,00 GB, la parte que debe residir en memoria de GPU, MTP incluido.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento `xhigh` empleado en las evaluaciones publicadas.
- Generación de código: HumanEval+ del 89,0 % y MBPP+ del 71,4 %.
- Conocimiento científico: GPQA Diamond del 86,9 %, idéntico al modelo original.
- Capacidades multimodales: MMMU-Pro del 77,0 % (evaluado con 10 opciones sobre 500 preguntas aleatorias).
- Function calling y tool calling: BFCL del 77,8 % y 78,3 % cuando se espera una llamada a herramienta; 59,8 % de llamadas válidas en 246 tareas.
- Decodificación especulativa mediante el bloque MTP incluido (1,85 tokens por pasada).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de agente y razonamiento multi-paso: evaluado con el conjunto agentic KL y BFCL.

## Casos de uso

- Asistente de código en local: con 14 GB de núcleo cabe en una RTX 3090 o RTX 5090 y ofrece HumanEval+ del 89,0 %, adecuado para autocompletado y generación de funciones en entornos sin conexión a la nube.
- Agentes con tool calling: el 78,3 % en BFCL cuando se espera llamada a herramienta permite integrar el modelo en flujos de agentes que invocan APIs y funciones externas mediante la API compatible con OpenAI de Formic Nest.
- Razonamiento científico y técnico: GPQA Diamond del 86,9 % lo hace apto para asistencia en preguntas de dominio científico con contexto largo (hasta 378.000 tokens en RTX 5090).
- Procesamiento de documentos extensos: la ventana de contexto de hasta 378.000 tokens permite analizar contratos, informes o bases de código completas en una sola pasada.
- Atención al cliente multi-turno: la API compatible con OpenAI (`/v1/chat/completions`) y el contexto largo permiten gestionar conversaciones con historial extenso en infraestructura propia.
- Evaluación multimodal: con MMMU-Pro del 77,0 %, puede emplearse en tareas de comprensión de imagen y texto combinados.
- Despliegue en estaciones de trabajo con GPU consumer: en RTX 3060 (12 GB) funciona a 41 tokens/s con 131.000 tokens de contexto, suficiente para prototipado y pruebas de integración.

## Benchmarks y rendimiento

Rendimiento de inferencia medido con el motor Formic Nest (muestreo, borradores MTP activados, una petición a la vez):

| Tarjeta grafica | Generacion | Contexto maximo |
|---|---|---|
| RTX 5090, 32 GB | 185 tokens/s | 378.000 tokens |
| RTX 3090, 24 GB | 107 tokens/s (lectura de prompt: 2.100 tokens/s) | 155.000 tokens |
| RTX 3060, 12 GB | 41 tokens/s | 131.000 tokens |
| RTX 3060 Ti, 8 GB | 36 tokens/s | 66.000 tokens |

Calidad frente al modelo original:

| Benchmark | Formic V2 Flash (14 GB) | Qwen4-35B-A3B (original) |
|---|---|---|
| GPQA Diamond (ciencia) | 86,9 % | 86,9 % |
| MMMU-Pro (multimodal) | 77,0 % | 76 % |
| HumanEval+ (generacion de codigo) | 89,0 % | 86,6 % |
| MBPP+ (programacion Python) | 71,4 % | 72,5 % |
| BFCL (function calling) | 77,8 % | 73,8 % |
| BFCL, tool call esperado | 78,3 % | 72,9 % |

Fidelidad respecto al BF16 (divergencia KL sobre 304 ventanas, 871.143 posiciones evaluadas):

| Modelo | Nucleo (GB) | KL global [IC 95 %] | KL prosa | KL codigo | KL agentic [IC 95 %] | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Unsloth UD-IQ3_XXS (GGUF) | 17,21 | 0,177 [0,170, 0,186] | 0,065 | 0,047 | 0,761 [0,722, 0,797] | 82,3 % |
| Formic V2 Flash | 14,00 | 0,199 [0,191, 0,209] | 0,085 | 0,064 | 0,802 [0,762, 0,841] | 81,7 % |
| Unsloth UD-IQ2_S (GGUF) | 14,02 | 0,256 [0,246, 0,267] | 0,116 | 0,091 | 0,972 [0,930, 1,013] | 78,5 % |
| IsValorum APEX MiniPlus V3 (GGUF) | 15,21 (sin MTP) | 0,264 [0,253, 0,276] | 0,121 | 0,098 | 0,985 [0,941, 1,027] | 78,5 % |
| bartowski IQ2_S (GGUF) | 13,03 | 0,417 [0,401, 0,435] | 0,258 | 0,205 | 1,246 [1,196, 1,294] | 74,2 % |

Otros datos: 59,8 % de llamadas a herramienta válidas en 246 tareas (frente al 56,9 % del BF16 original); tasa de aceptación del MTP cuantizado del 85,3 % (1,85 tokens por pasada).

## Requisitos de hardware

- VRAM estimada: 14,00 GB de núcleo, MTP incluido. Una tarjeta NVIDIA de 24 GB o más aloja el modelo completo; por debajo, parte de los expertos permanece en memoria del host y la velocidad cae varias veces.
- GPU recomendadas: RTX 5090 (32 GB, 185 tokens/s), RTX 3090 (24 GB, 107 tokens/s), RTX 3060 (12 GB, 41 tokens/s), RTX 3060 Ti (8 GB, 36 tokens/s).
- Cabe en GPU consumer: sí, desde 8 GB con penalización de rendimiento; el objetivo de diseño es 24 GB o más.
- Despliegue: exclusivamente mediante el motor Formic Nest (Apache-2.0), instalado desde GitHub con `native/build.sh` y `pip install -e .`; expone una API compatible con OpenAI en `http://127.0.0.1:8000/v1`. No compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Almacenamiento y sistema: unos 100 GB de disco (paquete más caché del motor), preferiblemente 32 GB de memoria del sistema, Linux x86-64 o Windows con WSL 2.
- Preparación inicial: 10 a 40 minutos en la primera ejecución para preparar el modelo para la máquina.

## Comparativa con modelos similares

| Modelo | Nucleo (GB) | KL global | KL agentic | Top-1 | Formato | Licencia |
|---|---:|---:|---:|---:|---|---|
| Unsloth UD-IQ3_XXS | 17,21 | 0,177 | 0,761 | 82,3 % | GGUF | no disponible |
| Formic V2 Flash | 14,00 | 0,199 | 0,802 | 81,7 % | `.fe8` | Apache-2.0 |
| Unsloth UD-IQ2_S | 14,02 | 0,256 | 0,972 | 78,5 % | GGUF | no disponible |
| IsValorum APEX MiniPlus V3 | 15,21 (sin MTP) | 0,264 | 0,985 | 78,5 % | GGUF | no disponible |
| bartowski IQ2_S | 13,03 | 0,417 | 1,246 | 74,2 % | GGUF | no disponible |

Formic V2 Flash presenta la mejor divergencia KL en su rango de tamaño: un 22 % menos de KL global y un 17 % menos de KL agentic que Unsloth UD-IQ2_S (14,02 GB), y supera en todas las medidas a IsValorum APEX MiniPlus V3 (15,21 GB). Solo Unsloth UD-IQ3_XXS obtiene mejores cifras, con un núcleo un 23 % mayor (3,2 GB más). La contrapartida es la portabilidad: las alternativas GGUF funcionan en llama.cpp, Ollama y vLLM, mientras que Formic V2 Flash exige su motor propietario.

## Limitaciones y advertencias

- Formato de pesos propietario (`.fe8`): no se puede cargar con Transformers, llama.cpp, vLLM ni MLX; requiere el motor Formic Nest y una GPU NVIDIA.
- Cuantización agresiva a 14 GB: aunque la fidelidad es alta, existe degradación respecto al BF16 (KL global de 0,199, top-1 del 81,7 %); MBPP+ baja de 72,5 % a 71,4 %.
- En tarjetas de menos de 24 GB parte de los expertos se queda en memoria del host y la velocidad cae varias veces.
- Requisitos de infraestructura: Linux x86-64 o Windows con WSL 2, unos 100 GB de disco y preferiblemente 32 GB de RAM del sistema; primera preparación de 10 a 40 minutos.
- Riesgo de alucinación: no se han publicado datos específicos sobre alucinación en la información disponible.
- Idiomas soportados: no disponible; no se detalla cobertura multilingüe.
- Sesgos conocidos: no disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio se creó el 16 de diciembre de 2026: es un lanzamiento muy reciente, sin validación externa publicada.
- Los resultados de benchmarks provienen del propio autor; no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ulycorp/Formic-V2-Flash
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Formic Nest (GitHub): https://github.com/Ulycorp/Formic-Nest
- README del motor: https://github.com/Ulycorp/Formic-Nest#readme

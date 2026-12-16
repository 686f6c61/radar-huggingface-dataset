# satellitedown/Ling-3.2-air-airengine

## Resumen
Ling-3.2-air-airengine es un empaquetado cuantizado del modelo inclusionAI/Ling-3.2-air, un transformer de mezcla de expertos (MoE) de 124.000 millones de parámetros totales con 5,5 mil millones activos por token y una ventana de contexto de 262.144 tokens. Lo publica el usuario satellitedown en un formato propio del motor de inferencia airengine, escrito en C++/CUDA específicamente para ejecutar este modelo en una única GPU RTX 5090 de 32 GB junto con 64 GB de RAM del sistema.

El pack cuantiza los expertos enrutados mediante llama.cpp (IQ2_S para gate/up e IQ3_XXS para down), mantiene embeddings, atención, expertos compartidos, router y cabeza en Q8_0 o FP32/BF16, y añade un bloque MTP (multi-token prediction) cuantizado en IQ4_NL para decodificación especulativa. El motor coloca en VRAM los expertos más usados según perfiles de enrutamiento precalculados y ejecuta el resto desde RAM en CPU con AVX-512. En una RTX 5090 reporta 350-450 tokens/s de generación y unos 7.300 tokens/s de lectura de prompt.

Su relevancia es práctica: demuestra que un MoE de 124B con contexto de 262K puede servirse en una GPU de consumo de gama alta con un motor especializado, a cambio de requisitos estrictos de hardware (RTX 5090, CPU con AVX-512 y VNNI, 64 GB de RAM) y de un formato de pesos que solo lee airengine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (capas de atención KDA y MLA, expertos compartidos, bloque MTP) |
| Parametros totales | 124B (modelo base Ling-3.2-air) |
| Parametros activos | 5,5B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_S (expertos enrutados gate/up), IQ3_XXS (expertos enrutados down), IQ4_NL (expertos MTP), Q8_0 y FP32/BF16 (embeddings, atención, expertos compartidos, router y cabeza) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Formato propietario de airengine (ficheros binarios `experts.bin`, `dense.bin`, `mtp_experts.bin` + `manifest.json`) |
| Expertos enrutados | 512 por capa (capas 2-41) |
| Tamano del repositorio | 47,1 GB |

## Arquitectura y entrenamiento
El modelo base Ling-3.2-air, desarrollado por inclusionAI, es un transformer de mezcla de expertos con 124B de parámetros totales y 5,5B activos por token. Según la información del pack, combina capas de atención KDA y MLA, expertos compartidos por capa, router y 512 expertos enrutados por capa en las capas 2 a 41, además de un bloque MTP empleado para drafting especulativo. La ventana de contexto es de 262.144 tokens.

Este repositorio no es un fine-tune ni una ablación: es una cuantización del checkpoint original FP8 de inclusionAI, realizada con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp junto con una matriz de importancia calculada por airengine, y reempaquetada con `native/tools/convert.py`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la información proporcionada no los incluye.

## Capacidades
- Generación de texto en modo conversacional con la API OpenAI Chat Completions del motor (`/v1/chat/completions`, `/v1/models`).
- Modo de razonamiento configurable mediante `reasoning_effort` (`none` lo desactiva) y `enable_thinking: false`, con salida separada en `reasoning_content` y etiquetas think.
- Decodificación especulativa con el bloque MTP del propio modelo, verificada siempre por el modelo completo.
- Streaming de respuestas.
- Contexto largo de hasta 262.144 tokens.
- Capacidades de tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso
- Servicio local de chat con contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de ventana, útil para asistentes personales o internos que procesan documentos extensos sin recortar el historial.
- Procesamiento de repositorios completos: con 262K de contexto se pueden analizar ficheros de código extensos o varios módulos a la vez en una estación de trabajo con una RTX 5090, sin infraestructura de servidor.
- Generación asistida con razonamiento controlable: la API permite activar o desactivar el modo de pensamiento por petición, lo que facilita usar el modelo tanto para respuestas rápidas como para tareas que requieren cadenas de razonamiento.
- Prototipado de agentes locales: el servidor expone la API compatible con OpenAI en `http://127.0.0.1:8004/v1`, de modo que frameworks de agentes existentes pueden conectarse sin adaptadores personalizados.
- Evaluación de cuantizaciones agresivas: el pack sirve para medir la calidad de IQ2_S/IQ3_XXS en un MoE de 124B frente al checkpoint FP8 original en tareas concretas.
- Despliegue en entornos con privacidad estricta: al ejecutarse íntegramente en local (GPU más RAM), los datos no salen de la máquina, algo relevante para documentos sensibles; el autor advierte de no exponer el servidor sin autenticación a redes no confiables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta métricas de rendimiento del motor en una RTX 5090:

| Metrica | Valor |
|---|---|
| Generacion | 350-450 tokens/s |
| Lectura de prompt | ~7.300 tokens/s |
| Hardware de medida | RTX 5090 (32 GB) + 64 GB RAM |

## Requisitos de hardware
- GPU: NVIDIA RTX 5090 (32 GB, compute capability 12.0); airengine se compila exclusivamente para `sm_120a`. No hay soporte indicado para otras GPU.
- CPU: AVX-512 con VNNI, BF16, VBMI, BITALG y VPOPCNTDQ; es decir, AMD Zen 4/Zen 5 (Ryzen 7000 o posterior, EPYC 9004 o posterior) o Intel Sapphire Rapids o posterior en servidor/estación de trabajo.
- RAM: 64 GB, con unos 23 GiB de expertos fijados en memoria; los expertos que no caben en VRAM se calculan en CPU desde RAM.
- Disco: ~51 GB (47 GB del repositorio, ~3 GB de toolkit CUDA y herramientas de compilación).
- Sistema: Linux x86_64, driver NVIDIA para CUDA 13 (580 o posterior), compilador C++20 (GCC 12-16), pkg-config y librerías de desarrollo de liburing; CMake 3.28 o posterior y Ninja para compilación manual.
- Despliegue: exclusivamente mediante airengine (`airengine-serve` o el instalador `get.sh`). Otros motores (vLLM, llama.cpp, Ollama, TGI) no leen este formato; para ellos habría que usar los pesos originales de inclusionAI.
- Latencia y throughput: 350-450 tokens/s de generación y ~7.300 tokens/s de prompt en RTX 5090 según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-airengine | 124B totales, 5,5B activos | 262.144 | MIT | Pack propio de airengine | Cuantización IQ2_S/IQ3_XXS; solo RTX 5090 |
| inclusionAI/Ling-3.2-air | 124B totales, 5,5B activos | 262.144 | MIT | Checkpoint FP8 original | Modelo base sin cuantizar; requiere hardware de mayor capacidad |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias
- La cuantización IQ2_S/IQ3_XXS de los expertos enrutados es agresiva; no se han publicado evaluaciones de la pérdida de calidad frente al checkpoint FP8 original.
- El formato de pesos es propietario de airengine: no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de hardware muy restrictivos: RTX 5090 exclusivamente (`sm_120a`), CPU con AVX-512 y VNNI, 64 GB de RAM y CUDA 13; no cabe en GPU de consumo inferiores.
- El rendimiento depende de los perfiles de enrutamiento: la carpeta del modelo debe ser escribible porque el motor guarda `routing-stats.bin` y va ajustando qué expertos residen en GPU.
- El servidor no incluye autenticación; el autor advierte de no exponerlo a redes no confiables.
- Es una versión no oficial de la comunidad, no respaldada por inclusionAI y sin garantía.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/satellitedown/Ling-3.2-air-airengine
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Motor airengine (GitHub): https://github.com/satellitedown/airengine
- README del motor: https://github.com/satellitedown/airengine#readme
- Instalador: https://raw.githubusercontent.com/satellitedown/airengine/main/get.sh
- llama.cpp: https://github.com/ggml-org/llama.cpp

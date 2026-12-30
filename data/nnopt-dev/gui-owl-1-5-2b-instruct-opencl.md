# nnopt-dev/GUI-Owl-1.5-2B-Instruct-OpenCL

## Resumen

GUI-Owl-1.5-2B-Instruct-OpenCL es un port para GPU móvil Adreno, mediante un runtime OpenCL propio de nnopt, del modelo GUI-Owl-1.5-2B-Instruct de mPLUG. El modelo original es un agente de interfaz gráfica (GUI agent) de tipo image-text-to-text construido sobre Qwen3-VL, con 2.000 millones de parámetros y enfocado en la ejecución de acciones sobre pantallas de aplicaciones móviles. La aportación de este repositorio no es un entrenamiento nuevo, sino la conversión de pesos a FP16 y un runtime en C++ con kernels OpenCL C que ejecutan tanto el codificador visual como las 28 capas del modelo de lenguaje íntegramente en la GPU del Samsung Galaxy S26 (Adreno 840, SoC Snapdragon 8 Elite Gen 5).

El modelo resuelve el problema de convertir una captura de pantalla y una instrucción en lenguaje natural en la siguiente acción del agente (un clic con coordenadas en escala 0-1000, en formato de tool call). El repositorio incluye los pesos convertidos (`build/model/weights.bin` con `weights.idx`, 4,26 GB en FP16), el binario precompilado para Android y los scripts de despliegue por adb. Está licenciado bajo MIT y solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal con codificador de visión) portado a OpenCL; 28 capas de lenguaje |
| Parámetros totales | 2B (según el nombre del modelo; no se detalla el desglose en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en la medición de referencia se usa un prompt de 1.144 tokens con 646 tokens de imagen) |
| Tipos de cuantización | FP16 (pesos, activaciones y KV cache), con acumulación FP32 y stream residual y logits en FP32 |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | Binario propio (`weights.bin` + `weights.idx`, 4,26 GB, FP16) y tablas del tokenizador; no safetensors ni GGUF |

| Parámetro | Valor |
|---|---|
| Dispositivo de referencia | Samsung Galaxy S26, Android 16 |
| SoC / GPU | Snapdragon 8 Elite Gen 5 (SM8850) / Adreno 840 |
| Runtime | C++ host + kernels OpenCL C propios (sin otro motor) |
| Decodificación | Greedy, un token por pasada |
| Alcance | Un paso: una captura, un turno, sin historial de acciones |
| Tamaño del repo | 4,3 GB |

## Arquitectura y entrenamiento

El modelo original, mPLUG/GUI-Owl-1.5-2B-Instruct, se construye sobre Qwen3-VL: un codificador de visión (24 bloques más los módulos mergers) acoplado a un modelo de lenguaje de 28 capas. El port de nnopt mantiene la arquitectura y ejecuta el codificador visual, las 28 capas de lenguaje, el `lm_head` y el argmax greedy en la GPU Adreno mediante kernels OpenCL C; la CPU solo decodifica el JPEG, redimensiona, dispone los parches, construye la tabla de posiciones, tokeniza y lanza los kernels. Se requiere un driver OpenCL 3.0 con `cl_khr_fp16` y unos 5 GB de memoria libre.

No se detallan en la información proporcionada los datos de entrenamiento del modelo original (número de tokens, composición del dataset ni si hubo RLHF o DPO). Sí se indica que el port está verificado frente al código de referencia del modelo original en entradas públicas y ocultas: 23 casos ejecutados, 99,5 % de acuerdo en el siguiente token (umbral mínimo del 98,0 %), 96,6 % de solapamiento en top-10, tokens de prompt idénticos en todos los casos y la misma acción que el original en el 91 % de los casos.

## Capacidades

- Comprensión de capturas de pantalla y generación de la siguiente acción en formato de tool call (clic con coordenadas en escala 0-1000).
- Razonamiento visual sobre interfaces de aplicaciones móviles (identificar botones, menús, elementos de lista, portadas de canciones, etc.).
- Soporte de tool calling: la salida es una acción estructurada en el formato propio del modelo.
- Ejecución de agentes de un solo paso (una captura y una instrucción producen una acción).
- Capacidades multilingües limitadas al inglés.
- No soporta historial de acciones ni razonamiento multi-paso dentro de este port: alcance de single screenshot y single turn.

## Casos de uso

- Automatización de tareas en Android desde el propio dispositivo: el modelo recibe una captura y una instrucción ("reproduce la canción X en la app Y") y devuelve la coordenada del elemento a pulsar, sin enviar datos a la nube.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural en acciones táctiles concretas sobre la pantalla, con latencia de unos 9 segundos por acción en el hardware de referencia.
- Pruebas automatizadas de aplicaciones móviles: generar secuencias de clics sobre capturas de pantalla para validar flujos de UI en dispositivos reales.
- Agentes de computer-use en el borde: ejecutar la inferencia en la GPU del teléfono para reducir la dependencia del servidor y preservar la privacidad de la pantalla.
- Prototipado de pipelines de agentes GUI: usar este repositorio como entorno de validación local de un agente de un paso antes de escalar a modelos mayores.
- Investigación en eficiencia de inferencia: servir como referencia reproducible de un runtime OpenCL propio (sin vLLM ni llama.cpp) para medir prefill, decode y memoria pico en Adreno.
- Demostraciones de portabilidad: el repositorio incluye 12 capturas públicas de AndroidControl con las acciones del modelo y del original para comparar visualmente.

## Benchmarks y rendimiento

No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos por el job de port nnopt (NN-DC7582) en el Samsung Galaxy S26 son los siguientes (captura de 540x1200, prompt de 1.144 tokens con 646 tokens de imagen):

| Métrica | Valor |
|---|---|
| Captura a acción (acción de 49 tokens) | 9,1 s |
| Codificador de visión | 3,0 s |
| Prefill | 3,2 s (147 tokens/s en el benchmark del check) |
| Decode | 16,3 tokens/s (16,2 tokens/s en el benchmark del check; 16,5 sobre los 12 casos públicos) |
| Time to first token | 8,15 s |
| Tiempo de carga | 2,81 s |
| Memoria pico | 4.727 MB |
| Acuerdo de siguiente token con el original | 99,5 % |
| Solapamiento top-10 | 96,6 % |
| Misma acción que el original | 91 % de los casos |
| Casos verificados | 23 (públicos y ocultos) |

## Requisitos de hardware

- GPU móvil Adreno con driver OpenCL 3.0 y extensión `cl_khr_fp16`. Probado en Samsung Galaxy S26 (Adreno 840, Snapdragon 8 Elite Gen 5).
- Memoria libre: unos 5 GB (memoria pico medida: 4.727 MB).
- Pesos: 4,26 GB en FP16; el repo completo ocupa 4,3 GB.
- Despliegue: runtime propio de nnopt (binario Android precompilado y kernels OpenCL) desplegado por adb con `fetch.sh` y `deploy.sh`; no se soportan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 9,1 s por acción de 49 tokens; carga en 2,81 s; time to first token de 8,15 s.
- No está pensado para GPUs de escritorio (A100, H100, RTX 4090); no se proporcionan datos para esos entornos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnopt-dev/GUI-Owl-1.5-2B-Instruct-OpenCL | 2B | No disponible | Agente GUI en dispositivo (OpenCL, FP16) | MIT | Hugging Face, runtime propio para Android |
| mPLUG/GUI-Owl-1.5-2B-Instruct | 2B | No disponible | Agente GUI image-text-to-text (modelo base) | No disponible en la información | Hugging Face |
| Otros agentes GUI de 2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Alcance restringido: un solo paso, una sola captura y un solo turno; no maneja historial de acciones ni tareas multi-paso.
- Solo inglés: las instrucciones y el prompt deben estar en inglés.
- Riesgo de alucinación en coordenadas: aunque el acuerdo con el original es del 99,5 % en el siguiente token, la coincidencia exacta de la acción es del 91 %, por lo que un 9 % de las acciones puede diferir del modelo de referencia.
- Requiere hardware específico: driver OpenCL 3.0 con `cl_khr_fp16` en GPU Adreno; no es ejecutable en GPUs de escritorio ni en CUDA.
- Decodificación greedy únicamente, sin muestreo ni técnicas de aceleración como decodificación especulativa.
- La licencia MIT del port cubre el trabajo de nnopt; los términos del modelo base mPLUG/GUI-Owl-1.5-2B-Instruct no se detallan en la información disponible y deben verificarse antes de uso comercial.
- El runtime y los kernels son propios y no cuentan con el ecosistema de herramientas de vLLM, llama.cpp u Ollama.
- El modelo está construido sobre Qwen3-VL, por lo que hereda los sesgos y limitaciones del modelo base, no detallados en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/GUI-Owl-1.5-2B-Instruct-OpenCL
- Modelo base: https://huggingface.co/mPLUG/GUI-Owl-1.5-2B-Instruct
- Código del modelo original (MobileAgent): https://github.com/X-PLUG/MobileAgent
- Sitio de nnopt: https://nnopt.dev
- Carpeta del port: https://huggingface.co/nnopt-dev/GUI-Owl-1.5-2B-Instruct-OpenCL/tree/main/sm8850-gpu-fp16
- Muestras de demostración: https://huggingface.co/nnopt-dev/GUI-Owl-1.5-2B-Instruct-OpenCL/tree/main/sm8850-gpu-fp16/demo/samples

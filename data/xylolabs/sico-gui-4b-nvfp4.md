# Xylolabs/Sico-GUI-4B-NVFP4

## Resumen

Sico-GUI-4B-NVFP4 es una versión cuantizada a NVFP4 del modelo multimodal microsoft/Sico-GUI-4B, un agente GUI para Android desarrollado por Microsoft dentro del proyecto Sico. El modelo observa la pantalla del teléfono mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Está afinado a partir de Qwen3.5-4B mediante siete rondas de "Data–Model Co-Evolution", un bucle cerrado en el que las trayectorias del agente alimentan la siguiente ronda de datos de entrenamiento.

La versión publicada por Xylolabs aplica cuantización NVFP4 (formato de punto flotante de 4 bits de NVIDIA) con la herramienta ModelOpt, reduciendo el checkpoint a 3,95 GB en modos W4A16 y W4A4. El modelo conserva la licencia MIT del checkpoint original y está pensado para despliegue en GPUs NVIDIA con soporte de FP4, como H200 o Blackwell.

Su relevancia radica en dos frentes: por un lado, demuestra un método de co-evolución datos-modelo aplicado a agentes GUI; por otro, ofrece una alternativa de 4 bits que reduce el coste de servir un agente multimodal de 4B parámetros con 262.144 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), basado en Qwen3.5-4B |
| Parametros totales | 4B (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) mediante NVIDIA ModelOpt; etiqueta 8-bit en metadatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 4,0 GB) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un LM multimodal decoder-only que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y emite un bloque de razonamiento seguido de una llamada a herramienta con una acción JSON etiquetada en XML. Se afinó desde Qwen3.5-4B durante octubre y noviembre de 2026 sobre 8 × NVIDIA H20 en 3,4 días repartidos en siete rondas.

El entrenamiento sigue el esquema de Data–Model Co-Evolution: en cada ronda, un modelo más fuerte explora tareas y genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación; a partir de ahí se generan tareas de corrección y cobertura y datos sintéticos de capacidades para la siguiente ronda. La versión NVFP4 de Xylolabs no añade entrenamiento: es una cuantización post-entrenamiento del checkpoint `957a5a8264` con ModelOpt, evaluada frente al BF16 original en una H200.

## Capacidades

- Agente GUI para Android: interpreta capturas de pantalla y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer).
- Razonamiento multimodal imagen-texto: genera un bloque de razonamiento y un resumen de paso antes de la acción.
- Tool calling / function calling: la salida es una llamada a herramienta con acción JSON etiquetada en XML.
- Ejecución de tareas multi-paso de extremo a extremo con memoria de pasos previos.
- Contexto largo de hasta 262.144 tokens en el modelo base.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: sí, mediante bloque de razonamiento previo a la acción.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de usuario sobre emuladores o dispositivos reales emitiendo acciones tap/type/scroll, útil para pipelines de QA que hoy se escriben con scripts frágiles.
- Asistentes de accesibilidad en móvil: dado que traduce capturas en acciones concretas, puede servir como capa de control por voz o texto para usuarios con dificultades motoras.
- RPA móvil en empresas: tareas repetitivas como rellenar formularios, consultar estados o navegar menús en apps internas sin API.
- Agentes de atención al cliente sobre apps nativas: el modelo puede completar gestiones dentro de una app bancaria o de reservas a partir de una instrucción en lenguaje natural.
- Investigación en agentes GUI: el checkpoint y el harness público permiten reproducir evaluaciones en AndroidWorld y estudiar co-evolución datos-modelo.
- Despliegue en producción con VRAM limitada: la versión NVFP4 (3,95 GB) permite servir el agente en GPUs con soporte FP4 reduciendo huella frente al BF16.
- Generación de datos de trayectorias: usar el agente para recolectar interacciones que alimenten el SMG de una app propia.

## Benchmarks y rendimiento

Evaluación de la cuantización NVFP4 frente al BF16 de microsoft/Sico-GUI-4B en una NVIDIA H200, sobre 159 fragmentos de 512 tokens en WikiText-2, chat en inglés y prosa reservada:

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 3,95 GB | 0,03958 | 0,05949 | 0,04608 | 0,04839 | 90,77% | 6/7 |
| Xylolabs NVFP4 (W4A4) | 3,95 GB | 0,11298 | 0,13904 | 0,11826 | 0,12343 | 84,62% | 6/7 |

Evaluación del modelo base en AndroidWorld (116 tareas), tasa de éxito en %:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Δ |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |

Los resultados de Sico-GUI-4B y Sico-GUI-9B no aparecen completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,95 GB de pesos en NVFP4; el total en GPU depende de KV cache y overhead de vLLM (no disponible en la información proporcionada).
- GPU recomendadas: NVIDIA H200 (usada en la evaluación de precisión) y GPUs con soporte nativo de FP4 (familia Blackwell). No se garantiza funcionamiento en GPUs sin soporte FP4.
- Cabe en GPU consumer: no confirmado; las RTX 40/50 no soportan NVFP4 de forma nativa y el backend `modelopt_fp4` de vLLM está orientado a GPUs de datacenter.
- Opciones de despliegue: `vllm serve Xylolabs/Sico-GUI-4B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-4B-NVFP4 (este) | 4B | 262.144 (base) | MIT | Hugging Face | Cuantizado NVFP4, requiere vLLM con `modelopt_fp4` |
| microsoft/Sico-GUI-4B | 4B | 262.144 | MIT | Hugging Face | Referencia BF16, mayor precisión, mayor huella |
| microsoft/Sico-GUI-2B | 2B | no disponible | MIT | Hugging Face | Menor tamaño, 41,1% en AndroidWorld |
| microsoft/Sico-GUI-9B | 9B | no disponible | MIT | Hugging Face | Mayor tamaño, resultados no disponibles |

## Limitaciones y advertencias

- La cuantización NVFP4 introduce divergencia respecto al BF16: Mean KL de 0,048 en W4A16 y 0,123 en W4A4, con Top-1 de 90,77% y 84,62% respectivamente.
- El modo W4A4 degrada más la fidelidad que W4A16; para tareas sensibles conviene validar el impacto en éxito de tarea antes de producción.
- El modelo está especializado en GUI Android; su uso fuera de ese dominio no está validado.
- Riesgo de alucinación en la generación de acciones: una acción incorrecta puede provocar cambios no deseados en el dispositivo, por lo que se recomienda sandbox o confirmación humana en flujos críticos.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingüe.
- Licencia MIT sin restricciones comerciales conocidas, pero el uso de NVFP4 puede requerir GPUs NVIDIA compatibles, lo que condiciona el despliegue.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- El alcance del recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Sico-GUI-4B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Sico-GUI-4B-NVFP4/blob/main/accuracy-by-size.csv

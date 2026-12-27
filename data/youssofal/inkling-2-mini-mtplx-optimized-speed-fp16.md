# Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed-FP16

## Resumen
Inkling-2-Mini-MTPLX-Optimized-Speed-FP16 es un paquete cuantizado del modelo Inkling-2-Mini de Thinking Machines Lab, publicado por el usuario Youssofal y adaptado para ejecutarse en Macs con Apple Silicon (M1 y M2) mediante la librería MTPLX. El modelo original es un Mixture-of-Experts de 26.400 millones de parámetros totales, de los que 3.400 millones se activan por token, con una ventana de contexto de hasta 1.048.576 tokens y un cabezal de borrador propio para decodificación especulativa (MTP).

Esta variante concreta es el paquete intermedio de tres disponibles: 17,24 GB de descarga con visión incluida, cuantización NVFP4 (4 bits) en los expertos salvo una capa en MXFP8, y 8 bits en atención, salida y tabla de vocabulario. Su relevancia radica en que permite ejecutar localmente en un Mac un modelo de la familia Inkling 2 con capacidades de agente, tool calling y codificación, integrándose con herramientas como Claude Code, Codex, OpenCode, Pi y Hermes.

Requiere MTPLX 2.13 o posterior (recomendado 3.2 en M1-M4) y macOS 14 o superior. El modelo base está liberado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con decodificacion especulativa (multi-token prediction, MTP) y vision; formato de pesos MLX |
| Parametros totales | 26.400 millones (modelo base) |
| Parametros activos | 3.400 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens (segun memoria disponible: 135.168 en 32 GB, 716.800 en 64 GB, 1.048.576 en 96 GB o mas) |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos (20 de 24 capas tal cual; 3 convertidas desde MXFP8; capa 20 en MXFP8); atencion, salida y tabla de vocabulario en 8 bits; Hadamard |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / MLX (libreria mtplx) |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde a un modelo Mixture-of-Experts de 26.400 millones de parametros con 3.400 millones activos por token, propia de Thinking Machines Lab. Incluye un cabezal de soporte de borrador para multi-token prediction, que MTPLX aprovecha para aplicar decodificacion especulativa en hardware Apple Silicon (M1 y M2). El paquete que nos ocupa aplica cuantizacion NVFP4 a los expertos (4 bits), con tres capas reconvertidas desde el formato MXFP8 de 8 bits original y la capa 20 mantenida en MXFP8; la atencion, la proyeccion de salida y la tabla de vocabulario se mantienen en 8 bits. Segun la model card, la divergencia KL media frente a los pesos oficiales es de 0,0155 y la coincidencia top-1 (probabilidad de que la siguiente palabra mas probable coincida) es del 96,1 %.

MTPLX es el proyecto que llevo MTP a Mac y este paquete forma parte de una familia de tres (Bare Speed FP16, Optimized Speed FP16 y Optimized Quality FP16), diferenciados por el nivel de cuantizacion y el equilibrio entre velocidad y calidad. No se dispone de detalles sobre el dataset de entrenamiento, numero de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional con soporte de modo de razonamiento (tags de pensamiento internas).
- Generacion de codigo y resolucion de tareas de programacion.
- Capacidades de vision: procesamiento de imagen y texto (pipeline `image-text-to-text`), incluyendo lectura de texto y numeros de capturas de pantalla.
- Soporte de tool calling y function calling.
- Soporte de agentes y razonamiento en multiples pasos.
- Integracion con flujos de trabajo de agentes de codigo (Claude Code, Codex, OpenCode, Pi, Hermes).
- Decodificacion especulativa mediante multi-token prediction (MTP).
- Capacidades multilingues: no disponibles.
- Vision y comprension de imagenes (segun pipeline tag y la model card).

## Casos de uso
- Desarrollo de codigo local en Mac: el paquete se integra directamente con Claude Code, Codex, OpenCode, Pi y Hermes mediante `mtplx start`, permitiendo a desarrolladores con un MacBook Pro M1/M2 de 32 GB o mas ejecutar un agente de codificacion completamente local sin conexion a la nube.
- Agentes de programacion automatizados: gracias al soporte de tool calling y a la decodificacion especulativa, puede ejecutar tareas multi-paso (leer ficheros, ejecutar comandos, iterar sobre errores) en un flujo agente con baja latencia en hardware local.
- Automatizacion de servicios de API locales: `mtplx serve` expone endpoints compatibles con las APIs de OpenAI y Anthropic en `127.0.0.1:8000`, permitiendo conectarlo a herramientas existentes que esperen esos formatos.
- Analisis de capturas de pantalla y documentos: el pipeline `image-text-to-text` permite extraer texto y numeros de imagenes (por ejemplo, logs de error o paneles de CI), tarea verificada en la model card sobre una captura de un test fallido.
- Conversaciones de contexto muy largo (codigo base extenso o documentacion completa): con 716.800 tokens de ventana maxima en Macs de 64 GB, se pueden analizar repositorios o corpus completos sin fragmentacion agresiva.
- Prototipado rapido offline: desarrolladores en entornos sin acceso a red pueden probar agentes conversacionales y pipelines de codigo asistido en su propio portatil, dado que toda la ejecucion es local.
- Integracion en pipelines de revision de codigo: gracias a su capacidad de razonamiento de multiples pasos, puede actuar como revisor de pull requests locales que combina el diff con el contexto del repositorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si reporta metricas de calidad frente a los pesos oficiales de Thinking Machines (evaluadas en 256 posiciones tras un prompt de 4.142 tokens, sobre la ruta de codigo de M1/M2):

| Paquete | Descarga | Expertos | Atencion/salida/vocab | KL media | Top-1 coincidente |
|---|---:|---|---|---:|---:|
| Bare Speed FP16 | 16,02 GB | 4-bit (NVFP4) | 4-bit | 0,0292 | 94,1% |
| Optimized Speed FP16 (este) | 17,24 GB | 4-bit (NVFP4), 1 capa 8-bit (MXFP8) | 8-bit | 0,0155 | 96,1% |
| Optimized Quality FP16 | 20,19 GB | Tal cual publicados (4-bit, ultimas 4 capas 8-bit) | 16-bit | 0,0174 | 95,7% |

Segun la model card, este paquete supero 6 de 6 pruebas de codigo pequenas el 22 de noviembre de 2026 y leyo nombre y numeros de un test fallido en una captura de pantalla. Las medidas se realizaron antes de un ajuste adicional de atencion y salida en Bare Speed y Optimized Speed.

## Requisitos de hardware
- Memoria: 32 GB de memoria unificada o mas en Mac con Apple Silicon (M1 o M2); la tabla de la model card indica 32 GB como minimo, 24 GB como ajuste apretado.
- No hay VRAM dedicada; se trata de memoria unificada de los Macs M1/M2.
- Chips objetivo: M1, M1 Max, M1 Ultra, M2, M2 Max, M2 Ultra (MacBook Pro, Mac Studio).
- Tamano de descarga del paquete: 17,24 GB (tamano del repositorio: 33,8 GB).
- Sistema: macOS 14 o superior.
- Runtime: MTPLX 2.13 o posterior (recomendado 3.2 en M1 a M4 por problemas de lectura de prompts en 3.0 y 3.1); instalacion via Homebrew (`brew install youssofal/mtplx/mtplx`) o `pip install mtplx`.
- Longitud maxima de conversacion segun memoria: 135.168 tokens en 32 GB, 716.800 en 64 GB, 1.048.576 en 96 GB o mas.
- Latencia y throughput: no se han medido M1 ni M2 con este paquete; la model card indica que un M1 o M2 sera mas lento que el M5 Max utilizado como referencia en la variante BF16.
- Opciones de despliegue: aplicacion MTPLX, CLI `mtplx start` o `mtplx serve` (APIs compatibles con OpenAI y Anthropic).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Optimized Speed FP16 (este) | 26,4 B | 3,4 B | Hasta 1.048.576 tokens segun memoria | Apache 2.0 | Hugging Face |
| Bare Speed FP16 (misma familia) | 26,4 B | 3,4 B | Hasta 1.048.576 tokens segun memoria | Apache 2.0 | Hugging Face; 16,02 GB; cuantizacion mas agresiva (4-bit en atencion/salida); KL 0,0292 |
| Optimized Quality FP16 (misma familia) | 26,4 B | 3,4 B | Hasta 1.048.576 tokens segun memoria | Apache 2.0 | Hugging Face; 20,19 GB; atencion/salida en 16-bit; KL 0,0174 |
| Qwen 4 35B-A3B (referenciado en la model card) | No disponible | No disponible | No disponible | No disponible | Hugging Face; sugerido para Macs de 36 GB o mas antes que Inkling |

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la model card no reporta tasas especificas. La cifra de coincidencia top-1 del 96,1 % indica que aproximadamente 1 de cada 25 tokens difiere del modelo oficial.
- Contexto: la ventana efectiva depende de la memoria disponible (135.168 tokens en 32 GB), muy inferior al maximo de 1.048.576 tokens.
- Idiomas: no se ha documentado la lista de idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las condiciones estandar del modelo base.
- Caveat importante: el repositorio es un tercero (Youssofal) no el de Thinking Machines Lab; es un paquete de terceros sobre el modelo oficial.
- Requiere compatiblemente MTPLX 2.13 o superior; las versiones 3.0 y 3.1 podrian leer un prompt de forma ligeramente incorrecta en M1 a M4.
- No hay datos medidos de rendimiento en M1/M2 para este paquete; las expectativas deben calibrarse por debajo de un M5 Max.
- Uso: pensado para macOS 14+ con Apple Silicon; no esta orientado a GPUs NVIDIA ni a despliegue en servidores estandar.

## Enlaces
- [Hugging Face: Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed-FP16](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed-FP16)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [MTPLX](https://mtplx.com)
- [MTPLX: pagina del modelo](https://mtplx.com/models/inkling-2-mini/)
- [MTPLX: comparativa](https://mtplx.com/compare/)
- [Pack Bare Speed FP16](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16)
- [Pack Optimized Quality FP16](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality-FP16)
- [Pack Bare Speed](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed)
- [Pack Optimized Speed](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed)
- [Pack Optimized Quality](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality)
- [Pack Qwen 4 35B-A3B](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16)
- [Pack MiMo V2.6 Qwen 9B](https://huggingface.co/Youssofal/MiMo-V2.6-Qwen-9B-MTPLX-Optimized-Speed)
- [Pack Qwen 3.5 9B FP16](https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16)

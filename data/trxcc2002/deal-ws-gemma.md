# trxcc2002/DEAL-WS-Gemma

## Resumen

DEAL-WS-Gemma es un ajuste fino del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario trxcc2002, orientado a tareas de asistencia en entornos de trabajo (workspace assistance) mediante agentes. El modelo se ha entrenado con el método Self-Rewarded Exploration (SRE), descrito en el articulo arXiv:2611.35765, sobre el flujo de tareas online DEAL-WS, compuesto por 2.000 tareas de despliegue y 200 tareas de evaluacion retenidas. El checkpoint publicado corresponde al ultimo estado tras un unico pase de despliegue online.

La propuesta central es el aprendizaje continuo en tiempo de despliegue: el agente ejecuta un intento real por tarea y recibe una unica retroalimentacion de resultado, a partir de la cual genera rollouts internos adicionales y actualiza sus parametros mediante GRPO interno, sin exponer la senal externa a los candidatos internos. Esto lo diferencia de los ajustes finos convencionales, que requieren conjuntos de datos etiquetados offline.

El modelo conserva la naturaleza multimodal image-text-to-text de la base, con una ventana de contexto de 64K tokens y una salida maxima de 8K tokens. Su relevancia actual radica en que demuestra una via practica para que agentes desplegados en produccion mejoren a partir de su propia experiencia, con ganancias medibles tanto en el benchmark interno como en benchmarks fuera de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base google/gemma-4-E4B-it |
| Parametros totales | 7.518.069.034 |
| Parametros activos | no disponible |
| Longitud de contexto | 64K tokens |
| Salida maxima | 8K tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (incluye tokenizer, chat template y configs de modelo/procesador) |
| Tamano del repositorio | 15,1 GB |
| Metodo de entrenamiento | Self-Rewarded Exploration (SRE) con GRPO interno |
| Dataset de despliegue | trxcc2002/DEAL-WS (2.000 tareas online, 200 retenidas) |
| Fecha de creacion | 2026-11-23 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Gemma 4 E4B IT, un transformer multimodal capaz de procesar imagenes y texto. Sobre esta base se aplica un proceso de aprendizaje continuo en tiempo de despliegue: el agente ejecuta una unica tentativa real por tarea a traves del arnes nanobot y recibe una retroalimentacion externa de resultado F_t = (u_t, c_t). A partir de ahi, SRE expande K = 7 rollouts adicionales en copias aisladas del snapshot inicial de la tarea y utiliza el modelo inicial congelado para construir una rubrica ancorada en la retroalimentacion, puntuando los candidatos internos con puertas duras deterministicas sobre el formato del entregable.

La actualizacion de parametros se realiza mediante GRPO solo con senales internas, sin exponer la retroalimentacion externa a los candidatos. El entrenamiento se llevo a cabo sobre el flujo DEAL-WS (Workspace Assistance) en un unico pase online. El paquete publicado incluye los pesos completos en safetensors, el tokenizer, la plantilla de chat y las configuraciones, con un manifiesto RELEASE-MANIFEST.json que registra sumas SHA-256; el estado del optimizador no se incluye. El trabajo esta respaldado por el Shanghai Artificial Intelligence Laboratory.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) heredado de Gemma 4 E4B IT.
- Ejecucion de tareas de asistencia en entornos de trabajo con entregables verificables (documentos, operaciones, registros, desarrollo y produccion).
- Aprendizaje a partir de retroalimentacion unica de resultado en despliegue, con exploracion auto-recompensada.
- Soporte de agentes y razonamiento multi-paso a traves del arnes nanobot.
- Capacidades de tool calling y function calling heredadas de la base (no detalladas en la model card).
- Ventana de contexto de 64K tokens para tareas con mucho contexto documental.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de oficina y gestion documental: el modelo puede ejecutar tareas de workspace assistance (operaciones, logistica, resolucion, desarrollo y produccion) generando entregables estructurados, gracias a su entrenamiento especifico sobre el flujo DEAL-WS.
- Agentes que aprenden de su propia experiencia en produccion: el metodo SRE permite que un agente desplegado mejore a partir de una unica senal de resultado por tarea, util en entornos donde no hay conjuntos etiquetados disponibles.
- Evaluacion y reproduccion de investigacion en aprendizaje continuo: el repositorio incluye scripts para servir el modelo con SGLang y reproducir la evaluacion de 200 tareas retenidas, lo que lo hace adecuado como referencia experimental.
- Asistencia en pipelines de desarrollo con contexto largo: con 64K tokens de contexto puede manejar repositorios, registros de operaciones y documentacion extensa en tareas de desarrollo y produccion.
- Procesamiento de entradas multimodales: al ser image-text-to-text, puede emplearse en tareas que combinen capturas de pantalla, diagramas o documentos escaneados con instrucciones textuales.
- Entrenamiento por refuerzo con recompensas internas: sirve como punto de partida para experimentos de GRPO y exploracion auto-recompensada en dominios de agentes.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia apache-2.0 facilita su integracion en productos comerciales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test retenido de 200 tareas DEAL-WS (ID), los benchmarks fuera de distribucion PinchBench y ClawGym-Bench, y 7 benchmarks de capacidad general:

| Metodo | Ganancia online | Ops. | Log. | Res. | Dev. | Prod. | DEAL-WS Avg. (ID) | PinchBench (OOD) | ClawGym-Bench (OOD) | Cap. general |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (Gemma4-E4B-IT) | 0,00 | 48,52 | 44,78 | 38,34 | 37,02 | 32,55 | 40,24 | 55,11 | 46,61 | 52,91 |
| EvoSkill | -6,50 | 47,58 | 49,22 | 35,35 | 38,61 | 33,74 | 40,90 | 50,87 | 46,86 | no disponible |
| CASCADE | +0,92 | 52,50 | 51,08 | 32,70 | 54,84 | 36,84 | 45,59 | 56,18 | 46,26 | no disponible |
| REINFORCE++ | -0,44 | 42,32 | 44,27 | 41,36 | 61,31 | 33,42 | 44,54 | 57,99 | 47,44 | 52,98 |
| DEAL-WS-Gemma (SRE) | +4,54 | 49,22 | 51,67 | 45,61 | 50,69 | 36,90 | 46,81 | 59,54 | 50,27 | 52,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 7.518 millones de parametros, en precision completa (fp16) se requieren aproximadamente 15 GB de VRAM; en cuantizacion de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para inferencia en precision completa y servicio con SGLang; RTX 4090 (24 GB) suficiente para fp16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en fp16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: el autor documenta el servicio con SGLang (scripts/serve_frozen_model.sh); al ser un modelo transformers con safetensors, es compatible con vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DEAL-WS Avg. (ID) | PinchBench (OOD) | Licencia |
|---|---|---|---|---|---|
| DEAL-WS-Gemma (SRE) | 7.518 M | 64K | 46,81 | 59,54 | apache-2.0 |
| Gemma4-E4B-IT (base) | no disponible | no disponible | 40,24 | 55,11 | no disponible |
| CASCADE | no disponible | no disponible | 45,59 | 56,18 | no disponible |
| REINFORCE++ | no disponible | no disponible | 44,54 | 57,99 | no disponible |

Los metodos comparados (EvoSkill, CASCADE, REINFORCE++) son tecnicas de ajuste aplicadas sobre la misma base, no modelos independientes; la model card no detalla sus tamanos ni contextos.

## Limitaciones y advertencias

- El modelo se ha entrenado sobre un flujo especifico de tareas (DEAL-WS); su rendimiento fuera de ese dominio puede degradarse, aunque los benchmarks OOD muestran mejoras.
- El checkpoint corresponde a un unico pase de despliegue online; no se documenta estabilidad a largo plazo ni riesgo de olvido catastrofico.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de fidelidad factual.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue optimo.
- La licencia apache-2.0 permite uso comercial, pero las condiciones de la base Gemma 4 deben verificarse por separado.
- El modelo requiere el arnes nanobot y scripts especificos para reproducir la evaluacion; no es un modelo de proposito general listo para usar sin infraestructura adicional.
- El estado del optimizador no se incluye, lo que limita la reanudacion exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/trxcc2002/DEAL-WS-Gemma
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper: https://arxiv.org/abs/2611.35765
- PDF del paper: https://arxiv.org/pdf/2611.35765
- Codigo: https://github.com/trxcc/SRE
- Coleccion HF: https://huggingface.co/collections/trxcc2002/sre-deal
- Dataset DEAL-WS: https://huggingface.co/datasets/trxcc2002/DEAL-WS
- Dataset DEAL-RS: https://huggingface.co/datasets/trxcc2002/DEAL-RS
- Checkpoint DEAL-RS-Gemma: https://huggingface.co/trxcc2002/DEAL-RS-Gemma
- Checkpoint DEAL-RS-Qwen: https://huggingface.co/trxcc2002/DEAL-RS-Qwen
- Checkpoint DEAL-WS-Qwen: https://huggingface.co/trxcc2002/DEAL-WS-Qwen

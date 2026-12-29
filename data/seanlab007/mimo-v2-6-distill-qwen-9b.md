# seanlab007/MiMo-V2.6-Distill-Qwen-9B

## Resumen

MiMo-V2.6-Distill-Qwen-9B es un modelo de 9.400 millones de parámetros desarrollado por Xiaomi MiMo mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo. Está diseñado para tareas agénticas: código, tareas generales de agente, programación visual y ciberseguridad. La ficha describe el checkpoint SFT publicado como punto de partida para investigación abierta en aprendizaje por refuerzo agéntico.

El modelo emplea una arquitectura basada en Qwen3.5 (transformer con soporte multimodal image-text-to-text) y se distribuye en formato safetensors, con tokenizador y plantilla de chat MiMo v2.6 incluidas. Su relevancia reside en el salto de calidad sobre el modelo base en benchmarks agénticos: en SWE Pro pasa de 32,0 a 44,6 (avg@3), y en Terminal Bench 2.1 de 27,0 a 37,1 (avg@1).

La información del repositorio procede de un espejo no oficial (seanlab007) del checkpoint original de XiaomiMiMo; los pesos no se han modificado y la licencia aplicable es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (familia qwen3_5), multimodal image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se somete a ajuste supervisado (SFT) sobre datos generados por MiMo, con mezcla ponderada de 77,4B tokens totales, de los cuales 27,2B son tokens con pérdida (loss-bearing). La composición del dataset: código 23,2B (29,9%), ciberseguridad 11,0B (14,2%), general 22,0B (28,5%) y visual 21,2B (27,4%). No se especifica el uso de RLHF o DPO en el checkpoint SFT; el modelo se presenta como base para investigación en RL agéntico.

La arquitectura es de tipo transformer con capacidades multimodales de entrada (image-text-to-text) y soporte de modo de razonamiento explícito mediante "etiquetas think", activable con `enable_thinking` en la plantilla de chat. El checkpoint incluye tokenizador y plantilla de chat MiMo v2.6, y está pensado para servirse con SGLang con parser de razonamiento `mimo`.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento explícito (etiquetas think) activable por parámetro.
- Programación y tareas de ingeniería de software, incluyendo resolución de problemas sobre repositorios (SWE Verified, SWE Pro).
- Tareas agénticas generales: automatización, uso de terminal, orquestación de herramientas (Toolathlon, Terminal Bench, AutomationBench, JobBench, OfficeQA).
- Soporte de tool calling y function calling en flujos agénticos multi-paso.
- Capacidades multimodales de entrada: proceso de imagen y texto para programación visual (MiMo Visual Coding).
- Tareas de ciberseguridad evaluadas en MiMo Cyber.
- Conversación multi-turno con plantilla de chat específica MiMo v2.6.
- Idiomas soportados: no disponibles en la información proporcionada.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede analizar código, reproducir errores y generar parches, gracias a su mejora en SWE Pro (44,6 frente a 32,0 del base) y a su ventana de razonamiento explícita.
- Asistentes de terminal y automatización de operaciones: con 37,1 en Terminal Bench 2.1, es adecuado para agentes que ejecutan comandos y depuran entornos de desarrollo.
- Orquestación de herramientas en pipelines internos: su puntuación en Toolathlon-Verified (35,2) y AutomationBench (30,3) lo hace apto para agentes que encadenan llamadas a APIs y herramientas.
- Programación visual: modelos image-text-to-text permiten generar o depurar código a partir de capturas de pantalla o diagramas de interfaz, con 64,0 en MiMo Visual Coding.
- Automatización de tareas de oficina y análisis documental: 19,5 en OfficeQA y 18,3 en JobBench lo posicionan para flujos de extracción y gestión documental asistida.
- Investigación en RL agéntico: publicado como checkpoint SFT de partida para entrenar políticas con refuerzo sobre tareas de código y agentes.
- Evaluación de ciberseguridad defensiva: capacidades en MiMo Cyber (31,3) útiles para análisis de vulnerabilidades y tareas controladas de seguridad.

## Benchmarks y rendimiento

Resultados reportados en el informe técnico de MiMo-V2.6 para el checkpoint SFT:

| Dominio | Benchmark | Métrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---:|---:|
| Código | SWE Verified | avg@3 | 60,0 | 61,1 |
| Código | SWE Pro | avg@3 | 32,0 | 44,6 |
| Código | MiMo Code (mini)† | avg@3 | 19,5 | 51,6 |
| Ciber | MiMo Cyber (mini)† | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini)† | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini)† | avg@1 | 61,7 | 64,0 |

† Conjuntos de evaluación internos. No se han publicado resultados de benchmarks públicos adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,41B parámetros, en FP16/BF16 se requiere aproximadamente 18-20 GB de VRAM, y en cuantizaciones de 4-8 bits el rango esperado sería de 5-10 GB (estimación orientativa, no confirmada en la fuente).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; por tamaño, sería esperable en GPUs de 24 GB (RTX 3090/4090) en cuantización, pero no se confirma.
- Opciones de despliegue: el autor recomienda SGLang con soporte Qwen3.5 y parser de razonamiento `mimo`; se desconoce soporte oficial en vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B | 9,41B | No disponible | SWE Pro 44,6; Terminal Bench 2.1 37,1 | MIT | Hugging Face (original XiaomiMiMo y espejo seanlab007) |
| Qwen3.5-9B (base) | ~9B (según base_model) | No disponible | SWE Pro 32,0; Terminal Bench 2.1 27,0 | No disponible en la ficha | Hugging Face (Qwen/Qwen3.5-9B) |
| Otros modelos agénticos de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de 9B con perfil agéntico multimodal en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint SFT, no un modelo final ajustado con RL; su rendimiento puede mejorar con entrenamiento posterior, pero tal cual está pensado como base de investigación.
- Riesgo de alucinación inherente a modelos generativos y a tareas agénticas con ejecución de herramientas; se requiere supervisión humana en acciones de riesgo.
- El modo de razonamiento (etiquetas think) debe activarse explícitamente con `enable_thinking: True`; su comportamiento con razonamiento desactivado no está documentado.
- No se especifican idiomas soportados ni longitud de contexto; ambos son datos críticos para producción y deben verificarse en el repo original.
- La licencia MIT del espejo debe contrastarse con las condiciones del repositorio original XiaomiMiMo; la model card incluye restricciones de uso (prohibición de usos ilícitos, militares, ciberataques maliciosos, ejecución autónoma de acciones de alto riesgo sin supervisión) que son recordatorios informativos y no modifican la licencia.
- El espejo tiene 0 descargas y 0 likes; su procedencia es no oficial y debe validarse el commit (`4ebd5043501b335f24e4968767f3995ab43e60a4`) frente al repositorio original.
- Los benchmarks marcados con † son conjuntos internos de MiMo, no verificables de forma independiente.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/seanlab007/MiMo-V2.6-Distill-Qwen-9B
- Repositorio original (XiaomiMiMo): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint RL relacionado: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Documentación de SGLang: https://docs.sglang.io/get_started/install.html
- Sitio de Xiaomi MiMo: https://mimo.xiaomi.com/
- Contacto legal: mimo-legal@xiaomi.com

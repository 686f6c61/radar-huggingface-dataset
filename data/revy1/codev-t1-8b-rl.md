# revy1/CodeV-T1-8B-RL

## Resumen

CodeV-T1-8B-RL es un checkpoint de ajuste fino del modelo Qwen/Qwen3-8B, desarrollado por el usuario revy1 en el marco del trabajo QiMeng-CodeV-T1: Training EDA-Interactive Models for Multi-Task RTL Design (ICLR 2027). Su propósito es especializar un modelo de lenguaje generalista en tareas de diseño RTL (Verilog), cubriendo generación multi-tarea, completado de código, optimización (lint y PPA) e invocación autónoma de herramientas EDA con revisión guiada por retroalimentación.

El modelo parte de la arquitectura y el tamaño de Qwen3-8B (8.000 millones de parámetros, transformer denso con modo de razonamiento) y aplica una etapa de aprendizaje por refuerzo PAPO multi-tarea durante 729 pasos, con 7.000 muestras funcionales y 1.000 de optimización. Se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 16,4 GB.

Es relevante porque aborda un nicho poco cubierto por los LLM generalistas: el flujo de trabajo real de diseño de hardware, donde el modelo no solo genera Verilog, sino que interactúa con herramientas EDA y corrige sus propios errores a partir del feedback de compilación y simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8B (modelo base Qwen/Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con soporte nativo de modo de razonamiento mediante etiquetas think. Sobre esa base se aplica una etapa de aprendizaje por refuerzo multi-tarea denominada PAPO, ejecutada durante 729 pasos con un conjunto de 7.000 muestras funcionales y 1.000 de optimización. El pipeline de RL está orientado a interacción con entornos EDA: el modelo aprende a invocar herramientas, interpretar su salida y revisar el código RTL generado en función de esa retroalimentación.

La innovación principal es el entrenamiento "EDA-interactive": en lugar de limitarse a la generación de código a partir de un prompt, el modelo se entrena para cerrar el bucle con compiladores y simuladores (lint, análisis PPA, simulación funcional), lo que permite revisiones iterativas del diseño. No se documentan en la información disponible detalles sobre la composición exacta del dataset, el uso de RLHF/DPO adicional o técnicas de decodificación especulativa.

## Capacidades

- Generación multi-tarea de RTL en Verilog.
- Completado de código (code completion) para ficheros Verilog.
- Optimización de diseño: lint y métricas PPA (potencia, rendimiento, área).
- Invocación autónoma de herramientas EDA (tool calling orientado a compiladores y simuladores).
- Revisión guiada por retroalimentación: el modelo corrige su salida a partir de la respuesta de las herramientas.
- Modo de razonamiento heredado de Qwen3 (etiquetas think).
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Generación de módulos Verilog a partir de especificaciones en lenguaje natural: el modelo produce RTL funcional para bloques como contadores, FIFOs o máquinas de estados, aprovechando su entrenamiento específico en VerilogEval v2 y RTLLM v2.
- Completado de código en entornos de edición RTL: integrado como asistente en un IDE, completa fragmentos de módulos y testbenches coherentes con el contexto del fichero.
- Optimización automática de diseños existentes: el modelo analiza código Verilog, ejecuta lint y propone refactorizaciones orientadas a reducir área o mejorar temporización (PPA).
- Agente EDA autónomo: el modelo invoca compiladores y simuladores, interpreta errores de compilación o fallos de simulación y regenera el código en un bucle de revisión, reduciendo la intervención manual en tareas de verificación.
- Generación de testbenches y estímulos de simulación: a partir de un módulo RTL, el modelo puede producir bancos de pruebas para validar su comportamiento funcional.
- Integración en pipelines de CI para hardware: como paso de verificación previa, el modelo puede ejecutar lint y simulaciones básicas sobre commits de RTL y señalar regresiones antes de la síntesis.
- Asistencia en documentación técnica de hardware: generar descripciones de módulos, diagramas de temporización textuales o comentarios explicativos a partir del código Verilog.

## Benchmarks y rendimiento

Resultados publicados en la model card (Pass@1 / Pass@5):

| Benchmark | Pass@1 | Pass@5 |
|---|---|---|
| CVDP (N=302) | 44,9 % | 63,2 % |
| VerilogEval v2 CC (N=156) | 75,4 % | 83,3 % |
| VerilogEval v2 SR (N=156) | 75,1 % | 84,6 % |
| RTLLM v2 (N=50, VCS) | 77,6 % | 86,0 % |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): en torno a 16 GB de pesos, más overhead de contexto y KV cache; se recomienda al menos 24 GB de VRAM para uso cómodo.
- Cuantización a 8 bits: aproximadamente 8-9 GB de VRAM; a 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16; en GPUs de 12-16 GB sería necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversión a GGUF), Transformers con safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeV-T1-8B-RL | 8B | No disponible | RTL/Verilog + EDA interactivo | Apache 2.0 | Hugging Face (revy1) |
| Qwen/Qwen3-8B (base) | 8B | No disponible | LLM generalista con razonamiento | Apache 2.0 | Hugging Face (Qwen) |
| CodeV-T1 (variantes del mismo trabajo) | No disponible | No disponible | RTL/Verilog + EDA interactivo | No disponible | Colección Hugging Face de revy1 |

El modelo base Qwen3-8B es el punto de partida directo; CodeV-T1-8B-RL añade especialización en RTL y flujo EDA. No se dispone de datos comparativos de rendimiento frente a otros modelos especializados en Verilog en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: su rendimiento fuera de tareas RTL/EDA no está documentado y probablemente sea inferior al de Qwen3-8B original en dominios generales.
- Riesgo de alucinación en código Verilog: aunque el entrenamiento con feedback EDA reduce errores, no los elimina; se recomienda validar siempre con simulación y síntesis.
- Longitud de contexto no documentada: no se puede garantizar el manejo de ficheros RTL extensos o proyectos completos.
- Idiomas soportados no documentados: el entrenamiento se centra en prompts técnicos en inglés y código Verilog; el soporte multilingüe no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el estado del modelo base Qwen3-8B.
- Repositorio con muy pocas descargas (6) y sin likes: no hay evidencia de validación comunitaria ni de mantenimiento continuado.
- El alcance del recuento de parámetros no está verificado en la información de Hugging Face; el tamaño de 8B se infiere del modelo base declarado.
- Checkpoint de investigación asociado a un paper (ICLR 2027): puede no estar optimizado para producción y carecer de garantías de estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/revy1/CodeV-T1-8B-RL
- Colección CodeV-T1: https://huggingface.co/collections/revy1/codev-t1-6b2531674f1db1e72dff949b
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Paper de referencia: QiMeng-CodeV-T1: Training EDA-Interactive Models for Multi-Task RTL Design (ICLR 2027) — enlace no disponible en la información proporcionada.

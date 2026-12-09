# ponzles/Agentic-Harness-3D-Coder-GGUF

## Resumen

Agentic Harness 3D Coder es un modelo de lenguaje multimodal (texto e imagen) de 27.320 millones de parámetros, publicado por el usuario ponzles en Hugging Face. Se trata de un merge de ocho modelos y adaptadores derivados de Qwen3.8-27B, orientado específicamente a programación agéntica y generación de contenido 3D: escenas de Blender, código Three.js y shaders GLSL. La distribución se realiza en formato GGUF cuantizado con imatrix, pensada para su uso en llama.cpp y LM Studio.

El modelo hereda la arquitectura de Qwen3.8-27B y combina linajes como DaisyRose-27B, ThinkingCap-Qwen3.8-27B, Swift-1.5-Qwen3.8-27b, Terse-Coder-LoRA, 3D-Coder y el adaptador super-adapter de harness-hub. El resultado es un modelo que prioriza el razonamiento multi-paso con tool calling, la generación de código escueto y la producción de geometría y shaders, además de conservar capacidades de visión para interpretar referencias visuales.

Su relevancia actual radica en el nicho: no compite como modelo generalista, sino como herramienta especializada para pipelines de creación 3D asistida por agentes. La licencia Apache 2.0 y la disponibilidad de pesos GGUF facilitan su integración en entornos de producción y en hardware de consumo, aunque el tamaño del repositorio (1.095,7 GB) refleja la gran cantidad de cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); multimodal image-text-to-text |
| Parametros totales | 27.320.697.856 (27,32 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos (base_model_relation: merge) que combina Qwen3.8-27B con siete linajes adicionales: RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b, Shockem/Qwen3.8-27b-Terse-Coder-LoRA, syaikhipin/Qwen3.8-27B-3D-Coder y 3dcodeverse/3dcodeverse-qwen3.8-27b-lora. La arquitectura subyacente es la de Qwen3.8-27B, un transformer denso con capacidades multimodales de entrada imagen-texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en los linajes originales. La model card menciona soporte de decodificación especulativa (etiqueta speculative-decoding y dflash), plantilla de chat propia (chat-template) y un adaptador de harness (harness-adapter), lo que sugiere una integración pensada para flujos agénticos con herramientas externas. Las cuantizaciones GGUF se generaron con imatrix, técnica que mejora la retención de calidad en niveles bajos de precisión.

## Capacidades

- Generación de código en múltiples lenguajes, con énfasis en JavaScript/Three.js, GLSL y scripting para Blender.
- Generación de contenido 3D: escenas, geometría procedural y shaders a partir de descripciones textuales o referencias visuales.
- Razonamiento agéntico multi-paso con soporte de tool calling y function calling.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text), útil para interpretar bocetos o capturas como referencia.
- Modo de razonamiento explícito mediante etiquetas think, heredado de los linajes ThinkingCap y super-adapter.
- Estilo de código escueto (Terse-Coder), orientado a respuestas concisas y directas.
- Conversación multi-turno con plantilla de chat propia.
- Soporte de decodificación especulativa para acelerar la inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de escenas de Blender por comandos: el modelo traduce instrucciones en lenguaje natural a scripts de Python para bpy, creando objetos, materiales e iluminación de forma automatizada en un pipeline de modelado.
- Prototipado de visualizaciones 3D web: genera código Three.js completo (escena, cámara, luces, geometría) que puede insertarse directamente en un frontend, gracias a su especialización en este framework.
- Autoría de shaders GLSL: produce fragment y vertex shaders para efectos visuales, con capacidad de iterar sobre errores de compilación en conversaciones multi-turno.
- Agente de refactorización de código: integrado en un pipeline de CI/CD, emplea tool calling para leer archivos, aplicar parches y ejecutar tests, apoyándose en su estilo de código conciso.
- Asistente de diseño 3D a partir de referencias visuales: al aceptar entrada de imagen, puede analizar un boceto o captura y proponer la geometría o el shader correspondiente.
- Automatización de tareas de software engineering en el editor: con LM Studio o llama.cpp como backend local, actúa como copiloto para tareas de generación y revisión de código sin enviar datos a la nube.
- Generación de assets procedurales en lote: para estudios pequeños que necesitan variaciones de escenas o materiales, el modelo puede producir scripts parametrizados de forma repetible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,32 mil millones de parámetros, una cuantización Q4 requiere aproximadamente 16-18 GB de VRAM; Q5 en torno a 20-22 GB; Q8 alrededor de 29-30 GB; FP16 unos 55 GB. Estas cifras son estimaciones por tamaño y no proceden de la model card.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 y cuantizaciones altas; RTX 4090 (24 GB) para Q4/Q5; RTX 3090 (24 GB) para Q4.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 4080 con cuantizaciones Q4; en GPUs de 16 GB solo con cuantizaciones bajas (Q3 o inferiores) o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, LM Studio (etiquetas explícitas en la model card), y servidores compatibles con endpoints (endpoints_compatible). vLLM y TGI no están confirmados para este formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Agentic Harness 3D Coder | 27,32 B | no disponible | Código agéntico y 3D | Apache 2.0 | GGUF |
| Qwen3.8-27B (base) | 27 B aprox. | no disponible | Generalista multimodal | no disponible | safetensors |
| ThinkingCap-Qwen3.8-27B | 27 B aprox. | no disponible | Razonamiento | no disponible | no disponible |
| Swift-1.5-Qwen3.8-27b | 27 B aprox. | no disponible | Código | no disponible | no disponible |

La comparativa se limita a los linajes declarados en la model card, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Al ser un merge de ocho linajes, el comportamiento puede ser menos predecible que el de un modelo entrenado de forma monolítica; los sesgos de cada componente pueden acumularse.
- Riesgo de alucinación en APIs de Blender, Three.js y GLSL: el modelo puede generar llamadas a funciones inexistentes o parámetros incorrectos que fallen en tiempo de ejecución.
- No hay información sobre la longitud de contexto efectiva ni sobre los idiomas soportados, lo que impide garantizar un rendimiento multilingüe.
- El repositorio ocupa 1.095,7 GB, por lo que la descarga completa es inviable en la mayoría de entornos; conviene seleccionar una única cuantización.
- Aunque la licencia es Apache 2.0, los modelos base y adaptadores pueden arrastrar condiciones adicionales; conviene verificar cada linaje antes de un uso comercial.
- Solo 5 likes y 97.650 descargas en el momento de la consulta: comunidad pequeña, con poca validación independiente.
- El soporte de decodificación especulativa requiere configuración específica en llama.cpp y no está garantizado en todos los backends.
- No se han publicado benchmarks, por lo que las afirmaciones de rendimiento no están respaldadas por métricas verificables.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Agentic-Harness-3D-Coder-GGUF
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.8-27B
- Linaje DaisyRose: https://huggingface.co/RadixArk/DaisyRose-27B
- Super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Terse-Coder-LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- 3D-Coder: https://huggingface.co/syaikhipin/Qwen3.8-27B-3D-Coder
- 3dcodeverse LoRA: https://huggingface.co/3dcodeverse/3dcodeverse-qwen3.8-27b-lora

# Xylolabs/Agent-Venus-35BA3B-EXL3-5.0bpw

## Resumen

Agent-Venus-35BA3B-EXL3-5.0bpw es una cuantización EXL3 de 5,0 bits por peso del modelo multimodal inclusionAI/Agent-Venus-35BA3B, publicada por Xylolabs como formato listo para servidores compatibles con ExLlamaV3 (por ejemplo, TabbyAPI). El modelo base, desarrollado por el Venus Team de Ant Group, es un agente multimodal de arquitectura Mixture-of-Experts (35B parámetros totales, 3B activos) entrenado para el uso de herramientas, ficheros, navegadores y aplicaciones de escritorio, con soporte de visión imagen-texto.

La relevancia de esta variante es práctica: comprime el modelo base en un repositorio de 45,6 GB (24,75 GB de pesos en memoria de GPU) que cabe en tarjetas NVIDIA de 32 GB, manteniendo una divergencia KL media frente a BF16 de 0,0665 y un acierto Top-1 del 92,95 % en la evaluación de Xylolabs. La cuantización conserva la torre de visión y la cabecera MTP, y se acompaña de una tabla de n-gramas de 20,8 GB que se lee de disco y no consume VRAM.

Con licencia Apache-2.0, idiomas inglés y chino, y una ventana de contexto de 32 768 tokens en la configuración de referencia, se presenta como una opción viable para despliegues de agentes computer-use en entornos con GPUs de gama alta de 32 GB (H100/H200 o RTX 5090, entre otras) sin necesidad de infraestructura de 80 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mixture-of-Experts (qwen4_moe) con torre de visión y cabecera MTP |
| Parametros totales | 35B (metadatos Hub de pesos: 12.367.027.840; el nombre del modelo indica 35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 32 768 tokens (configuración de referencia en TabbyAPI) |
| Tipos de cuantizacion | EXL3 5,0 bpw (repo principal); la serie Xylolabs incluye también EXL3 4.0 y 3.0 bpw y cuantizaciones GGUF (Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ4_XS, IQ3_XXS, IQ2_M) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors EXL3 (ExLlamaV3), biblioteca `exllamav3` |

## Arquitectura y entrenamiento

El modelo base, Agent-Venus-35BA3B, es un agente multimodal Mixture-of-Experts (MoE) de la familia qwen4_moe con 35 000 millones de parámetros totales y 3000 millones activos por token. Integra una torre de visión para tareas imagen-texto y una cabecera MTP (Multi-Token Prediction) destinada a la decodificación especulativa; la cuantización EXL3 publicada por Xylolabs conserva ambas. Está entrenado para completar tareas de forma eficiente respetando el alcance de la petición del usuario, lo que conecta su entrenamiento con el objetivo declarado del Venus Team de Ant Group de avanzar en la frontera capacidad-seguridad en inteligencia agéntica eficiente.

Los detalles sobre número total de tokens de entrenamiento, composición del dataset y metodología de ajuste (RLHF/DPO, si procede) no están disponibles en la información proporcionada. La model card y el informe técnico (arXiv:2612.39625) están referenciados en los enlaces, pero su contenido no se ha suministrado. La cuantización EXL3 5.0 bpw se ha evaluado con una divergencia KL media de 0,0665 frente a BF16, un Top-1 del 92,95 % y un indicador de calidad en llamadas a herramientas de 0,2891, según la tabla de precisión publicada por Xylolabs.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada imagen-texto, salida texto).
- Uso de herramientas (tool calling / function calling), con entrenamiento específico para agentes.
- Agentes multi-paso: uso de ficheros, navegadores y aplicaciones de escritorio (computer-use).
- Capacidad de "pensamiento" (thinking) activada por defecto, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Soporte bilingüe inglés y chino.
- Decodificación especulativa mediante la cabecera MTP incluida en la cuantización.
- Integración con la skill Agent-Venus CUA (Computer-Use Agents) para comprobación de herramientas de escritorio y guiones de clic sobre macOS.

## Casos de uso

- Automatización de escritorio: como agente CUA, el modelo puede interpretar capturas de pantalla y emitir acciones (clics, teclas) sobre aplicaciones de macOS y Linux, apoyado en la skill oficial Agent-Venus CUA y en la torre de visión que conserva la cuantización.
- Asistentes de navegador: dada su ventana de 32 768 tokens en la configuración de referencia, puede mantener el historial de una sesión de navegación con múltiples páginas y llamadas a herramientas, lo que reduce la pérdida de contexto en tareas largas.
- Orquestación de llamadas a API en pipelines internos: el modelo está entrenado para tool calling; sirve como planificador que decide qué herramienta invocar, con qué argumentos, y valida la respuesta antes de encadenar el siguiente paso.
- Análisis de documentos con imágenes incrustadas: el pipeline image-text-to-text permite extraer información de capturas de pantalla, tablas o diagramas dentro de flujos de trabajo sobre ficheros locales.
- Atención al cliente asistida por agente: aunque el modelo está orientado a tareas, su soporte de contexto largo y de idiomas en/zh lo hace adecuado para flujos multi-turno en inglés y chino con herramientas de consulta a sistemas internos.
- Prototipado rápido en un servidor con 32 GB de VRAM: al ejecutarse en TabbyAPI con 24,2 GiB a 32 768 tokens y 156 tok/s en una H200, permite poner en marcha un agente completo sin infraestructura de 80 GB.
- Investigación en seguridad de agentes: el objetivo declarado del modelo base (capacidad-seguridad en inteligencia agéntica) y la variante cuantizada permiten reproducir evaluación de comportamiento agéntico con huella reducida.

## Benchmarks y rendimiento

La model card de Xylolabs reporta evaluación de fidelidad frente al modelo en BF16 sobre ocho textos (divergencia KL media, menor es mejor). Los propios benchmarks de tarea del modelo base no aparecen en la información proporcionada.

| Cuantizacion | Pesos en GPU | Tamano repo | Mean KL | Tool calls | Own replies | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q6_K (GGUF) | 29,44 GB | 52,68 GB | 0,0749 | 0,3477 | 0,0320 | 92,74 % |
| Xylolabs Q5_K_M (GGUF) | 26,63 GB | 43,13 GB | 0,0803 | 0,3526 | 0,0390 | 92,25 % |
| **Xylolabs EXL3 5.0 bpw** | **24,75 GB** | **45,55 GB** | **0,0665** | **0,2891** | **0,0341** | **92,95 %** |
| Xylolabs Q4_K_M (GGUF) | 23,29 GB | 35,76 GB | 0,1066 | 0,4239 | 0,0529 | 90,94 % |
| Xylolabs EXL3 4.0 bpw | 20,55 GB | 41,35 GB | 0,0937 | 0,3593 | 0,0519 | 91,32 % |
| Xylolabs IQ4_XS (GGUF) | 20,07 GB | 32,54 GB | 0,1313 | 0,4867 | 0,0678 | 89,65 % |
| Xylolabs Q3_K_M (GGUF) | 19,03 GB | 31,44 GB | 0,1582 | 0,5690 | 0,0873 | 88,55 % |
| Xylolabs IQ3_XXS (GGUF) | 16,80 GB | 29,20 GB | 0,1968 | 0,6462 | 0,1192 | 87,02 % |
| Xylolabs EXL3 3.0 bpw | 16,34 GB | 37,14 GB | 0,1623 | 0,4853 | 0,0999 | 88,11 % |
| Xylolabs IQ2_M (GGUF) | 14,76 GB | 27,17 GB | 0,2692 | 0,7664 | 0,1740 | 84,59 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los resultados completos del modelo base están referenciados externamente en el repositorio `inclusionAI/Agent-Venus` (apartado de benchmarks).

## Requisitos de hardware

- VRAM: 24,2 GiB con contexto de 32 768 tokens en la configuración de referencia de TabbyAPI; los pesos de la cuantización ocupan 24,75 GB.
- GPU recomendadas: NVIDIA H200 (156 tok/s con 32 768 tokens de contexto según la model card); cualquier NVIDIA con 32 GB de VRAM, como H100 de 80 GB (sobra) o RTX 5090 de 32 GB, que es el segmento objetivo declarado del autor.
- No cabe en GPUs de consumo con 24 GB (RTX 4090, RTX 3090) en esta cuantización; sí caben las variantes EXL3 4.0 bpw (20,55 GB de pesos) o IQ4_XS (20,07 GB), aunque la tabla de precisión indica mayor degradación.
- Lectura de disco: la tabla de n-gramas de 20,8 GB se lee del almacenamiento y no ocupa VRAM; el autor recomienda SSD.
- Opciones de despliegue: TabbyAPI con ExLlamaV3 (flujo documentado, con `--vision true` y `--cache-size 32768`). Para las cuantizaciones GGUF hermanas se usaría llama.cpp/Ollama, pero esta variante EXL3 no es compatible con esos motores.
- Throughput de referencia: 156 tok/s en una H200 con 32 768 tokens de contexto. Latencia no publicada.

## Comparativa con modelos similares

La información disponible no incluye datos de otros modelos de la misma categoría (tamaño o tarea), por lo que la comparación se limita a variantes cuantizadas del mismo modelo base.

| Variante | Tamano de pesos | Formato | Motor | Mean KL | Top-1 | Uso comercial |
|---|---:|---|---|---:|---:|---|
| EXL3 5.0 bpw (esta) | 24,75 GB | Safetensors EXL3 | TabbyAPI / ExLlamaV3 | 0,0665 | 92,95 % | Apache-2.0, sí |
| EXL3 4.0 bpw | 20,55 GB | Safetensors EXL3 | TabbyAPI / ExLlamaV3 | 0,0937 | 91,32 % | Apache-2.0, sí |
| GGUF Q5_K_M | 26,63 GB | GGUF | llama.cpp / Ollama | 0,0803 | 92,25 % | Apache-2.0, sí |
| GGUF Q4_K_M | 23,29 GB | GGUF | llama.cpp / Ollama | 0,1066 | 90,94 % | Apache-2.0, sí |

La comparativa frente a otros modelos de la misma familia (por ejemplo, Agent-Venus-125BA6B) o frente a otros agentes multimodales MoE no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo se declaran inglés y chino; el rendimiento en castellano no está documentado y no debe asumirse.
- Riesgo de alucinación en uso agéntico: la evaluación publicada mide fidelidad frente a BF16, no la tasa de errores semánticos en producción.
- La cuantización EXL3 5.0 bpw descarta información frente a BF16 (Mean KL 0,0665, Top-1 92,95 %); para tareas sensibles a formato de tool calls conviene revisar el indicador Tool calls, que empeora respecto a Q6_K de referencia en despliegues que requieran salida JSON estricta.
- Restricción de motor: el formato EXL3 solo se ejecuta con ExLlamaV3/TabbyAPI; no es compatible con vLLM, TGI, llama.cpp ni Ollama.
- Dependencia de disco: 20,8 GB de n-gramas leídos en file system local; en almacenamiento lento o de red cabe esperar latencia adicional.
- Requisito mínimo de 32 GB de VRAM para la configuración de 32 768 tokens; sin esa memoria hay que recortar contexto o pasar a 4.0/3.0 bpw.
- La licencia Apache-2.0 cubre el modelo y la cuantización; los modelos de seguridad y las marcas asociadas (Agent-Venus, Xylolabs) se rigen por sus propias condiciones en NOTICE.
- El repositorio tiene pocas descargas (72) y un único like en el momento de la consulta; conviene validar reproducibilidad y versiones de TabbyAPI fijadas (commit 263a740) antes de llevar a producción.
- El modelo base va marcado como cuantizado desde `inclusionAI/Agent-Venus-35BA3B` (revisión `b462b7c0`); cambios futuros del original no están reflejados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Variante hermana 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- GGUF de Xylolabs: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF
- Guía de ejecución Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/agent-venus-35ba3b-exl3-5.0bpw/
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de cuantizaciones Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico (arXiv:2612.39625): https://arxiv.org/pdf/2612.39625
- Página del proyecto Agent-Venus: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio Agent-Venus: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo de clic en macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- Licencia Apache 2.0: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE

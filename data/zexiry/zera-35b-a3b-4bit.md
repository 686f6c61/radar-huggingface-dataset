# Zexiry/Zera-35B-A3B-4bit

## Resumen

Zera-35B-A3B-4bit es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Zexiry, obtenido mediante un ajuste fino con QLoRA sobre el modelo cuantizado `mlx-community/Qwen3.6-35B-A3B-4bit`. El adaptador QLoRA se ha fusionado en los pesos finales, por lo que se distribuye como un modelo autónomo listo para inferencia sin necesidad de cargar adaptadores separados. Cuenta con 34,66 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional.

El modelo está orientado a conversación natural, programación, seguimiento de instrucciones y una identidad consistente denominada "Zera". Su formato es MLX en cuantización de 4 bits, lo que lo hace adecuado para ejecución en hardware Apple Silicon. La licencia Apache 2.0 facilita su uso comercial y su integración en proyectos de código abierto.

Su relevancia radica en ofrecer una alternativa ligera y ejecutable localmente para tareas de asistencia conversacional y generación de código, con un coste de inferencia reducido gracias a la arquitectura MoE y a la cuantización de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), basada en Qwen3.6 (qwen3_5_moe) |
| Parametros totales | 34,66B |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX, safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) derivada de Qwen3.6, con 34,66 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. Esta configuración permite mantener una alta capacidad de representación mientras se reduce el coste computacional por token durante la inferencia. El modelo parte de la versión cuantizada a 4 bits `mlx-community/Qwen3.6-35B-A3B-4bit` y se ajusta mediante QLoRA, cuyo adaptador se fusiona posteriormente en los pesos del modelo base.

El entrenamiento combina un currículo de datos que incluye ejemplos de identidad y asistente general escritos a mano, respuestas preferidas del conjunto `argilla/ultrafeedback-binarized-preferences-cleaned` (licencia MIT) y ejemplos de programación verificados con tests del conjunto `nvidia/OpenCodeInstruct` (licencia CC-BY-4.0). Se reportan métricas de evaluación sobre datos reservados: pérdida de respuesta de 0,571 y perplejidad de 1,769. No se especifican detalles sobre el número total de tokens de entrenamiento ni sobre el uso de técnicas de RLHF o DPO más allá de la inclusión de datos de preferencias.

## Capacidades

- Generación de texto conversacional en inglés con una identidad consistente ("Zera").
- Programación: generación y asistencia en código, respaldada por ejemplos verificados con tests del conjunto OpenCodeInstruct.
- Seguimiento de instrucciones en tareas de asistente general.
- Razonamiento y respuesta a preguntas de carácter general.
- Soporte de modo "thinking" configurable mediante la plantilla de chat (parámetro `enable_thinking`).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni capacidades de agente multi-paso.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `mlx-lm` en equipos Apple Silicon, gestionando conversaciones multi-turno mediante la plantilla de chat integrada y la identidad configurable vía mensaje de sistema.
- Generación de código en entornos de desarrollo locales: su ajuste con ejemplos de programación verificados lo hace adecuado para autocompletar funciones, explicar fragmentos de código o proponer correcciones durante el desarrollo, sin depender de servicios en la nube.
- Prototipado de chatbots con identidad personalizada: al incluir ejemplos de identidad en el entrenamiento, puede utilizarse como base para asistentes con personalidad definida en aplicaciones de escritorio o herramientas internas.
- Educación y tutoría técnica: puede responder preguntas de programación y conceptos generales en inglés, con la ventaja de ejecutarse localmente y preservar la privacidad de las consultas.
- Evaluación de modelos MoE cuantizados: sirve como referencia práctica para investigadores que quieran medir el impacto del ajuste QLoRA sobre un modelo MoE de 4 bits en tareas conversacionales y de código.
- Integración en pipelines de generación de texto offline: al no requerir conexión a internet ni adaptadores separados, puede desplegarse en entornos aislados para tareas de generación de documentación técnica o resúmenes en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de evaluación interna sobre datos reservados:

| Metrica | Valor |
|---|---|
| Held-out answer loss | 0,571 |
| Held-out perplexity | 1,769 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 19,5 GB en cuantización de 4 bits, lo que da una referencia del espacio en disco necesario.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documenta soporte para GPU NVIDIA.
- Cabe en equipos consumer con Apple Silicon y memoria unificada suficiente para cargar los pesos de 4 bits (referencia: repositorio de 19,5 GB).
- Opciones de despliegue: `mlx-lm` (librería oficial para inferencia MLX). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Zera-35B-A3B-4bit | 34,66B totales / ~3B activos | No disponible | Apache 2.0 | MLX 4-bit | Hugging Face (Zexiry) |
| Qwen3.6-35B-A3B-4bit (base) | 35B totales / ~3B activos | No disponible | No disponible en la informacion | MLX 4-bit | Hugging Face (mlx-community) |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base `mlx-community/Qwen3.6-35B-A3B-4bit` es la referencia directa más cercana, ya que Zera se obtiene mediante ajuste QLoRA sobre él. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Las respuestas generadas pueden ser incorrectas; se recomienda verificar afirmaciones factuales importantes y revisar el código generado antes de usarlo en producción.
- El modelo está entrenado y etiquetado únicamente para inglés, por lo que su rendimiento en otros idiomas no está garantizado.
- No se documenta la longitud de contexto soportada, lo que supone una incertidumbre para aplicaciones que requieran ventanas extensas.
- No se documenta soporte de tool calling ni de razonamiento multi-paso con agentes, lo que limita su uso en flujos automatizados complejos.
- El formato MLX restringe su despliegue a hardware Apple Silicon; no hay evidencia de compatibilidad con ecosistemas CUDA.
- Aunque la licencia Apache 2.0 permite uso comercial, los datos de entrenamiento incluyen conjuntos con licencias propias (MIT y CC-BY-4.0) cuyas condiciones deben respetarse.
- El número de descargas (13) y likes (1) es muy bajo, por lo que el modelo carece de validación comunitaria extensa.
- El recuento de parámetros no está verificado según la información de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Zexiry/Zera-35B-A3B-4bit
- Modelo base: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- Dataset de preferencias: https://huggingface.co/datasets/argilla/ultrafeedback-binarized-preferences-cleaned
- Dataset de programación: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
